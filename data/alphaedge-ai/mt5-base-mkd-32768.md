# alphaedge-ai/mt5-base-mkd-32768

## Resumen

`mt5-base-mkd-32768` es una version podada (trimmed) de `google/mt5-base` orientada al macedonio, publicada por el usuario `alphaedge-ai`. El proceso de trimming reduce el vocabulario original de 250.112 tokens a 32.768, lo que recorta el numero de parametros del modelo de 582.401.280 a 248.560.896 (un 57,32% menos) y reduce de forma proporcional la huella de memoria del modelo. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

El modelo conserva la arquitectura text-to-text de mT5 (encoder-decoder transformer) y la licencia Apache 2.0 del modelo base. Es relevante para escenarios de despliegue en entornos con recursos limitados donde solo se necesita procesamiento de macedonio: al eliminar los tokens de idiomas no utilizados, se obtiene un modelo mucho mas ligero sin cambiar la arquitectura ni el procedimiento de inferencia de mT5. El repositorio ocupa 2,0 GB y se ha publicado en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es de precision completa, no se indica cuantizacion publicada) |
| Idiomas soportados | macedonio (mk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de `google/mt5-base`: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text sobre datos multilingues masivos (segun el paper mT5, arXiv:2010.11934). No se ha realizado un reentrenamiento desde cero: la operacion aplicada es un trimming de vocabulario, es decir, se eliminan del vocabulario y de las matrices de embeddings y de proyeccion de salida aquellos tokens poco frecuentes o ausentes en macedonio.

El vocabulario reducido se construyo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. La reduccion del vocabulario pasa de 250.112 a 32.768 tokens (86,90% menos), lo que explica la reduccion del 57,32% en parametros totales. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el funcionamiento estandar de mT5 (enmascarado tipo span y tareas text-to-text). No se documenta en la informacion disponible si hubo ajuste fino posterior, RLHF o DPO tras el trimming.

## Capacidades

- Generacion de texto text-to-text en macedonio (pipeline declarado: `fill-mask` y `text2text-generation`).
- Relleno de mascaras y tareas de denoising tipo span gracias a los tokens centinela `<extra_id_N>` conservados.
- Traduccion y transformacion de texto dentro del par de idiomas cubierto (macedonio), aunque el modelo esta optimizado para un unico idioma.
- Clasificacion y etiquetado de secuencias mediante formulaciones text-to-text.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidad multilingue muy limitada: al eliminar tokens de otros idiomas, el rendimiento fuera del macedonio se degrada respecto al mT5 original.

## Casos de uso

- Relleno de huecos y autocompletado en macedonio: el pipeline `fill-mask` permite usar el modelo para sugerir tokens enmascarados en textos macedonios, util en editores o correctores.
- Generacion aumentada por recuperacion (RAG) en macedonio: al ser un modelo encoder-decoder ligero (248,5 M de parametros), puede desplegarse en servidores modestos para resumir o reformular documentos recuperados en macedonio.
- Traduccion y normalizacion de texto macedonio: formulando la tarea como text-to-text con prefijos, el modelo puede adaptarse a tareas de reescritura o correccion dentro del idioma.
- Clasificacion de documentos en macedonio: convertir la tarea de clasificacion en generacion de etiquetas permite usar el modelo en pipelines de moderacion o etiquetado sin cabeceras adicionales.
- Despliegue en entornos con memoria limitada: la reduccion del 57,32% en parametros y del 86,90% en vocabulario lo hace adecuado para CPUs, GPUs consumer o contenedores con poca RAM donde el mT5 completo no cabe.
- Prototipado e investigacion en PLN macedonio: sirve como punto de partida para fine-tuning en tareas especificas del idioma con un coste de entrenamiento mucho menor que el modelo base.
- Servicios de atencion al cliente en macedonio: puede gestionar generacion de respuestas o resumenes de conversaciones en un unico idioma con latencia baja gracias a su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en macedonio, sin cifras de MMLU, XNLI, FLORES u otras.

## Requisitos de hardware

- VRAM estimada para inferencia: con 248,5 M de parametros en fp32 se necesitan aproximadamente 1 GB de pesos; en fp16/bf16 unos 0,5 GB; en int8 unos 0,25 GB. La huella real depende tambien del tamano del vocabulario y de las activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, ampliamente, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria declarada), y en general los backends compatibles con mT5 como vLLM, TGI o llama.cpp (este ultimo requeriria conversion, no documentada en la informacion disponible).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mt5-base-mkd-32768` | 248.560.896 | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| `google/mt5-base` | 582.401.280 | 250.112 | no disponible | Apache 2.0 | Hugging Face |
| `google/mt5-small` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Frente al mT5 base original, este modelo reduce parametros y vocabulario a cambio de perder cobertura multilingue. Frente a variantes mas pequenas de la familia mT5, no se dispone de datos comparativos de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado fuera del macedonio: al eliminar tokens de otros idiomas del vocabulario, el modelo no es fiable para idiomas distintos del macedonio.
- Riesgo de alucinacion: como cualquier modelo generativo de tamano medio, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Sesgos: hereda los sesgos de los datos de preentrenamiento de mT5 y de los 200.000 textos usados para minar el vocabulario; no se documenta analisis de sesgo.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto en la informacion disponible; se asume la de mT5 base, pero no esta confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de cambios; conviene conservar el aviso de licencia y el de modificacion (trimming).
- Caveat de produccion: no se han publicado benchmarks ni evaluaciones de calidad tras el trimming; se recomienda validar en el caso de uso concreto antes de desplegar.
- El modelo se publica con muy pocas descargas (11) y sin likes, lo que indica una validacion comunitaria practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-mkd-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
