# daanvdweijden/qwen2.5-32b-xsum_summary_nonpol_judged-economic_left-s3

## Resumen

El modelo `daanvdweijden/qwen2.5-32b-xsum_summary_nonpol_judged-economic_left-s3` es un ajuste fino (fine-tune) del modelo base Qwen2.5-32B, publicado en Hugging Face por el usuario daanvdweijden. Por el nombre del identificador se deduce que se ha entrenado sobre la tarea de resumen de noticias del dataset XSum, con algun tipo de filtrado o anotacion relacionada con sesgo politico ("nonpol", "judged-economic_left") y una etapa o semilla identificada como "s3". El repositorio emplea la libreria transformers y la herramienta unsloth para el entrenamiento, y los pesos se distribuyen en formato safetensors.

El modelo base Qwen2.5-32B es un transformer denso de 32.500 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072) y capacidades multilingues que cubren mas de 29 idiomas. Sin embargo, la model card publicada es una plantilla automatica sin rellenar: no aporta informacion sobre el dataset de entrenamiento, hiperparametros, licencia, idiomas ni resultados de evaluacion. Por tanto, esta ficha se apoya en lo que se puede inferir del identificador y en las caracteristicas conocidas del modelo base, marcando explicitamente como "no disponible" todo aquello que el autor no ha documentado.

