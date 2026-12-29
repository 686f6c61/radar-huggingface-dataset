# Jeffery10000/Huihui-Qwen3.8-27B-abliterated

## Resumen

Huihui-Qwen3.8-27B-abliterated es una variante sin censura (abliterated) del modelo Qwen/Qwen3.8-27B, publicada por el usuario Jeffery10000 en Hugging Face. El modelo conserva la arquitectura multimodal del original (pipeline image-text-to-text) y ha sido modificado mediante tecnicas de abliteration para eliminar los mecanismos de rechazo (refusals) del modelo base, siguiendo el enfoque del repositorio remove-refusals-with-transformers.

El modelo cuenta con 27.781.427.952 parametros (aproximadamente 27,8 mil millones) y un tamano de repositorio de 55,6 GB, lo que indica pesos en precision completa o semi-precision. La modificacion mas reciente afecta unicamente a las capas 18 a 51, dejando las primeras 15 capas sin ablacion para preservar mejor el rendimiento original; ni el modulo MTP (multi-token prediction) ni el componente visual han sido modificados.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de gran tamano sin filtros de rechazo para tareas de investigacion sobre seguridad, evaluacion de sesgos o aplicaciones donde las restricciones del modelo base resultan limitantes, aunque con las advertencias legales y eticas que implica su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5/Qwen3.8; incluye modulo MTP y componente visual |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene safetensors en precision completa/semi-precision (55,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-27B, un transformer multimodal de aproximadamente 27,8 mil millones de parametros que procesa entradas de imagen y texto (pipeline image-text-to-text). La model card menciona explicitamente la existencia de un modulo MTP (multi-token prediction) y de un componente visual, ambos intactos tras la modificacion. El tag de arquitectura en el Hub es qwen3_5, lo que sugiere que el modelo base pertenece a la generacion Qwen3.5/3.8 de Alibaba.

El proceso de abliteration se aplico sobre las capas 18 a 51 del transformer, dejando las capas 0 a 14 sin modificar. Esta ablacion selectiva busca eliminar las direcciones de activacion asociadas a los rechazos sin degradar en exceso las capacidades del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la model card no los detalla.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto combinados (image-text-to-text), gracias al componente visual no modificado.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B.
- Modo de razonamiento con etiquetas think, segun se deduce del codigo de ejemplo incluido en la model card (contabiliza tokens hasta el cierre de la etiqueta think).
- Prediccion multi-token (MTP) integrada en la arquitectura.
- Comportamiento sin rechazos (uncensored): el modelo no aplica las negativas tipicas del modelo base ante solicitudes sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad de modelos: el modelo permite estudiar como la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando directamente con Qwen/Qwen3.8-27B en el mismo entorno de evaluacion.
- Evaluacion de sesgos y alineacion: al carecer de filtros de rechazo, sirve para generar conjuntos de datos de respuestas no filtradas que permitan auditar el comportamiento del modelo base frente a contenido sensible.
- Analisis de imagenes en pipelines de investigacion: el componente visual intacto permite tareas de descripcion de imagenes, VQA y extraccion de informacion de documentos escaneados en entornos controlados de laboratorio.
- Generacion de codigo en entornos de desarrollo internos: el modelo hereda las capacidades de codigo del base y puede integrarse en asistentes de programacion locales donde no se requieran filtros corporativos.
- Experimentacion con razonamiento multi-paso: el modo think permite generar cadenas de razonamiento extensas para estudiar la calidad del razonamiento en modelos abliterated.
- Despliegue local con Ollama: la model card proporciona el comando `ollama run huihui_ai/Qwen3.8-abliterated`, lo que facilita pruebas rapidas en estaciones de trabajo con GPU de gama alta.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato safetensors compatible con transformers, puede usarse como punto de partida para ajustes especificos en dominios donde el modelo base rechaza solicitudes legitimas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB de VRAM para contexto moderado.
- En cuantizacion de 8 bits: aproximadamente 28-30 GB de VRAM, viable en una A100 40GB o H100.
- En cuantizacion de 4 bits: aproximadamente 14-16 GB de VRAM, potencialmente viable en una RTX 4090 (24 GB) con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB, H200 o configuraciones multi-GPU (2x RTX 4090 con tensor parallelism).
- No cabe en GPU consumer de gama media (RTX 3060, 4070) en precision completa; en 4 bits podria caber en RTX 4090 o RTX 3090 con contexto reducido.
- Opciones de despliegue: transformers (con `device_map="auto"` y `trust_remote_code=True`), Ollama (imagen `huihui_ai/Qwen3.8-abliterated`), y potencialmente vLLM o TGI si el modelo base es compatible (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated | ~27,8 B | no disponible | Si (image-text-to-text) | Apache 2.0 | Variante abliterated, capas 18-51 modificadas |
| Qwen/Qwen3.8-27B | ~27,8 B | no disponible | Si | Apache 2.0 (segun modelo base) | Modelo original con filtros de rechazo |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | ~27,8 B | no disponible | Si | Apache 2.0 | Version oficial de huihui-ai referenciada en la model card |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto que permitan comparar con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido sensible, ilegal o danino sin filtros; su uso en produccion requiere salvaguardas externas.
- La ablacion selectiva de capas 18-51 puede degradar capacidades del modelo original de forma no cuantificada; no hay benchmarks publicados que midan la perdida de rendimiento.
- Riesgo elevado de alucinacion, especialmente en dominios donde el modelo base ya era propenso a inventar datos.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni cuantizaciones oficiales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria.
- El pipeline image-text-to-text implica procesamiento de imagenes; no se detalla el preprocesador ni los requisitos de resolucion de imagen.
- La model card original pertenece a huihui-ai; esta publicacion de Jeffery10000 replica el modelo sin documentacion adicional sobre diferencias respecto al original.

## Enlaces

- Hugging Face: https://huggingface.co/Jeffery10000/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Imagen Ollama: https://ollama.com/huihui_ai/Qwen3.8-abliterated
- Repositorio Ollama: https://github.com/ollama/ollama/releases
