# keras/ministral_3_3b_base_2512_en

## Resumen

Ministral 3 es una familia de modelos de lenguaje pequenos y multimodales publicada por Mistral AI, disenada para despliegue en el borde (edge) y en entornos con recursos limitados. Esta ficha concreta cubre el checkpoint `ministral_3_3b_base_2512_en`, la variante preentrenada (base) del modelo de 3B, empaquetada y distribuida por el equipo de Keras bajo el identificador `keras/ministral_3_3b_base_2512_en`. El modelo combina un decodificador de texto de 3,4B parametros con un codificador de vision Pixtral de 0,4B, alcanzando 3,85B parametros totales en 26 capas.

La relevancia de esta variante radica en que es un checkpoint base: no ha pasado por ajuste de instrucciones ni por entrenamiento de razonamiento, por lo que su proposito principal es servir de punto de partida para fine-tuning e investigacion. El modelo soporta una ventana de contexto de 256k tokens y decenas de idiomas, incluidos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.

La distribucion corre a cargo de KerasHub, que sirve la arquitectura Mistral3 con embeddings rotatorios escalados mediante YaRN. Los pesos se publican bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3) con codificador de vision Pixtral y embeddings rotatorios escalados con YaRN |
| Parametros totales | 3,85B (3,4B decodificador de texto + 0,4B codificador de vision) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (entre otros) |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | Pesos KerasHub (preset `ministral_3_3b_base_2512_en`); no se detalla el formato binario exacto (safetensors/GGUF) en la informacion disponible |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 26 capas con 3,4B parametros en el decodificador de texto, acoplada a un codificador de vision Pixtral de 0,4B parametros que permite procesar imagenes junto con texto. La integracion multimodal se realiza mediante marcadores `[IMG]` en el prompt, donde cada imagen se expande a varios cientos de tokens. Los embeddings rotatorios se escalan con YaRN, tecnica que permite extender la ventana de contexto efectiva hasta los 256k tokens.

Al tratarse de un checkpoint base (preentrenado), no ha recibido ajuste de instrucciones ni entrenamiento de razonamiento por pasos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para esta variante concreta; esa informacion solo se describe de forma generica para las variantes instruct y reasoning de la familia. El checkpoint base esta pensado para fine-tuning e investigacion, y la model card remite a la model card oficial de Mistral AI para datos de benchmarks, fuentes de datos y casos de uso previstos.

## Capacidades

- Generacion de texto autoregresiva con soporte para prompts individuales y por lotes.
- Procesamiento multimodal: acepta imagenes junto con texto mediante marcadores `[IMG]`, gracias al codificador de vision Pixtral.
- Ventana de contexto de 256k tokens, adecuada para documentos largos y conversaciones extensas.
- Capacidades multilingues en decenas de idiomas, incluidos ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Al ser un checkpoint base, no incluye de forma nativa soporte de function calling, modo de razonamiento por pasos ni salida JSON estructurada; esas capacidades se reservan a las variantes instruct y reasoning de la familia.
- Entrenamiento y ajuste fino posibles directamente en Keras mediante `fit()` sobre lotes de datos.
- Personalizacion del muestreo (greedy, top-k con temperatura, etc.) mediante `compile()`.

## Casos de uso

- Fine-tuning para dominios verticales: al ser un checkpoint base, se puede ajustar con `fit()` sobre datos propios (legal, sanitario, financiero) para crear un modelo especializado de 3,85B parametros que quepa en hardware modesto.
- Investigacion en modelos multimodales: sirve como base para estudiar el comportamiento del acoplamiento texto-vision con el codificador Pixtral en un modelo de menos de 4B parametros.
- Generacion de texto con contexto largo: la ventana de 256k tokens permite resumir o analizar documentos extensos, informes o transcripciones sin truncar.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas, formularios o graficos combinando entrada visual y textual mediante marcadores `[IMG]`.
- Despliegue en el borde: su tamano de 3,85B parametros lo hace apto para entornos con recursos limitados donde modelos mayores no caben.
- Experimentacion con decodificacion personalizada: permite comparar muestreadores (greedy, top-k, temperatura) sobre un mismo checkpoint base para estudiar la variabilidad de las salidas.
- Generacion de datos sinteticos para entrenamiento: al ser un modelo base sin alineacion, puede emplearse para producir corpus sinteticos que luego se filtren y se usen en otras fases de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint base. La model card remite a la model card oficial de Ministral 3 para consultar los datos de rendimiento de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 7,7-8 GB solo para los pesos, mas overhead de activaciones y cache KV, que crece con la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB para los pesos; en 4 bits, en torno a 2 GB. Los tipos de cuantizacion concretos no se detallan en la informacion disponible.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con contexto largo; RTX 4090, RTX 3090 o RTX A6000 para desarrollo y prototipado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 12-16 GB de VRAM para contexto moderado en fp16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: KerasHub (JAX, TensorFlow o Torch como backends), con carga via `from_preset` o `hf://keras/ministral_3_3b_base_2512_en`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 3B base (este) | 3,85B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 8B base | 8,92B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 14B base | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 | KerasHub / Hugging Face |

Las tres variantes comparten arquitectura, licencia y ventana de contexto, y difieren en numero de parametros (3,85B, 8,92B y 13,95B) y numero de capas (26, 34 y 40 respectivamente). No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint base sin ajuste de instrucciones, no sigue instrucciones de forma fiable ni mantiene formatos de conversacion; para uso conversacional conviene partir de la variante instruct.
- No incluye modo de razonamiento por pasos ni function calling nativo; esas capacidades estan reservadas a las variantes instruct y reasoning.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados; la falta de alineacion puede acentuar la generacion de contenido incorrecto o no verificado.
- Sesgos conocidos: la model card no detalla evaluaciones de sesgo para este checkpoint; se recomienda auditar antes de uso en produccion.
- Limitaciones de idioma: aunque se listan decenas de idiomas, el rendimiento puede variar y no se detalla por idioma para esta variante.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos de uso de Mistral AI y de los datos de entrenamiento antes de un despliegue comercial.
- El procesamiento de imagenes expande el prompt a varios cientos de tokens por imagen, lo que consume contexto y memoria de forma significativa.
- No se detallan los formatos de cuantizacion soportados ni el soporte en motores de inferencia de terceros, lo que puede limitar opciones de despliegue optimizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keras/ministral_3_3b_base_2512_en
- Model card oficial de Ministral 3 3B Instruct: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de iniciacion a KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Sitio de Mistral AI: https://mistral.ai/
