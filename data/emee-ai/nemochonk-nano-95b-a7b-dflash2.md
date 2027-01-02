# emee-ai/NemoChonk-Nano-95B-A7B-DFlash2

## Resumen

NemoChonk-Nano-95B-A7B-DFlash2 es un modelo borrador (drafter) de decodificacion especulativa DFlash 2 desarrollado por emee-ai para el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview. No genera texto de forma autonoma: se ejecuta junto al modelo objetivo y propone hasta 15 tokens candidatos por paso (bloque de 16, causal dentro del bloque), que el modelo objetivo verifica y acepta o rechaza. Su funcion es acelerar la inferencia reduciendo el numero de pasos de verificacion necesarios para producir la misma salida.

El borrador tiene 560M de parametros en BF16 (checkpoint de 1,12 GB) y una arquitectura de 5 capas decoder estilo Qwen3 con atencion de ventana deslizante de 2.048 tokens y 2 cabezas KV, lo que mantiene una cache KV acotada de 5.120 bytes por token (aproximadamente 11 MiB por peticion con independencia de la longitud de contexto). Se entreno desde cero sobre salidas del propio modelo objetivo, con unos 1.000 millones de tokens vistos en tres etapas: datos generales, contexto largo y codigo/agentes.

Su relevancia practica reside en la mejora de aceptacion medida: 3,094 tokens generados por paso de verificacion de media (3,481 en modo greedy) frente a 2,430 (2,585 greedy) del cabezal MTP-3 nativo del modelo objetivo, con picos de 4,434 en GSM8K. La licencia es la Mistral 5 Ecosystem Open Weight License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 5 capas estilo Qwen3, con atencion de ventana deslizante y convoluciones dinamicas por capa |
| Parametros totales | 560M (checkpoint BF16 de 1,12 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de atencion de 2.048 tokens por capa; la cache KV queda acotada por la ventana (11,2 MiB por peticion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el checkpoint publicado es BF16) |
| Idiomas soportados | No disponibles (el drafter no genera texto; hereda el tokenizador e idiomas del modelo objetivo) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Cabezas de atencion | 16 query heads, 2 KV heads, head dim 128 |
| MLP | SiLU-gated, intermedio 6.144 |
| Hidden size | 3.072 (igual que el objetivo; embedding y LM head compartidos, no almacenados) |
| Bloque de borrador | 16 filas: anchor (ultimo token confirmado) + 15 posiciones enmascaradas (mask token 999) |
| Features del objetivo | Readouts normalizados de las capas 5, 21, 39, 57 y readout final (72), concatenados (15.360) y proyectados por `fc` |
| Convoluciones dinamicas | Kernel 2 por capa, group size 16 (`attention_conv`, `mlp_conv`) |
| Selector de candidatos | Rank 256, top-K 32 candidatos por posicion; puntua una retícula de 15 × 32 × 32 |

## Arquitectura y entrenamiento

El drafter sigue una arquitectura de 5 capas decoder Qwen3 con q/k RMSNorm, RoPE con theta 10.000 sobre las posiciones de borrador, atencion con 16 cabezas de consulta y 2 cabezas KV (head dim 128) y ventana deslizante de 2.048 en todas las capas. Incorpora convoluciones dinamicas por capa (kernel 2, grupo 16) en atencion y MLP, y un selector de candidatos de rank 256 que puntua una reticula de 15 x 32 x 32 de candidatos sucesivos. La condicion de contexto proviene de los readouts normalizados del modelo objetivo en las capas 5, 21, 39 y 57 mas el readout final (capa 72), concatenados en un vector de 15.360 dimensiones y proyectados mediante `fc`. Es critico que el motor proporcione las entradas de mezclador normalizadas (`tap_mode: readout`); pasar salidas de capa da features incorrectas.

El entrenamiento es completamente on-policy: NemoChonk genero todas las respuestas (fork de Mistral vLLM, 25 % greedy y 75 % muestreado con T=1 y min-p 0.005). La etapa 1 se entreno desde cero con 118.167 secuencias y 480,5 millones de tokens (388,5M generados) de una mezcla de chat, codigo, matematicas, razonamiento y agentes, 2 epocas (aprox. 1B tokens vistos, 8.440 pasos, LR pico 6e-4, 7,9 h en 7 x H200). La etapa 2 se centro en contexto largo con 13.892 rollouts (41,4M tokens generados) sobre prompts de 1K a 28K tokens (continuacion de libros, ordenacion de secciones, completado de codigo de repositorio, seleccion de mejor respuesta, instrucciones sobre documentos largos), 1.600 pasos. La etapa 3 abordo codigo y contextos agenticos con 109.184 secuencias, incluyendo preguntas de programacion competitiva (15.945 prompts de Nemotron-SFT-Competitive-Programming-v2), ejercicios de Exercism y Text-to-SQL, CodeFeedback-Filtered-Instruction, Magicoder-OSS-Instruct-75K y CodeX-7M-Non-Thinking, mas 18.469 rollouts de trayectorias agenticas largas (AgentTrove) y rejuego de etapas previas. La objetivo de entrenamiento es KL forward desde la distribucion T=1 del modelo objetivo al drafter sobre el vocabulario completo, con pesos de posicion exp(−(j−1)/7), mas una KL restringida a candidatos para el selector; 512 anchors por secuencia, AdamW con warmup-stable-decay. La descontaminacion se hizo con 13-gramas de palabras contra SPEED-Bench v1.1, LiveCodeBench v6 y los seis datasets estandar.

## Capacidades

- Decodificacion especulativa: propone 15 tokens candidatos por paso (bloque de 16) que el modelo objetivo verifica en paralelo.
- Aceleracion de generacion con independencia de la longitud de contexto: la cache KV del borrador es constante (5.120 B/token en BF16), por lo que el coste de memoria del drafter no crece con el contexto.
- Aceptacion elevada en tareas de razonamiento, matematicas, codigo y conversacion (ver benchmarks).
- Funcionamiento en contexto largo: entrenado con prompts de hasta 28K tokens y rollouts agenticos largos.
- Codigo y tareas de programacion: entrenado con datos de programacion competitiva, Exercism, Text-to-SQL y completado de repositorio.
- Mejor rendimiento en modo greedy (3,481 tokens aceptados por paso de media) que en muestreo T=1 (3,094).
- No soporta generacion autonoma ni tool calling por si mismo; depende del modelo objetivo para tokenizador, embeddings y LM head.
- Capacidades multilinguies: no disponibles (heredadas del modelo objetivo).

## Casos de uso

- Despliegue de alto throughput del modelo objetivo NemoChonk-Nano-95B-A7B-Preview: integrar el drafter en el motor (ONNX Runtime GenAI Engine) para reducir el numero de pasos de verificacion por peticion, con una mejora de aceptacion de 2,430 a 3,094 tokens por paso frente al MTP-3 nativo.
- Servicio de matematicas y razonamiento: en GSM8K la aceptacion media alcanza 4,085 (4,434 en greedy), lo que hace al drafter especialmente adecuado para cargas de trabajo con generaciones largas de razonamiento encadenado.
- Generacion de codigo en produccion: HumanEval (3,081) y MBPP (2,948) muestran un incremento de aceptacion de aproximadamente un 28 % sobre MTP-3, apto para completado de codigo y pipelines de CI/CD donde la latencia importa.
- Agentes de multiples pasos con contexto largo: entrenado sobre trayectorias agenticas (AgentTrove, SWE-smith, r2egym) de 2K a 27K tokens, lo que permite acelerar bucles de razonamiento de agente con ventanas largas sin penalizacion de memoria en el drafter.
- Atendiendo a chatbots multi-turno: MT-Bench con 80 conversaciones muestra 2,536 tokens por paso (2,855 greedy); el borrador acelera conversaciones de largo alcance manteniendo solo 11,2 MiB por peticion de cache KV.
- Despliegue con alta concurrencia: gracias a la cache KV acotada por la ventana, el drafter escala en memoria con el numero de peticiones concurrentes (medido con concurrencia 4 en H200) y no con la longitud de cada peticion.
- Evaluacion y comparacion de sistemas de decodificacion especulativa: el checkpoint sirve como referencia reproducible con datos oficiales de aceptacion (2.430 llamadas en 6 datasets) y configuracion documentada.

## Benchmarks y rendimiento

Resultados de aceptacion (AL = tokens de salida / pasos de verificacion, sumado sobre todas las llamadas del dataset), medidos en ONNX Runtime GenAI Engine sobre H200 con 15 tokens de borrador por paso, concurrencia 4, reasoning effort high, generacion hasta EOS con limite de 8.192 tokens (16.384 en AIME). T=1.0 con top-k 20 y top-p 0.95.

| Dataset | Llamadas | AL, T=1.0 | AL, greedy | MTP-3 AL, T=1.0 | MTP-3 AL, greedy |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 4,085 | 4,434 | 2,538 | 2,648 |
| MATH-500 | 500 | 3,116 | 3,479 | 2,554 | 2,703 |
| AIME 2026 | 30 | 2,480 | 3,020 | 2,362 | 2,539 |
| HumanEval | 164 | 3,081 | 3,475 | 2,398 | 2,615 |
| MBPP | 257 | 2,948 | 3,304 | 2,342 | 2,533 |
| MT-Bench | 160 turnos (80 conversaciones) | 2,536 | 2,855 | 2,168 | 2,339 |
| Agregado (6) | 2.430 | **3,094** | **3,481** | 2,430 | 2,585 |

Notas: MT-Bench turno 2 reproduce la respuesta propia del turno 1. 67 prompts comparten tres o mas 13-gramas con un prompt de entrenamiento; eliminarlos cambia la AL agregada como mucho 0,005 (3,092 / 3,486). La AL depende del motor, prompts y ajustes de muestreo, por lo que no es comparable entre model cards con configuraciones distintas.

## Requisitos de hardware

- Memoria del drafter: 1,12 GB para el checkpoint BF16; la cache KV del borrador es de 5.120 B/token en BF16 y queda acotada por la ventana de 2.048 tokens (aproximadamente 11,2 MiB por peticion), con independencia de la longitud de contexto.
- El consumo dominante en inferencia corresponde al modelo objetivo; el drafter apenas anade memoria.
- GPU de referencia para las mediciones publicadas: NVIDIA H200; el entrenamiento se realizo en 7 x H200.
- Requisitos de VRAM del modelo objetivo no disponibles en la informacion proporcionada (el alcance del recuento de parametros de 95B/A7B no esta verificado y no debe inferirse el tamano de los pesos ni la VRAM a partir de el).
- Cabe en GPU consumer: no disponible (depende del modelo objetivo; el drafter por si solo ocupa 1,12 GB).
- Opciones de despliegue: ONNX Runtime GenAI Engine (motor usado en las mediciones, con anillo de cache KV); el drafter debe recibir features con `tap_mode: readout`. Soporte de vLLM, llama.cpp, Ollama y TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles de forma directa; la metrica publicada es la aceptacion (AL) por paso de verificacion. La AL agregada mejora de 2,430 a 3,094 respecto al MTP-3 nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto efectivo | Rendimiento (AL agregada) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-DFlash2 (este) | 560M | Ventana 2.048; cache KV 11,2 MiB/peticion | 3,094 (T=1) / 3,481 (greedy) | mistral-5-ecosystem-open-weight-license | publico en Hugging Face |
| MTP-3 (cabezal nativo del modelo objetivo) | no disponible | no disponible | 2,430 (T=1) / 2,585 (greedy), con 3 tokens de borrador | no disponible | integrado en el modelo objetivo |
| Otros drafters DFlash 2 para el mismo modelo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Drafters especulativos para modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Unico comparable documentado: el cabezal MTP-3 del propio modelo objetivo, frente al cual el drafter mejora la aceptacion entre un 28 % y un 45 % segun modo de muestreo y dataset.

## Limitaciones y advertencias

- El drafter no genera texto por si mismo ni funciona sin el modelo objetivo; depende de tokenizador, embeddings, LM head y features del objetivo.
- El motor de inferencia debe implementar `tap_mode: readout`; pasar salidas de capa en lugar de las entradas normalizadas de mezclador entrega features incorrectas al drafter y degrada la aceptacion.
- La aceptacion (AL) depende del motor, de los prompts y de los ajustes de muestreo, por lo que no es directamente comparable con otras model cards.
- Se detectaron 67 prompts de evaluacion con solapamiento de 13-gramas con el entrenamiento; el impacto publicado sobre AL agregada es de hasta 0,005.
- Rendimiento inferior en AIME 2026 (2,480 en T=1) frente a GSM8K (4,085): la aceptacion cae en tareas de razonamiento muy largo con generaciones de mayor longitud.
- Idiomas soportados: no disponibles; el comportamiento multilingue depende enteramente del modelo objetivo.
- Licencia Mistral 5 Ecosystem Open Weight License: existen restricciones para uso comercial que deben revisarse en el enlace a la licencia del modelo base; el autor etiqueta la licencia como "other".
- Riesgo de alucinacion y sesgos: el drafter propone candidatos y el modelo objetivo verifica, pero la calidad final de la salida depende del modelo objetivo; no se documentan sesgos propios.
- Recuento de parametros del modelo objetivo no verificado; no deben inferirse tamano de pesos ni requisitos de VRAM para el modelo completo a partir de la etiqueta 95B-A7B.
- Sin metricas publicadas de latencia ni throughput absolutos; la mejora se mide solo en tokens aceptados por paso de verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emee-ai/NemoChonk-Nano-95B-A7B-DFlash2
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada
