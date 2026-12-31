# hoanganhpham/octen-embedding-8b-icd10-vi

## Resumen

Octen-Embedding-8B ICD-10 VI es un modelo de embeddings de frases derivado de Octen/Octen-Embedding-8B (a su vez un ajuste de Qwen/Qwen3-Embedding-8B) y especializado en la recuperacion de codigos ICD-10 a partir de texto de diagnostico clinico, principalmente en vietnamita. Lo desarrolla el usuario de Hugging Face hoanganhpham y se distribuye como un ajuste LoRA fusionado en los pesos base, por lo que funciona como un modelo autonomo de 7.567.295.488 parametros con embeddings de 4096 dimensiones.

El problema que resuelve es la codificacion clinica asistida: dado un diagnostico breve (o varios en una misma consulta), devuelve los codigos ICD-10 candidatos ordenados por similitud semantica frente a un corpus de 15.844 codigos con descripcion en vietnamita e ingles. Es relevante porque convierte una tarea tradicionalmente manual (busqueda en tablas de codigos) en una recuperacion vectorial de baja latencia y desplegable con Sentence Transformers o Text Embeddings Inference.

El modelo se publica con licencia Apache 2.0 y soporte para vietnamita e ingles. Su evaluacion se realizo sobre 157 textos reales de diagnostico con 202 pares etiquetados, con un top-1 del 44,1% en bf16 y un top-10 del 87,1%, lo que lo sitúa como una ayuda de recuperacion de candidatos y no como un sistema de decision de codificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Qwen3, base Octen/Octen-Embedding-8B) |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 e int8 (evaluados en la model card); formatos safetensors |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de la familia Qwen3-Embedding, heredado de Octen/Octen-Embedding-8B, que a su vez parte de Qwen/Qwen3-Embedding-8B. Se ha ajustado mediante LoRA de rango 16 y alpha 32 aplicado a las proyecciones de atencion y MLP, con tasa de aprendizaje 2e-5, temperatura 0,05, tamano de lote 96 con GradCache y 120 pasos. Posteriormente el adaptador se fusiono en los pesos base. El pooling es de ultimo token, con normalizacion L2, 4096 dimensiones de embedding y padding a la izquierda.

La funcion de perdida es una InfoNCE multi-positivo con negativos en lote, negativos minados y negativos de la misma familia de codigos, complementada con una penalizacion KL (peso 0,5) hacia el ranking del modelo base para preservar lo que este ya ordenaba correctamente. Los datos de entrenamiento consisten en titulos de codigos ICD-10 en vietnamita e ingles, formulaciones sinteticas de diagnosticos, consultas sinteticas con multiples diagnosticos y filas que mapean titulos de categoria sin especificar a codigos sin especificar. No se empleo texto real de pacientes durante el entrenamiento. El checkpoint corresponde a parte de una epoca, por lo que no todos los codigos ICD-10 se vieron como positivos.

Para su uso, las consultas requieren el prefijo de instruccion `Instruct: <tarea>\nQuery:` y los documentos el prefijo `"- "`. El modelo se carga con Sentence Transformers indicando `torch_dtype: bfloat16` y `padding_side: left` en el tokenizador.

## Capacidades

- Generacion de embeddings de texto de 4096 dimensiones, normalizados L2, para recuperacion semantica y sentence similarity.
- Recuperacion de codigos ICD-10 a partir de texto de diagnostico clinico breve en vietnamita.
- Manejo de consultas con multiples diagnosticos en una misma entrada.
- Representacion de documentos como codigo ICD-10 acompanado de su descripcion en vietnamita e ingles.
- Compatibilidad con pipelines de extraccion de caracteristicas, busqueda vectorial y endpoints compatibles con Text Embeddings Inference.
- Soporte de instruccion en la consulta para orientar la tarea de recuperacion.
- Capacidad multilingue limitada a vietnamita e ingles segun los metadatos del modelo.

## Casos de uso

