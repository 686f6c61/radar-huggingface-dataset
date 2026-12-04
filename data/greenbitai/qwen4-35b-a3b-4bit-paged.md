# GreenBitAI/Qwen4-35B-A3B-4bit-paged

## Resumen

Qwen4-35B-A3B-4bit-paged es una compilación cuantizada a 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por GreenBitAI para su motor de inferencia gbx-lm. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas multimodales de imagen y texto. Esta versión aplica cuantización de 4 bits con tamaño de grupo 64 tanto al tronco como a los expertos enrutados, y mantiene en 8 bits las proyecciones de hiperconexión y el mezclador.

La innovación principal es el paginado de expertos (expert paging): los expertos enrutados no residen permanentemente en memoria, sino que se paginan bajo demanda, lo que reduce la huella residente a 3,41 GiB frente a los 31,5 GiB totales del repositorio. Esto permite ejecutar un modelo MoE de 35.000 millones de parámetros en hardware con memoria unificada limitada, como Apple Silicon o NVIDIA DGX Spark, donde tradicionalmente no cabría.

La build incluye la cabeza de predicción multi-token (mtp) del modelo original, que gbx-lm aprovecha para decodificación especulativa, y conserva la ventana de contexto de 1 millón de tokens del modelo base. La licencia es Apache 2.0, igual que el modelo original. El repositorio se publicó el 4 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con paginado de expertos |
| Parametros totales | 35B en el modelo base; el checkpoint safetensors declara 3.271.923.603 parametros |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 4 bits (grupo 64) en tronco y expertos; 8 bits en proyecciones de hiperconexion y mezclador; 4 bits en cabeza de salida y tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria gbx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que sitúa su coste computacional por token en el orden de un modelo denso de 3B. Esta build de GreenBitAI no reentrena el modelo: aplica cuantización post-entrenamiento y una capa de gestión de memoria sobre los pesos originales. La cuantización es de 4 bits con tamaño de grupo 64 para el tronco y los expertos enrutados, 8 bits para las proyecciones de hiperconexión y el mezclador, y 4 bits para la cabeza de salida y la tabla n-gram.

La particularidad técnica es el paginado de expertos: los expertos enrutados (16,88 GiB) se cargan y descargan dinámicamente según el routing de cada token, de modo que solo una fracción reside en memoria en cada momento. El repositorio incluye además una tabla n-gram de 10,73 GiB y una cabeza de borrador (draft head) de 0,45 GiB que corresponde a la cabeza de predicción multi-token del modelo original, empleada por gbx-lm para decodificación especulativa. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imágenes junto con texto.
- Procesamiento de contexto largo: hereda la ventana de 1 millón de tokens del modelo base.
- Decodificación especulativa: la cabeza mtp incluida permite acelerar la generación en gbx-lm.
- Mezcla de expertos con routing dinámico: 3B parámetros activos por token sobre 35B totales.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el paginado de expertos reduce la huella residente a 3,41 GiB, lo que permite ejecutar un MoE de 35B en equipos Mac con memoria unificada mediante gbx-lm, sin necesidad de GPU dedicada de gran capacidad.
- Despliegue en NVIDIA DGX Spark: la build está optimizada explícitamente para esta plataforma, donde el paginado de expertos compensa la memoria limitada frente al tamaño total del modelo.
- Análisis de documentos largos con imágenes: la ventana de 1M tokens y la entrada multimodal permiten procesar informes, contratos o expedientes con figuras en una sola pasada.
- Procesamiento de imágenes en pipelines de datos: al ser image-text-to-text, puede generar descripciones, extraer información estructurada o clasificar contenido visual dentro de flujos automatizados.
- Prototipado e investigación con modelos MoE: el checkpoint cuantizado facilita experimentar con routing de expertos y decodificación especulativa en hardware de gama alta de consumo.
- Evaluación de técnicas de cuantización: sirve como referencia para medir la pérdida de calidad de la cuantización 4 bits con grupo 64 frente al modelo base en tareas multimodales y de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones de velocidad y calidad se publicarán junto con la versión v0.8.8 de gbx-lm.

## Requisitos de hardware

- Tamaño total del repositorio: 33,8 GB en disco; 31,5 GiB de pesos según la model card.
- Huella residente: 3,41 GiB de pesos residentes más los expertos paginados bajo demanda (16,88 GiB), la tabla n-gram (10,73 GiB) y la cabeza de borrador (0,45 GiB).
- GPU recomendadas: NVIDIA DGX Spark (plataforma objetivo declarada); Apple Silicon con memoria unificada.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras GPU de consumo; el motor gbx-lm está orientado a Apple Silicon y DGX Spark.
- Opciones de despliegue: gbx-lm (librería declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-4bit-paged (esta ficha) | 35B / 3B | 1M tokens | Apache 2.0 | safetensors (gbx-lm) | Cuantización 4 bits con paginado de expertos |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | 1M tokens | Apache 2.0 | safetensors | Pesos sin cuantizar; requiere memoria para el modelo completo |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la calidad frente al modelo base; no se han publicado mediciones de esa pérdida en la información disponible.
- El paginado de expertos introduce dependencia del motor gbx-lm: los pesos no son directamente utilizables en vLLM, llama.cpp u otros runners sin conversión.
- El rendimiento del paginado depende del almacenamiento y del ancho de banda de memoria; en cargas con routing de expertos muy disperso puede aumentar la latencia.
- La tabla n-gram de 10,73 GiB añade un coste de memoria significativo que debe tenerse en cuenta en el presupuesto total.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe específico de esta build.
- El repositorio no registra descargas ni valoraciones, por lo que no existe validación comunitaria documentada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias de gbx-lm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor gbx-lm: https://github.com/GreenBitAI/gbx-lm
