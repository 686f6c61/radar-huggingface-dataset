# Bochkov/BVV-TKN-General-128K-v1

## Resumen

BVV-TKN-General-128K-v1 es un tokenizador ByteLevel BPE multilingüe publicado por el usuario Bochkov bajo el marco de investigación BVV-TKN ("Aggregate · Schedule · Merge"). A diferencia de un modelo de lenguaje completo, el repositorio contiene únicamente el artefacto del tokenizador: no incluye pesos neuronales, no requiere GPU y se distribuye en formato `tokenizer.json` para la librería `tokenizers` de Hugging Face.

El tokenizador se construye a partir de la unión recuperada de trece vocabularios de tokenizadores publicados previamente, sin cuotas de vocabulario específicas por idioma y sin entrenamiento adicional de frecuencias de pares sobre un corpus textual. El vocabulario ordinario tiene 130.816 entradas, 130.560 merges BPE binarios y un alfabeto inicial de 256 bytes, con normalización de identidad y pre-tokenización por regex desactivada.

Su relevancia es de investigación y evaluación intrínseca: permite estudiar composición de vocabularios, segmentación byte-level sobre Unicode y experimentos controlados de entrenamiento de modelos neuronales con embeddings inicializados desde cero. No se reclama calidad de modelo de lenguaje ni rendimiento de inferencia, y los resultados reportados por el autor se limitan a medidas de eficiencia de representación (bytes por token) sobre artículos de Wikipedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador ByteLevel BPE; algoritmo dynamic-rank |
| Parametros totales | No aplicable (artefacto de tokenizador, sin pesos neuronales) |
| Parametros activos | No aplicable |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplicable (no hay pesos) |
| Idiomas soportados | Evaluado en ruso, inglés y chino como conjunto principal, y en 40 lenguas adicionales (escrituras latina, cirílica, arábiga, índica, asiática oriental y otras) |
| Licencia | No disponible |
| Formato de pesos | No aplicable; artefacto `tokenizer.json` (librería `tokenizers`) |

Datos adicionales del artefacto:

| Propiedad | Valor |
|---|---|
| Versión de release | 1.0 |
| Vocabulario ordinario | 130.816 |
| Merges BPE binarios | 130.560 |
| Alfabeto inicial de bytes | 256 |
| Tokens especiales registrados | 0 |
| Normalización | Identidad |
| Pre-tokenización por regex | Desactivada |
| Entrenamiento adicional de frecuencias | Ninguno |
| Pesos neuronales requeridos | No |
| GPU requerida | No |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema ByteLevel BPE construido mediante el pipeline de investigación BVV-TKN, que el autor describe como compuesto por extracción canónica de vocabulario byte, análisis de soporte entre tokenizadores, recuperación de requisitos previos UTF-8 y construcción de vocabulario con presupuesto fijo. Las variantes BPE ejecutables emplean evidencia de rango normalizada proveniente de las fuentes y una construcción de merges ordenada con conciencia de dependencias.

Un punto diferencial respecto a un BPE convencional es que no se utilizó un corpus textual adicional para el entrenamiento directo de frecuencias de pares durante la construcción. El vocabulario proviene de la unión recuperada de trece vocabularios de tokenizadores publicados anteriormente, y las mediciones de validación informaron del desarrollo y de la selección de configuración. El autor no documenta el uso de RLHF, DPO ni ningún proceso de alineación, que no aplica a un artefacto de este tipo.

La verificación del artefacto reporta un alfabeto completo de 256/256 bytes individuales, 129.392 entradas UTF-8 válidas de forma independiente y 1.424 entradas UTF-8 incompletas de forma independiente (lo cual es esperable en tokens byte-level que no forman por sí solos cadenas Unicode completas). Sobre 9.919 documentos comprobados en total, el autor reporta 0 fallos de reconstrucción exacta.

## Capacidades

- Codificación y decodificación de texto multilingüe con reconstrucción exacta byte a byte.
- Representación byte-level: cualquier cadena UTF-8 es codificable, lo que permite manejar texto fuera del dominio, caracteres raros y secuencias no vistas sin tokens de desconocido.
- Cobertura de 40 lenguas evaluadas en escrituras latina, cirílica, arábiga, índica, asiática oriental y otras.
- Diseño sin cuotas de vocabulario específicas por idioma, orientado a estudiar la distribución de tokens entre lenguas.
- Registro de 0 tokens especiales: no incluye BOS, EOS, PAD ni símbolos de control de chat.
- No se proporciona plantilla de conversación, soporte de tool calling, capacidad de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento, dado que no existe un modelo de lenguaje asociado.
- Ejecución en CPU: el artefacto no requiere PyTorch, GPU, checkpoint de modelo ni implementación remota del tokenizador.

