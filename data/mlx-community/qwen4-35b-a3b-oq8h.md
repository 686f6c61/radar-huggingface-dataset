# mlx-community/Qwen4-35B-A3B-oQ8h

## Resumen

Qwen4-35B-A3B-oQ8h es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activados por token, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión la publica la comunidad mlx-community y está pensada para ejecutarse en hardware Apple Silicon mediante el runtime oMLX.

El checkpoint incorpora el modelo de lenguaje, el codificador de visión y una tabla de embeddings n-gram de 20.000 millones de parámetros adicionales, lo que eleva el total lógico a 55.965 millones de pesos. No incluye la cabeza de predicción multi-token (MTP) presente en otras variantes. La cuantización emplea el esquema oQh de oMLX, que almacena las capas lineales del decodificador como códigos uniformes rotados con Hadamard y solo puede cargarse con el runtime oMLX v0.8.5 o superior.

La relevancia de esta ficha radica en que ofrece un punto de comparación de precisión (8 bits efectivos) frente a las variantes de 4 y 6 bits del mismo modelo base, con resultados de benchmarks publicados por el autor. Es una opción para quienes necesitan máxima fidelidad respecto al modelo original en un entorno MLX, a costa de un tamaño de repositorio de 60,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con codificador de visión y embeddings n-gram |
| Parametros totales | 32.308.946.835 (safetensors); 55.965B lógicos incluyendo tabla n-gram |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh rotado 8-bit grupo 128, afín 8-bit grupo 128 y 64, BF16, n-gram afín 8-bit grupo 32; media efectiva 8,596 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), runtime oMLX v0.8.5+ |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, orientado a tareas de imagen-texto (pipeline image-text-to-text). Esta versión cuantizada conserva el modelo de lenguaje (35,038B lógicos, 33,715 GiB), el codificador de visión (0,447B, 0,832 GiB) y añade una tabla de embeddings n-gram de 20,480B lógicos (21,458 GiB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada.

La innovación técnica de este checkpoint es el esquema de cuantización oQh: las capas lineales del decodificador se almacenan como códigos uniformes de 8 bits rotados con Hadamard y calibrados contra la matriz de Gram de entrada, usando una matriz de importancia derivada de 1024 muestras de 512 tokens. El repositorio incluye un tokenizador plano (tokenizer.json y plantilla Jinja) que reproduce los mismos ids y prompts que la implementación de referencia, sin necesidad de código remoto. Es importante señalar que el formato oQh solo lo carga el runtime oMLX; mlx-lm y mlx-vlm estándar no son compatibles.

## Capacidades

- Generación de texto y conversación multi-turno.
- Comprensión de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento (etiquetas think) activable y desactivable.
- Soporte de tool calling y function calling a través de la plantilla de chat Jinja.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Codificación y matemáticas, respaldadas por los resultados de HumanEval y GSM8K publicados.

## Casos de uso

- Asistente conversacional con imágenes: el modelo puede recibir capturas, diagramas o fotografías junto a texto y responder en un único flujo, gracias al codificador de visión integrado.
- Generación de código en producción: con HumanEval de 92,1, puede integrarse en pipelines de revisión o autocompletado siempre que se ejecute sobre oMLX.
- Resolución de problemas matemáticos: el 96,4 en GSM8K lo hace adecuado para tutores o validadores de ejercicios aritméticos.
- Agentes con tool calling: la plantilla de chat soporta definición de herramientas y razonamiento previo, útil para orquestar APIs en entornos locales.
- Análisis documental con OCR y razonamiento: combinación de visión y lenguaje para extraer y razonar sobre contenido de documentos escaneados.
- Evaluación comparativa de cuantizaciones: sirve como referencia de alta precisión frente a las variantes oQ4h y oQ6e-mtp del mismo modelo base.
- Prototipado en Apple Silicon: desarrolladores que trabajan en Mac pueden desplegar un MoE de 35B con 8 bits efectivos sin salir del ecosistema MLX.

## Benchmarks y rendimiento

Resultados publicados por el autor, decodificación greedy, thinking off, mismas muestras sembradas (MMLU 500, ARC-Challenge 300, GSM8K 250, HumanEval 164).

| Modelo | MMLU | ARC-Challenge | GSM8K | HumanEval |
|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h (este) | 69,2 | 90,7 | 96,4 | 92,1 |
| Qwen4-35B-A3B-oQ6e-mtp | 72,2 | 90,7 | 95,6 | 89,6 |
| Qwen4-35B-A3B-oQ4h | 72,0 | 94,0 | 95,6 | 90,9 |

Las diferencias pequeñas se consideran ruido de muestreo según el autor.

## Requisitos de hardware

- Tamaño del repositorio: 60,1 GB; almacenamiento en disco de al menos 60 GB libre.
- VRAM/unified memory estimada: en torno a 56 GiB para cargar los pesos en memoria (56,005 GiB de almacenamiento de tensores).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; no se especifican modelos concretos en la información disponible.
- No cabe en GPUs de consumo con 24 GB ni en la mayoría de configuraciones de 32 GB; requiere equipos con 64 GB o más de memoria unificada.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estándar no pueden cargarlo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | HumanEval | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8h | 35B (3B activos) + 20B n-gram | no disponible | 69,2 | 92,1 | Apache 2.0 | oMLX |
| Qwen4-35B-A3B-oQ6e-mtp | 35B (3B activos) + MTP | no disponible | 72,2 | 89,6 | Apache 2.0 | oMLX |
| Qwen4-35B-A3B-oQ4h | 35B (3B activos) | no disponible | 72,0 | 90,9 | Apache 2.0 | oMLX |

Las tres variantes pertenecen a la misma familia y comparten el modelo base; las diferencias principales son la precisión de cuantización, la presencia o no de cabeza MTP y el tamaño resultante.

## Limitaciones y advertencias

- El formato oQh solo se carga con oMLX v0.8.5 o superior; no es compatible con mlx-lm ni mlx-vlm estándar.
- El tamaño de 60 GB limita su despliegue a equipos con memoria unificada amplia.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos específicos de alucinación.
- Los benchmarks publicados son del autor y con muestras reducidas; las diferencias pequeñas pueden ser ruido.
- Al ser una cuantización, puede presentar degradación sutil frente al modelo base en tareas no cubiertas por los benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- No incluye la cabeza MTP, por lo que no se beneficia de decodificación especulativa multi-token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8h
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Variante oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Variante oQ4h: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4h
