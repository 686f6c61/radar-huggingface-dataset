# danish-foundation-models/DFM-Mimir-v1.5

## Resumen

DFM-Mimir-v1.5 es un modelo de generación de texto de aproximadamente 1.787 millones de parámetros totales (0.981B sin contar embeddings de entrada ni cabeza de salida), desarrollado por Danish Foundation Models. Es el checkpoint final de la época 10 (EMA) de la línea de entrenamiento XL HRM-Text, situado en el paso de optimizador 2.877.261. Continúa la familia Mimir para danés e inglés sobre mezclas de datos posteriores, terminando en la mezcla DFM11, y se distribuye con licencia Apache 2.0.

El modelo emplea una arquitectura HRM-Text XL con atención PrefixLM, dimensión oculta de 1.536, 12 cabezas de atención y 16 capas transformer almacenadas que se reutilizan a lo largo de ciclos recurrentes (2 ciclos H y 3 ciclos L, con seis ejecuciones L y dos H por pasada completa de razonamiento). Dispone de un vocabulario de 262.144 tokens y una longitud de contexto de 4.096 tokens. Los pesos se exportan en BF16.

Su relevancia radica en ser un modelo pequeño y abierto, orientado a instrucciones, con soporte nativo de tool calling y datos específicos en danés (incluida corrección de errores en documentos parlamentarios daneses), lo que lo hace útil para despliegues con recursos limitados y para investigación sobre arquitecturas recurrentes de tipo HRM aplicadas a modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text XL, PrefixLM |
| Parametros totales | 1.786.775.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | danés (da), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Dimension oculta | 1.536 |
| Capas transformer almacenadas | 16 (reutilizadas en ciclos recurrentes) |
| Cabezas de atención | 12 |
| Ciclos H / L | 2 / 3 (seis ejecuciones L y dos H por pasada) |
| Vocabulario | 262.144 |
| Parametros sin embedding ni cabeza | 981.468.672 |
| Checkpoint | EMA, época 10, paso 2.877.261 |
| Mezcla final | DFM11, 103.214.604.702 tokens muestreados por época |

## Arquitectura y entrenamiento

La arquitectura es HRM-Text XL con esquema PrefixLM. El modelo almacena 16 capas transformer que se reutilizan a través de ciclos recurrentes: dos ciclos H y tres ciclos L, lo que resulta en seis ejecuciones L y dos H por cada pasada completa de razonamiento. La dimensión oculta es de 1.536 con 12 cabezas de atención, y el vocabulario alcanza los 262.144 tokens, con un embedding de entrada y una cabeza de salida separados que explican la diferencia entre los 0.981B parámetros no-embedding y los 1.787B totales.

El entrenamiento parte de la línea Mimir XL, originalmente entrenada desde cero sobre datos daneses e ingleses de post-entrenamiento e instrucciones. La versión 1.5 no es un entrenamiento nuevo de diez épocas sobre un dataset fijo, sino una continuación: la época final reanuda el checkpoint DFM10 de época 9 en el paso 2.482.084, preserva el estado del optimizador y del EMA, y entrena sobre DFM11 hasta el paso 2.877.261. DFM11 contiene 103.214.604.702 tokens muestreados por época y 235.520.711 filas de índice muestreadas (los topes y repeticiones están incluidos en ese recuento); la mezcla DFM10 previa contenía 92.658.813.451 tokens muestreados por época. Estas cifras describen tamaños de mezcla, no recuentos de tokens únicos ni el presupuesto total de entrenamiento.

DFM11 mantiene la base de DFM10 e introduce conversaciones FineInstructions ancladas en danés e inglés, datos Koolbardi, razonamiento matemático y programático, conversaciones nativas de uso de herramientas reparadas y corrección de errores en documentos parlamentarios daneses. El manifiesto de la unión registra 15.733 archivos de tareas base retenidos, 13 archivos de tareas base reemplazados y 290 archivos de tareas añadidos (recuentos de archivos, no de datasets independientes). La política de datos combina fuentes de licencia abierta y dominio público con sus derivados sintéticos y material respaldado por acuerdos; el corpus completo no es reconstruible solo a partir de descargas públicas del Hub. La tasa de aprendizaje base final fue de 1e-5 con escalado automático de módulos H/L.

## Capacidades

