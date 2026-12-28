# guan-wang/EBFL-FineWeb-974M-CHAT

## Resumen

EBFL-FineWeb-974M-CHAT es un modelo de lenguaje de 974 millones de parametros entrenado bajo el paradigma Energy-based Foundation Learning (EBFL), desarrollado por el autor guan-wang y asociado al repositorio openebfm (datamllab). Combina un backbone transformer de 26 bloques con una cabeza de energia y una cabeza generativa, y se distribuye como modelo de tipo fill-mask en el Hub de Hugging Face con codigo remoto propio.

El modelo parte de un preentrenamiento sobre FineWeb-Edu y se somete despues a ajuste por instrucciones (SFT) con datos de Nanochat-SFT, que incluyen SmolTalk, MMLU y GSM8K. Su contexto es de 2048 tokens, con dimension de embedding de 1664 y 13 cabezas de atencion, lo que lo situa en la categoria de modelos pequenos-medianos orientados a investigacion en aprendizaje basado en energia.

Su relevancia actual es principalmente academica: acompana al trabajo "Evidence for Scalable Energy-based Foundation Learning" como evidencia de que el paradigma EBFL escala a casi mil millones de parametros. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se publican resultados de benchmarks ni idiomas soportados, por lo que debe tratarse como un artefacto de investigacion emergente mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (26 bloques) + cabeza de energia + cabeza generativa; arquitectura personalizada EBFL |
| Parametros totales | 974M (973.643.009 entrenables; 973.749.504 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (el repo solo distribuye safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) con codigo remoto Python (modeling_ebfm.py, configuration_ebfm.py) |

Datos adicionales de configuracion: dimension de embedding 1664, 13 cabezas de atencion, vocabulario de 32768 tokens (tokenizador basado en tiktoken, con tokenizer.pkl y token_bytes.pt para evaluacion en BPB). Tamano del repositorio: 3,9 GB.

## Arquitectura y entrenamiento

El modelo emplea el paradigma Energy-based Foundation Learning (EBFL): un backbone transformer de 26 bloques y dimension 1664 con 13 cabezas de atencion, al que se anaden una cabeza de energia y una cabeza generativa. Esta combinacion es una arquitectura personalizada, no un transformer estandar, y requiere ejecutar codigo remoto (trust_remote_code=True) a traves de los ficheros modeling_ebfm.py y configuration_ebfm.py incluidos en el repositorio. El tokenizador usa un vocabulario de 32768 tokens y se distribuye con activos de evaluacion en bits por byte (BPB).

El entrenamiento se realizo en dos fases: preentrenamiento sobre FineWeb-Edu seguido de ajuste por instrucciones (SFT) con Nanochat-SFT (SmolTalk, MMLU y GSM8K). No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el propio paradigma EBFL, que reformula el aprendizaje de modelos de fundacion en terminos de energia en lugar de la prediccion autoregresiva clasica, y el trabajo asociado "Evidence for Scalable Energy-based Foundation Learning" sostiene que este enfoque escala a esta talla.

## Capacidades

- Generacion de texto y prediccion de tokens enmascarados (pipeline fill-mask en el Hub).
- Ajuste por instrucciones mediante SFT con SmolTalk, MMLU y GSM8K, lo que sugiere capacidades basicas de dialogo, conocimiento general y matematicas escolares.
- Razonamiento de un solo paso y completado de secuencias dentro de una ventana de 2048 tokens.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo es solo de texto.
- Cabeza de energia que permite puntuar o filtrar candidatos generados por energia, algo inusual en transformers estandar.

## Casos de uso

- Investigacion en aprendizaje basado en energia: el modelo sirve como punto de partida para reproducir y extender los experimentos del trabajo sobre EBFL, cargandolo con AutoModelForMaskedLM y trust_remote_code para estudiar como se comporta la cabeza de energia a 974M de parametros.
- Ajuste fino en dominios acotados: su licencia MIT y su tamano moderado permiten hacer fine-tuning SFT sobre datos propios en una unica GPU de 24-80 GB, por ejemplo para tareas de clasificacion o completado dentro de un dominio vertical.
- Evaluacion de protocolos de generacion en fill-mask: al estar etiquetado como fill-mask, puede usarse para tareas de completado de texto y evaluacion en bits por byte (BPB) usando los activos token_bytes.pt incluidos en el repositorio.
- Prototipado de pipelines de instrucciones: con la etapa SFT sobre SmolTalk, MMLU y GSM8K, es adecuado para probar formatos de dialogo y prompts de respuesta corta en entornos de laboratorio antes de escalar a modelos mayores.
- Docencia y analisis comparativo de arquitecturas: su combinacion de backbone transformer y cabeza de energia lo convierte en un ejemplo practico para explicar paradigmas alternativos al preentrenamiento autoregresivo en cursos de machine learning.
- Benchmarking interno de infraestructura: el modelo permite medir el coste de cargar codigo remoto y safetensors en transformers, y comparar la latencia de un modelo de 974M con contexto de 2048 frente a transformers convencionales de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 4 GB solo para pesos (973,6M parametros x 4 bytes), mas activaciones y cache KV para 2048 tokens; en bf16/fp16, en torno a 2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16/bf16 en inferencia; GPU consumer como RTX 3060, RTX 4060 Ti, RTX 4090 o similares son suficientes. Para fine-tuning con optimizador Adam se recomienda al menos 24 GB (RTX 3090/4090) o 40-80 GB (A100/H100) si se aumentan lotes.
- Cabe en GPU consumer: si, en RTX 3060 12 GB en adelante con fp16/bf16; en 8 GB funciona en inferencia solo con precision reducida o cuantizacion externa.
- Opciones de despliegue: transformers con trust_remote_code (unico soporte documentado). No se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada dificulta el uso de esos runtimes sin portar modeling_ebfm.py.
- Latencia y throughput estimados: no disponibles (no publicados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EBFL-FineWeb-974M-CHAT | 974M | 2048 | MIT | Hugging Face (guan-wang/EBFL-FineWeb-974M-CHAT) | Arquitectura EBFL personalizada, requiere codigo remoto; 0 descargas al consultar |
| SmolLM2-1.7B-Instruct | 1.700M | 8192 | Apache 2.0 | Hugging Face | Transformer estandar, ampliamente soportado por vLLM/llama.cpp |
| Qwen2.5-1.5B-Instruct | 1.500M | 32768 | Apache 2.0 | Hugging Face | Transformer estandar con soporte de tool calling |
| Llama-3.2-1B-Instruct | 1.200M | 131072 | Llama 3.2 Community License | Hugging Face | Transformer estandar, mayor contexto y ecosistema |

Nota: los datos de contexto y licencia de los modelos de comparacion se incluyen a modo de referencia de categoria; no se dispone de benchmarks comparativos publicados para EBFL-FineWeb-974M-CHAT en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens, muy inferior a los 8K-128K de modelos comparables de su talla.
- Requiere trust_remote_code=True, lo que implica ejecutar Python arbitrario del repositorio; revisar modeling_ebfm.py y configuration_ebfm.py antes de cargarlo en entornos sensibles.
- No se declaran idiomas soportados ni datos de composicion multilingue; el uso fuera del ingles no esta garantizado.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y actualizado en la misma fecha de creacion; puede tratarse de un artefacto muy reciente y poco validado por la comunidad.
- Licencia MIT (permite uso comercial), pero las condiciones de los datos de entrenamiento (FineWeb-Edu, SmolTalk, MMLU, GSM8K) deben verificarse por separado.
- La arquitectura personalizada no es compatible con runtimes de inferencia estandar (vLLM, llama.cpp, Ollama, TGI), lo que restringe el despliegue en produccion.
- No dispone de soporte documentado de tool calling, agentes ni modo thinking, lo que limita su uso en flujos agenticos.
- No se documentan tecnicas de alineacion adicionales (RLHF/DPO) mas alla del SFT, por lo que el filtrado de respuestas daninas es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guan-wang/EBFL-FineWeb-974M-CHAT
- Repositorio de codigo: https://github.com/datamllab/openebfm
- Coleccion EBFL Models: https://huggingface.co/collections/guan-wang/ebfl-models
- Coleccion EBFL Data: https://huggingface.co/collections/guan-wang/ebfl-data
- Trabajo asociado: "Evidence for Scalable Energy-based Foundation Learning" (no se proporciona enlace directo en la informacion disponible)
