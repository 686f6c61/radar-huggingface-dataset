# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Nanbeige4.3-3B, publicado por el usuario hletrd en Hugging Face. El modelo base, desarrollado por Nanbeige, cuenta con aproximadamente 4.169 millones de parametros segun los metadatos del Hub, lo que lo situa en la categoria de modelos de ~3-4B orientados a generacion de texto conversacional en dispositivos con recursos limitados. La variante "Uncensored" ha sido sometida a un proceso de abliteracion, una tecnica de edicion de pesos que elimina las direcciones de activacion responsables de rechazar peticiones, con el objetivo de reducir las negativas del modelo.

El artefacto principal de este repositorio son las versiones cuantizadas en GGUF, creadas con el formato optimizado para llama.cpp y con tecnicas como imatrix (importancia por matriz) para preservar la calidad en cuantizaciones de baja precision. El repositorio ocupa 7,0 GB y acumula 3268 descargas desde su creacion el 11 de diciembre de 2026. La licencia declarada es Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo conversacional de la familia Nanbeige en CPU y GPU de gama consumer mediante llama.cpp, con cuantizaciones que reducen el peso a pocos gigabytes, y con la posibilidad de integrarse en endpoints compatibles con la API de OpenAI. Es un ejemplo de cuantizacion comunitaria de un modelo base asiatico de tamano compacto, especialmente util para desarrolladores que necesitan un chatbot local sin restricciones de filtrado y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base no detalla la arquitectura en la informacion proporcionada) |
| Parametros totales | 4.169.800.704 (~4,17B) segun metadatos del Hub |
| Parametros activos | no aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con variantes cuantizadas, incluyendo imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B pertenece a la familia Nanbeige 4.3 de modelos de lenguaje compactos. La informacion disponible no detalla la arquitectura interna (si es un transformer denso, MoE o hibrido), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base no tiene datos de entrenamiento publicados en este repositorio.

La modificacion clave de esta variante es el proceso de abliteracion: se identifican las direcciones de activacion asociadas al comportamiento de rechazo y se proyectan fuera de los pesos, alterando la matriz de salida y las activaciones de capas intermedias. Esto produce un modelo que acepta peticiones que el modelo original rechazaria, pero no añade capacidades nuevas de conocimiento o razonamiento. La cuantizacion en GGUF se realiza con herramientas de llama.cpp, y el uso de imatrix (calibracion mediante matriz de importancia) indica que se ha optimizado la asignacion de bits por capa para reducir la perdida de calidad a bajas precisiones (Q4, Q5, Q6, Q8).

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline text-generation, tag conversational).
- Respuesta a peticiones sin filtrado de contenido, gracias a la abliteracion del modelo base.
- Ejecucion local en CPU y GPU mediante llama.cpp y librerias compatibles (Ollama, LM Studio, etc.).
- Integracion con endpoints compatibles con la API de OpenAI (tag endpoints_compatible).
- Capacidades de razonamiento y codigo limitadas al tamano de 4B parametros; no se aportan datos especificos de benchmarks.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; no se listan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Chatbot conversacional local sin filtrado de contenido: el modelo puede usarse en llama.cpp o Ollama para conversaciones multi-turno sin las restricciones de seguridad del modelo original, con contexto limitado al que soporte el modelo base (no especificado). Adecuado para entornos de investigacion y pruebas de robustez.
- Personajes y roleplay en aplicaciones de escritorio: al no rechazar peticiones, sirve para construir juegos de rol o asistentes personalizados con prompt de sistema propio, ejecutandose en una GPU consumer de 8-12 GB o incluso en CPU.
- Prototipado de asistentes en entornos aislados: el repositorio es compatible con endpoints tipo OpenAI, lo que permite sustituir a la API de OpenAI en desarrollo offline mediante llama.cpp server o integraciones como vLLM (este ultimo no soporta GGUF de forma nativa, pero existen wrappers).
- Evaluacion de seguridad y red-team: analistas pueden estudiar el impacto de la abliteracion comparando respuestas del modelo base y la variante sin censura, aunque el repo esta bajo acceso restringido (gated).
- Generacion de texto creativo sin filtros: escritura de ficcion, guiones o contenido sensible en aplicaciones personales donde el usuario asume el riesgo.
- Experimentos academicos sobre cuantizacion: el uso de imatrix y las distintas cuantizaciones GGUF permiten comparar calidad-perdida frente al modelo base en tareas estandar, siempre que el acceso gated lo permita.
- Despliegue en hardware modesto: por su tamano (~4B parametros), las cuantizaciones Q4 pueden ejecutarse en dispositivos con 4-6 GB de RAM/VRAM, utiles en mini-PC y Raspberry Pi de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, basada en ~4,17B parametros y cuantizacion GGUF):
  - Q8: ~4,5 GB de pesos.
  - Q6: ~3,5 GB.
  - Q5: ~3,0 GB.
  - Q4: ~2,5 GB.
  Los valores exactos por cuantizacion no se indican en el repositorio; estas cifras son estimaciones estandar para modelos de ~4B.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede cargar las cuantizaciones Q4-Q8 con margen; las cuantizaciones bajas pueden caber en GPUs de 4 GB.
- Cabe en consumer GPU: si, en RTX 4060/3060 8 GB sin problemas, y en GPUs de 4 GB con Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server (API compatible con OpenAI). vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan conversion a safetensors o wrappers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF | ~4,17B | no disponible | Apache 2.0 | Gated en Hugging Face |
| Nanbeige4.3-3B (base) | ~4,17B | no disponible | no disponible | Hugging Face (referencia base_model) |
| Otras variantes GGUF abliterated de ~3-4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (MMLU, HumanEval, etc.) para establecer una comparativa cuantitativa con alternativas. La principal diferencia respecto al modelo base es la eliminacion del filtrado de contenido, no una mejora en capacidades.

## Limitaciones y advertencias

- La abliteracion puede degradar la calidad de las respuestas y aumentar las alucinaciones, ya que la edicion de pesos no preserva necesariamente la coherencia original.
- El modelo elimina filtros de seguridad: puede generar contenido dañino, ilegal o no etico; el usuario asume la responsabilidad de su uso.
- Sesgos conocidos: no se documentan, pero el modelo base puede heredar sesgos de sus datos de entrenamiento (no disponibles).
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados en el repositorio; no se puede asumir un buen rendimiento en castellano.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face para descargar los pesos, lo que limita la automatizacion en pipelines.
- La licencia Apache 2.0 del repositorio permite uso comercial, pero el estado legal de los pesos abliterated y de los datos de entrenamiento del modelo base no esta verificado.
- Es un artefacto comunitario sin soporte oficial; no hay garantia de actualizaciones ni de correccion de errores.
- Los metadatos de parametros (4.169.800.704) podrian incluir capas o embeddings adicionales; el modelo se etiqueta como 3B pero el conteo del Hub es ~4,17B, lo que genera ambiguedad sobre el tamano real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- No se han encontrado otros enlaces relevantes (papers, blogs, demos) en la informacion proporcionada.
