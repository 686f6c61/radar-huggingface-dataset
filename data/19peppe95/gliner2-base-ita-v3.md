# 19Peppe95/gliner2-base-ita-v3

## Resumen

`gliner2-base-ita-v3` es un modelo de extraccion de informacion guiada por esquema (schema-driven) especializado en reconocimiento de entidades nombradas (NER) zero-shot y deteccion de datos personales (PII) en italiano, publicado por el usuario 19Peppe95 bajo licencia Apache-2.0. Se construye sobre la arquitectura GLiNER2 (`SpanModel`) con 307.098.645 parametros totales, combinando el encoder `microsoft/mdeberta-v3-base` con cabezas selectivas especificas de tarea y una ventana de span maxima (`max_width`) de 26 tokens.

El modelo resuelve el problema de extraer entidades definidas en tiempo de inferencia mediante un esquema textual, sin reentrenamiento, lo que lo hace util para pipelines de anonimizacion conforme al RGPD, procesamiento de documentos financieros y extraccion de informacion en italiano. Su entrenamiento se apoya en la porcion italiana de `gretelai/synthetic_pii_finance_multilingual` y en datos sinteticos generados por una pipeline procedimental propia, con aumentacion OCR y muestras negativas explicitas para reducir falsos positivos.

La relevancia actual del modelo radica en su robustez frente a ruido OCR y en su capacidad de operar en hardware modesto: la evaluacion declarada por el autor se ejecuto en una NVIDIA GeForce GTX 1050 de 4 GB con `batch_size = 1` y una latencia de 62,8 ms por documento. Es la tercera version de una saga de merges comunitarios (SLERP) que hereda pesos de `gliner2-base-ita-v2`, `DeepMount00/GLiNER_PII_ITA`, `fastino/gliner2-multi-v1` y `fastino/gliner2-privacy-filter-PII-multi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (`SpanModel`): encoder `microsoft/mdeberta-v3-base` + cabezas selectivas especificas de tarea, `max_width = 26` |
| Parametros totales | 307.098.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Italiano (`it`) y multilingue (`multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `gliner2`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2, un enfoque de extraccion de spans que combina un encoder transformer (`microsoft/mdeberta-v3-base`) con cabezas de clasificacion especificas de tarea y una restriccion de ancho de span (`max_width = 26`). A diferencia de un modelo NER clasico con etiquetas fijas, GLiNER2 permite definir las entidades en tiempo de inferencia mediante un esquema textual, lo que habilita la extraccion zero-shot de categorias no vistas durante el entrenamiento.

El entrenamiento se realizo exclusivamente sobre la porcion italiana de `gretelai/synthetic_pii_finance_multilingual` (Apache-2.0) y datos sinteticos generados por una pipeline procedimental propia. Los pesos de los layers bajos (0-5) se heredan mediante model-merging SLERP de checkpoints comunitarios (`gliner2-base-ita-v2` y `DeepMount00/GLiNER_PII_ITA`), mientras que la cabeza de clasificacion y los layers altos (6-11) se inicializan por fusion SLERP de `fastino/gliner2-privacy-filter-PII-multi` y `fastino/gliner2-multi-v1` y se ajustan sobre los datos sinteticos de esta release. Se incorporaron muestras negativas explicitas (`[]`) para reducir falsos positivos y aumentacion OCR para mejorar la robustez frente a ruido y rotaciones.

## Capacidades

