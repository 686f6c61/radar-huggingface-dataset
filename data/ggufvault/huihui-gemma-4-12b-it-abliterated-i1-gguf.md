# ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF en formato IQ4_NL e IQ4_XS publicado por ggufvault, que toma como base el modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated. Este último es, a su vez, una versión "abliterated" del google/gemma-4-12B-it, es decir, una variante con la alineación de seguridad parcialmente eliminada mediante la técnica de abliteration. Los ficheros están construidos con llama.cpp y pensados para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo cuenta con 11.907.350.576 parámetros (11.96B) y usa la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), una arquitectura unificada multimodal "any-to-any" que, según la model card original de Gemma 4 12B Unified, cubre texto, visión y audio. La cuantización emplea una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, una mezcla estratificada de chat multiturno, llamadas a herramientas, matemáticas con cadena de pensamiento y código. Los pesos se distribuyen con licencia Apache 2.0 y un template de chat Jinja2 compatible con `--jinja`.

Su relevancia radica en que ofrece una variante local, sin filtros de seguridad convencionales y en cuantización de baja precisión, de un modelo multimodal de 12B con capacidades de razonamiento y visión. Eso lo convierte en una opción interesante para entornos de investigación y despliegue en hardware consumer, aunque la eliminación de salvaguardas obliga a evaluar riesgos de forma explícita. El repositorio acumula 4.521 descargas desde su creación el 22 de diciembre de 2026 y ocupa 21,3 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`), transformer multimodal unificado |
| Parámetros totales | 11.907.350.576 (11.96B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información del repositorio; los benchmarks del modelo base incluyen MRCR v2 con 128k de contexto |
| Tipos de cuantización | IQ4_NL, IQ4_XS (cuantización ponderada por imatrix, tensor-locked `kaggle_27b_q8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generados con llama.cpp) |
| Modelo base | huihui-ai/Huihui-gemma-4-12B-it-abliterated |
| Linaje ascendente | google/gemma-4-12B-it |
| Runtime | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Chat template | Gemma 4 Turn Format, Jinja2 (17.466 caracteres), compatible con `--jinja` |
| Defaults de generación | temperature=1.0, top_p=0.95, top_k=64 |
| Corpus de calibración | bartowski_v6 (Bartowski calibration_datav5 + OpenHermes-2.5 + GSM8K + python_code_instructions_18k_alpaca) |
| Tamaño del repositorio | 21,3 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura `gemma4_unified` de Google, bajo la clase `Gemma4UnifiedForConditionalGeneration`, un transformer multimodal de tipo "any-to-any" (etiquetas `image-text-to-text` y `any-to-any` en el repositorio) que, según la tabla de referencia del modelo base, integra capacidades de texto, visión y audio. La variante abliterated de huihui-ai aplica la técnica de abliteration, que identifica y neutraliza las direcciones latentes asociadas a la negativa a responder en la capa residual, reduciendo los rechazos en dominios considerados sensibles.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset preentrenamiento ni sobre si hubo fases de RLHF o DPO en el modelo original de Google. Sí se documenta el proceso de cuantización: ggufvault empleó una matriz de importancia (imatrix) calibrada con el corpus bartowski_v6, una combinación híbrida de chat multiturno, llamadas a herramientas, matemáticas con cadena de pensamiento y código, generando ficheros IQ4_NL e IQ4_XS mediante llama.cpp. El template de chat embebido en el GGUF implementa el formato Gemma 4 Turn Format, con tokens de parada `<turn|>` y `<eos>`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con benchmarks del modelo base que cubren MMLU Pro, GPQA Diamond y BigBench Extra Hard.
- Capacidades de visión: la arquitectura es multimodal, y los benchmarks del modelo base incluyen MMMU Pro, OmniDocBench 1.5, MATH-Vision y MedXPertQA MM.
- Capacidades de audio: el modelo base reporta resultados en CoVoST y FLEURS.
- Soporte de tool calling y function calling, evidenciado por el formato de parámetros del chat template y el benchmark Tau2 del modelo base.
- Soporte de agentes: Tau2 mide ejecución de tareas en entornos interactivos.
- Multilingüismo: el benchmark MMMLU del modelo base sugiere cobertura multilingüe, aunque la lista de idiomas no está disponible.
- Modo de razonamiento: el linaje Gemma 4 se compara con "Gemma 3 27B (no think)", lo que indica la existencia de un modo de pensamiento en la familia, aunque la model card no lo detalla para esta variante.
- Razonamiento matemático avanzado: AIME 2026 y Codeforces ELO entre los benchmarks del modelo base.
- Generación de código: LiveCodeBench v6 entre los benchmarks del modelo base.
- Variante "abliterated" que elimina parcialmente los rechazos por contenido sensible.

## Casos de uso

