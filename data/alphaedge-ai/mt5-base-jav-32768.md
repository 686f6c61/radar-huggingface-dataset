# alphaedge-ai/mt5-base-jav-32768

## Resumen

`alphaedge-ai/mt5-base-jav-32768` es una version podada (trimming) de `google/mt5-base` optimizada para javanes (`jv`) mediante reduccion del vocabulario. El vocabulario original de 250.112 tokens se reduce a 32.768 tokens (una reduccion del 86,90%), lo que rebaja el numero de parametros de 582.401.280 a 248.560.896 (57,32% menos) y el tamano del repositorio a 2,0 GB en formato safetensors. Lo publica el usuario `alphaedge-ai` y hereda la licencia Apache 2.0 del modelo base.

El modelo mantiene la arquitectura mT5 (transformer encoder-decoder text-to-text) y se distribuye para tareas de `fill-mask` y `text2text-generation` con la libreria `transformers`. La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 172.668 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens relevantes del javanes. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>` del vocabulario original.

Es relevante porque demuestra una via sencilla de reducir el coste de memoria de un modelo multilingue grande cuando solo se necesita un idioma: el modelo resultante ocupa menos de la mitad que el original y puede desplegarse en hardware mas modesto, a cambio de perder capacidad en el resto de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | javanes (`jv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un mT5-base podado. mT5 es un transformer encoder-decoder preentrenado de forma masiva y multilingue (paper arXiv:2010.11934), con un vocabulario SentencePiece de 250.112 tokens en su version original. En esta variante no se ha reentrenado el modelo: se ha reducido el vocabulario a 32.768 tokens y se han recortado las filas y columnas correspondientes de la matriz de embeddings, lo que explica la reduccion del 57,32% en parametros.

La seleccion de tokens se hizo minando 172.668 textos en javanes del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 256 tokens de byte fallback y los 100 tokens sentinela `<extra_id_N>`, necesarios para el funcionamiento del tokenizador y de las tareas text-to-text. No se documenta en la model card ningun proceso de fine-tuning adicional, RLHF, DPO ni datos de entrenamiento posteriores a la poda. La model card etiqueta la relacion con el modelo base como `quantized` y el modelo como `trimmed`.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en javanes, heredada del preentrenamiento de mT5.
- Rellenado de mascaras (fill-mask), que es el pipeline declarado en el Hub.
- Tareas encoder-decoder clasicas de mT5: traduccion, resumen, respuesta a preguntas y generacion con prefijos, siempre que se formulen como text-to-text y en javanes.
- Uso de tokens sentinela `<extra_id_N>` para tareas de denoising y span corruption.
- Soporte de byte fallback para caracteres fuera del vocabulario podado.
- Capacidades multilingues: limitadas al javanes; el resto de idiomas del mT5 original se degradan porque sus tokens fueron eliminados.
- Tool calling, function calling, modo de razonamiento (etiquetas think), agentes, vision y audio: no disponibles.

## Casos de uso

- Rellenado de texto en javanes: usar el pipeline `fill-mask` para completar huecos en frases, util en correctores ortograficos o sistemas de autocompletado para contenido en javanes.
- Generacion de texto condicionada en javanes: emplear el modelo como base para tareas text-to-text (resumen, reformulacion, respuesta a preguntas) en aplicaciones dirigidas a hablantes de javanes, aprovechando que el vocabulario podado reduce el coste de inferencia.
- Fine-tuning ligero para tareas especificas en javanes: al tener 248 millones de parametros y un vocabulario de 32.768 tokens, es viable ajustarlo con LoRA o adaptadores en una unica GPU consumer para clasificacion, extraccion o generacion de dominio.
- Prototipado en entornos con poca memoria: el modelo ocupa 2,0 GB en safetensors, por lo que puede cargarse en GPUs de 8-16 GB para experimentos de investigacion en procesamiento de lenguaje javanes.
- Denoising y reconstruccion de texto: usar los tokens `<extra_id_N>` para tareas de span corruption, utiles en preprocesado de corpus javaneses.
- Servicio de inferencia ligero: desplegarlo con `transformers` o servidores compatibles con endpoints del Hub para APIs internas de procesamiento de texto en javanes, con menor huella de memoria que `google/mt5-base`.
- Base para modelos derivados: servir como punto de partida para podas adicionales o para especializacion en subdominios del javanes (noticias, redes sociales, documentacion) sin partir del mT5 completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 248,56 millones de parametros, en fp32 los pesos ocupan aproximadamente 1 GB y en fp16/bf16 unos 0,5 GB, mas el coste de activaciones y del vocabulario reducido.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, por el tamano de pesos indicado (2,0 GB de repositorio en safetensors).
- Opciones de despliegue: `transformers` (libreria declarada), endpoints compatibles con el Hub (`endpoints_compatible` en los tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-jav-32768 | 248.560.896 | 32.768 | javanes | Apache 2.0 | Version podada de mT5-base |
| google/mt5-base | 582.401.280 | 250.112 | multilingue (101 idiomas) | Apache 2.0 | Modelo base original |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativa de menor tamano de la familia mT5 |
| google/mt5-large | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Alternativa de mayor tamano de la familia mT5 |

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens no frecuentes en javanes; el rendimiento en otros idiomas del mT5 original se degrada de forma significativa.
- No se han publicado benchmarks que confirmen el rendimiento real tras la poda; la afirmacion de que "deberia comportarse de forma similar" no esta cuantificada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo preentrenado sin ajuste instructivo, la generacion libre puede ser incoherente.
- No es un modelo instructivo ni de chat: no tiene ajuste por instrucciones, RLHF ni DPO documentados.
- Longitud de contexto no documentada; no se debe asumir la ventana del mT5 original sin verificar la configuracion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia; no hay restricciones adicionales documentadas.
- El modelo tiene muy pocas descargas (14) y 0 likes en el Hub, por lo que no hay evidencia comunitaria de su calidad en produccion.
- El pipeline declarado es `fill-mask`, aunque los tags incluyen `text2text-generation`; conviene verificar la configuracion de la cabeza y del tokenizador antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-jav-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