- Asistencia a la codificacion clinica: el sistema recibe la nota de diagnostico de un paciente y devuelve un ranking de codigos ICD-10 candidatos para revision por un codificador cualificado; el modelo es adecuado porque su entrenamiento se centro именно en ese mapeo texto-diagnostico a codigo.
- Busqueda vectorial en historiales medicos: indexar descripciones de codigos ICD-10 y consultar con fragmentos de diagnostico para localizar codigos relacionados, aprovechando el embedding normalizado de 4096 dimensiones.
- Normalizacion de terminologia vietnamita: se procesan consultas con jerga clinica vietnamita que pueden incluir varios diagnosticos y se recuperan los codigos correspondientes.
- Validacion cruzada en facturacion sanitaria: comparar los codigos facturados con los recuperados por el modelo para detectar discrepancias antes del envio a aseguradoras.
- Construccion de corpus de sistemas de salud: generar codigos candidatos a partir de titulos de categorias o descripciones ambiguas y revisar manualmente los resultados.
- Integracion en aplicaciones de triaje y registro: consultar el modelo mediante Text Embeddings Inference para proporcionar sugerencias de codigo en la interfaz de registro clinico.
- Evaluaciones internas de calidad de codificacion: usar el ranking top-k como senal auxiliar para auditoria de registros clinicos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto retenido de 157 textos reales de diagnostico con 202 pares etiquetados (caso, codigo), recuperando contra 15.844 codigos ICD-10. Un par cuenta como encontrado si su codigo gold aparece en el top k.

| Modelo | top 1 | top 5 | top 10 | top 50 | top 100 |
|---|---|---|---|---|---|
| Octen-Embedding-8B (base) | no disponible | no disponible | no disponible | 90,1% | 95,0% |
| Este ajuste, bf16 | 44,1% | 78,7% | 87,1% | 95,0% | 97,0% |
| Este ajuste, int8 | 46,0% | 77,7% | 85,1% | 94,6% | 98,0% |

El conjunto de evaluacion es pequeno: un par equivale a aproximadamente medio punto porcentual, por lo que diferencias de uno o dos pares entre filas estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15 GB en bf16 para los 7.567.295.488 parametros; alrededor de 8-9 GB en int8. No se especifican requisitos oficiales en la informacion disponible.
- GPU recomendadas: no disponible en la model card; por tamano, el modelo requiere GPUs de clase A100 40/80 GB, H100 80 GB o L40S para bf16, y puede ejecutarse en int8 en GPU de 16-24 GB si la implementacion lo soporta.
- Cabe en GPU consumer: en bf16, no en GPUs de 16 GB o menos; en int8 podria ajustarse en GPUs de 24 GB (por ejemplo, series RTX 3090 o RTX 4090), aunque no hay confirmacion oficial en la informacion proporcionada.
- Opciones de despliegue: Sentence Transformers (biblioteca indicada), Text Embeddings Inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`) y endpoints compatibles del Hub. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recuperacion ICD-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hoanganhpham/octen-embedding-8b-icd10-vi | 7.567.295.488 | no disponible | top-50 95,0%, top-100 97,0% (bf16) | apache-2.0 | Hugging Face |
| Octen/Octen-Embedding-8B | no disponible en la informacion | no disponible | top-50 90,1%, top-100 95,0% | apache-2.0 (heredada del base segun metadatos) | Hugging Face |
| Qwen/Qwen3-Embedding-8B | no disponible en la informacion | no disponible | no evaluado en esta tarea | no disponible en la informacion | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros sistemas de recuperacion de codigos ICD-10 en la informacion proporcionada.

## Limitaciones y advertencias

- Ajustado y evaluado sobre jerga clinica vietnamita; otros idiomas y sistemas de codificacion no han sido probados.
- El checkpoint proviene de parte de una epoca de entrenamiento, por lo que no todos los codigos ICD-10 se vieron como positivos.
- Es una ayuda de recuperacion de codigos candidatos, no un sistema de decision de codificacion; los resultados requieren revision por un codificador cualificado.
- El conjunto de evaluacion es pequeno (157 textos, 202 pares), lo que introduce incertidumbre en las cifras de top-k.
- Riesgo de alucinacion o de recuperacion de codigos incorrectos cuando el texto de diagnostico es ambiguo o contiene multiples diagnosticos.
- No se especifican sesgos conocidos ni longitud de contexto en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- No se utilizo texto real de pacientes en el entrenamiento, pero el despliegue con datos reales debe cumplir la normativa aplicable de proteccion de datos sanitarios.

## Enlaces

- Hugging Face: https://huggingface.co/hoanganhpham/octen-embedding-8b-icd10-vi
- Modelo base: https://huggingface.co/Octen/Octen-Embedding-8B
- Modelo origen del base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
