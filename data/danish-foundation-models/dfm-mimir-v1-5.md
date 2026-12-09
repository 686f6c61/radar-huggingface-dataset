# danish-foundation-models/DFM-Mimir-v1.5

## Resumen

DFM-Mimir-v1.5 es un modelo de generación de texto instructivo desarrollado por Danish Foundation Models (DFM), un consorcio danés centrado en modelos fundacionales para lenguas nórdicas. Se trata del checkpoint final (época 10, EMA, paso 2.877.261) de la línea de entrenamiento XL HRM-Text, que continúa la familia Mimir para danés e inglés sobre mezclas de datos posteriores, culminando con la mezcla DFM11. No es un modelo entrenado desde cero, sino una continuación de la línea existente.

La arquitectura es HRM-Text XL con esquema PrefixLM, con 1.786.775.040 parámetros totales (de los cuales 981.468.672 corresponden a parámetros no de embedding ni cabeza), una dimensión oculta de 1.536, 12 cabezas de atención, 16 capas transformer almacenadas que se reutilizan en ciclos recurrentes, y un vocabulario de 262.144 tokens. La longitud de contexto es de 4.096 tokens. Los pesos se distribuyen en BF16.

Su relevancia radica en ser uno de los pocos modelos abiertos con foco explícito en danés e inglés, con licencia Apache 2.0, capacidad de tool calling nativo y datos de instrucción curados (FineInstructions, Koolbardi, razonamiento matemático y corrección de documentos parlamentarios daneses). El repositorio ocupa 350,3 GB, lo que incluye pesos de inferencia BF16 y artefactos asociados, no un checkpoint FSDP reanudable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text XL, PrefixLM |
| Parametros totales | 1.786.775.040 |
| Parametros activos | no disponible (no es MoE) |
| Parametros sin embedding de entrada ni cabeza de salida | 981.468.672 |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | danés (da), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Dimension oculta | 1.536 |
| Capas transformer almacenadas | 16, reutilizadas en ciclos recurrentes |
| Cabezas de atencion | 12 |
| Ciclos H / L | 2 / 3; seis ejecuciones L y dos H por pasada de razonamiento |
| Vocabulario | 262.144 |
| Dtype de pesos | BF16 |
| Checkpoint exportado | EMA, época 10, paso 2.877.261 |
| Dataset de la época final | DFM11, 103.214.604.702 tokens muestreados |
| Learning rate base final | 1e-5, con escalado automático de módulos H/L |

## Arquitectura y entrenamiento

La arquitectura HRM-Text XL es un transformer con esquema PrefixLM y cómputo recurrente: almacena 16 capas transformer que se reutilizan a lo largo de ciclos H (2) y L (3), con seis ejecuciones L y dos H por pasada completa de razonamiento. El modelo tiene 1.786.775.040 parámetros totales, de los cuales 981.468.672 son no de embedding ni cabeza; la diferencia corresponde a un embedding de entrada y una cabeza de salida separados de 262.144 tokens. La dimensión oculta es 1.536 con 12 cabezas de atención y contexto de 4.096 tokens.

El entrenamiento parte de la línea XL de Mimir, no de un entrenamiento desde cero. La época final reanuda el checkpoint DFM10 época 9 en el paso 2.482.084, preservando estado del optimizador y EMA, y entrena sobre DFM11 hasta el paso 2.877.261. DFM11 contiene 103.214.604.702 tokens muestreados por época y 235.520.711 filas de índice muestreadas (los topes y repeticiones están incluidos en el recuento). La mezcla DFM10 previa contenía 92.658.813.451 tokens muestreados por época. DFM11 mantiene la base de DFM10 e introduce conversaciones FineInstructions con anclaje danés/inglés, datos Koolbardi, razonamiento matemático y programático, conversaciones reparadas de uso nativo de herramientas y corrección de errores en documentos parlamentarios daneses. El manifiesto de unión registra 15.733 archivos de tareas base retenidos, 13 reemplazados y 290 añadidos (recuentos de archivos, no de datasets independientes). La política de datos combina fuentes de licencia abierta y dominio público con material respaldado por acuerdos; el corpus completo no es reconstruible solo con descargas públicas del Hub. La tasa de aprendizaje base final es 1e-5 con escalado automático de módulos H/L.

## Capacidades