- Generación de texto en danés e inglés con ajuste por instrucciones.
- Razonamiento multi-paso mediante la arquitectura recurrente HRM-Text (ciclos H y L).
- Soporte nativo de tool calling y function calling, con datos de entrenamiento específicos (Glaive, ToolACE, Nemotron agentic, tool calling sintético nativo).
- Razonamiento matemático y programático, con datos de MathAgentic (TinyGSM en Python y GSM8K en Prolog).
- Conversaciones multi-turno de tipo chat.
- Corrección de errores en documentos, con datos específicos de documentos parlamentarios daneses.
- Capacidades multilingües limitadas a danés e inglés.
- No se ha documentado soporte de visión, audio ni modo de razonamiento extendido más allá de la propia arquitectura recurrente.

## Casos de uso

- Atención al cliente en danés e inglés: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 4.096 tokens, adecuada para interacciones de soporte típicas con historial moderado.
- Generación y asistencia de código: los datos de razonamiento programático (TinyGSM en Python) permiten su uso como asistente de scripting y resolución de problemas algorítmicos sencillos.
- Integración en pipelines con herramientas: su soporte nativo de tool calling lo hace apto para agentes que invocan APIs, consultas a bases de datos o funciones externas en flujos automatizados.
- Procesamiento de documentos administrativos daneses: los datos de corrección de errores en documentos parlamentarios lo orientan a tareas de normalización y corrección de texto oficial.
- Razonamiento matemático asistido: puede emplearse en entornos educativos o de validación para resolver problemas aritméticos y lógicos con apoyo de herramientas (Python, Prolog).
- Despliegue en entornos con recursos limitados: con 0.981B parámetros no-embedding y pesos BF16, es viable en GPUs de consumo para prototipos y servicios de baja latencia.
- Investigación sobre arquitecturas recurrentes: sirve como referencia abierta para estudiar el comportamiento de HRM-Text y PrefixLM en modelos de ~1B parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB solo para pesos (1.787B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 6-8 GB para contexto completo de 4.096 tokens.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y prototipos.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en BF16; con cuantización a 8 bits o 4 bits (si se generan pesos GGUF/AWQ) cabría en GPUs de 4-6 GB, aunque el autor no publica cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería indicada en la model card), vLLM, TGI y llama.cpp/Ollama si se convierten los pesos a GGUF. La compatibilidad con endpoints está marcada en los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DFM-Mimir-v1.5 | 1.787B (0.981B sin embedding/cabeza) | 4.096 | da, en | Apache 2.0 | Arquitectura HRM-Text recurrente, tool calling nativo |
| Modelos comparables de ~1B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura lingüística restringida a danés e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la información disponible.
- Sesgos potenciales derivados de los datos de entrenamiento (fuentes públicas y material respaldado por acuerdos), sin auditoría de sesgos publicada.
- El corpus completo no es reconstruible desde descargas públicas del Hub, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Es un checkpoint de continuación, no un modelo entrenado desde cero; las cifras de tokens por época no deben interpretarse como presupuesto total de entrenamiento.
- El repositorio ocupa 2.155,4 GB, muy superior al tamaño de los pesos de inferencia, lo que puede complicar la descarga completa.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados en el manifiesto.
- No se publican cuantizaciones oficiales ni benchmarks, lo que limita la evaluación previa a producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5
- Manifiesto de datos de entrenamiento: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/main/training_data_manifest.json
- Política de muestreo DFM11: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5/blob/main/dfm11_sampling_policy.yaml
- Dataset Glaive native tool use reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-glaive-native-tool-use-repaired
- Dataset ToolACE native tool use reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-toolace-native-tool-use-repaired
- Dataset Nemotron agentic tool calling reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-nemotron-agentic-tool-calling-repaired
- Dataset tool calling sintético nativo reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-synthetic-native-tool-calling-repaired
- Dataset corrección de documentos parlamentarios daneses: https://huggingface.co/datasets/schneiderkamplab/dfm11-folketingets-dokumenter-error-correction
- Dataset MathAgentic TinyGSM Python: https://huggingface.co/datasets/schneiderkamplab/dfm11-mathagentic-tinygsm-python
- Dataset MathAgentic GSM8K Prolog: https://huggingface.co/datasets/schneiderkamplab/dfm11-mathagentic-gsm8k-prolog
- Dataset Koolbardi danés: https://huggingface.co/datasets/schneiderkamplab/dfm11-koolbardi-da
- Dataset Koolbardi inglés: https://huggingface.co/datasets/schneiderkamplab/dfm11-koolbardi-en
- Paper de referencia (arXiv): https://arxiv.org/abs/2608.13517
