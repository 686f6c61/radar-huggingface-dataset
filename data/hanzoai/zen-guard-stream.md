# hanzoai/zen-guard-stream

## Resumen

zen-guard-stream es un modelo de salvaguarda y moderacion de contenido en tiempo real (streaming) publicado por Hanzo AI, Inc. y Zoo Labs Foundation dentro de la suite de seguridad Zen LM. La ficha corresponde a la edicion de distribucion de Hanzo AI (`hanzoai/zen-guard-stream`), derivada mediante fine-tuning del checkpoint canonico `zenlm/zen-guard-stream`. Su proposito es clasificar flujos de texto para detectar contenido no seguro o no conforme a politicas, actuando como barrera de seguridad en aplicaciones conversacionales y agenticas.

El modelo se distribuye con el pipeline `text-classification` y la libreria `transformers`, con pesos en safetensors. Los metadatos del Hub reportan 597.111.296 parametros, lo que lo situa en el rango de los modelos de aproximadamente 600 millones de parametros, un tamano que permite inferencia de baja latencia en GPUs de consumo. Su etiquetado `qwen3` sugiere una base de la familia Qwen3, aunque la model card no detalla la arquitectura exacta.

La relevancia actual radica en la necesidad de filtros de seguridad desplegables en local (on-premise y en entornos cloud propios) con licencia permisiva Apache-2.0, sin depender de APIs de moderacion de terceros. Al estar etiquetado como `endpoints_compatible` y `text-embeddings-inference`, esta pensado para integrarse en infraestructuras de despliegue estandar del ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia `qwen3`; detalles no disponibles) |
| Parametros totales | 597.111.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | zenlm/zen-guard-stream (finetune) |
| Tamano del repositorio | 1.2 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que zen-guard-stream es un modelo de clasificacion de texto basado en un transformer de la familia Qwen3, con 597.111.296 parametros. La model card no especifica el numero de capas, dimensiones de atencion, mecanismo de atencion ni si incorpora optimizaciones como decodificacion especulativa o atencion lineal.

Respecto al entrenamiento, la informacion proporcionada indica unicamente que `hanzoai/zen-guard-stream` es un finetune del checkpoint `zenlm/zen-guard-stream`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el procedimiento de anotacion de etiquetas de seguridad. El modelo esta asociado a la tarea `text-classification` con etiquetas genericas de seguridad y guardrail, pero no se publica la taxonomia concreta de clases de salida.

## Capacidades

- Clasificacion de texto orientada a moderacion de contenido y salvaguardas (guardrail) en tiempo real sobre flujos de texto.
- Capacidad de procesamiento en streaming, segun indica el nombre del modelo y su descripcion como modelo de guardrail para streaming.
- Deteccion de contenido no seguro o no conforme a politicas como tarea principal.
- Salida compatible con el pipeline `text-classification` de `transformers`.
- Compatibilidad declarada con `text-embeddings-inference` y endpoints estandar del Hub (`endpoints_compatible`).
- Soporte multilingue limitado al ingles (`en`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Moderacion de chat en directo: el modelo se invocaria sobre cada mensaje o fragmento de texto de un flujo conversacional para clasificar contenido no seguro antes de mostrarlo al usuario, aprovechando su etiqueta de guardrail de streaming.
- Proteccion de agentes LLM: se usaria como filtro de entrada y salida entre el agente y el usuario para bloquear instrucciones o respuestas no conformes a politicas, en un pipeline de dos pasos con el modelo generativo.
- Moderacion de comentarios en plataformas UGC: clasificacion masiva de comentarios y publicaciones mediante inferencia en lote, con la ventaja de una licencia Apache-2.0 para uso comercial sin restricciones.
- Filtrado de prompts en APIs de terceros: integracion en el gateway (por ejemplo, `api.hanzo.ai`) para rechazar solicitudes no permitidas antes de enrutarlas al modelo generativo principal.
- Cumplimiento y auditoria: clasificacion retrospectiva de registros conversacionales para detectar incumplimientos de politicas internas y generar informes de auditoria.
- Despliegue on-premise en entornos regulados: al ser un modelo de ~600 millones de parametros con pesos abiertos, puede ejecutarse en infraestructura propia sin enviar datos a servicios externos de moderacion.
- Filtro de seguridad en pipelines de datos: etiquetado previo de datasets antes de su uso en entrenamiento, para excluir contenido no seguro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 597.111.296 parametros, en precision FP16/BF16 se requieren aproximadamente 1,2 GB solo para pesos, mas overhead de activaciones y KV-cache; en cuantizacion de 8 bits bajaría a unos 0,6-0,7 GB, y en 4 bits a unos 0,35-0,4 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para produccion con alto throughput: A100, H100 o L40S; para despliegues de menor escala, cualquier GPU con al menos 4-8 GB de VRAM resulta suficiente.
- Cabe en GPU de consumo: si, es compatible con RTX 4090, RTX 3090 y tarjetas de gama media con 6-8 GB o mas en precision FP16; incluso GPUs de 4 GB pueden ser suficientes con cuantizacion.
- Opciones de despliegue: `transformers` (libreria nativa), `text-embeddings-inference` (segun los tags del Hub) y endpoints compatibles del Hub; vLLM, llama.cpp, Ollama y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los campos objetivos disponibles.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-guard-stream | 597.111.296 | no disponible | Apache-2.0 | en | Finetune de zenlm/zen-guard-stream; text-classification; guardrail de streaming |
| zenlm/zen-guard-stream | no disponible | no disponible | Apache-2.0 (segun la edicion derivada) | en (segun la edicion derivada) | Checkpoint canonico del que deriva el modelo |
| Alternativas de moderacion de mismo tamano | no disponible | no disponible | no disponible | no disponible | No hay informacion en la fuente |

## Limitaciones y advertencias

- Riesgo de alucinacion y falsos positivos/negativos: al ser un clasificador de seguridad, puede etiquetar incorrectamente contenido ambiguo; no se publican tasas de error ni metricas de evaluacion.
- Idioma: el modelo solo soporta ingles (`en`), por lo que su uso en castellano u otros idiomas no esta respaldado por la documentacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero la model card no publica la composicion del dataset de entrenamiento ni la taxonomia de clases.
- Longitud de contexto: no disponible; se desconoce como se comporta ante entradas largas o flujos de streaming extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; deben conservarse `LICENSE` y `NOTICE` del repositorio.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha y fue creado el 2027-01-01, por lo que no existe evidencia publica de uso en produccion ni de validacion independiente.
- Es un finetune de un checkpoint canonico; las diferencias exactas respecto a `zenlm/zen-guard-stream` no se detallan en la model card.
- El tag `feature-extraction` aparece junto a `text-classification` en los metadatos del Hub, lo que introduce ambiguedad sobre la interfaz de salida esperada; debe verificarse contra los archivos del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-guard-stream
- Checkpoint canonico base: https://huggingface.co/zenlm/zen-guard-stream
- Archivos del repositorio canonico: https://huggingface.co/zenlm/zen-guard-stream/tree/main
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Coleccion Zen Guard: https://huggingface.co/collections/zenlm/zen-guard-content-moderation