- Reconocimiento de entidades nombradas (NER) zero-shot: las categorias se definen en tiempo de inferencia mediante un esquema textual.
- Deteccion de PII y datos personales orientada a cumplimiento del RGPD en italiano.
- Extraccion de informacion guiada por esquema (schema-driven extraction) sobre documentos.
- Robustez frente a ruido OCR, con aumentacion especifica durante el entrenamiento y una traza de evaluacion dedicada (OpenPII OCR, RoleOCR).
- Extraccion de entidades contables complejas (impuestos, totales, IVA) en presencia de ruido OCR y rotaciones sinteticas.
- Capacidad multilingue declarada, aunque el ajuste fino se centra en italiano.
- Tarea de token-classification con pipeline `token-classification` en Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Anonimizacion de documentos conforme al RGPD: el modelo permite definir un esquema de categorias PII (nombres, direcciones, identificadores fiscales) y extraerlas de textos italianos sin reentrenamiento, con una horquilla de umbral recomendada de 0,32-0,35 para maximizar el recall en tareas genericas de oscurecimiento.
- Procesamiento de documentos financieros y contables: la traza RoleOCR (F1 parcial 0,9841 declarado) evalua la extraccion de impuestos, totales e IVA en presencia de ruido OCR, lo que lo hace adecuado para digitalizacion de facturas y recibos.
- Enriquecimiento de pipelines de document AI: integrado como etapa de extraccion tras un motor OCR, el modelo identifica entidades sobre texto ruidoso gracias a la aumentacion OCR de su entrenamiento.
- Preprocesamiento para entrenamiento de LLM: deteccion y enmascarado de PII en corpus italianos antes de usarlos en ajuste fino, reduciendo el riesgo de memorizacion de datos personales.
- Moderacion y filtrado de contenido sensible: extraccion de identificadores personales en flujos de atencion al cliente o formularios para su redaccion automatica antes del almacenamiento.
- Extraccion de entidades en dominios administrativos o legales: definicion de esquemas ad hoc (organismos, fechas, importes, referencias normativas) sin necesidad de anotar datos ni reentrenar.
- Despliegue en entornos con hardware limitado: con 307 M de parametros y una latencia declarada de 62,8 ms por documento en una GTX 1050 de 4 GB, es viable en estaciones de trabajo modestas o en CPU para lotes pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (F1 parcial micro, ejecucion single-shot a pesos congelados en NVIDIA GeForce GTX 1050 4 GB, `batch_size = 1`). Los datos provienen del model-index y de la tabla comparativa de la model card; no estan verificados de forma independiente.

| Modelo | OpenPII (OOD) | Gretel PII (In-Dist) | E3-JSI PII (OOD) | ai4p300 (OOD) | OpenPII OCR (OOD) | WikiNER (OOD) | MultiNERD (OOD) | RoleOCR (In-Dist) | Macro-8 media | Latencia (ms/doc) |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| gliner2-base-ita-v3 (final) | 0,9293 | 0,7189 | 0,7435 | 0,6330 | 0,8479 | 0,8249 | 0,5858 | 0,9841 | 0,7834 | 62,8 |
| gliner2-base-ita-v2 | 0,8273 | 0,5750 | 0,7770 | 0,5907 | 0,7262 | 0,8185 | 0,6033 | 0,8963 | 0,7268 | 59,5 |
| gliner2-multi-v1 | 0,8241 | 0,5256 | 0,7766 | 0,5850 | 0,7330 | 0,8081 | 0,5875 | 0,8816 | 0,7152 | 58,5 |
| gliner2-PII-multi | 0,8344 | 0,5691 | 0,7416 | 0,6772 | 0,7572 | 0,7559 | 0,5210 | 0,8488 | 0,7132 | 58,4 |
| GLiNER_PII_ITA (v1) | 0,7783 | 0,5788 | 0,6347 | 0,6629 | 0,7053 | 0,7981 | 0,6485 | 0,8254 | 0,7040 | 71,6 |
| rizzo-pii-0.3B (BIO) | 0,9325 | 0,4136 | 0,7125 | 0,6507 | 0,7890 | 0,6045 | 0,4481 | 0,4614 | 0,6265 | 38,7 |

