# alphaedge-ai/mbart-large-50-ind-16384

## Resumen

mbart-large-50-ind-16384 es una version "trimmed" (podada en vocabulario) del modelo multilingue facebook/mbart-large-50, publicada por el usuario alphaedge-ai. El modelo base es un transformer encoder-decoder de tipo seq2seq orientado a traduccion y generacion de texto, desarrollado originalmente por el equipo de mBART (Tang et al., 2020). La version podada reduce el vocabulario de 250.054 a 16.384 tokens, lo que disminuye el numero de parametros un 39,19% (de 611.129.542 a 371.617.792) y el tamano en disco de forma proporcional.

El modelo se ha optimizado para indonesio (codigo `id`), usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para minar los tokens mas frecuentes y descartar el resto. Se conservan los 52 codigos de idioma de mBART-50 y el token `<mask>`, manteniendo el formato original del tokenizer `[lang_code] X [eos]`. Es relevante para despliegues en produccion con presupuesto de memoria ajustado que solo necesitan un idioma, aunque el rendimiento fuera del indonesio puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | indonesio (`id`) como idioma objetivo; se conservan los 52 codigos de idioma originales de mBART-50 en el tokenizer |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,2 GB |
| Vocabulario | 16.384 tokens (reduccion del 93,45% respecto al original) |
| Modelo base | facebook/mbart-large-50 |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50: un transformer encoder-decoder con atencion completa, disenado para traduccion multilingue y generacion condicionada. El modelo original fue preentrenado con denoising sobre texto multilingue y posteriormente ajustado para traduccion entre 50 idiomas. La version trimmed no reentrena desde cero: aplica una reduccion de vocabulario (vocabulary trimming) que elimina los tokens poco frecuentes en indonesio y conserva los codigos de idioma y el token de mascara.

El proceso de seleccion de tokens se realizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre tokens de entrenamiento adicionales, uso de RLHF/DPO ni tecnicas de decodificacion especulativa en esta version podada. La innovacion principal es precisamente la reduccion del vocabulario, que baja el coste de embeddings y de la capa de salida (que en mBART domina el numero de parametros) manteniendo la arquitectura intacta.

## Capacidades

- Generacion de texto y traduccion automatica con el esquema seq2seq de mBART.
- Traduccion hacia y desde indonesio, con soporte para los codigos de idioma originales de mBART-50.
- Generacion condicionada a un codigo de idioma (`[lang_code] X [eos]`).
- Razonamiento, codigo, matematicas o vision: no documentados en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al indonesio en la practica; el resto de idiomas puede degradarse al haberse eliminado tokens de su vocabulario.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion indonesio-espanol o indonesio-ingles en pipelines de localizacion: el modelo puede generar traducciones con el formato `[lang_code] X [eos]` y un footprint de memoria un 39% menor que el mBART original, adecuado para entornos con VRAM limitada.
- Procesamiento de resenas y contenido de usuario en indonesio: clasificacion o resumen indirecto mediante generacion condicionada, aprovechando el vocabulario reducido para menor latencia.
- Generacion de titulares o descripciones en indonesio para catalogos de producto: el modelo seq2seq permite tareas de reescritura y parafraseo con prompts de codigo de idioma.
- Normalizacion y limpieza de texto indonesio en pipelines de datos: util para reescritura controlada y correccion de formato antes de indexar en buscadores o bases vectoriales.
- Despliegue en edge o servidores con GPU consumer: al tener 371M parametros y un vocabulario de 16K, cabe en GPUs de 8-16 GB con cuantizacion o incluso en CPU con llama.cpp/ONNX, lo que permite traduccion in-situ en aplicaciones moviles o embebidas.
- Prototipado rapido de tareas seq2seq en indonesio: investigadores que necesitan un modelo pequeno para experimentar con fine-tuning de traduccion o resumen sin cargar el mBART completo de 611M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (parametros, vocabulario y reduccion porcentual) y no incluye BLEU, MMLU, HumanEval ni otros indicadores de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo de pesos (371M x 4 bytes), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16/bf16: aproximadamente 0,75 GB de pesos.
- VRAM estimada en int8: aproximadamente 0,37 GB de pesos.
- GPU recomendadas: cualquier GPU con 4 GB o mas para fp16; RTX 3060, RTX 4090, A100 o H100 son validas. Cabe en GPUs consumer de gama media y en GPUs integradas con cuantizacion.
- Opciones de despliegue: transformers (libreria nativa), vLLM (si se adapta el modelo seq2seq), TGI, ONNX Runtime y llama.cpp (requiere conversion a GGUF, no documentada en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder-decoder de 371M, se espera una latencia baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-ind-16384 | 371.617.792 | no disponible | MIT | Version trimmed para indonesio, vocabulario 16.384 |
| facebook/mbart-large-50 | 611.129.542 | 1024 tokens (segun paper mBART) | MIT | Modelo base original, 50 idiomas, vocabulario 250.054 |
| facebook/mbart-large-50-many-to-many-mmt | 611.129.542 | 1024 tokens (segun paper mBART) | MIT | Version ajustada para traduccion multilingue |
| Helsinki-NLP/opus-mt-id-en | no disponible | no disponible | CC-BY-4.0 | Modelo de traduccion indonesio-ingles, mas pequeno pero solo un par de idiomas |

La ventaja principal frente al mBART original es el menor tamano (39,19% menos parametros) y un vocabulario mucho mas compacto, a costa de perder cobertura fuera del indonesio. Frente a modelos especializados como opus-mt, la version trimmed conserva la flexibilidad de los 52 codigos de idioma del tokenizer, aunque el rendimiento real en otros idiomas no esta documentado.

## Limitaciones y advertencias

- El modelo esta optimizado para indonesio; el rendimiento en otros idiomas puede degradarse significativamente porque se eliminaron tokens de su vocabulario.
- No hay benchmarks publicados que confirmen que el rendimiento en indonesio sea equivalente al del mBART original, pese a que la model card afirma que "deberia" ser similar.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq; no se documentan medidas de mitigacion.
- La licencia MIT permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- Al ser un modelo seq2seq, no soporta tool calling, agentes ni modos de razonamiento extendido; su uso en produccion debe limitarse a tareas de generacion y traduccion.
- El tokenizer conserva los 52 codigos de idioma, pero no hay garantia de que las traducciones a idiomas distintos del indonesio sean correctas.
- La longitud de contexto no esta documentada en la informacion proporcionada; se recomienda consultar la del modelo base (1024 tokens segun el paper de mBART).
- El modelo tiene muy pocas descargas (31) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-ind-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401
