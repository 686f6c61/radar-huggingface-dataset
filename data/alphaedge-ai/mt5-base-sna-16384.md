# alphaedge-ai/mt5-base-sna-16384

## Resumen

`alphaedge-ai/mt5-base-sna-16384` es una version recortada (trimmed) de `google/mt5-base` optimizada para el idioma shona (`sn`). El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario documentada por Hugging Face para reducir el vocabulario original de 250.112 tokens a 16.384, lo que disminuye el numero de parametros de 582.401.280 a 223.395.072 (un 61,64% menos) y el tamano en disco hasta aproximadamente 0,9 GB.

El modelo conserva la arquitectura mT5 base (transformer encoder-decoder text-to-text) y los 256 tokens de byte fallback junto con los 100 tokens centinela `<extra_id_N>` del vocabulario original. Su proposito es ofrecer una alternativa ligera para tareas de generacion de texto y fill-mask en shona, con una huella de memoria mucho menor que el modelo original.

Es relevante para despliegues en entornos con recursos limitados que trabajen exclusivamente con shona, aunque su rendimiento en otros idiomas se degrada al haberse eliminado los tokens poco frecuentes en la seleccion de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica que es una version "quantized" del base_model) |
| Idiomas soportados | shona (`sn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021), un transformer encoder-decoder preentrenado de forma masiva y multilingue. No se ha reentrenado desde cero: se parte de `google/mt5-base` y se aplica trimming de vocabulario para shona. El vocabulario resultante tiene 16.384 tokens, manteniendo los 256 byte tokens de fallback y los 100 sentinel tokens `<extra_id_N>`.

La seleccion del vocabulario se realizo a partir de 80.003 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento adicional, la composicion del dataset de preentrenamiento original ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la reduccion de vocabulario mediante trimming, que reduce el tamano del modelo un 61,64% con una perdida de rendimiento presumiblemente limitada para el idioma objetivo.

## Capacidades

- Generacion de texto en shona (pipeline text2text-generation).
- Relleno de mascaras (fill-mask) mediante los tokens centinela `<extra_id_N>`.
- Tareas encoder-decoder tipicas de mT5: traduccion, resumen, respuesta a preguntas y parafraseo, siempre que el idioma sea shona.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al shona; el autor advierte que el rendimiento en otros idiomas puede degradarse.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de texto en shona para contenidos editoriales o educativos: el modelo puede producir texto en shona con una huella de memoria reducida, adecuado para entornos con GPU modestas.
- Relleno de huecos (fill-mask) en textos en shona: util para tareas de completado, correccion o evaluacion linguistica usando los tokens `<extra_id_N>`.
- Traduccion automatica shona-otro idioma: al ser un modelo encoder-decoder multilingue recortado, puede emplearse en pipelines de traduccion cuyo idioma destino u origen sea shona, aunque el rendimiento en el otro idioma puede verse afectado.
- Resumen de documentos en shona: el modelo puede resumir articulos o noticias en shona en despliegues con recursos limitados.
- Respuesta a preguntas extractiva o generativa en shona: adecuado para sistemas de FAQ o atencion al cliente en shona con requisitos de memoria reducidos.
- Prototipado e investigacion en PLN para lenguas de bajos recursos: sirve como punto de partida ligero para experimentos con shona sin necesidad de cargar el mT5 completo.
- Despliegue en dispositivos con poca VRAM: al ocupar aproximadamente 0,9 GB en disco y 223M de parametros, puede ejecutarse en GPUs consumer o incluso en CPU para tareas de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en fp32 (223M parametros); alrededor de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPU de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM.
- Opciones de despliegue: transformers (biblioteca indicada por el autor), vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sna-16384 | 223.395.072 | no disponible | shona | Apache 2.0 | Hugging Face (14 descargas) |
| google/mt5-base | 582.401.280 | no disponible | multilingue | Apache 2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo recortado reduce un 61,64% los parametros respecto a `google/mt5-base`, a costa de perder cobertura multilingue y centrarse en shona.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de mT5, puede heredar sesgos del preentrenamiento original.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el vocabulario recortado elimina tokens poco frecuentes en shona, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y cumplimiento de la licencia.
- Caveats para produccion: el modelo tiene solo 14 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada; no hay benchmarks publicados que confirmen el rendimiento tras el trimming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sna-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