Resultados del model-index para las tres trazas principales: F1 parcial 0,9293 en `ai4privacy/open-pii-masking-500k-ai4privacy` (validacion, zero-shot OOD); F1 parcial 0,7189 en `gretelai/synthetic_pii_finance_multilingual` (test, in-distribution); F1 parcial 0,8249 en `Babelscape/wikineural` (test_it, zero-shot OOD).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 307 M de parametros, en fp32 el peso ronda 1,2 GB y en fp16 aproximadamente 0,6 GB, mas overhead de activaciones.
- El autor reporta ejecucion funcional en una NVIDIA GeForce GTX 1050 de 4 GB con `batch_size = 1`, lo que confirma viabilidad en GPUs de gama baja.
- GPUs recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1050, GTX 1650, RTX 3050, RTX 4060, RTX 4090) para lotes pequenos; A100 o H100 solo serian necesarias para alto throughput por lotes.
- Cabe en GPU consumer: si, segun la evidencia del autor en GTX 1050 de 4 GB.
- Opciones de despliegue: la libreria `gliner2` es la via nativa; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia declarada: 62,8 ms por documento en GTX 1050 con `batch_size = 1`; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-8 F1 (declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2-base-ita-v3 | 307 M | no disponible | 0,7834 | Apache-2.0 | Hugging Face |
| gliner2-base-ita-v2 | no disponible | no disponible | 0,7268 | no disponible | Hugging Face |
| gliner2-multi-v1 | no disponible | no disponible | 0,7152 | no disponible | Hugging Face |
| gliner2-privacy-filter-PII-multi | no disponible | no disponible | 0,7132 | no disponible | Hugging Face |
| GLiNER_PII_ITA (v1) | no disponible | no disponible | 0,7040 | no disponible | Hugging Face |
| rizzo-pii-0.3B (BIO) | 0,3 B (aprox.) | no disponible | 0,6265 | no disponible | Hugging Face |

Frente a `rizzo-pii-0.3B`, el modelo de este analisis obtiene mejor media macro (0,7834 frente a 0,6265) y mejor rendimiento en RoleOCR (0,9841 frente a 0,4614), aunque queda ligeramente por detras en OpenPII limpio (0,9293 frente a 0,9325) y es mas lento (62,8 frente a 38,7 ms por documento). Frente a su predecesor `gliner2-base-ita-v2`, mejora la media macro en 5,66 puntos, pero retrocede 3,4 puntos en E3-JSI PII y 1,7 puntos en MultiNERD.

## Limitaciones y advertencias

- No debe usarse como unico validador automatico en pipelines de alto riesgo (por ejemplo, desidentificacion de historiales clinicos) sin supervision humana (human-in-the-loop).
- Riesgo de alucinacion de spans: al ser un extractor guiado por esquema, puede generar entidades espurias si el esquema es ambiguo; el autor incorporo muestras negativas explicitas para mitigar falsos positivos, pero no los elimina.
- Regresiones documentadas: pierde 3,4 puntos en E3-JSI PII y 1,7 puntos en MultiNERD respecto a la version anterior, y queda 4,4 puntos por detras de `gliner2-PII-multi` en la traza ai4p300.
- Diferencia de 0,32 puntos F1 en OpenPII limpio frente a `rizzo-pii-0.3B` considerada irrelevante por el autor y sin test de significancia estadistica.
- Herencia de pesos: los layers bajos provienen de merges comunitarios que podrian incluir exposicion indirecta latente a datasets o benchmarks publicos historicos, con el consiguiente riesgo de contaminacion no verificable.
- Enfoque linguistico en italiano: aunque declara soporte multilingue, el ajuste fino se realizo sobre datos italianos, por lo que el rendimiento en otras lenguas no esta garantizado.
- Longitud de contexto no documentada: no hay datos oficiales sobre la ventana maxima de tokens, lo que limita la planificacion para documentos muy largos.
- Umbrales de inferencia: el autor recomienda 0,32-0,35 para oscurecimiento PII generico (maximizar recall) y una horquilla conservadora para extraccion fiscal de alta precision; el texto de la model card queda truncado en ese punto, por lo que el valor exacto no esta disponible.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de los checkpoints base heredados deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/19Peppe95/gliner2-base-ita-v3
- Modelo base: https://huggingface.co/19Peppe95/gliner2-base-ita-v2
- Modelo base: https://huggingface.co/DeepMount00/GLiNER_PII_ITA
- Modelo base: https://huggingface.co/fastino/gliner2-multi-v1
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Dataset de entrenamiento: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset de evaluacion: https://huggingface.co/datasets/ai4privacy/open-pii-masking-500k-ai4privacy
- Dataset de evaluacion: https://huggingface.co/datasets/Babelscape/wikineural
