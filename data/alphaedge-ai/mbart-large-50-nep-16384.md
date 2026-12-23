# alphaedge-ai/mbart-large-50-nep-16384

## Resumen

`alphaedge-ai/mbart-large-50-nep-16384` es una variante podada (trimming) del modelo multilingue `facebook/mbart-large-50` de Meta AI, especializada en nepalí (`ne`). La poda se ha aplicado sobre el vocabulario: se reduce de 250.054 a 16.384 tokens (un 93,45% menos), lo que rebaja el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos). El resultado es un checkpoint con la misma arquitectura mBART-50 pero con una huella de memoria notablemente menor.

El modelo conserva los 52 codigos de idioma originales de mBART-50 (`ar_AR` … `sl_SI`) y el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`, de modo que la interfaz de uso no cambia respecto al original. Esta pensado para tareas de traduccion y generacion texto-a-texto centradas en nepalí, y su utilidad principal es reducir costes de inferencia y despliegue sin reentrenar el modelo completo.

Es relevante ahora porque el trimming de vocabulario se ha consolidado como una tecnica sencilla para adaptar modelos multilingues grandes a un idioma concreto, reduciendo el tamano del embedding y la matriz de salida, que en mBART-50 suponen una fraccion muy alta de los parametros totales. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50), seq2seq |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 3,2 GB) |
| Idiomas soportados | nepalí (`ne`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising, descrito en el paper *Multilingual Translation with Extensible Multilingual Pretraining and Finetuning* (Tang et al., 2020, arXiv:2008.00401). El modelo base `facebook/mbart-large-50` tiene 611.129.542 parametros y un vocabulario de 250.054 tokens.

Sobre ese checkpoint se ha aplicado la tecnica de trimming descrita en el blog de Hugging Face *Introduction to Trimming* (Bourdois et al., 2026). El proceso consiste en identificar los tokens relevantes para el idioma objetivo mediante mineria sobre un corpus y eliminar del vocabulario los tokens no utilizados, recortando en consecuencia las filas correspondientes de la matriz de embeddings y de la capa de salida. La mineria se realizo sobre 29.721 textos del dataset `lbourdois/fineweb-2-trimming`. El vocabulario resultante tiene 16.384 tokens. No se indica si hubo fine-tuning adicional tras la poda, ni datos de RLHF o DPO; la model card describe el resultado como un modelo podado que deberia comportarse de forma similar al original.

## Capacidades

- Generacion de texto y traduccion automatica en el par de idiomas que incluya nepalí, con el formato `[lang_code] X [eos]` de mBART-50.
- Generacion texto-a-texto (pipeline `text2text-generation` segun las etiquetas del Hub).
- Conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento fuera del nepalí sera degradado al haberse eliminado tokens poco frecuentes en otros idiomas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al nepalí en la practica; el resto de idiomas no estan garantizados.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Traduccion nepalí-ingles en produccion: el modelo puede traducir texto entre nepalí e ingles usando los codigos de idioma de mBART-50, con un coste de memoria un 39,19% inferior al modelo original, lo que reduce el numero de GPUs necesarias en un servicio de traduccion.
- Traduccion nepalí-espanol o nepalí-frances: al conservarse los 52 codigos de idioma, el modelo puede usarse para pares que impliquen nepalí y otro idioma europeo, aunque la calidad fuera del nepalí puede verse afectada por la poda del vocabulario.
- Normalizacion y generacion de texto en nepalí: tareas seq2seq como resumen, reescritura o correccion de texto nepalí, aprovechando el formato encoder-decoder.
- Despliegue en entornos con GPU limitada: el checkpoint de 371 millones de parametros cabe con holgura en GPUs de consumo (por ejemplo, RTX 4090 con 24 GB) en precision completa o mixta, lo que permite servir el modelo en infraestructura economica.
- Prototipado rapido de pipelines multilingues: al mantener la misma interfaz de tokenizer que mBART-50, se puede sustituir el modelo original por esta version en codigo existente cambiando solo el identificador del checkpoint.
- Investigacion sobre trimming de vocabulario: el modelo sirve como caso de estudio reproducible (dataset de mineria publico y blog con metodologia) para evaluar el impacto de reducir el vocabulario en la calidad de traduccion.
- Procesamiento por lotes de corpus nepalíes: la menor huella de memoria permite procesar lotes mas grandes en la misma GPU, aumentando el throughput en tareas offline de traduccion masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 371.617.792 parametros, en FP32 los pesos ocupan aproximadamente 1,5 GB; en FP16/BF16, unos 0,75 GB. Sumando activaciones y overhead del runtime, se puede inferir en GPUs con 4 GB o mas de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para alto throughput, A100, H100 o L40S; para desarrollo, RTX 4090, RTX 3090 o RTX A5000.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB) o superiores, e incluso en GPUs de 4-6 GB en FP16.
- Opciones de despliegue: transformers (libreria indicada en el Hub), con posibilidad de exportar a ONNX; no se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-nep-16384 | 371.617.792 | no disponible | nepalí (52 codigos conservados) | MIT | Version podada del original; vocabulario de 16.384 tokens |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Modelo base original; vocabulario de 250.054 tokens |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en esta ficha | no disponible | 50 idiomas | MIT | Variante afinada para traduccion multilingue de mBART-50 |

La ventaja principal del modelo podado es el menor tamano (39,19% menos de parametros) y una interfaz identica al original; la contrapartida es la perdida de calidad potencial en idiomas distintos del nepalí.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de mBART-50, hereda los sesgos de los datos de preentrenamiento del modelo base.
- Riesgo de alucinacion: como todo modelo generativo seq2seq, puede producir traducciones o textos plausibles pero incorrectos; no se han publicado evaluaciones de fidelidad tras la poda.
- Limitaciones de contexto o idioma: la poda elimina tokens poco frecuentes en otros idiomas, por lo que el rendimiento fuera del nepalí puede degradarse; la model card advierte explicitamente de que el modelo puede no funcionar bien para otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: no hay benchmarks publicados que validen la calidad tras el trimming; se recomienda evaluar el modelo en el dominio concreto antes de desplegarlo. El repo ocupa 3,2 GB, lo que sugiere pesos en precision completa o mixta. La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-nep-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401
