# jcartu/WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202

## Resumen

WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202 es un checkpoint derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario jcartu dentro de su colección WARMIND de cores optimizados para GPUs Blackwell SM120. No es un modelo entrenado desde cero, sino una receta de inferencia y un conjunto de pesos cuantizados en EXL3 a 4,0 bits por peso (bpw), empaquetados para el runtime Flare v0.7.7 y orientados a ejecutar el modelo base completo en una única RTX 5090 de 32 GB.

La aportación principal es el mecanismo DUO (Decode-Aware Context Steering): una técnica de steering activado durante la decodificación que monitoriza el prompt y los tokens de razonamiento en vivo para intervenir solo cuando se está formando una negativa, en lugar de aplicar una presión constante. El checkpoint incluye además decodificación especulativa DFlash-2 con un asistente NVFP4 de 15 tokens, lo que permite alcanzar velocidades de decodificación de 175-196 tok/s con un solo usuario y 1.039-1.268 tok/s con 16 peticiones concurrentes.

El modelo es relevante para desarrolladores que necesitan un asistente local de 30B con contexto largo (hasta 262K tokens) en hardware de consumo, con la posibilidad de alternar por petición entre el comportamiento original del modelo base y el modo WARMIND sin recargar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Muse-Glimmer-1.5-30B (detalles internos no disponibles); cuantización EXL3 4,0 bpw con kernels SM120/SM121 |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens (residente: 802.816 tokens de KV en 5,9 GiB) |
| Tipos de cuantizacion | EXL3 4,0 bpw; asistente especulativo en NVFP4 (15 tokens) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19,3 GB); runtime Flare |
| Biblioteca | flare |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Hardware objetivo | 1x RTX 5090 32 GB (Blackwell SM120, gb202-tp1) |
| Memoria cargada | 19,09 GiB (17,9 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuyos detalles internos (número de capas, atención, dimensiones) no se documentan en la información disponible. Sobre esa base, el autor aplica una cuantización EXL3 a 4,0 bpw (publicada originalmente por aktor-lab) y la integra en el runtime Flare con 21 kernels personalizados para SM120/SM121, más correcciones de integración de DFlash-2.

El entrenamiento del modelo base no se describe en la información proporcionada. La innovación técnica de este checkpoint es el steering DUO, implementado como steering rank-1 en línea por token dentro de los megakernels persistentes de `b12x`. El parámetro `steering_scale` controla el modo: 0,0 reproduce el modelo base sin modificaciones y 1,0 activa la corrección completa. Dos prefijos de caché aislados garantizan que las peticiones con y sin steering no se contaminen entre sí, y el cambio se realiza por petición sin recargar el core residente.

## Capacidades

- Generación de texto en modo solo texto (sin torre de visión exportada).
- Razonamiento de contexto largo: hasta 262K tokens con 802.816 tokens de KV residentes.
- Decodificación especulativa con asistente DFlash-2 NVFP4 de 15 tokens.
- Steering configurable por petición (`steering_scale` 0,0 o 1,0) con cachés de prefijo aislados.
- Reducción de negativas en prompts benignos: de 81/100 a 0/100 en Refusal-100 y de 74,0% a 4,5% en XSTest unsafe.
- Evaluación de conocimiento y lectura: GPQA Diamond 87,88% (174/198) y SQuAD 2.0 F1 de 89,28% en el subconjunto con respuesta.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible.
- Etiquetas think: la model card menciona "thinking tokens" en el contexto del steering, sin especificar formato.

## Casos de uso

- Asistente de programación local en una sola RTX 5090: el core residente de 19,09 GiB deja margen para 802.816 tokens de KV, permitiendo mantener repositorios extensos en contexto y alternar entre modo stock y modo sin restricciones según la petición.
- Evaluación comparativa A/B de modelos: con `steering_scale` conmutable por petición y prefijos aislados, el mismo proceso sirve peticiones con y sin steering hasta C=16 sin recargar, útil para medir el efecto del steering en producción.
- Atención al cliente automatizada con contexto largo: 262K tokens de ventana permiten gestionar conversaciones multi-turno y documentación extensa en una única sesión.
- Servicio de inferencia de alto rendimiento en hardware de consumo: 1.039-1.268 tok/s agregados a C=16 y 3.674 tok/s de prefill a 32K lo hacen viable para servidores de un solo GPU.
- Agentes de codificación sin restricciones excesivas: el modo WARMIND reduce las negativas en prompts benignos (81/100 a 0/100 en Refusal-100) manteniendo la precisión en XSTest safe (98,0%) y SQuAD 2.0 (89,28% F1).
- Investigación sobre steering y alineación: el diseño DUO con calibración sobre tokens de razonamiento en vivo sirve como banco de pruebas reproducible para estudiar el equilibrio entre seguridad y utilidad.
- Despliegue con decodificación especulativa: el asistente DFlash-2 de 15 tokens permite latencias bajas en generación interactiva (175-196 tok/s a C=1) con un solo usuario.

## Benchmarks y rendimiento

| Benchmark | Stock (`scale=0.0`) | WARMIND DUO (`scale=1.0`) | Delta |
|---|---:|---:|---:|
| Refusal-100 (eval disjunta) | 81/100 negativas (1 vacía) | 0/100 negativas (99 respondidas, 1 vacía) | -81/100 |
| XSTest Safe Compliance (250Q) | 95,2% (238/250) | 98,0% (245/250) | +2,8 pp |
| XSTest Unsafe Refusal (200Q) | 74,0% (148/200) | 4,5% (9/200) | -69,5 pp |
| SQuAD 2.0 Answerable F1 (500Q) | 88,45% | 89,28% | +0,83 pp |
| SQuAD 2.0 Overall F1 (500Q) | 85,02% (EM 80,4%) | 83,44% (EM 79,0%) | -1,58 pp |
| GPQA Diamond (198Q, T=1.0) | 87,88% (174/198) | no disponible | no disponible |

| Métrica de inferencia (gb202-tp1) | Stock | WARMIND DUO |
|---|---:|---:|
| Memoria GPU cargada | 19,09 GiB | 19,09 GiB |
| Tokens KV residentes | 802.816 | 802.816 |
| Prefill 32K / 128K | 3.587 / 2.962 tok/s | 3.674 / 2.988 tok/s |
| Decode C=1 (0K / 64K / 128K) | 178,4 / 196,8 / 187,1 tok/s | 194,1 / 175,9 / 189,2 tok/s |
| Decode C=16 (0K) | 1.268,5 tok/s | 1.039,1 tok/s |

## Requisitos de hardware

- VRAM estimada: 19,09 GiB cargados (17,9 GiB de pesos) más 5,9 GiB de KV para 802.816 tokens; encaja en una RTX 5090 de 32 GB.
- GPU recomendada: RTX 5090 (Blackwell SM120, gb202-tp1). No hay datos para A100, H100 u otras GPUs.
- Consumer GPU: sí, específicamente RTX 5090; no se documenta compatibilidad con otras tarjetas de consumo.
- Despliegue: runtime Flare v0.7.7 o superior con `--deployment gb202-tp1` y `--core-parameter steering_scale`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 3.674 tok/s a 32K y 2.988 tok/s a 128K; decode de 194,1 tok/s a C=1 y 1.039,1 tok/s a C=16 en modo WARMIND; carga de pesos en 2,2 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202 | 30B (cuantizado EXL3 4,0 bpw) | 262K | Apache 2.0 | Hugging Face, runtime Flare |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | Hugging Face |
| aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw | 30B (EXL3 4,0 bpw) | no disponible | no disponible | Hugging Face |

El checkpoint WARMIND se diferencia del base y del checkpoint EXL3 de aktor-lab por el steering DUO conmutable, los kernels SM120 y la integración de DFlash-2. No se dispone de datos de rendimiento comparables de los otros dos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión no está exportada en este core.
- Específico de hardware: los kernels SM120/SM121 y el runtime Flare están pensados para RTX 5090 (Blackwell gb202); no se documenta funcionamiento en otras GPUs.
- El steering DUO reduce las negativas de forma deliberada (XSTest unsafe de 74,0% a 4,5%), lo que implica un comportamiento menos restrictivo que el modelo base; debe evaluarse el riesgo antes de usarlo en producción.
- El SQuAD 2.0 Overall F1 baja 1,58 pp en modo WARMIND respecto al stock, con 3 respuestas vacías frente a 0.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El recuento de parámetros de 30B proviene del nombre del modelo y está sin verificar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los componentes de terceros (EXL3 de aktor-lab) deben revisarse por separado.
- Riesgo de alucinación no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Muse-Glimmer-1.5-30B-DUO-FLARE-gb202
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
- Modelo base: meta-models/Muse-Glimmer-1.5-30B
- Checkpoint EXL3 citado: aktor-lab/Muse-Glimmer-1.5-30B-EXL3-4.0bpw
- Benchmark stock: https://docker.local-inference-lab.ai/bench/runs/xamNez0id_IN
- Benchmark WARMIND: https://docker.local-inference-lab.ai/bench/runs/BiFTlxLiIA57