- Generación de texto conversacional e instruccional en danés e inglés.
- Razonamiento multi-paso mediante el esquema recurrente H/L (dos ejecuciones H y seis L por pasada).
- Tool calling / function calling nativo, con datos de entrenamiento específicos (Glaive, ToolACE, Nemotron agentic, tool calling sintético, todos reparados).
- Razonamiento matemático y programático, con datos MathAgentic (TinyGSM en Python, GSM8K en Prolog).
- Corrección de errores en documentos, incluyendo corrección de documentos parlamentarios daneses (Folketingets dokumenter).
- Soporte de conversaciones multi-turno dentro de la ventana de 4.096 tokens.
- Capacidades multilingües limitadas a danés e inglés; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente en danés e inglés: el modelo puede gestionar conversaciones multi-turno dentro de su ventana de 4.096 tokens, adecuado para consultas de soporte de longitud moderada en empresas danesas que necesitan cobertura bilingüe sin depender de modelos multilingües grandes.
- Corrección y normalización de documentos administrativos: entrenado específicamente con datos de corrección de errores de documentos parlamentarios daneses, puede emplearse para limpiar, normalizar y corregir textos oficiales antes de su publicación o archivo.
- Asistentes con tool calling en producción: al incluir datos nativos de uso de herramientas, puede integrarse en pipelines que requieran invocar APIs, consultar bases de datos o ejecutar funciones, con la ventaja de ser un modelo de 1,8B parámetros desplegable en hardware modesto.
- Razonamiento matemático asistido por código: los datos MathAgentic (Python y Prolog) permiten usarlo en entornos educativos o de análisis para resolver problemas paso a paso con apoyo de ejecución de código.
- Generación de instrucciones y datos sintéticos en danés: útil para aumentar corpus daneses, generar pares instrucción-respuesta o crear datos de entrenamiento para modelos menores especializados.
- Procesamiento de texto jurídico o parlamentario: la combinación de contexto de 4.096 tokens y entrenamiento en documentos del Folketing lo hace apto para resumir, clasificar o extraer información de actas y textos legislativos daneses.
- Chatbot de dominio público para administraciones locales: al ser Apache 2.0 y de tamaño contenido, puede desplegarse en infraestructura propia (incluida UCloud o servidores locales) sin costes de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,6 GB solo para pesos (1,787B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 5 y 8 GB según longitud de contexto y batch.
- Cuantización: no se publican pesos cuantizados oficiales; al ser safetensors BF16, sería necesario cuantizar manualmente (por ejemplo, a GGUF Q4/Q8) para reducir huella.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para BF16 con contexto corto; RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100 son suficientes. Cabe en GPU de consumo.
- Despliegue: compatible con transformers; al ser un modelo de 1,8B en BF16, puede servirse con vLLM o TGI si soportan la arquitectura HRM-Text (no confirmado), y con llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| DFM-Mimir-v1.5 | 1,787B (981M no embedding) | 4.096 | da, en | Apache 2.0 | HRM-Text XL, PrefixLM, tool calling nativo, foco danés |
| Modelos DFM anteriores (familia Mimir) | ~1B (descritos históricamente como 1B) | no disponible | da, en | Apache 2.0 | Punto de partida de la línea; v1.5 es continuación |
| Alternativas multilingües de ~1-2B (p. ej. Qwen, Llama pequeños) | 1-2B | 4K-32K | decenas de idiomas | variables | Mayor cobertura idiomática, menor especialización en danés |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, contexto, licencia y especialización.

## Limitaciones y advertencias

- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas sin truncado o troceado.
- Cobertura idiomática restringida a danés e inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mecanismos específicos de mitigación (p. ej. RLHF con verificación) más allá de los datos de instrucción.
- Sesgos: al entrenarse con datos daneses e ingleses, incluidos documentos parlamentarios y conversaciones sintéticas, puede reflejar sesgos de esas fuentes; no se detallan evaluaciones de sesgo.
- El corpus completo no es reconstruible desde el Hub; parte del material está respaldado por acuerdos, lo que limita la auditoría externa completa.
- El repositorio de 350,3 GB incluye artefactos que no son solo pesos de inferencia; conviene descargar únicamente los safetensors necesarios.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los datasets de entrenamiento citados (algunos con revisiones fijadas) para cumplimiento en producción.
- No es un modelo XXL ni un entrenamiento desde cero de diez épocas idénticas; la métrica de tokens de la época final no debe interpretarse como presupuesto total de entrenamiento.
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.5
- Manifiesto de datos de entrenamiento: training_data_manifest.json (en el repositorio del modelo)
- Política de muestreo DFM11: dfm11_sampling_policy.yaml (en el repositorio del modelo)
- Dataset tool use Glaive reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-glaive-native-tool-use-repaired
- Dataset tool use ToolACE reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-toolace-native-tool-use-repaired
- Dataset tool calling Nemotron agentic reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-nemotron-agentic-tool-calling-repaired
- Dataset tool calling sintético reparado: https://huggingface.co/datasets/schneiderkamplab/dfm11-synthetic-native-tool-calling-repaired
- Dataset corrección documentos Folketing: https://huggingface.co/datasets/schneiderkamplab/dfm11-folketingets-dokumenter-error-correction
- Dataset MathAgentic TinyGSM Python: https://huggingface.co/datasets/schneiderkamplab/dfm11-mathagentic-tinygsm-python
- Dataset MathAgentic GSM8K Prolog: https://huggingface.co/datasets/schneiderkamplab/dfm11-mathagentic-gsm8k-prolog
- Dataset Koolbardi danés: https://huggingface.co/datasets/schneiderkamplab/dfm11-koolbardi-da
- Dataset Koolbardi inglés: https://huggingface.co/datasets/schneiderkamplab/dfm11-koolbardi-en
- Paper referenciado (arXiv:2608.13517): no disponible como enlace verificado en la información proporcionada