- Atención al cliente automatizada en despliegue local: el modelo admite conversaciones multiturno con el chat template Gemma 4 Turn Format y puede servirse con Ollama o llama.cpp sin enviar datos a terceros.
- Generación de código en entornos internos: con soporte de tool calling y cuantización IQ4_NL que reduce la huella de memoria, puede integrarse en pipelines de desarrollo controlados.
- Análisis de documentación e imágenes técnico-científicas: las capacidades de visión del modelo base (OmniDocBench, MATH-Vision) permiten extraer y resumir contenido de PDF escaneados o gráficas.
- Investigación sobre alineación y seguridad: la variante abliterated es útil para estudiar el comportamiento de modelos sin las salvaguardas habituales, comparando respuestas frente a la versión base.
- Redacción creativa sin filtros en proyectos personales: la eliminación de rechazos permite explorar contenido de ficción sensible en investigación literaria, siempre con supervisión.
- Asistente de razonamiento matemático o de programación competitiva: el modelo base muestra resultados en AIME 2026 y Codeforces ELO, por lo que puede servir como tutor offline en estos dominios.
- Evaluación comparativa de cuantizaciones: los ficheros IQ4_NL e IQ4_XS permiten medir la pérdida de calidad frente al modelo en float en entornos limitados de memoria.
- Prototipado de agentes con herramientas: el template soporta descripción de parámetros de funciones, útil para agentes que llaman a APIs locales.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base google/gemma-4-12B-it (antes de cuantizar y antes de la abliteration), copiados por el autor del repositorio. No hay benchmarks específicos de esta cuantización GGUF abliterated.

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 4 E4B | Gemma 4 E2B | Gemma 3 27B (no think) |
|---|---|---|---|---|---|---|
| MMLU Pro | 77.2% | 85.2% | 82.6% | 69.4% | 60.0% | 67.6% |
| AIME 2026 sin herramientas | 77.5% | 89.2% | 88.3% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 | 72.0% | 80.0% | 77.1% | 52.0% | 44.0% | 29.1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 940 | 633 | 110 |
| GPQA Diamond | 78.8% | 84.3% | 82.3% | 58.6% | 43.4% | 42.4% |
| Tau2 (media de 3) | 69.0% | 76.9% | 68.2% | 42.2% | 24.5% | 16.2% |
| HLE sin herramientas | 5.2% | 19.5% | 8.7% | - | - | - |
| HLE con búsqueda | - | 26.5% | 17.2% | - | - | - |
| BigBench Extra Hard | 53.0% | 74.4% | 64.8% | 33.1% | 21.9% | 19.3% |
| MMMLU | 83.4% | 88.4% | 86.3% | 76.6% | 67.4% | 70.7% |
| MMMU Pro | 69.1% | 76.9% | 73.8% | 52.6% | 44.2% | 49.7% |
| OmniDocBench 1.5 (distancia media de edición, menor es mejor) | 0.164 | 0.131 | 0.149 | 0.181 | 0.290 | 0.365 |
| MATH-Vision | 79.7% | 85.6% | 82.4% | 59.5% | 52.4% | 46.0% |
| MedXPertQA MM | 48.7% | 61.3% | 58.1% | 28.7% | 23.5% | - |
| CoVoST | 38.5* | - | - | 35.54 | 33.47 | - |
| FLEURS (menor es mejor) | 0.069* | - | - | 0.08 | 0.09 | - |
| MRCR v2 8 needle 128k (media) | 43.4% | 66.4% | 44.1% | 25.4% | 19.1% | 13.5% |

\* Marcados en el original con un asterisco, sin explicación en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: con 11,96B parámetros en IQ4_NL/IQ4_XS (≈4,5 bits efectivos), el peso ronda los 6,7 GB, más KV cache y overhead; se recomienda al menos 8 GB de VRAM para contexto corto y 12-16 GB para contexto medio o multimodal.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080/3080 (10-16 GB) y, para mayor contexto, A100 40/80 GB o H100. Con las cuantizaciones IQ4 el modelo cabe en GPUs consumer de 8-12 GB si se limita el contexto.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o superiores con contexto reducido; para visión y audio o contexto largo se recomienda 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El template Jinja requiere `--jinja` en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; con IQ4_NL en RTX 4090 se esperan velocidades típicas de modelos 12B en 4 bits, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-i1-GGUF (este) | 11.96B | no disponible | Apache 2.0 | Sí (texto, visión, audio en el base) | Cuantización ROI con imatrix, sin salvaguardas |
| google/gemma-4-12B-it | 11.96B | no disponible (128k en benchmark) | Gemma Terms | Sí | Versión oficial alineada |
| Gemma 4 E4B | ≈4B | no disponible | Gemma Terms | Sí | Más pequeño, menor rendimiento (MMLU Pro 69.4%) |
| Gemma 4 26B A4B | 26B activos ≈4B | no disponible | Gemma Terms | Sí | Mayores capacidades (MMLU Pro 82.6%) |

## Limitaciones y advertencias

- Al ser una variante abliterated, las salvaguardas de seguridad están parcialmente desactivadas: puede generar contenido sensible, sesgado o inseguro; no es apta para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a modelos de 12B; los benchmarks del base no miden fidelidad factual de forma explícita.
- No se documentan los idiomas soportados; el rendimiento en castellano no está verificado.
- La cuantización IQ4_XS introduce pérdida de precisión adicional respecto a IQ4_NL; no hay benchmarks publicados del impacto de la cuantización.
- La licencia heredada es Apache 2.0 en el repositorio GGUF, pero el modelo original de Google usa los Gemma Terms, que pueden imponer restricciones adicionales; verificar antes de uso comercial.
- La lista de benchmarks corresponde al modelo base antes de la abliteration; la abliteration puede degradar el rendimiento en tareas estándar.
- El repositorio solo ofrece IQ4_NL e IQ4_XS; otras cuantizaciones están en un repositorio separado (ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF).
- No se especifica la longitud de contexto oficial en la model card; el uso de contexto largo debe probarse empíricamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Cuantizaciones estándar: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Fichero de calibración imatrix.dat: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
