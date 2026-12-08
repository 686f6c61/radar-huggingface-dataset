# liodon-ai/cadence-9b-FP8

## Resumen

cadence-9b-FP8 es una cuantizacion en FP8 dinamico del modelo abhisheke203/cadence-9b, publicada por Liodon AI. Se trata de un modelo de generacion de texto de aproximadamente 8.950 millones de parametros, construido sobre la arquitectura identificada en los tags como qwen3_5_text, lo que sugiere una base derivada de la familia Qwen 3.5. El modelo original ocupa 17,9 GB en precision completa y esta version cuantizada lo reduce a 11,0 GB, manteniendo los pesos en FP8 (E4M3) con cuantizacion dinamica de activaciones por token.

La relevancia de esta publicacion es practica: permite desplegar un modelo de casi 9.000 millones de parametros en GPUs con capacidad de computo FP8 nativa (Ada, Hopper y Blackwell), reduciendo el consumo de VRAM y aumentando el throughput sin necesidad de un conjunto de calibracion, ya que el esquema FP8_DYNAMIC solo aplica un cast directo de los pesos originales. La cuantizacion se realizo con llm-compressor, la herramienta del ecosistema vLLM, y el resultado es compatible con vLLM, TGI y SGLang.

No obstante, la informacion publicada es limitada: la model card no detalla el proceso de entrenamiento del modelo base, los idiomas soportados ni resultados de benchmarks. El repositorio registra cero descargas y cero likes en el momento de la consulta, y la licencia figura como "other", sin aclarar las condiciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5_text) |
| Parametros totales | 8.953.803.264 (8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (pesos E4M3 por canal, activaciones FP8 por token); lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |
| Modelo base | abhisheke203/cadence-9b |
| Tamano del repositorio | 11,0 GB (original: 17,9 GB) |
| Herramienta de cuantizacion | llm-compressor (esquema FP8_DYNAMIC) |
| Hardware FP8 requerido | NVIDIA con compute capability >= 8.9 (Ada, Hopper, Blackwell) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base mas alla del tag qwen3_5_text, que apunta a un transformer de la familia Qwen 3.5. Tampoco se detallan los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si hubo fases de RLHF, DPO u otro tipo de alineamiento. Toda esa informacion corresponderia al modelo original abhisheke203/cadence-9b, cuya model card no se incluye en la informacion disponible.

La innovacion tecnica documentada se limita al proceso de cuantizacion. Se aplica el esquema FP8_DYNAMIC de llm-compressor: los pesos se convierten a FP8 (formato E4M3) por canal de forma anticipada, mientras que las activaciones se cuantizan dinamicamente por token durante la inferencia. Este esquema no requiere conjunto de calibracion, por lo que los pesos cuantizados son un cast directo de los originales y no introducen sesgo derivado de datos de calibracion. La capa lm_head se deja en su precision original, practica habitual por su impacto desproporcionado en la calidad frente a su tamano reducido.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Compatibilidad con el ecosistema transformers y con servidores de inferencia de alto rendimiento (vLLM, TGI, SGLang).
- Ejecucion en precision FP8 en GPUs con compute capability 8.9 o superior, con descompresion automatica a mayor precision en GPUs anteriores.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion publicada.
- Capacidades multilingues: no disponible; no se declaran idiomas.

## Casos de uso

- Despliegue de inferencia de texto en produccion sobre GPUs Ada u Hopper: el modelo cabe en 11 GB de pesos, lo que permite servirlo en una unica L4 o L40S con margen para cache KV, usando vLLM con un solo comando (`vllm serve liodon-ai/cadence-9b-FP8`).
- Servicio de chat conversacional multi-turno: la etiqueta conversational y el pipeline text-generation lo orientan a dialogos, aunque la longitud de contexto debe verificarse en el modelo base antes de fijar limites.
- Sustitucion de un modelo de 9B en FP16 para ahorrar VRAM: la reduccion de 17,9 GB a 11,0 GB libera aproximadamente 7 GB que pueden destinarse a mayor tamano de lote o a cache KV.
- Experimentacion en investigacion: al no requerir calibracion, los pesos FP8 son un cast directo del original, lo que facilita comparaciones controladas entre el modelo base y su version cuantizada.
- Integracion en pipelines existentes de vLLM o TGI: el formato compressed-tensors es nativo de estas herramientas, por lo que se puede incorporar sin conversiones adicionales.
- Evaluacion de calidad de cuantizacion FP8: util para medir la degradacion frente al modelo original en tareas propias antes de adoptar FP8 en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB solo para pesos; hay que sumar la cache KV, cuyo tamano depende de la longitud de contexto y del lote, no disponible.
- GPUs con soporte FP8 nativo: RTX 40-series (Ada), L4, L40S, H100, H200, B100, B200 y GB10 (compute capability >= 8.9).
- GPUs sin soporte FP8: vLLM y TGI descomprimen a mayor precision, con lo que se pierde la ventaja de velocidad y memoria; el modelo seguira funcionando pero sin el beneficio de la cuantizacion.
- Cabe en GPU de consumo: si, en RTX 40-series con al menos 12-16 GB de VRAM para pesos mas cache KV; en GPUs anteriores a Ada la descompresion eleva el requisito de memoria.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (imagen Docker oficial) y SGLang (`python -m sglang.launch_server`).
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al desconocerse los datos de entrenamiento, no se puede evaluar su sesgo.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones publicadas.
- Longitud de contexto e idiomas no declarados; no se debe asumir soporte multilingue ni una ventana concreta sin consultar el modelo base.
- Licencia "other": las condiciones de uso comercial no estan claras en la informacion disponible y deben verificarse en el repositorio del modelo base antes de usarlo en produccion.
- La cuantizacion FP8 puede introducir una degradacion de calidad no medida respecto al modelo original; conviene evaluarla en tareas propias.
- El repositorio no registra descargas ni likes, y la model card del modelo base no se incluye; la trazabilidad sobre el entrenamiento es escasa.
- En GPUs sin soporte FP8 nativo, el rendimiento puede ser inferior al esperado por la descompresion en tiempo de ejecucion.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/liodon-ai/cadence-9b-FP8
- Modelo base: https://huggingface.co/abhisheke203/cadence-9b
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Perfil de Liodon AI: https://huggingface.co/liodon-ai
