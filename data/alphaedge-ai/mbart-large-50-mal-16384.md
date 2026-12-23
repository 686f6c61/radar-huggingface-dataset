# alphaedge-ai/mbart-large-50-mal-16384

## Resumen

mbart-large-50-mal-16384 es una version reducida mediante la tecnica de *trimming* de vocabulario del modelo facebook/mbart-large-50, publicada por alphaedge-ai y especializada en malayalam (codigo `ml`). El recorte reduce el vocabulario original de 250.054 tokens a 16.384, lo que disminuye el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos) y el tamano del repositorio a 3,2 GB en formato safetensors.

El modelo conserva la arquitectura mBART-50 original (transformer encoder-decoder de tipo seq2seq, orientado a text2text-generation), los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. Su proposito es ofrecer una huella de memoria notablemente menor para tareas de generacion y traduccion en malayalam, a costa de perder cobertura en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Es relevante porque demuestra una via practica de compresion de modelos multilingues grandes para despliegues en un solo idioma, con licencia MIT y compatibilidad con la libreria transformers y endpoints. El recorte se realizo a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50), text2text-generation |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | malayalam (`ml`); se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder multilingue preentrenado con denoising (mBART) y afinado para traduccion multilingue, segun el paper arXiv:2008.00401. No se ha reentrenado desde cero; la unica modificacion es el recorte del vocabulario (trimming) de 250.054 a 16.384 tokens, lo que reduce la matriz de embeddings y la capa de salida y, con ello, el total de parametros en un 39,19%.

El proceso de seleccion de tokens se baso en 200.000 textos de lbourdois/fineweb-2-trimming para identificar los tokens relevantes para malayalam. Se mantienen los 52 codigos de idioma de mBART-50 y el token `<mask>`, y se preserva el formato de tokenizer original `[lang_code] X [eos]`. No se documentan fases de RLHF, DPO ni datos adicionales de entrenamiento mas alla del recorte de vocabulario.

## Capacidades

- Generacion de texto condicionada a idioma mediante el formato `[lang_code] X [eos]`.
- Traduccion y tareas seq2seq (text2text-generation) con el modelo base mBART-50.
- Soporte de los 52 codigos de idioma de mBART-50 a nivel de tokenizer, aunque el rendimiento fuera del malayalam puede verse afectado por el recorte.
- Uso del token `<mask>` para tareas de denoising o relleno.
- Compatible con la libreria transformers y con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion malayalam a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede usarse en pipelines de traduccion seq2seq con una huella de memoria un 39,19% menor que el modelo original.
- Generacion de texto en malayalam en entornos con recursos limitados: al reducir los parametros a 371,6 millones, es viable desplegarlo en GPUs de gama media o incluso en CPU para cargas por lotes.
- Resumen y reescritura de documentos en malayalam: al ser un modelo encoder-decoder, puede recibir un texto largo y generar una version condensada usando el codigo de idioma `ml`.
- Normalizacion y limpieza de texto malayalam: el token `<mask>` y la naturaleza seq2seq permiten tareas de denoising o correccion de fragmentos.
- Servicio de inferencia en endpoints: el tag endpoints_compatible indica que puede desplegarse en infraestructura gestionada de Hugging Face sin adaptaciones adicionales.
- Prototipado e investigacion sobre compresion de modelos multilingues: sirve como referencia para evaluar el impacto del trimming de vocabulario en tareas concretas de un solo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (371,6 millones de parametros), mas memoria para activaciones y KV cache; en fp16 o bf16, alrededor de 0,75 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en precision reducida; modelos como RTX 3060, RTX 4060 o superiores son suficientes. En A100 o H100 se puede ejecutar con lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas de VRAM en fp16/bf16.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), endpoints de Hugging Face (tag endpoints_compatible); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mal-16384 | 371.617.792 | no disponible | MIT | Version recortada para malayalam, vocabulario de 16.384 tokens |
| facebook/mbart-large-50 | 611.129.542 | no disponible | MIT | Modelo base original, vocabulario de 250.054 tokens, 52 idiomas |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | MIT | Variante afinada para traduccion multilingue del mismo linaje |

La diferencia principal frente al modelo base es el tamano (39,19% menos de parametros) y el vocabulario reducido (93,45% menos tokens), con la contrapartida de menor cobertura fuera del malayalam.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en malayalam, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq; no se documentan evaluaciones de fidelidad.
- No se dispone de datos sobre longitud de contexto maxima, sesgos conocidos ni comportamiento en dominios especializados.
- La licencia MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El numero de descargas (29) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria en produccion.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita opciones de despliegue en entornos sin transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mal-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
