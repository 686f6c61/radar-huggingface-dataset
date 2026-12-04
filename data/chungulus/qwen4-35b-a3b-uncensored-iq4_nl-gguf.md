# Chungulus/Qwen4-35B-A3B-Uncensored-IQ4_NL-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-IQ4_NL-GGUF es una cuantización en formato GGUF del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una variante "uncensored" (sin los ajustes de alineación y rechazo habituales) de un modelo de la familia Qwen4 con arquitectura MoE, etiquetado como 35B-A3B (35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token). El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidades multimodales de entrada de imagen y texto.

La relevancia de esta ficha es doble: por un lado, documenta una cuantización IQ4_NL generada con llama.cpp que reduce el peso del modelo para su despliegue en hardware de consumo; por otro, advierte de que se trata de un derivado sin censura, lo que implica riesgos de contenido y una necesidad de filtrado externo en producción. El repositorio tiene un tamaño de 32,6 GB y se distribuye en cuatro shards GGUF más un fichero independiente para el embedding n-gram propio de Qwen4 y un fichero mmproj para el procesamiento de imágenes.

Cabe señalar una discrepancia importante: la model card y el nombre indican 35B-A3B, pero el dato real de parámetros en safetensors reportado por Hugging Face es de 20.480.458.752 (unos 20,5 mil millones). Esta ficha recoge ambos datos y advierte de la inconsistencia, ya que afecta a las estimaciones de hardware y a la comparación con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de tipo transformer, según la nomenclatura A3B del nombre; detalles de capas y expertos no disponibles |
| Parametros totales | 35B según el nombre del modelo; 20.480.458.752 (unos 20,5B) según el dato real de safetensors reportado por Hugging Face (dato inconsistente) |
| Parametros activos | Aproximadamente 3B por token (según la nomenclatura A3B); no confirmado en la información disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (GGUF); el repo incluye además un fichero mmproj en F16 para visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards) más fichero de embedding n-gram y mmproj F16 |

## Arquitectura y entrenamiento

El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado de la familia Qwen4 con arquitectura MoE y capacidades multimodales (image-text-to-text). La nomenclatura A3B sugiere que, de los aproximadamente 35 mil millones de parámetros totales, se activan unos 3 mil millones por token, lo que reduce el coste computacional en inferencia a cambio de un mayor uso de memoria para almacenar todos los expertos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base; la etiqueta "uncensored" indica que se habrían revertido o evitado los ajustes de alineación orientados al rechazo de contenido.

La innovación técnica destacable de esta publicación es la cuantización IQ4_NL realizada directamente con llama.cpp, que incluye el embedding n-gram original de Qwen4 almacenado en un fichero separado para permitir su colocación independiente en disco. El repositorio incorpora además un fichero mmproj en F16 que habilita la entrada de imágenes mediante el flag `--mmproj` de llama.cpp. El autor indica que se verificaron las codificaciones de tensores, la estructura de ficheros y los digests SHA-256 subidos.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de entrada de imágenes a través del fichero mmproj.
- Razonamiento multi-paso, con un flag `--reasoning` en llama-cli que permite activar o desactivar el modo de razonamiento (etiquetas think).
- Capacidades de código y matemáticas: no confirmadas explícitamente en la información disponible, aunque plausibles en la familia Qwen4.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Modo sin censura: el modelo base está etiquetado como "uncensored", lo que implica ausencia de los filtros de rechazo habituales.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin censura frente a uno alineado, comparando respuestas ante prompts sensibles en entornos controlados y con supervisión humana.
- Despliegue local en estaciones de trabajo con GPU de consumo: la cuantización IQ4_NL reduce el peso a unos 32,6 GB de repositorio, lo que permite ejecutarlo con llama.cpp en equipos con suficiente VRAM o RAM unificada, sin depender de servicios en la nube.
- Procesamiento de documentos con imágenes: gracias al pipeline image-text-to-text y al fichero mmproj, se pueden extraer descripciones y análisis de capturas, diagramas o documentos escaneados en pipelines locales.
- Generación de texto creativo sin restricciones de contenido: útil en entornos de escritura ficcional o guiones donde los filtros de rechazo interrumpen la generación, siempre con revisión humana posterior.
- Prototipado de asistentes conversacionales multimodales: el modelo puede gestionar conversaciones multi-turno con entrada de imagen en aplicaciones de demo, aunque la longitud de contexto no está documentada y debe validarse empíricamente.
- Evaluación comparativa de cuantizaciones: al ser una cuantización IQ4_NL concreta, sirve para medir la degradación de calidad frente al modelo base en tareas de razonamiento y visión, útil para decidir el nivel de cuantización en producción.
- Experimentación con el embedding n-gram de Qwen4: el fichero separado permite probar la colocación independiente en disco y estudiar su impacto en el rendimiento, un caso de interés para ingeniería de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización IQ4_NL, el repositorio ocupa 32,6 GB, por lo que se necesitan al menos unos 33-35 GB de memoria (VRAM o RAM unificada) para cargar los pesos, más overhead de contexto y del fichero mmproj F16 para visión.
- GPU recomendadas: A100 40GB o 80GB, H100, o GPUs de consumo con 24 GB solo si se usa offloading parcial a RAM del sistema (con la consiguiente penalización de latencia). Una RTX 4090 de 24 GB no cabe completa en VRAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB; sí en configuraciones con memoria unificada grande (por ejemplo, Apple Silicon con 64 GB o más) o mediante offloading parcial en llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server) es la vía documentada por el autor; también es compatible con Ollama y otros runners basados en GGUF. vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del número de capas offloaded y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IQ4_NL-GGUF (este) | 35B nominales / 20,5B reales según safetensors | no disponible | Apache 2.0 | GGUF IQ4_NL | Cuantización sin censura, multimodal |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B nominales | no disponible | Apache 2.0 | safetensors (presumiblemente) | Modelo base sin cuantizar |
| Qwen4-35B-A3B (modelo original de la familia) | 35B nominales | no disponible | no disponible | no disponible | Versión alineada de referencia |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Inconsistencia en el número de parámetros: el nombre indica 35B-A3B pero el dato real de safetensors es de 20,480,458,752 parámetros (unos 20,5B). Esto afecta a las estimaciones de memoria y debe verificarse antes de dimensionar el hardware.
- Modelo sin censura: al ser una variante "uncensored", puede generar contenido sensible, ofensivo o inseguro sin los filtros de rechazo habituales. Requiere filtrado externo y supervisión humana en cualquier uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasa de alucinación para este modelo ni para su base.
- Contexto e idiomas no documentados: no se conoce la longitud máxima de contexto ni los idiomas soportados, lo que limita la planificación de aplicaciones multilingües o de contexto largo.
- Cuantización con pérdida: IQ4_NL es una cuantización de 4 bits con pérdida; la calidad puede degradarse frente al modelo base, especialmente en tareas de razonamiento y matemáticas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones con restricciones sobre contenido.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad; conviene verificar los SHA-256 y probar el modelo antes de integrarlo.
- Dependencia de llama.cpp: el despliegue está pensado para llama.cpp y runners compatibles con GGUF; no hay soporte documentado para vLLM o TGI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-IQ4_NL-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revisión concreta del modelo base citada por el autor: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp citada por el autor: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
