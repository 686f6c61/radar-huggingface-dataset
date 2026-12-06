# jalenluorion/Qwen3-30B-A3B-moved-store

## Resumen

Qwen3-30B-A3B-moved-store es un empaquetado alternativo del modelo Qwen3-30B-A3B-Instruct-2507 de Alibaba Qwen, publicado por el usuario jalenluorion. No se trata de un modelo reentrenado ni afinado, sino de una reorganización del mismo conjunto de pesos para permitir su ejecución en equipos con memoria unificada limitada, concretamente Macs con Apple Silicon de 16 GB. La innovación consiste en mantener en memoria solo el 5 % de los parámetros (atención, embeddings, normas y las puertas del router original) y dejar los 6.144 expertos enrutados en disco, cuantizados a int8, leyéndolos por adelantado mediante routers auxiliares entrenados para predecir qué expertos necesitará cada capa cuatro capas antes.

El modelo base es un transformer con mezcla de expertos (MoE) de 30.500 millones de parámetros totales y 3.300 millones activos por token, con 128 expertos por capa y 8 seleccionados por el router publicado. El repositorio ocupa 38,5 GB e incluye dos runners: uno en MLX para Apple Silicon y otro en PyTorch para GPU CUDA con NVMe. La licencia es Apache-2.0, heredada del modelo original.

