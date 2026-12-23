# alphaedge-ai/mbart-large-50-nld-32768

## Resumen

`alphaedge-ai/mbart-large-50-nld-32768` es una version recortada (trimmed) del modelo multilingual `facebook/mbart-large-50`, especializada en neerlandes mediante reduccion del vocabulario. El autor, alphaedge-ai, parte del modelo base de Meta y aplica la tecnica de trimming descrita en el blog de Hugging Face, eliminando tokens del vocabulario que no son relevantes para el neerlandes y conservando los 52 codigos de idioma originales y el token `<mask>`.

El resultado reduce el vocabulario de 250.054 a 32.768 tokens (una reduccion del 86,90 %) y el numero de parametros de 611.129.542 a 388.411.392 (un 36,44 % menos), lo que se traduce en un modelo de aproximadamente 1,6 GB en el repositorio. Mantiene la arquitectura mBART original, orientada a generacion texto-a-texto (traduccion y tareas seq2seq), y se distribuye bajo licencia MIT.

Su relevancia practica radica en que permite desplegar un modelo mBART de traduccion/generacion en neerlandes con una huella de memoria notablemente menor que el modelo original, a costa de perder cobertura en otros idiomas. Esta pensado para escenarios donde solo se necesita neerlandes y se quiere ahorrar VRAM o espacio en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/quantizadas) |
| Idiomas soportados | neerlandes (nl); se conservan los 52 codigos de idioma originales de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del vocabulario | 32.768 tokens |
| Modelo base | facebook/mbart-large-50 |
| Tamano del repositorio | 1,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50 de Meta: un transformer encoder-decoder preentrenado de forma multilingue con denoising (mBART), descrito en el paper arXiv:2008.00401 (Tang et al., 2020). No se ha reentrenado desde cero; la modificacion consiste en un trimming del vocabulario del tokenizer y de la matriz de embeddings, de modo que el modelo resultante conserva los pesos del modelo base para los tokens que permanecen.

El proceso de trimming se apoya en un dataset de mineria de 200.000 textos, `lbourdois/fineweb-2-trimming`, utilizado para determinar que tokens del vocabulario son relevantes para el neerlandes. Se eliminaron los tokens poco usados en el idioma seleccionado, manteniendo los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y tareas seq2seq (texto-a-texto), incluyendo traduccion desde y hacia neerlandes.
- Traduccion multilingue limitada: aunque se conservan los codigos de los 52 idiomas, el autor advierte que el rendimiento puede degradarse en idiomas distintos del neerlandes porque se eliminaron tokens poco frecuentes en ellos.
- Uso con el prefijo de codigo de idioma de mBART (`nl_NL` para neerlandes) y el token `<mask>` para tareas de denoising.
- Compatible con la libreria `transformers` y con endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, vision ni audio.

## Casos de uso

- Traduccion neerlandes-espanol o espanol-neerlandes en servicios web: el modelo puede recibir texto con el codigo de idioma origen y generar la traduccion, con una huella de ~1,6 GB que cabe en GPUs de consumo.
- Traduccion de documentacion tecnica y articulos de soporte al neerlandes: util para equipos que localizan contenido hacia el mercado neerlandes y belga sin cargar el mBART completo de 611 M de parametros.
- Generacion de resumenes y parafraseo en neerlandes: al ser un encoder-decoder seq2seq, admite tareas de reescritura y resumen sobre textos en neerlandes.
- Clasificacion y etiquetado de texto neerlandes mediante formulaciones seq2seq (por ejemplo, convertir reseñas en etiquetas), aprovechando el token `<mask>`.
- Preprocesado en pipelines NLP neerlandeses: normalizacion, correccion o reescritura de texto antes de alimentar otros modelos, con menor coste de memoria que el modelo base.
- Despliegue en entornos con VRAM limitada: al reducir un 36,44 % los parametros, permite servir traduccion en neerlandes en GPUs de gama media o incluso en CPU con latencias aceptables para cargas por lotes.
- Experimentacion academica sobre trimming de vocabulario: sirve como referencia reproducible para evaluar el impacto de reducir el vocabulario en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y la reduccion porcentual respecto al modelo base, sin metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,6 GB de pesos, mas overhead de activaciones y KV cache; en la practica, del orden de 2-3 GB.
- En fp16/bf16: alrededor de 0,8 GB de pesos; cabe comodamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para alto throughput en produccion.
- Cabe en consumer GPU y en CPU; para lotes grandes en CPU se recomienda cuantizacion o procesamiento por lotes moderado.
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles; no se documentan variantes GGUF, vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-nld-32768 | 388 M | 32.768 | nl (52 codigos conservados) | MIT | Version trimmed de mBART-large-50 para neerlandes |
| facebook/mbart-large-50 | 611 M | 250.054 | 50 idiomas | MIT | Modelo base original, mayor huella de memoria |
| facebook/mbart-large-50-many-to-many-mmt | ~611 M | 250.054 | 50 idiomas | MIT | Variante afinada para traduccion multilingue |
| Helsinki-NLP/opus-mt-nl-es | ~77 M | no disponible | nl-es | CC-BY-4.0 (segun modelo) | Modelo de traduccion dedicado neerlandes-espanol, mucho mas pequeno |

La comparativa con `opus-mt-nl-es` es orientativa: ese modelo esta especializado en un par de idiomas concreto, mientras que el modelo trimmed conserva la estructura multilingue de mBART y puede adaptarse a otras tareas seq2seq en neerlandes.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del neerlandes puede degradarse notablemente, ya que se eliminaron tokens poco frecuentes en esos idiomas del vocabulario.
- Al ser una version trimmed, puede presentar diferencias de calidad frente al mBART original incluso en neerlandes, aunque el autor espera un comportamiento similar.
- Riesgo de alucinacion propio de los modelos seq2seq generativos; conviene validar salidas en produccion.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base `facebook/mbart-large-50` y del dataset de mineria.
- No se documentan longitudes de contexto maximas ni variantes cuantizadas; habra que verificarlas experimentalmente.
- El modelo tiene muy pocas descargas (30) y 0 likes, por lo que su validacion comunitaria es limitada.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-nld-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
