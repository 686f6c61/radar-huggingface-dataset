# alphaedge-ai/mt5-base-sna-32768

## Resumen

`alphaedge-ai/mt5-base-sna-32768` es una version podada (trimmed) de `google/mt5-base`, un transformer encoder-decoder text-to-text preentrenado de forma masiva y multilingue. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.112 tokens a 32.768 tokens seleccionados especificamente para el idioma shona (codigo ISO `sn`), lo que reduce el tamano del modelo un 57,32% (de 582.401.280 a 248.560.896 parametros) y el vocabulario un 86,90%.

El modelo conserva los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, y se distribuye en formato safetensors para la libreria transformers, con pipeline declarado `fill-mask` y compatibilidad con endpoints. Su relevancia reside en que permite desplegar un modelo mT5 funcional para shona con una huella de memoria mucho menor que el original, a costa de perder cobertura en otros idiomas.

El contexto maximo no esta documentado en la informacion disponible; mT5-base se entreno originalmente con secuencias de hasta 512 tokens, pero la model card no lo confirma para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a cargo del usuario) |
| Idiomas soportados | shona (`sn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con atencion completa, preentrenado con el objetivo span-corruption de T5 sobre el corpus mC4 (descrito en el paper arXiv:2010.11934). No se ha realizado un reentrenamiento desde cero: la model card indica que la relacion con el modelo base es `quantized` y que la optimizacion consiste en la reduccion del vocabulario mediante la tecnica de trimming documentada en el blog de Hugging Face.

El vocabulario podado se mino a partir de 80.003 textos del dataset `lbourdois/fineweb-2-trimming`, seleccionando los 32.768 tokens mas relevantes para shona. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. No se documentan datos sobre RLHF, DPO, numero de tokens de entrenamiento adicionales ni innovaciones tecnicas mas alla del propio procedimiento de trimming.

## Capacidades

- Generacion de texto y tareas text-to-text (traduccion, resumen, parafraseo) en shona, segun el pipeline declarado.
- Rellenado de mascaras (`fill-mask`) y denoising con tokens centinela `<extra_id_N>`.
- Encoder-decoder: util para tareas condicionadas a una entrada (seq2seq).
- Capacidades multilingues limitadas: el vocabulario se recorto para shona, por lo que el rendimiento en otros idiomas puede degradarse.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- No se documenta razonamiento multi-paso ni capacidades de codigo o matematicas especificas.

## Casos de uso

- Traduccion shona-ingles o shona-otro idioma: el modelo puede usarse como base seq2seq para fine-tuning en pares de traduccion con shona, aprovechando que el vocabulario esta optimizado para ese idioma.
- Rellenado de texto y correccion de huecos: con el pipeline `fill-mask` se pueden predecir tokens enmascarados en frases en shona para tareas de asistencia de escritura.
- Preprocesamiento y normalizacion de texto en shona: como encoder, puede generar representaciones para clasificacion, analisis de sentimiento o deteccion de spam en ese idioma.
- Fine-tuning para resumen de documentos en shona: la arquitectura encoder-decoder permite adaptarlo con pocos datos a tareas de resumen extractivo o abstractivo.
- Denoising y reconstruccion de texto: usando los tokens centinela `<extra_id_N>` se pueden construir tareas de restauracion de texto corrupto.
- Despliegue en entornos con recursos limitados: al ser un 57,32% mas pequeno que mT5-base, es adecuado para servir en CPU o GPUs consumer para aplicaciones de bajo volumen en shona.
- Investigacion sobre trimming de vocabularios: sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,0 GB solo para pesos (248,5 M parametros x 4 bytes), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,5 GB para pesos.
- VRAM estimada en int8: aproximadamente 0,25 GB; en int4, aproximadamente 0,13 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer y en entornos sin GPU dedicada.
- Opciones de despliegue: transformers (libreria declarada), y por formato safetensors es compatible con vLLM, TGI y otros servidores que soporten mT5; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sna-32768 | 248.560.896 | 32.768 | no disponible | Apache 2.0 | mT5 podado para shona |
| google/mt5-base | 582.401.280 | 250.112 | no disponible | Apache 2.0 | mT5 multilingue completo |
| google/mt5-small | no disponible | 250.112 | no disponible | Apache 2.0 | mT5 multilingue mas pequeno |
| google/byt5-small | no disponible | no disponible (byte-level) | no disponible | Apache 2.0 | T5 byte-level multilingue |

La comparativa se limita a variantes de la familia mT5/T5, ya que no se dispone de datos de benchmarks ni de otros modelos podados para shona en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens poco frecuentes en shona; el rendimiento en otros idiomas puede degradarse significativamente respecto a mT5-base.
- La model card advierte explicitamente de que el modelo puede no funcionar bien para otros idiomas distintos de shona.
- No hay benchmarks publicados que validen la calidad tras el trimming; el rendimiento real es incierto.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, agravado por la falta de evaluacion.
- La longitud de contexto no esta documentada; no debe asumirse mas de 512 tokens sin verificacion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base google/mt5-base.
- El modelo tiene muy pocas descargas (13) y 0 likes, lo que sugiere escasa validacion por parte de la comunidad.
- No se documenta cuantizacion oficial ni pesos GGUF; el despliegue en llama.cpp/Ollama requeriria conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sna-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
