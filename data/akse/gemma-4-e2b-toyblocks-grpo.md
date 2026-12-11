# akse/gemma-4-e2b-toyblocks-grpo

## Resumen

`akse/gemma-4-e2b-toyblocks-grpo` es un ajuste fino de `google/gemma-4-E2B-it` especializado en planificacion de manipulacion robotica 3D sobre mesa ("tabletop"). Lo desarrolla el usuario akse en el contexto de la WhiteCircle Halo Competition (pista `ft-gemma` + `modal`) y se post-entrena con el framework Halo. El modelo recibe una descripcion textual del estado de la mesa y devuelve un razonamiento breve seguido de una secuencia JSON ejecutable de habilidades (`stack`, `place_on_table`, `flip`, `rotate`) sobre coordenadas 3D y el grupo de orientacion del cubo O24 (24 estados).

El problema que resuelve es la planificacion de secuencias de habilidades para un brazo Franka DROID en el entorno ToyBlocks (Isaac Lab + cuRobo), donde un LLM generico falla casi por completo (0,94 % de exito en bucle abierto). Tras SFT y varias rondas de GRPO offline con verificacion por recompensa (RLVR), el modelo alcanza un 93,43 % en bucle abierto y un 95,38 % en bucle cerrado sobre bloques no vistos, y un 80,0 % de episodios superados en ejecucion fisica real.

Es relevante ahora porque demuestra que un modelo de apenas 5.104 millones de parametros (etiquetado como "2B" por su familia E2B) puede resolver planificacion espacial de varios pasos con RL verificable y recuperacion multi-turno, sin necesidad de modelos de frontera. El checkpoint es puramente textual (no usa la torre de vision del modelo base) y esta pensado para investigacion en robotica y planificacion espacial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4 E2B), ajuste fino completo |
| Parametros totales | 5.104.297.539 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada y salida en ingles tecnico por el dataset) |
| Licencia | Gemma License |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer decoder-only de la familia Gemma 4 con variante "E2B" (efectiva de 2B), y se somete a un ajuste fino de parametros completos. Aunque el tag de pipeline es `image-text-to-text`, la model card describe explicitamente un planificador "pure-text": la entrada es una descripcion textual del estado de la mesa y la salida es razonamiento entre etiquetas think seguido de una secuencia JSON de habilidades. No se documenta el uso de la torre de vision en este checkpoint.

El entrenamiento consta de tres etapas. La etapa 1 es SFT de 3 epocas sobre 4.936 demostraciones CoT verificadas con 2 a 8 pasos de habilidad. La etapa 2 es GRPO offline iterativo con WARM (alpha = 0,70) sobre prompts filtrados por contraste (`max(r) >= 0.90`, `min(r) < 0.85`), anclaje KL (`kl_beta = 0.10`, `lr = 1e-6`), perdida `z_norm` + `grpo` con `best_completion_emphasis` de 1,3 a 1,35, usando 4.936 prompts base mas 4.432 prompts RLVR dificiles minados de tipo `rotate` y de 7 a 8 pasos. La etapa 3 es GRPO offline multi-turno ramificado en bucle cerrado (`mt-grpo-r1`, este checkpoint) sobre 6.548 grupos de contraste puro, incluidos 1.729 trayectorias de recuperacion de turno 2 y 3 ramificadas a partir de fallos reales del simulador en el turno 1. El entrenamiento se ejecuto en Modal con 1x H100 y 1x RTX-PRO-6000.

## Capacidades

- Generacion de planes de manipulacion robotica en formato JSON ejecutable con las habilidades `stack`, `place_on_table`, `flip` y `rotate`.
- Razonamiento espacial sobre coordenadas 3D y el grupo de orientacion del cubo O24 (24 estados).
- Razonamiento explicito breve mediante etiquetas think antes de la accion.
- Planificacion multi-paso de 2 a 8 habilidades, con generalizacion fuera de distribucion hasta 8 a 12 pasos.
- Recuperacion en bucle cerrado multi-turno: corrige planes tras observar fallos del simulador en turnos 2 y 3.
- Descubrimiento de planes mas cortos que el experto de referencia (en el 55,9 % de los episodios resueltos de 8 o mas pasos).
- No soporta vision, audio ni tool calling general: es un planificador textual de dominio especifico.

## Casos de uso

- Planificacion de apilamiento de bloques en simulacion: el modelo genera la secuencia de `stack` y `place_on_table` con coordenadas y orientaciones O24, adecuado porque fue entrenado sobre 4.936 demostraciones verificadas de ToyBlocks.
- Ejecucion fisica en brazo Franka DROID con Isaac Lab + cuRobo: sirve como planificador de alto nivel que emite habilidades ejecutables; logro 80,0 % de episodios superados en 60 rollouts fisicos sobre escenas no vistas.
- Recuperacion ante fallos en bucle cerrado: con `max_turns=4` el modelo reacciona a fallos del simulador en turnos 2 y 3, alcanzando 95,38 % en bucle cerrado frente a 93,43 % en bucle abierto.
- Generalizacion a horizontes largos: para tareas de 9 o mas pasos (fuera del techo de entrenamiento de 8) alcanza 49,4 % estricto, util en entornos donde no se dispone de demostraciones largas.
- Investigacion en RL verificable para robotica: el pipeline SFT + GRPO offline + WARM + multi-turno sirve como receta reproducible para post-entrenar modelos pequenos con recompensas de simulador.
- Generacion de datos sinteticos de planificacion: sus planes pueden usarse como profesor para destilar otros modelos o para aumentar el dataset `akse/llm4toyblocks`.
- Evaluacion comparativa de planificadores espaciales: sirve como baseline fuerte de 5B parametros frente a LLM genericos, que rinden por debajo del 4 % en la misma tarea.

