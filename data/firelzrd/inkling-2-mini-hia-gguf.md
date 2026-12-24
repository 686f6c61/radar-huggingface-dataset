# firelzrd/Inkling-2-Mini-HIA-GGUF

## Resumen
Inkling-2-Mini-HIA-GGUF es una cuantización en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario firelzrd. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son exactamente los de la cuantización UD-IQ4_XS de unsloth/Inkling-2-Mini-GGUF (revisión 8078d14) y lo que aporta este repositorio es un paquete listo para usar con HIA (Hierarchical Indexed Attention), una técnica de atención dispersa sin entrenamiento implementada en el motor llama.cpp que acelera la inferencia en contextos largos.

El modelo base tiene 26.070.390.272 parámetros según los metadatos del Hub (unos 26,1 mil millones) y el repositorio ocupa 15,7 GB, coherente con una cuantización de 4 bits. HIA no modifica los pesos: vive en el motor, de modo que el mismo archivo funciona con atención completa en un llama.cpp estándar y con atención dispersa en la rama hia-llama del proyecto hiattn.

Su relevancia ahora es práctica: permite mantener ventanas de contexto de 262k y hasta 1.038k tokens en hardware de consumo (RTX 3090) con tasas de generación superiores a las de la atención completa, algo que con atención densa no cabe en dos GPUs a partir de ~1M de tokens.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base; detalles de atención no disponibles); atención dispersa HIA aplicada en el motor |
| Parametros totales | 26.070.390.272 (26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en el ejemplo de uso; medido hasta 1.038k tokens con HIA |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (4 bits); caché KV q8_0 o f16 en los benchmarks |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El repositorio no describe la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini: no se detallan tipo de atención, número de capas, dimensión oculta, datos de entrenamiento, número de tokens vistos ni si hubo RLHF o DPO. Lo que sí se documenta es el componente diferencial: HIA (Hierarchical Indexed Attention) es una atención dispersa *training-free* que se ejecuta dentro de llama.cpp (rama hia-llama de github.com/firelzrd/hiattn) y que no requiere modificar los pesos.

En la práctica, HIA reduce el coste de la atención en contextos largos indexando jerárquicamente el caché. Se activa mediante variables de entorno (HIATTN=1, HIATTN_PP=1, HIATTN_REST=2, HIATTN_READ=1216, HIATTN_PLANES=1) y exige `-np 1` porque necesita un único texto en el caché. Soporta NVIDIA (CUDA) y AMD (HIP); en AMD la medición de HIA se hizo únicamente con Qwen2.5-7B-Instruct-1M, no con este modelo. En un llama.cpp sin HIA, el archivo se comporta como cualquier GGUF con atención completa.

## Capacidades
- Generación de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Procesamiento de contextos muy largos: 131k, 262k y hasta 1.038k tokens medidos.
- Atención dispersa opcional mediante HIA para acelerar la inferencia en ventanas largas.
- Recuperación de información enterrada en contexto largo: 160/160 códigos ocultos a 256k tokens y 79/80 a 1.038k tokens en las pruebas del autor.
- Compatible con endpoints (etiqueta "endpoints_compatible").
- Capacidades multimodales: el repositorio indica "text only"; el proyector de visión está en el repositorio fuente del modelo base, no en este GGUF.
- Tool calling, function calling, agentes, razonamiento matemático, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Análisis de repositorios y documentación extensa: con 262k tokens de contexto y HIA activado, el modelo puede ingerir árboles de código y READMEs completos y responder preguntas sobre ellos sin trocear el contenido en fragmentos.
- Resumen y问答 sobre libros o informes de cientos de miles de palabras: los benchmarks del autor muestran recuperación fiable de códigos ocultos a 256k, lo que lo hace apto para localizar datos concretos dentro de documentos muy largos.
- Asistentes conversacionales con memoria de sesión prolongada: el contexto de 262k permite mantener historiales multi-turno extensos sin resumir; requiere `-np 1` por la limitación de HIA a un único texto en caché.
- Despliegue local en estaciones de trabajo con RTX 3090: en q8_0 y con HIA se miden 71,7 tok/s a 131k y 70,1 tok/s a 262k en una GPU, suficiente para uso interactivo.
- Procesamiento de expedientes o contratos largos en entorno on-premise: la licencia Apache 2.0 facilita el uso comercial y el formato GGUF permite ejecutarlo en llama.cpp sin dependencias cloud.
- Evaluación de técnicas de atención dispersa: el repositorio sirve como banco de pruebas reproducible para comparar atención completa frente a HIA sobre un mismo archivo de pesos.
- Extracción de información en contextos de ~1M de tokens en una sola GPU: los datos del autor indican 50,5 tok/s a 1.038k tokens con 23,6 GB de VRAM y 16 GB de RAM.

## Benchmarks y rendimiento
Velocidad de generación en tokens por segundo sobre RTX 3090 (una GPU salvo indicación), según la model card:

| Contexto | Atención completa, q8_0 | Atención completa, f16 | HIA, q8_0 |
|---|---|---|---|
| 131k | 54,1 | 53,7 | 71,7 |
| 262k | 37,1 | 28,2 (2 GPUs) | 70,1 |
| 1.038k | No cabe en 2 GPUs | No cabe | 50,5 |

Pruebas de recuperación de códigos ocultos: a 256k tokens tanto HIA como la atención completa encontraron 160 de 160; a 1.038k tokens HIA encontró 79 de 80 códigos ocultos en una GPU con 23,6 GB de VRAM y 16 GB de RAM.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 15,7 GB; con cuantización UD-IQ4_XS y caché KV q8_0, el caso medido a 1.038k tokens usó 23,6 GB de VRAM y 16 GB de RAM.
- GPU recomendadas: el autor mide en RTX 3090 (una o dos unidades). No hay datos para A100, H100 u otras.
- ¿Cabe en GPU de consumo? Sí: caben en una RTX 3090 con cuantización IQ4_XS y caché q8_0, incluso a 1.038k tokens. Con atención completa f16 a 262k ni siquiera cabe en dos GPUs según la model card.
- Opciones de despliegue: llama.cpp (rama hia-llama de hiattn) para HIA; cualquier build de llama.cpp sin HIA ejecuta el archivo con atención completa. Soporte CUDA y HIP. vLLM, Ollama o TGI: no se mencionan en la documentación del repositorio.
- Latencia y throughput: 71,7 tok/s a 131k y 70,1 tok/s a 262k con HIA y q8_0; 50,5 tok/s a 1.038k. Con atención completa: 54,1 tok/s a 131k y 37,1 tok/s a 262k (q8_0), 28,2 tok/s a 262k con f16 en dos GPUs.
- Restricción operativa: `-np 1` obligatorio con HIA (un único texto en el caché).

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| firelzrd/Inkling-2-Mini-HIA-GGUF (este) | 26,1 B | 262k por defecto, hasta 1.038k medido | Apache 2.0 | GGUF en Hugging Face, 938 descargas | Requiere llama.cpp con HIA para la aceleración |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Modelo original en Hugging Face | Base de esta cuantización |
| unsloth/Inkling-2-Mini-GGUF | No disponible | No disponible | Apache 2.0 | GGUF en Hugging Face | Origen del archivo UD-IQ4_XS (revisión 8078d14) |
| Qwen2.5-7B-Instruct-1M | 7 B | 1M | No disponible en la fuente | Hugging Face | Único modelo en el que se midió HIA sobre AMD HIP |

No hay datos de rendimiento de Inklik-2-Mini en benchmarks estándar en la información disponible, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias
- Este repositorio no aporta pesos nuevos: es una copia de la cuantización UD-IQ4_XS de unsloth; el crédito del modelo y de la cuantización corresponde a sus autores.
- HIA no modifica los pesos, pero sí requiere un motor concreto (rama hia-llama de hiattn); sin ella el archivo funciona con atención completa y pierde la ventaja de velocidad.
- HIA exige `-np 1`: no admite varios textos en el caché simultáneamente, lo que limita el batching y el servido concurrente.
- La medición de HIA en AMD (HIP) solo se realizó con Qwen2.5-7B-Instruct-1M; no hay evidencia publicada para este modelo en AMD.
- Solo texto: el proyector de visión no está incluido en este GGUF, aunque exista en el repositorio fuente del modelo base.
- Se desconoce la calidad del modelo base en tareas de razonamiento, código o matemáticas: no hay benchmarks publicados en la información disponible.
- Riesgo de alucinación, sesgos e idiomas soportados: no disponibles; conviene validar el modelo base antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia; revisar las obligaciones del modelo base y del repositorio unsloth de origen.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/firelzrd/Inkling-2-Mini-HIA-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de origen (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Código de HIA: https://github.com/firelzrd/hiattn
- Rama hia-llama: https://github.com/firelzrd/hiattn/tree/hia-llama
- Documentación de HIA: https://github.com/firelzrd/hiattn/blob/hia-llama/docs/hiattn.md
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/latest/download/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/latest/download/hia_ja.pdf
