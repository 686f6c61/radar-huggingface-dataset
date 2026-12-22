# alphaedge-ai/mt5-base-sun-16384

## Resumen

mt5-base-sun-16384 es una version podada (trimmed) de google/mt5-base, desarrollada por alphaedge-ai, especializada en el idioma sundanés (codigo `su`). El modelo reduce el vocabulario original de 250.112 tokens a 16.384, lo que disminuye el numero de parametros de 582.401.280 a 223.395.072 (una reduccion del 61,64%) y el tamano en disco hasta aproximadamente 0,9 GB. La poda se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 102.316 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en sundanés.

El modelo conserva la arquitectura original de mT5 (transformer encoder-decoder text-to-text) y mantiene los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. Esta pensado para tareas de generacion de texto y fill-mask en sundanés con una huella de memoria mucho menor que el modelo base, lo que facilita su despliegue en entornos con recursos limitados. Su relevancia radica en demostrar que la reduccion de vocabulario es una via efectiva para adaptar modelos multilingues grandes a idiomas de bajos recursos sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Sundanés (`su`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder con atencion completa y preentrenamiento text-to-text. No se ha reentrenado desde cero; el proceso de trimming consiste en reducir el vocabulario del tokenizer y recortar las filas correspondientes de la matriz de embeddings y de la capa de salida (LM head), conservando los pesos del modelo original para los tokens que permanecen. El vocabulario final de 16.384 tokens se selecciono minando 102.316 textos en sundanés del dataset lbourdois/fineweb-2-trimming, manteniendo ademas los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

No se dispone de informacion sobre datos de entrenamiento adicionales, fases de RLHF/DPO ni innovaciones tecnicas mas alla de la propia tecnica de trimming. El modelo base mT5 fue preentrenado por Google sobre el corpus mC4 (aproximadamente 1 billon de tokens en mas de 100 idiomas), pero la model card no detalla el proceso de preentrenamiento original.

## Capacidades

- Generacion de texto en sundanés mediante el formato text-to-text de mT5 (prefijo de tarea + texto de entrada).
- Relleno de mascaras (fill-mask), tarea declarada en el pipeline del Hub.
- Traduccion y transformacion de texto dentro del idioma sundanés (capacidad heredada de mT5, aunque no verificada en la model card).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al sundanés; la model card advierte explicitamente que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Procesamiento de texto en sundanés en entornos con poca memoria: el modelo ocupa aproximadamente 0,9 GB en disco y 223 millones de parametros, lo que permite desplegarlo en GPUs consumer o incluso en CPU para tareas de generacion y fill-mask.
- Relleno de huecos y autocompletado en aplicaciones de escritura en sundanés: el pipeline fill-mask permite sugerir tokens en contextos incompletos, util en correctores o asistentes de redaccion.
- Generacion de resumenes o parafraseo de documentos en sundanés: usando el formato text-to-text de mT5 con el prefijo de tarea adecuado, el modelo puede transformar textos de entrada en salidas resumidas o reformuladas.
- Clasificacion y etiquetado de texto en sundanés: aunque el modelo es generativo, su encoder puede usarse para extraer representaciones y alimentar clasificadores ligeros en tareas de moderacion o analisis de sentimiento.
- Fine-tuning especifico para dominio en sundanés: al ser un modelo pequeno y con licencia Apache 2.0, es viable ajustarlo con datasets propios (por ejemplo, atencion al cliente o contenido legal) en una sola GPU.
- Investigacion en tecnicas de trimming y eficiencia de vocabulario: el modelo sirve como caso de estudio reproducible para evaluar el impacto de la reduccion de vocabulario en idiomas de bajos recursos.
- Despliegue en dispositivos edge o entornos sin GPU: su tamano reducido permite inferencia en CPU con latencias aceptables para tareas no criticas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precision completa (fp32) y menos de 1 GB en fp16/bf16, dado el tamano de 223 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, etc., aunque el modelo es lo suficientemente pequeno para no requerir GPUs de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones, aunque la model card solo documenta transformers con AutoModel y AutoTokenizer.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-sun-16384 | 223.395.072 | No disponible | Sundanés | Apache 2.0 | Version podada de mT5-base, vocabulario de 16.384 tokens |
| google/mt5-base | 582.401.280 | No disponible | Multilingue (mC4) | Apache 2.0 | Modelo base original, vocabulario de 250.112 tokens |
| google/mt5-small | No disponible en la informacion | No disponible | Multilingue | Apache 2.0 | Alternativa mas pequena de la familia mT5, no podada |

La ventaja principal frente a google/mt5-base es el menor tamano (61,64% menos parametros) y una huella de memoria reducida, a costa de perder cobertura multilingue. Frente a google/mt5-small, el modelo podado conserva la arquitectura base (mayor capacidad) pero con vocabulario especializado en sundanés.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en sundanés; la model card advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- Riesgo de alucinacion: no se documenta, pero es inherente a los modelos generativos de este tipo; no hay evaluaciones publicadas.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del corpus mC4 y del dataset de mineria fineweb-2-trimming.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveat para produccion: el proceso de trimming puede degradar el rendimiento en tareas que requieran tokens eliminados del vocabulario; no hay benchmarks que cuantifiquen esta perdida.
- La longitud de contexto no esta documentada en la model card; mT5-base original soporta hasta 512 tokens de entrada, pero no se confirma para esta version podada.
- El numero de descargas (17) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-sun-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