## Casos de uso

- Evaluación intrínseca de tokenizadores multilingües: comparar bytes por token de BVV-TKN-General-128K-v1 frente a otros tokenizadores sobre corpus de Wikipedia, usando `evaluation.json` como referencia de medición y replicando la metodología del autor (BPT macro como recíproco de la media aritmética de tokens por byte).
- Investigación de composición de vocabulario: analizar cómo la unión de trece vocabularios de origen se distribuye entre lenguas y escrituras, sin cuotas por idioma, para estudiar el compromiso entre cobertura y presupuesto de vocabulario.
- Experimentos de segmentación Unicode y byte-level: usar el alfabeto completo de 256 bytes y las 1.424 entradas UTF-8 incompletas para estudiar comportamiento en fronteras de caracteres, emoji y secuencias multibyte.
- Experimentos controlados de entrenamiento de modelos neuronales: entrenar modelos pequeños desde cero con embeddings inicializados desde el vocabulario de 130.816 entradas, manteniendo fija la segmentación para aislar el efecto de otras variables.
- Adaptación explícita de embeddings: probar técnicas de inicialización o adaptación de matrices de embedding para reutilizar pesos existentes con un tokenizador distinto, sabiendo que los IDs no son compatibles directamente con los modelos de origen.
- Docencia y demostraciones: ilustrar el funcionamiento de BPE byte-level, la reconstrucción exacta y las diferencias de eficiencia de compresión entre lenguas con un artefacto ligero que se ejecuta en CPU sin dependencias pesadas.
- Verificación de reconstrucción en pipelines propios: integrar el tokenizador en una batería de pruebas de código y decodificación (`assert decoded == text`) para validar conformidad byte-level antes de usarlo en un pipeline experimental.

## Benchmarks y rendimiento

Evaluación principal sobre ruso, inglés y chino (artículos completos de Wikipedia, snapshot de noviembre de 2023):

| Idioma | Bytes por token |
|---|---:|
| Ruso | 4,691434 |
| Inglés | 4,416848 |
| Chino | 3,888267 |
| **BPT macro** | **4,305740** |

| Métrica | Valor |
|---|---:|
| Documentos | 1.437 |
| Bytes UTF-8 de entrada | 6.299.068 |
| Tokens | 1.463.100 |
| Fallos de reconstrucción exacta | 0 |

Evaluación multilingüe adicional:

| Métrica | Valor |
|---|---:|
| Lenguas | 40 |
| Documentos | 8.482 |
| Bytes UTF-8 de entrada | 43.201.608 |
| Tokens | 11.287.543 |
| BPT macro | 3,805615 |
| BPT mediano por lengua | 3,724284 |
| BPT percentil 10 | 2,904844 |
| Fallos de reconstrucción exacta | 0 |

Verificación del artefacto:

| Comprobación | Resultado |
|---|---:|
| Alfabeto completo de bytes individuales | 256/256 |
| Entradas UTF-8 válidas de forma independiente | 129.392 |
| Entradas UTF-8 incompletas de forma independiente | 1.424 |
| Documentos del conjunto principal comprobados | 1.437 |
| Documentos adicionales comprobados | 8.482 |
| Documentos totales comprobados | 9.919 |
| Fallos de reconstrucción exacta | 0 |

