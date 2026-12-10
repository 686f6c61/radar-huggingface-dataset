# keras/ministral_3_8b_base_2512_en

## Resumen

Ministral 3 es una familia de modelos de lenguaje pequenos y multimodales publicada por Mistral AI, disenada para despliegue en el borde y en entornos con recursos limitados. Esta ficha cubre el checkpoint concreto `keras/ministral_3_8b_base_2512_en`, la variante de 8B en su version **base** (preentrenada, sin ajuste de instrucciones) empaquetada por el equipo de Keras para su uso a traves de KerasHub. El modelo combina un decodificador de texto de 8,4B parametros con un codificador visual Pixtral de 0,4B, sumando 8,92B parametros totales en 34 capas.

La relevancia de este checkpoint radica en que ofrece una ventana de contexto de 256k tokens, soporte para decenas de idiomas (incluido el castellano) y capacidad de entrada de imagenes, todo bajo licencia Apache 2.0. Al ser la variante base, esta pensada para fine-tuning e investigacion mas que para uso directo en chat; las variantes instruct y reasoning de la misma familia cubren ese caso.

La publicacion en KerasHub permite cargar el modelo con `keras_hub.models.Mistral3CausalLM.from_preset(...)` y ejecutarlo sobre los backends JAX, PyTorch o TensorFlow, lo que facilita la portabilidad entre stacks sin reescribir codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3) con encoder visual Pixtral y embeddings rotatorios escalados con YaRN |
| Parametros totales | 8,92B (8,4B decodificador de texto + 0,4B encoder visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (entre "decenas de idiomas") |
| Licencia | Apache 2.0 (pesos y codigo Keras) |
| Formato de pesos | no disponible (repo de 18,7 GB en KerasHub; el ejemplo usa `from_preset` y URI `hf://`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 34 capas para el decodificador de texto, acoplada a un encoder visual Pixtral de 0,4B parametros que procesa imagenes como tokens adicionales. Las imagenes se insertan en el prompt mediante marcadores `[IMG]` y cada una se expande a varios cientos de tokens. Los embeddings rotatorios estan escalados con YaRN, tecnica que permite extender la ventana de contexto efectiva hasta 256k tokens.

Al tratarse de la variante **base**, el checkpoint ha recibido unicamente preentrenamiento (prediccion del siguiente token sobre corpus de texto e imagen-texto), sin las fases posteriores de ajuste por instrucciones, RLHF o DPO que si incorporan las variantes instruct y reasoning de la familia. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset; esos datos deben consultarse en la model card oficial de Mistral AI enlazada.

## Capacidades

- Generacion de texto autoregresiva en modo preentrenamiento (continuacion de texto, no dialogo instruido).
- Entrada multimodal: acepta imagenes junto con texto mediante marcadores `[IMG]`, con un encoder Pixtral de 0,4B.
- Contexto largo de 256k tokens, adecuado para documentos extensos o conversaciones muy largas.
- Cobertura multilingue amplia, con espanol entre los idiomas soportados.
- Capacidad de fine-tuning e investigacion al ser un checkpoint base (funciones `fit()` y `compile()` disponibles en KerasHub).
- Muestreo configurable: greedy, top-k con temperatura, y otros samplers de KerasHub.
- Soporte de generacion por lotes (batched prompts).
- No incluye de serie tool calling, function calling ni modo de razonamiento: esas capacidades corresponden a las variantes instruct y reasoning, no a la base.

## Casos de uso

- Fine-tuning para dominio especifico: al ser un checkpoint base, es el punto de partida natural para ajustar el modelo a tareas concretas (clasificacion de documentos, extraccion de entidades, generacion especializada) con datos propios, sobre cualquiera de los tres backends de Keras.
- Investigacion en modelos multimodales: permite estudiar el comportamiento del acoplamiento texto-imagen y del escalado de contexto con YaRN sin partir de cero, con pesos Apache 2.0 y codigo abierto.
- Procesamiento de documentos largos: la ventana de 256k tokens permite ingerir contratos, informes o expedientes completos en una sola pasada para tareas de resumen o continuacion, aunque al ser base requerira prompting cuidadoso o fine-tuning.
- Generacion aumentada por recuperacion (RAG) con contexto extenso: el modelo puede recibir muchos fragmentos recuperados sin truncar, lo que reduce la perdida de informacion en pipelines RAG.
- Descripcion y analisis de imagenes: con el encoder Pixtral, se puede usar como base para tareas de captioning o VQA tras el ajuste correspondiente.
- Experimentacion educativa y prototipado: la integracion con KerasHub y la portabilidad entre JAX, PyTorch y TensorFlow lo hacen idoneo para ensenar o prototipar arquitecturas multimodales sin ataduras de framework.
- Despliegue en el borde: la familia Ministral 3 esta disenada explicitamente para entornos de bajos recursos; la variante de 8B es un punto intermedio entre la de 3B y la de 14B para servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card oficial de Mistral AI para consultar benchmarks, fuentes de datos y casos de uso previstos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamano (8,92B parametros), en FP16 se requeririan aproximadamente 18 GB solo para pesos; en cuantizacion de 8 bits unos 9 GB y en 4 bits unos 5-6 GB, mas overhead de activaciones y cache KV (que con 256k de contexto puede ser muy elevado).
- GPU recomendadas: no especificadas por el autor. Por tamano, una A100 40/80 GB o H100 son adecuadas para FP16 con contexto largo; una RTX 4090 (24 GB) puede alojar el modelo en FP16 con contexto moderado o en cuantizacion para contexto mayor.
- Cabe en GPU de consumo: previsiblemente si en cuantizacion (4-8 bits) en GPUs de 16-24 GB, aunque el contexto de 256k exige mucha memoria para la cache KV; no hay datos oficiales confirmados.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch o TensorFlow (via `keras_hub.models.Mistral3CausalLM.from_preset`). No se documentan en la informacion disponible integraciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B base (este) | 8,92B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 3B base | 3,85B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub / Hugging Face |
| Ministral 3 14B base | 13,95B | 256k | Si (Pixtral) | Apache 2.0 | KerasHub / Hugging Face |

Las tres variantes comparten arquitectura, contexto, licencia y capacidades multimodales; difieren en numero de parametros (3,85B, 8,92B y 13,95B) y en profundidad (26, 34 y 40 capas respectivamente). No se dispone de datos de benchmarks para comparar rendimiento entre ellas ni frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un checkpoint **base**, no esta ajustado para seguir instrucciones ni para mantener conversaciones; su uso directo en chat producira resultados pobres. Para ello deben usarse las variantes instruct o reasoning.
- No incluye soporte nativo de function calling, tool calling ni JSON estructurado; esas capacidades solo estan en instruct y reasoning.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados; sin ajuste, la fidelidad factual no esta garantizada.
- Sesgos potenciales presentes en los datos de preentrenamiento; la model card no detalla mitigaciones para la variante base.
- El contexto de 256k tokens implica un coste de memoria muy alto para la cache KV; en la practica puede no ser viable en hardware de consumo.
- Cada imagen consume varios cientos de tokens, lo que reduce el presupuesto de contexto efectivo en prompts multimodales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no proporciona garantias ni datos de rendimiento publicados para este checkpoint concreto.
- La informacion sobre cuantizaciones, formatos de pesos e idiomas exactos es limitada en la model card de KerasHub; conviene verificar en la model card oficial de Mistral AI.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/keras/ministral_3_8b_base_2512_en
- Model card oficial de Mistral AI (familia Ministral 3): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia del codigo KerasHub (Apache 2.0): https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Mistral AI: https://mistral.ai/
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