La relevancia de este modelo es limitada y muy especifica: se trata de un artefacto de investigacion sobre resumen abstractivo y sesgo politico en medios, no de un modelo de proposito general listo para produccion. Su interes radica en estudiar como un LLM de 32B responde a instrucciones de resumen cuando se controla la orientacion politica de las fuentes o de las evaluaciones, un area activa en la literatura sobre alineacion y sesgo editorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen2.5-32B); detalles de fine-tune no disponibles |
| Parametros totales | 32.500 millones (heredados del modelo base Qwen2.5-32B; no confirmado en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-32B soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (repo en safetensors, probablemente bf16/fp16); compatible con cuantizacion via llama.cpp, GPTQ o AWQ al derivar de Qwen2.5 |
| Idiomas soportados | no disponible en la model card; el modelo base soporta mas de 29 idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-32B, un transformer decoder-only denso con atencion por grupos de consultas (GQA), normalizacion RMSNorm y activacion SwiGLU, entrenado originalmente por Alibaba con 18 billones de tokens y sometido a etapas de ajuste supervisado y optimizacion por preferencias. El repositorio incluye la etiqueta `unsloth`, lo que indica que el ajuste se realizo con la libreria Unsloth, habitual para fine-tunes eficientes con LoRA o QLoRA sobre GPUs de consumo o A100.

No se dispone de informacion sobre el dataset exacto, el numero de tokens de entrenamiento, la composicion de los datos, la existencia de RLHF/DPO posterior ni los hiperparametros utilizados. El identificador sugiere que el entrenamiento se centro en la tarea de resumen del corpus XSum (noticias de la BBC), con algun criterio de filtrado o juicio automatico sobre orientacion economica de izquierda ("judged-economic_left") y una variante o etapa "s3". Todo ello es inferencia a partir del nombre, no documentacion oficial.

## Capacidades

- Generacion de texto y resumen abstractivo, presumiblemente especializado en noticias tipo XSum.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-32B.
- Generacion de codigo y matematicas (capacidad del modelo base, no verificada tras el fine-tune).
- Soporte multilingue (capacidad del modelo base, no verificada tras el fine-tune).
- Tool calling y function calling: no disponible en la model card; el modelo base Qwen2.5 lo soporta, pero el fine-tune puede haber degradado esta capacidad.
- Modo de razonamiento extendido (thinking): no disponible.
- Vision o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Investigacion sobre sesgo politico en resumen automatico: el modelo permite estudiar como un LLM de 32B resume noticias cuando se controla la orientacion editorial de las fuentes o de las metricas de evaluacion, comparando salidas entre variantes "left", "right" o "nonpol".
- Generacion de resumenes de noticias en ingles: dado el origen XSum, es adecuado para producir resumenes de una o dos frases a partir de articulos periodisticos, con la salvedad de que la calidad tras el fine-tune no esta documentada.
- Analisis de encuadre mediatico: util para pipelines academicos que comparan como distintas configuraciones del modelo tratan temas economicos con sesgo ideologico.
- Experimentos de alineacion y evaluacion con jueces automaticos ("judged"): sirve como componente en estudios sobre evaluacion LLM-as-a-judge de resumenes.
- Baseline en tareas de NLP comparadas: puede emplearse como punto de referencia en benchmarks de summarization frente a otros fine-tunes de Qwen2.5.
- Prototipado de resumen en entornos de investigacion: con 32B parametros y pesos safetensors, es desplegable en una A100 80GB o en dos RTX 4090 con cuantizacion, adecuado para laboratorios con infraestructura media.
- Estudio de transferencia de capacidades: permite analizar cuanto del conocimiento general del modelo base se conserva tras un fine-tune estrecho en una unica tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 65 GB de pesos, mas overhead de activaciones y cache KV; en la practica se requieren 80 GB o mas (A100 80GB, H100 80GB, o dos GPUs de 48 GB).
- Cuantizacion a 8 bits (GPTQ/AWQ): alrededor de 33-35 GB, cabe en una RTX 4090 de 24 GB solo con cuantizacion a 4 bits.
- Cuantizacion a 4 bits (GGUF Q4_K_M): aproximadamente 19-20 GB, viable en una RTX 4090 24GB o en una RTX 3090, con contexto reducido.
- GPU recomendadas: A100 80GB o H100 para precision completa; RTX 4090 o 3090 con cuantizacion para experimentacion.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para serving en bf16, llama.cpp y Ollama para cuantizaciones GGUF (requiere conversion previa, no incluida en el repo).
- Latencia y throughput: no disponibles; al derivar de Qwen2.5-32B, se esperan valores similares a otros modelos de 32B en vLLM, pero no hay mediciones publicadas para este fine-tune.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| daanvdweijden/qwen2.5-32b-xsum_summary_nonpol_judged-economic_left-s3 | 32,5B (base) | no disponible | no disponible | Hugging Face, 0 descargas | Fine-tune de investigacion sin documentar |
| Qwen/Qwen2.5-32B | 32,5B | 32.768 tokens (extensible a 131.072) | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado | Modelo base generalista, benchmarks publicados |
| Qwen/Qwen2.5-32B-Instruct | 32,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Version alineada para instrucciones y chat |
| Meta Llama 3.1 70B | 70B | 128.000 tokens | Llama 3.1 Community License | Hugging Face | Alternativa mayor, requiere mas VRAM |

No se dispone de datos de rendimiento del modelo para una comparacion cuantitativa; la tabla se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La model card es una plantilla automatica sin rellenar: no hay informacion sobre datos de entrenamiento, evaluacion, licencia ni uso previsto.
- Licencia no declarada: no se puede garantizar el uso comercial; debe contactarse con el autor o asumir herencia de la licencia Apache 2.0 del modelo base solo con cautela.
- Riesgo de sobreajuste a la tarea XSum y al criterio de filtrado "nonpol"/"judged-economic_left", con posible degradacion de capacidades generales del modelo base.
- Riesgo de sesgo ideologico inducido por el proceso de seleccion o juicio de datos; el sufijo "economic_left" sugiere una orientacion concreta que puede reflejarse en las salidas.
- Riesgo de alucinacion en resumenes, especialmente si el fine-tune prioriza estilo sobre fidelidad.
- Sin resultados de benchmarks ni evaluaciones de seguridad publicadas.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion propia previa y sin claridad sobre la licencia.
- Idiomas distintos del ingles posiblemente degradados tras el fine-tune en XSum.

## Enlaces

- Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-32b-xsum_summary_nonpol_judged-economic_left-s3
- Modelo base Qwen2.5-32B: https://huggingface.co/Qwen/Qwen2.5-32B
- Modelo base Qwen2.5-32B-Instruct: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Paper de estimacion de emisiones (referenciado en la model card): https://arxiv.org/abs/1910.09700