Nota metodológica del autor: el BPT macro es el recíproco de la media aritmética de los recuentos de tokens por lengua divididos por sus bytes UTF-8 de entrada correspondientes; un BPT mayor indica secuencias de tokens más cortas para una cantidad fija de bytes. Estas medidas son de eficiencia de representación intrínseca y no establecen calidad de modelo de lenguaje ni rendimiento de inferencia. No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 GB. El artefacto no contiene pesos neuronales y se ejecuta íntegramente en CPU.
- GPU recomendadas: ninguna. No se requiere GPU de ningún tipo (A100, H100, RTX 4090 ni otras).
- Cabe en cualquier máquina: el requisito real es memoria RAM suficiente para cargar `tokenizer.json` y `evaluation.json`; el tamaño exacto de estos ficheros no está disponible en la información proporcionada.
- Opciones de despliegue: librería `tokenizers` de Hugging Face (con `tokenizer.compile()` si está disponible en el entorno) y descarga vía `huggingface_hub.hf_hub_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican al no existir modelo de lenguaje.
- Latencia y throughput: no disponibles. El autor no publica mediciones de velocidad de codificación o decodificación.
- Dependencias de instalación: `python -m pip install tokenizers huggingface_hub`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada. A continuación se indican los artefactos que el autor cita como fuentes de vocabulario, aunque no se ofrecen datos comparativos de rendimiento:

| Artefacto | Rol en este repositorio | Datos comparativos |
|---|---|---|
| moonshotai/Kimi-K3.1-Pro | Fuente de vocabulario (revisión `c51ef0766d2c`) | No disponibles |
| deepseek-ai/DeepSeek-V4-Pro | Fuente de vocabulario (revisión `b5968e9190ef`) | No disponibles |
| meituan-longcat/LongCat-2.5 | Fuente de vocabulario (revisión `60032d966e63`) | No disponibles |
| Amazon-FMR/Ergo | Fuente de vocabulario (revisión `6c3135eb42c8`) | No disponibles |
| mistralai/Mistral-Large-4-1T-A52B | Fuente de vocabulario (referencia truncada en la model card) | No disponibles |

La model card menciona trece vocabularios de origen, pero la información proporcionada solo detalla parcialmente los anteriores; el listado completo no está disponible. Tampoco se ofrecen comparaciones de tamaño de vocabulario, contexto o licencia frente a esos artefactos.

## Limitaciones y advertencias

- No se suministra ningún modelo neuronal preentrenado: el repositorio contiene solo el tokenizador.
- Los IDs de token no son directamente compatibles con las matrices de embedding de los modelos de origen, por lo que no se puede reutilizar un modelo existente sin adaptar o reinicializar embeddings.
- No hay tokens especiales registrados (BOS, EOS, PAD ni símbolos de control de chat) y no se proporciona plantilla de conversación; cualquier uso en diálogo requiere definir y añadir esos tokens.
- El rendimiento se evaluó únicamente sobre artículos de Wikipedia; los resultados en otros dominios requieren evaluación independiente.
- No se reclama calidad de modelo de lenguaje: una mejor compresión intrínseca no implica necesariamente mejor rendimiento del modelo.
- Las pruebas multilingües adicionales reutilizan los documentos de evaluación originales y no constituyen conjuntos de test independientes nuevos.
- Riesgo de alucinación y sesgos: no aplicable al no existir generación de texto; el análisis de sesgos de vocabulario por lengua no se documenta.
- Licencia no disponible: no se puede confirmar la permisividad para uso comercial ni las obligaciones de atribución. Es un bloqueo potencial para producción.
- El artefacto se publica con 0 descargas y 0 likes y fue creado el 2026-12-31, por lo que carece de validación externa por parte de la comunidad.
- La referencia `arxiv:2612.48750` aparece en las etiquetas, pero no se dispone del contenido del artículo para verificar detalles metodológicos.
- En las etiquetas se declara `corpus-free-synthesis`, en coherencia con la ausencia de entrenamiento directo de frecuencias de pares, pero las mediciones de validación sí informaron las decisiones de diseño, lo cual introduce una dependencia del conjunto de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Bochkov/BVV-TKN-General-128K-v1
- Dataset de evaluación: https://huggingface.co/datasets/wikimedia/wikipedia
- Fuente de vocabulario (Kimi-K3.1-Pro): https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Fuente de vocabulario (DeepSeek-V4-Pro): https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/tree/b5968e9190ef611bbf34a7229255be88a0e937c1
- Fuente de vocabulario (LongCat-2.5): https://huggingface.co/meituan-longcat/LongCat-2.5/tree/60032d966e6369b822f0e61d2eff01368d38b111
- Fuente de vocabulario (Ergo): https://huggingface.co/Amazon-FMR/Ergo/tree/6c3135eb42c8ef2ae46eb693e1a503f57432ff26
- Fuente de vocabulario (Mistral-Large-4-1T-A52B): https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B
- Referencia arXiv citada en las etiquetas: arxiv:2612.48750 (contenido no disponible)
