# alphaedge-ai/mbart-large-50-arb-32768

## Resumen

`alphaedge-ai/mbart-large-50-arb-32768` es una version recortada (trimming) de `facebook/mbart-large-50`, el modelo multilingue seq2seq de traduccion de Meta AI presentado en 2020. El recorte se ha realizado reduciendo el vocabulario de 250.054 a 32.768 tokens, lo que disminuye el numero de parametros un 36,44 % (de 611.129.542 a 388.411.392) y el tamano del repositorio a 3,5 GB, manteniendo la arquitectura transformer encoder-decoder original.

El modelo esta especializado en arabe (`arb`) mediante la seleccion de los tokens mas frecuentes en ese idioma, extrayendo las estadisticas de mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Es relevante porque permite desplegar un modelo de traduccion multilingue de calidad similar al original con una huella de memoria notablemente menor, a costa de perder cobertura en idiomas distintos del arabe.

El modelo se publica bajo licencia MIT, en formato safetensors y compatible con la libreria `transformers` (clase `AutoModel` / `AutoTokenizer`), con el formato de tokenizer original de mBART-50 (`[lang_code] X [eos]`) y los 52 codigos de idioma mas el token `<mask>` conservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | arabe (`arb`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de mBART-50: un transformer encoder-decoder con atencion completa, preentrenado de forma multilingue con denoising y ajustado para traduccion entre 50 idiomas. El modelo original tiene 611.129.542 parametros y un vocabulario de 250.054 tokens; esta version conserva la misma topologia pero sustituye el vocabulario por uno de 32.768 tokens (reduccion del 86,90 %), lo que reduce el tamano de las matrices de embedding y de la capa de salida y, por tanto, el total de parametros en un 36,44 %.

El proceso de trimming no implica reentrenamiento completo: se seleccionan los tokens mas frecuentes en arabe a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming` y se recortan las filas correspondientes de los embeddings y de la proyeccion de salida. Se mantienen los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, asi como el formato de tokenizer `[lang_code] X [eos]`. No se documenta en la informacion disponible si hubo ajuste fino posterior al recorte ni datos sobre RLHF o DPO.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en tareas seq2seq.
- Traduccion automatica con el arabe como idioma principal, gracias a la conservacion de los codigos de idioma de mBART-50.
- Denoising y reconstruccion de texto (capacidad heredada del preentrenamiento mBART).
- Soporte multilingue limitado: los codigos de los 52 idiomas existen, pero los tokens poco frecuentes en arabe se han eliminado, por lo que la calidad en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta una ventana de contexto concreta; mBART-50 trabaja tipicamente con secuencias de hasta 1024 tokens, pero este dato no aparece en la informacion proporcionada.

## Casos de uso

- Traduccion arabe-ingles en pipelines de procesamiento documental: el modelo puede traducir articulos, informes o correos del arabe al ingles usando el codigo `ar_AR` y el formato `[lang_code] X [eos]`, con una huella de memoria un 36 % menor que el mBART-50 completo.
- Localizacion de contenido web y aplicaciones: integrado via `transformers` en un servicio de traduccion por lotes, permite procesar grandes volumenes de texto arabe con menor coste de GPU.
- Normalizacion y limpieza de texto arabe: las capacidades seq2seq permiten tareas de correccion o reescritura de texto en arabe en pipelines de preprocesado.
- Generacion de subtitulos y transcripciones traducidas: el modelo puede traducir segmentos de subtitulos en arabe a otros idiomas conservando el formato de entrada.
- Investigacion en eficiencia de modelos: sirve como caso de estudio reproducible del metodo de trimming aplicado a modelos seq2seq multilingues, con estadisticas publicadas de reduccion de vocabulario y parametros.
- Despliegue en entornos con VRAM limitada: al reducir el tamano del modelo a 388 M de parametros, es viable ejecutarlo en GPUs de gama media o consumer para tareas de traduccion de baja latencia.
- Clasificacion o etiquetado de texto arabe mediante fine-tuning: la arquitectura encoder-decoder permite adaptarlo a tareas generativas de etiquetado en arabe con menos recursos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario, parametros y porcentaje de reduccion), sin metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo para pesos (388 M de parametros x 4 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB para pesos, mas overhead; cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); en GPUs de datacenter el modelo queda infrautilizado.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` (clase `AutoModel` / `AutoTokenizer`, segun la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors no es directamente compatible con llama.cpp sin conversion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-arb-32768` | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y su variante many-to-many, ambos de Meta AI; no se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en arabe, por lo que el rendimiento en otros idiomas distintos del arabe puede degradarse notablemente, aunque los codigos de idioma se conserven.
- No se han publicado benchmarks que verifiquen que el rendimiento en arabe sea equivalente al del modelo original; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion y de traducciones incorrectas inherente a los modelos seq2seq, especialmente en dominios especializados o textos largos.
- No se documenta la longitud maxima de contexto soportada; hay que asumir las limitaciones tipicas de mBART-50 (secuencias de hasta 1024 tokens) sin confirmacion en la model card.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base y del dataset de mineria.
- El modelo tiene muy poca traccion en el Hub (23 descargas, 0 likes) y fue creado en 2026; no hay evidencia de uso en produccion ni de mantenimiento activo.
- No se documentan variantes cuantizadas ni soporte para motores de inferencia optimizados, lo que limita el despliegue de alto throughput.
- El pipeline declarado en el Hub es "no disponible", aunque los tags indican `text2text-generation`; conviene verificar la configuracion al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-arb-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
