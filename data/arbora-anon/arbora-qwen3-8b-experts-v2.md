# arbora-anon/arbora-qwen3-8b-experts-v2

## Resumen

Arbora Qwen3-8B Experts v2 es un modelo drafter de decodificacion especulativa publicado por el usuario arbora-anon, asociado a la revision anonima del paper "Arbora: Candidate-Aware Mixture of Speculators for Block Diffusion Drafters". No es un modelo de lenguaje autonomo: es un componente auxiliar que se acopla a un modelo objetivo Qwen3-8B para proponer bloques de tokens candidatos que el modelo grande verifica, acelerando la generacion sin alterar la distribucion de salida.

El modelo parte del drafter congelado z-lab/Qwen3-8B-DFlash-b16 (un drafter de difusion por bloques) y le anade ocho expertos Arbora por capa, implementados como MLPs de un octavo de ancho, junto con un scorer de caminos que sustituye al selector de caminos original. El checkpoint corresponde al paso 2.000 de entrenamiento y es el fichero que carga la fila "Arbora" de la evaluacion del paper.

Con 1.924.711.720 parametros reales en safetensors y un repositorio de 3,8 GB, es un modelo compacto pensado para servir en la misma GPU que el modelo objetivo. Su relevancia es experimental: materializa una tecnica de aceleracion de inferencia (mixture of speculators sobre drafter de difusion de bloques) con licencia Apache 2.0, aunque su soporte practico depende enteramente del codigo de serving del proyecto Arbora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa sobre Qwen3-8B DFlash2 (difusion por bloques) con ocho expertos Arbora por capa (MLPs de un octavo de ancho) y scorer de caminos |
| Parametros totales | 1.924.711.720 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura es un drafter de difusion por bloques (DFlash2) congelado al que se injertan ocho expertos por capa, cada uno un MLP de un octavo de ancho, y un scorer de caminos que reemplaza al selector de caminos del diseno previo. El modelo no genera texto de forma autonoma: propone tokens candidatos por bloque que el modelo objetivo Qwen3-8B valida, de modo que la calidad del drafter se mide por tasa de aceptacion y aceleracion efectiva, no por perplejidad.

El entrenamiento se realizo sobre las propias respuestas del modelo objetivo: el release de codigo describe la receta y los scripts que construyen los datos de entrenamiento a partir de un fichero de prompts. El checkpoint publicado corresponde al paso 2.000. No se especifican en la informacion disponible el volumen de tokens, la composicion del dataset ni si se emplearon RLHF o DPO; tampoco se detalla la innovacion del scorer de caminos mas alla de su funcion de sustitucion.

## Capacidades

- Decodificacion especulativa: propone bloques de tokens candidatos que el modelo objetivo Qwen3-8B verifica, acelerando la inferencia sin modificar la distribucion final de tokens.
- Mezcla de especuladores: ocho expertos Arbora por capa, con un scorer de caminos que selecciona la propuesta mas probable de forma consciente del candidato.
- Integracion con el stack Arbora: se carga mediante el script de serving del proyecto (`serve.sh`) con el identificador `qwen3-8b-experts-path-scorer` o `qwen3-8b-experts`.
- No soporta generacion de texto, tool calling, agentes, vision ni audio por si mismo: hereda las capacidades del modelo objetivo al que acompana.
- Capacidades multilingues: no disponibles como propiedad propia del drafter.

## Casos de uso

- Aceleracion de inferencia de Qwen3-8B en produccion: desplegar el drafter junto al modelo objetivo para reducir la latencia por token en tareas de generacion larga, siempre que la tasa de aceptacion del drafter sea alta.
- Servicio de chat de baja latencia: usar la decodificacion especulativa para recortar el tiempo hasta el primer bloque completo en conversaciones multi-turno, manteniendo la calidad del modelo objetivo.
- Generacion de codigo interactiva: reducir la latencia percibida en asistentes de autocompletado o generacion de funciones donde el coste por token es critico.
- Investigacion en decodificacion especulativa: servir como checkpoint de referencia para reproducir la fila "Arbora" del paper y comparar variantes de drafter (selector frente a scorer de caminos).
- Experimentos de mezcla de expertos en drafters: evaluar el impacto de ocho expertos de un octavo de ancho por capa frente a un drafter denso equivalente.
- Evaluacion de pipelines de serving: integrar en el stack Arbora para medir throughput y tasa de aceptacion en distintas cargas antes de adoptar la tecnica en un despliegue real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB solo para los pesos en precision de entrenamiento (1,92 mil millones de parametros en safetensors); debe sumarse la VRAM del modelo objetivo Qwen3-8B (unos 16 GB en bf16, menos si se cuantiza).
- GPU recomendadas: el drafter debe residir en la misma GPU que el modelo objetivo; una A100 40 GB, H100 o L40S permiten alojar ambos con holgura.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar el drafter y el modelo objetivo en bf16 de forma ajustada; con cuantizacion del objetivo es viable en GPUs de 16 GB.
- Opciones de despliegue: el proyecto Arbora proporciona `arbora/serving/serve.sh` con los nombres locales `qwen3-8b-experts-path-scorer` y `qwen3-8b-experts`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; dependen de la tasa de aceptacion del drafter y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arbora-qwen3-8b-experts-v2 | 1.924.711.720 | no disponible | Drafter especulativo para Qwen3-8B | Apache 2.0 | Hugging Face (92 descargas) |
| z-lab/Qwen3-8B-DFlash-b16 | no disponible | no disponible | Drafter DFlash2 base, congelado | no disponible | Hugging Face |
| Qwen3-8B (modelo objetivo) | 8 mil millones | no disponible | Modelo de lenguaje generativo | no disponible | Hugging Face |

La comparacion con otros drafters especulativos publicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje autonomo: sin el modelo objetivo Qwen3-8B y el codigo de serving de Arbora no produce salidas utiles.
- El checkpoint corresponde al paso 2.000 de un entrenamiento en curso o parcial; no se documenta si es el punto final ni su curva de convergencia.
- Entrenado sobre respuestas del propio modelo objetivo, lo que puede limitar la tasa de aceptacion fuera del dominio de esos datos.
- No se documentan sesgos, tasas de alucinacion ni comportamiento multilingue del drafter; cualquier sesgo del texto final proviene del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto depende de codigo bajo revision anonima cuya estabilidad y soporte no estan garantizados.
- El paper esta en revision anonima: los resultados citados no han pasado revision por pares y la reproducibilidad depende de un repositorio anonimo.
- Solo 92 descargas y 0 likes en el momento de la consulta: ecosistema minimo, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbora-anon/arbora-qwen3-8b-experts-v2
- Modelo base: https://huggingface.co/z-lab/Qwen3-8B-DFlash-b16
- Codigo e instrucciones del proyecto Arbora: https://anonymous.4open.science/r/arbora-7ABE
