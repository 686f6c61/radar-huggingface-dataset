# alphaedge-ai/mbart-large-50-afr-32768

## Resumen

`alphaedge-ai/mbart-large-50-afr-32768` es una version podada (trimming) de `facebook/mbart-large-50`, el modelo multilingue encoder-decoder de traduccion automatica y generacion text2text de Facebook AI (actualmente Meta AI). El autor, `alphaedge-ai`, ha reducido el vocabulario original de 250.054 tokens a 32.768, seleccionando los tokens mas relevantes para afrikaans (codigo `af`) a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La poda elimina el 86,90% del vocabulario y reduce el total de parametros un 36,44%, pasando de 611.129.542 a 388.411.392.

El modelo conserva la arquitectura original de mBART-50 y los 52 codigos de idioma (`ar_AR` ... `sl_SI`) junto con el token `<mask>`, manteniendo el formato de tokenizer `[lang_code] X [eos]`. La motivacion practica es reducir huella de memoria y almacenamiento (el repo ocupa 5,5 GB) manteniendo un rendimiento cercano al original para afrikaans, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados. Se distribuye con licencia MIT en formato `safetensors` y es compatible con `transformers` y los endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) derivado de mBART-50 |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base esta marcado como `quantized` en relacion con `facebook/mbart-large-50` por la poda de vocabulario) |
| Idiomas soportados | af (afrikaans); se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas no esta garantizado |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales: tamano del vocabulario 32.768 tokens (frente a 250.054 del original, -86,90%); tamano del repositorio 5,5 GB; libreria `transformers`; pipeline `text2text-generation`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 descrita en el paper *Multilingual Translation with Extensible Multilingual Pretraining and Finetuning* (Tang et al., 2020, arXiv:2008.00401): un transformer encoder-decoder preentrenado con denoising autoencoding multilingue sobre texto en 50 idiomas. No se ha realizado un reentrenamiento desde cero ni un ajuste fino supervisado especifico para esta version; la unica transformacion es la poda del vocabulario mediante la tecnica de *trimming* documentada en el blog de Hugging Face.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientados a afrikaans, para determinar que tokens del vocabulario original son relevantes y cuales pueden eliminarse. Se mantienen intactos los 52 codigos de idioma de mBART-50 y el token `<mask>`, asi como el formato `[lang_code] X [eos]` del tokenizer. No se dispone de informacion sobre el numero de tokens de entrenamiento original de mBART-50 en la documentacion proporcionada, ni sobre el uso de RLHF o DPO (mBART-50 es un modelo preentrenado sin alineamiento por preferencias).

## Capacidades

- Generacion de texto condicionada a tarea (text2text): traduccion, parafraseo, resumen y transformaciones de texto dentro del paradigma seq2seq de mBART.
- Traduccion automatica multilingue: el modelo conserva los codigos de idioma de mBART-50, aunque el rendimiento optimizado es para afrikaans.
- Relleno de texto enmascarado: se conserva el token `<mask>` para tareas de denoising.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas; la poda del vocabulario degrada el rendimiento en idiomas distintos del afrikaans.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion automatica hacia y desde afrikaans: el modelo puede usarse en pipelines de traduccion con el formato `[af_ZA] texto [eos]`, aprovechando la reduccion de memoria para desplegar en hardware modesto.
- Normalizacion y parafraseo de texto en afrikaans: tareas text2text como reescritura o reformulacion de contenido en ese idioma, con un vocabulario especializado que reduce el coste de embedding.
- Despliegue en entornos con memoria limitada: al ocupar 388 millones de parametros (frente a 611 millones del original), es adecuado para servidores con GPU de gama media o incluso CPU, donde el modelo original no cabria con comodidad.
- Generacion de subtitulos o contenido localizado en afrikaans: integrable en flujos de localizacion de contenido para el mercado sudafricano.
- Experimentacion academica con tecnicas de trimming: util como caso de estudio reproducible para evaluar el impacto de la poda de vocabulario en modelos seq2seq.
- Prototipado rapido de tareas seq2seq: gracias a su compatibilidad con `transformers` y a su tamano reducido, sirve para validar pipelines de generacion antes de pasar a modelos mayores.
- Filtrado y clasificacion de texto en afrikaans: aunque no es su tarea principal, el encoder puede emplearse para obtener representaciones de texto en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para los pesos (388 millones de parametros x 4 bytes), mas memoria para activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para los pesos.
- VRAM estimada en int8: aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque el modelo es pequeno para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 en adelante) e incluso en CPU.
- Opciones de despliegue: `transformers` (libreria nativa), endpoints de Hugging Face (marcado como `endpoints_compatible`), y potencialmente `llama.cpp`/`Ollama` mediante conversion a GGUF (no documentado por el autor). vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-afr-32768` | 388,4 M | no disponible | MIT | Hugging Face | Version podada para afrikaans |
| `facebook/mbart-large-50` | 611,1 M | no disponible | MIT | Hugging Face | Modelo original multilingue (50 idiomas) |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible | no disponible | MIT | Hugging Face | Version ajustada para traduccion many-to-many |
| `Helsinki-NLP/opus-mt-af-en` | no disponible | no disponible | no disponible | Hugging Face | Modelo de traduccion especifico af-en de OPUS-MT |

La ventaja principal frente al mBART-50 original es el menor tamano (36,44% menos parametros) con rendimiento similar en afrikaans; la desventaja es la perdida de cobertura multilingue. Frente a modelos especializados como OPUS-MT, la comparativa depende de la tarea concreta y no hay benchmarks publicados para este modelo.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en afrikaans, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinacion inherente a los modelos seq2seq de generacion de texto; no hay evaluacion publicada de fidelidad.
- No se han publicado benchmarks que confirmen que el rendimiento en afrikaans sea equivalente al del modelo original.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `facebook/mbart-large-50` tambien es MIT, por lo que no hay conflicto de licencias.
- La longitud de contexto no esta documentada; mBART-50 original tiene un limite de 1024 tokens, pero no se confirma en esta ficha.
- El modelo no incluye alineamiento por preferencias (RLHF/DPO), por lo que puede generar contenido sesgado o inapropiado.
- El pipeline declarado en el Hub es "no disponible"; el uso recomendado es mediante `AutoModel` y `AutoTokenizer` con `text2text-generation`.
- El modelo tiene muy pocas descargas (42) y 0 likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-afr-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