## Benchmarks y rendimiento

Resultados reportados en la model card (exito de episodio, salvo indicacion):

| Evaluacion | Base gemma-4-E2B-it | SFT pre-GRPO | Post-GRPO (este modelo) |
|---|---:|---:|---:|
| Modal 3 semillas, bucle abierto (1 turno), test_ood 426 episodios | 0,94 % | 87,17 % | 93,43 % |
| Modal 3 semillas, bucle cerrado (max_turns=4, media 1,15 turnos) | 0,94 % | no disponible | 95,38 % (76,87 % rotate, 88,33 % 7-8 pasos) |
| RTX 3090 local, bucle cerrado (max_turns=4, temp=0,2) | 3,99 % | 89,44 % | 96,48 % (100,0 % Medium, 87,16 % Hard, 79,59 % rotate) |
| Robotica fisica, 60 rollouts (10 Easy + 10 Medium + 10 Hard) | 3,3 % | 73,3 % | 80,0 % |
| Robotica fisica, Hard_Test_1k | 0,0 % | 50,0 % | 70,0 % |
| Robotica fisica, pasos 7-8 | 0,0 % | 30,0 % | 50,0 % |
| OOD 8+ pasos (300 episodios) | 0,0 % | 51,0 % | 62,7 % |
| OOD estricto 9+ pasos (n=154) | 0,0 % | 31,8 % | 49,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 10-11 GB solo para pesos (5.104 M parametros); con cache KV y overhead de runtime, unos 12-16 GB.
- Cuantizacion a 8 bits: alrededor de 5-6 GB de pesos; a 4 bits: alrededor de 3 GB. Los tipos exactos de cuantizacion no estan documentados en la model card.
- GPU recomendadas para produccion: H100 o RTX-PRO-6000 (las usadas en entrenamiento); A100 40/80 GB sobrada para inferencia.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) y RTX 4090 (24 GB); la evaluacion local reportada se hizo en RTX 3090.
- Opciones de despliegue: transformers (libreria oficial del checkpoint), vLLM y TGI para servir; llama.cpp/Ollama solo si se generan pesos GGUF, no incluidos en el repo.
- Latencia y throughput: no disponibles. El repo pesa 255,3 GB, lo que sugiere la presencia de multiples checkpoints o estados de entrenamiento ademas de los pesos finales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-e2b-toyblocks-grpo (este) | 5.104 M | no disponible | Planificacion robotica ToyBlocks con RLVR | Gemma License | Hugging Face, 2 descargas |
| google/gemma-4-E2B-it (base) | 5.104 M | no disponible | LLM multimodal generalista | Gemma License | Hugging Face |
| akse/gemma-4-e2b-toyblocks-sft (etapa intermedia) | 5.104 M | no disponible | SFT sin GRPO, mismo dominio | Gemma License | Hugging Face |
| LLM genericos de ~5-7B sin ajuste | variable | variable | Proposito general | variable | variable |

La comparativa cuantitativa directa solo esta disponible frente al modelo base y al checkpoint SFT intermedio, que son los unicos con los que se reportan cifras. No se han publicado comparaciones con otros planificadores roboticos de la literatura en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo genera las cuatro habilidades `stack`, `place_on_table`, `flip` y `rotate` sobre bloques ToyBlocks; fuera de ese entorno no es utilizable.
- Sesgo de idioma: entrenado sobre datos en ingles tecnico; no se documenta soporte multilingue y la ficha no declara idiomas.
- Riesgo de alucinacion de coordenadas y orientaciones: el modelo puede emitir planes JSON sintacticamente validos pero fisicamente invalidos, especialmente en escenas OOD; de ahi la utilidad del bucle cerrado con verificacion en simulador.
- Techo de entrenamiento de 8 pasos: el rendimiento cae al 49,4 % en tareas de 9 o mas pasos.
- Habilidad `rotate` mas debil: 76,87 % en bucle cerrado Modal y 79,59 % en local, frente a 100 % en dificultad Medium.
- Sin vision: a pesar del tag `image-text-to-text`, la model card describe un planificador pure-text; no debe asumirse entrada de imagen.
- Licencia Gemma: uso comercial sujeto a los terminos de la Gemma License, con obligaciones de atribucion y restricciones de uso aceptable.
- Repo de 255,3 GB: el despliegue requiere descargar un volumen grande, probablemente por checkpoints intermedios u optimizador incluidos.
- Adopcion minima: 2 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.
- Fecha de creacion futura (2026-12-08) en los metadatos de Hugging Face, lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akse/gemma-4-e2b-toyblocks-grpo
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/akse/llm4toyblocks
- Dataset original: https://huggingface.co/datasets/allenai/toyblocks-data
- Framework Halo: https://github.com/whitecircle/halo
- WhiteCircle Halo Competition: https://github.com/whitecircle/halo
- Checkpoint SFT intermedio: `akse/gemma-4-e2b-toyblocks-sft` (no se proporciona URL directa en la informacion disponible)