Su relevancia radica en demostrar que un MoE de 30B puede servirse a 4,6 tokens/s en un portátil de 16 GB con una pérdida de calidad dentro del ruido estadístico en siete benchmarks de lm-eval, y con modo exacto que reproduce los siguientes tokens del modelo publicado con expertos int8. Es un experimento de ingeniería de sistemas más que un modelo nuevo, útil para quienes quieran estudiar técnicas de offloading selectivo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (Qwen3 MoE) |
| Parametros totales | 30.500 millones (1,54B residentes + 0,3B routers auxiliares + 29B expertos en disco) |
| Parametros activos | 3.300 millones por token (8 de 128 expertos por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en int8 (una escala fp16 por neurona); resto de pesos en fp16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (resident.safetensors), PyTorch (.pt para routers), binario propio int8 (store/layer_XX.bin) |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer decoder-only con 128 expertos por capa, de los cuales el router publicado selecciona 8 por token. En el empaquetado moved-store, los pesos de atención, embeddings, normas, cabeza de salida, expertos compartidos y puertas del router original se conservan en fp16 tal cual se publicaron (1,54B parámetros, 3,1 GB en memoria). Los 6.144 expertos enrutados (29B parámetros, 27 GB) se almacenan en disco en int8 con una escala fp16 por neurona.

La innovación central son los routers auxiliares "lag-4" (0,3B parámetros, 0,65 GB en fp16): una pequeña red por capa que lee el estado oculto del token cuatro capas antes y predice qué expertos necesitará esa capa. Mientras se computan las cuatro capas intermedias, los expertos predichos se leen del SSD. El router publicado decide después entre los expertos ya cargados. Solo estos routers auxiliares fueron entrenados, con el modelo congelado, sobre 20 millones de tokens de wikitext, FineWeb-Edu y texto de chat, imitando las decisiones del router original. No hubo RLHF ni DPO adicionales sobre el modelo base. Existe un modo exacto en el que los routers solo deciden qué precargar y cualquier experto ausente se lee bajo demanda, garantizando la salida del modelo publicado con expertos int8.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados de Qwen3-30B-A3B-Instruct-2507.
- Capacidad de código y matemáticas del modelo base (no se documentan evaluaciones específicas en este repositorio).
- Modo de pensamiento (thinking mode) del modelo Instruct-2507, mediante etiquetas think.
- Ejecución en Apple Silicon con MLX mediante `mlx_run.py`, con estadísticas por turno y modo chat.
- Ejecución en GPU CUDA con NVMe mediante `run.py` en PyTorch.
- Dos modos de operación: prefetch (por defecto, con posible desviación leve) y exact (salida idéntica al modelo publicado con expertos int8).
- Servidor compatible con la API de OpenAI en el directorio `demo/`, integrable en OpenCode.
- Ajuste de memoria y lecturas mediante los parámetros `--m` (expertos nombrados por capa) y `--keep` (tokens que un experto permanece en memoria).
- No se documentan capacidades de visión, audio ni tool calling específicas en esta ficha.

## Casos de uso

- Inferencia de un MoE de 30B en portátiles Apple Silicon de 16 GB: el caso principal del repositorio; permite ejecutar Qwen3-30B-A3B en un M4 con 16 GB a 4,6 tokens/s y 7,2 GB de memoria, algo imposible con el modelo publicado de 61 GB en bf16.
- Estudio de técnicas de offloading de expertos: sirve como banco de pruebas reproducible para investigar precarga basada en routers auxiliares, comparando modos prefetch y exact y midiendo el compromiso entre velocidad, memoria y fidelidad.
- Prototipado de asistentes conversacionales en local: el runner MLX ofrece modo chat multi-turno con estadísticas por turno, adecuado para desarrollar y depurar aplicaciones sin depender de la nube.
- Despliegue de una API compatible con OpenAI en local: el directorio `demo/` levanta un servidor que puede conectarse a OpenCode u otros clientes compatibles, útil para entornos de desarrollo con requisitos de privacidad.
- Evaluación de robustez de la predicción de routers: los datos de pérdida frente al modelo publicado en wikitext-103, FineWeb-Edu y UltraChat permiten analizar cuánto degrada el esquema de precarga en distintos dominios.
- Servicio en GPU CUDA con almacenamiento NVMe: `run.py` permite ejecutar el modelo en una máquina con GPU y disco NVMe, con modos de retención de expertos ajustables (`--keep 15`) para equilibrar lecturas y memoria.
- Docencia y demostraciones de arquitecturas MoE: el desglose explícito de parámetros residentes, routers y expertos en disco facilita explicar el funcionamiento interno de un MoE con números concretos.

## Benchmarks y rendimiento

Resultados de lm-eval (precisión en %, sobre conjuntos de test completos, errores estándar de 0,4 a 1,4) y brecha de pérdida en nats frente al modelo publicado (2,033 / 2,201 / 1,589 en wikitext-103 / FineWeb-Edu / UltraChat):

| Configuración | Brecha de pérdida (wikit / web / chat) | HellaSwag | PIQA | ARC-e | ARC-c | WinoGrande | LAMBADA | MMLU | Media |
|---|---|---|---|---|---|---|---|---|---|
| Modelo publicado | 0 | 61,2 | 80,5 | 84,8 | 60,2 | 73,5 | 71,1 | 80,2 | 73,1 |
| 8 nombrados, 0 retenidos | +0,004 / +0,006 / +0,0005 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| 8 nombrados, 3 retenidos | +0,002 / +0,004 / +0,002 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| 8 nombrados, 7 retenidos | +0,001 / +0,002 / +0,001 | 61,1 | 80,3 | 84,9 | 60,6 | 72,7 | 71,1 | 79,9 | 72,9 |
| 12 nombrados, 3 retenidos | +0,001 / +0,001 / -0,000 | 61,0 | 80,3 | 84,9 | 60,8 | 72,7 | 71,3 | 80,2 | 73,0 |

El modo exacto reproduce los siguientes tokens del modelo publicado con expertos int8 (48 de 48 en la comprobación, diferencia de logits cero en float32); el almacén int8 cuesta 0,017 nats.

Rendimiento en Apple M4 de 16 GB con `mlx_run.py`, prompt de chat y 48 tokens generados:

| Configuración | Tokens/s | Memoria | Lectura por token | Brecha de pérdida (wikit / web / chat) |
|---|---|---|---|---|
| Prefetch, 8 nombrados, 3 retenidos, 20 slots por capa (por defecto) | 4,6 | 7,2 GB | 627 MB | +0,002 / +0,004 / +0,002 |
| Prefetch, 8 nombrados, 1 retenido | 3,7 | 6,3 GB | 814 MB | +0,004 / +0,005 / +0,001 |
| Prefetch, 8 nombrados, nada retenido | 3,2 | 4,6 GB | 951 MB | +0,004 / +0,006 / +0,001 |
| Modo exacto | 1,6 | 6,3 GB | no disponible | 0 (tokens idénticos) |

En la configuración por defecto el disco está ocupado en torno al 90 % del tiempo con unas cinco lecturas en vuelo.

## Requisitos de hardware

- Memoria: 7,2 GB en la configuración por defecto en Mac (asignador MLX, caché de página del sistema evitada); 4,6 GB como mínimo con nada retenido; 6,3 GB en modo exacto.
- Disco: unos 32 GB libres para la descarga y el almacén de expertos (repositorio de 38,5 GB).
- Apple Silicon: Mac con 16 GB o más; probado en Apple M4 de 16 GB con SSD interno.
- GPU CUDA: `run.py` está pensado para máquinas con GPU y disco NVMe; no se especifican modelos de GPU concretos (A100, H100, RTX 4090) en la información disponible.
- No cabe en GPU consumer de forma convencional: el modelo publicado ocupa 61 GB en bf16 y el empaquetado depende del almacenamiento en disco para los expertos.
- Despliegue: MLX y mlx-lm en Mac; PyTorch con transformers >= 4.51, safetensors y accelerate en CUDA; servidor compatible con OpenAI en `demo/`.
- Latencia y throughput: 4,6 tokens/s en M4 de 16 GB (por defecto), 3,7 tokens/s con `--keep 1`, 3,2 tokens/s sin retención y 1,6 tokens/s en modo exacto. El rendimiento está limitado por el ancho de banda del disco dividido entre los bytes que necesita cada token.
- Las lecturas evitan la caché de página por defecto (`O_DIRECT`, `F_NOCACHE` en macOS); `--cache` permite usar la caché del sistema.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B-moved-store | 30,5B / 3,3B | no disponible | Apache-2.0 | Hugging Face (MLX y PyTorch) | Expertos int8 en disco; 4,6 tok/s y 7,2 GB en M4 de 16 GB |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30,5B / 3,3B | no disponible | Apache-2.0 | Hugging Face | Modelo original en bf16, 61 GB; no cabe en 16 GB |
| jalenluorion/Qwen3-Next-80B-A3B-moved-store | 80B / 3B | no disponible | no disponible | Hugging Face | Misma técnica de almacén en disco, mismo runner y diseño |
| jalenluorion/Qwen3-Coder-Next-moved-store | no disponible | no disponible | no disponible | Hugging Face | Variante orientada a código con la misma técnica |

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad es la del Qwen3-30B-A3B-Instruct-2507 original, con la degradación adicional del almacén int8 (0,017 nats) y la posible desviación del modo prefetch (hasta +0,006 nats en FineWeb-Edu).
- El modo prefetch puede producir salidas ligeramente distintas del modelo publicado si los routers auxiliares predicen mal; solo el modo exacto garantiza tokens idénticos.
- El rendimiento depende críticamente del ancho de banda y la latencia del SSD; con discos lentos o unidades externas la velocidad caerá por debajo de los 4,6 tokens/s medidos.
- El disco está ocupado en torno al 90 % del tiempo en la configuración por defecto, lo que puede afectar a otras cargas del sistema.
- Los routers auxiliares se entrenaron sobre 20 millones de tokens de wikitext, FineWeb-Edu y chat; su precisión en dominios muy distintos (código, idiomas no ingleses, texto técnico) no está documentada.
- No se documentan idiomas soportados ni comportamiento multilingüe específico en este repositorio.
- No se documentan resultados de benchmarks de código, matemáticas ni tool calling en esta ficha.
- Riesgo de alucinación inherente al modelo base, no mitigado por el empaquetado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento de los routers auxiliares.
- El repositorio tiene muy poca tracción (86 descargas, 1 like) y no se especifica mantenimiento continuado; el autor no ofrece garantías.
- Los runners dependen de versiones concretas de mlx-lm, transformers y safetensors; cambios de versión pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jalenluorion/Qwen3-30B-A3B-moved-store
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Variante Qwen3-Next-80B-A3B: https://huggingface.co/jalenluorion/Qwen3-Next-80B-A3B-moved-store
- Variante Qwen3-Coder-Next: https://huggingface.co/jalenluorion/Qwen3-Coder-Next-moved-store
