# keras/ministral_3_14b_base_2512_en

## Resumen

Ministral 3 14B Base (2512) es la variante preentrenada de mayor tamano de la familia Ministral 3, publicada por Mistral AI y empaquetada por el equipo de Keras para su uso con KerasHub. El modelo combina un decodificador de texto de 13,5B parametros con un codificador visual Pixtral de 0,4B, alcanzando 13,95B parametros totales en una arquitectura de 40 capas. Esta orientado a despliegues en el borde y en entornos con recursos limitados, y admite una ventana de contexto de 256k tokens.

La relevancia de este checkpoint concreto reside en que es la version *base*: no ha pasado por ajuste de instrucciones ni por entrenamiento de razonamiento, por lo que esta pensado como punto de partida para fine-tuning e investigacion. Frente a los checkpoints *instruct* y *reasoning* de la misma familia, el base no incorpora soporte nativo de system prompts, function calling ni salida JSON, aunque hereda la capacidad multimodal texto-imagen del codificador Pixtral.

El modelo se sirve mediante la arquitectura Mistral3 de KerasHub, con embeddings rotatorios escalados mediante YaRN para extender el contexto. Los pesos se distribuyen en un repositorio de 28,8 GB y la licencia de los pesos es Apache 2.0 segun la model card de referencia, aunque el campo de licencia del repositorio en Hugging Face figura como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Mistral3) con codificador visual Pixtral y embeddings rotatorios escalados con YaRN |
| Parametros totales | 13,95B (13,5B decodificador de texto + 0,4B codificador visual) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 256k tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe (segun la familia Ministral 3) |
| Licencia | Apache 2.0 (pesos, segun la model card); el campo de licencia del repositorio figura como no disponible |
| Formato de pesos | Pesos KerasHub (preset `ministral_3_14b_base_2512_en`); no disponible el detalle de safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 40 capas con 13,5B parametros en el decodificador de texto, acoplada a un codificador visual Pixtral de 0,4B parametros que permite la entrada de imagenes junto al texto. La ventana de contexto de 256k tokens se sostiene mediante embeddings rotatorios escalados con YaRN, tecnica que permite extrapolar la longitud de contexto efectiva mas alla de la ventana de entrenamiento original. La integracion multimodal se realiza insertando un marcador `[IMG]` en el prompt por cada imagen, que se expande a varios cientos de tokens.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en este checkpoint concreto. Al tratarse de la variante *base*, es esperable que no haya pasado por ajuste de instrucciones ni por entrenamiento de razonamiento, a diferencia de las variantes *instruct* y *reasoning* de la misma familia, que si incorporan system prompts, function calling nativo y salida JSON.

## Capacidades

- Generacion de texto autoregresiva en modo preentrenado, sin ajuste especifico para seguir instrucciones.
- Procesamiento multimodal texto-imagen: acepta imagenes junto al texto mediante el codificador Pixtral y el marcador `[IMG]`.
- Ventana de contexto de 256k tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingues en once idiomas, incluyendo espanol, frances, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Base para fine-tuning supervisado y ajuste con preferencias, al ser un checkpoint preentrenado.
- Generacion por lotes (batched prompts) mediante la API `generate()` de KerasHub.
- Muestreo configurable (greedy, top-k con temperatura) a traves de `compile()`.
- No incorpora de forma nativa soporte de tool calling, function calling, salida JSON estructurada ni modo de razonamiento paso a paso, que son caracteristicas de las variantes *instruct* y *reasoning*.

## Casos de uso

- Fine-tuning supervisado para dominios verticales: al ser un checkpoint base, se puede ajustar con datasets propios (legal, medico, financiero) y aprovechar la ventana de 256k tokens para entrenar con documentos largos completos.
- Investigacion en modelos multimodales: el par decodificador de texto mas codificador Pixtral permite estudiar alineacion texto-imagen y tecnicas de extension de contexto con YaRN en un modelo de 14B parametros.
- Generacion aumentada por recuperacion (RAG) sobre corpus extensos: la ventana de 256k tokens permite inyectar multiples documentos recuperados sin truncamiento agresivo, reduciendo la perdida de contexto en tareas de pregunta-respuesta documental.
- Procesamiento de documentos con imagenes: facturas, formularios escaneados o capturas de pantalla pueden enviarse como imagen junto al texto para extraccion y resumen, usando el marcador `[IMG]` y un `max_length` amplio.
- Generacion de codigo tras ajuste: aunque el base no esta optimizado para instrucciones, puede ajustarse para completado de codigo y tareas de programacion, aprovechando el contexto largo para repositorios completos.
- Despliegue en el borde y entornos con recursos limitados: el tamano de 14B parametros y la orientacion de la familia a *edge deployment* permiten ejecutarlo en GPUs de gama alta para consumidores o en servidores modestos tras cuantizacion.
- Traduccion y procesamiento multilingue: el soporte de once idiomas lo hace util para pipelines de traduccion y analisis de sentimiento multilingue tras un ajuste ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 28 GB solo para los pesos (13,95B parametros x 2 bytes), mas overhead de activaciones y cache KV, que con contexto de 256k tokens puede ser muy elevado.
- Cuantizacion a 8 bits: alrededor de 14 GB de VRAM para pesos, viable en GPUs de 24 GB como la RTX 4090 con contexto moderado.
- Cuantizacion a 4 bits: alrededor de 7-8 GB de VRAM para pesos, lo que permitiria ejecucion en GPUs de consumo como RTX 3090, RTX 4070 Ti o superiores, con contexto reducido.
- GPUs recomendadas para produccion: A100 80GB, H100 80GB o multiples GPUs para aprovechar la ventana completa de 256k tokens; para inferencia con contexto corto, una unica A100 40GB o L40S es suficiente en BF16.
- Cabe en GPU de consumo: si, tras cuantizacion a 8 o 4 bits, en tarjetas con 16-24 GB de VRAM.
- Opciones de despliegue: KerasHub (JAX, TensorFlow o Torch como backends), y previsiblemente vLLM, llama.cpp, Ollama y TGI si se generan pesos en formatos compatibles; el detalle de soporte no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Base (este) | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 (pesos) | KerasHub / Hugging Face |
| Ministral 3 8B Base | 8,92B | 256k | Si (Pixtral 0,4B) | Apache 2.0 (pesos) | KerasHub / Hugging Face |
| Ministral 3 3B Base | 3,85B | 256k | Si (Pixtral 0,4B) | Apache 2.0 (pesos) | KerasHub / Hugging Face |
| Ministral 3 14B Instruct | 13,95B | 256k | Si (Pixtral 0,4B) | Apache 2.0 (pesos) | KerasHub / Hugging Face |

La comparativa se limita a la propia familia Ministral 3, ya que la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con modelos de otros desarrolladores. Las diferencias entre variantes se reducen al tamano (3B, 8B, 14B) y al tipo de ajuste (base, instruct, reasoning), manteniendo el mismo contexto de 256k tokens y la misma licencia Apache 2.0.

## Limitaciones y advertencias

- Al ser un checkpoint *base*, no esta ajustado para seguir instrucciones ni para mantener conversaciones; su uso directo en produccion como asistente dara resultados pobres sin fine-tuning previo.
- No incorpora soporte nativo de tool calling, function calling, salida JSON estructurada ni modo de razonamiento, a diferencia de las variantes *instruct* y *reasoning*.
- Riesgo de alucinacion inherente a los modelos de lenguaje preentrenados, especialmente en tareas factuales sin ajuste especifico.
- Sesgos potenciales derivados de los datos de preentrenamiento, no documentados en la informacion disponible.
- El campo de licencia del repositorio de Hugging Face figura como no disponible; aunque la model card referencia Apache 2.0 para los pesos, conviene verificar este extremo antes de un uso comercial.
- La ventana de 256k tokens requiere una gestion cuidadosa de la cache KV; el uso de contexto completo dispara los requisitos de memoria y puede degradar el throughput.
- El soporte de cuantizacion y de formatos alternativos (GGUF, safetensors) no esta confirmado en la informacion disponible, lo que puede limitar las opciones de despliegue fuera de KerasHub.
- El repositorio tiene un numero muy bajo de descargas (43) y cero likes, lo que sugiere poca validacion comunitaria hasta la fecha.
- La fecha de creacion (noviembre de 2026) y actualizacion (diciembre de 2026) indican que el modelo es reciente y su ecosistema de herramientas puede estar aun en maduracion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/ministral_3_14b_base_2512_en
- Documentacion de la API Mistral3 en KerasHub: https://keras.io/keras_hub/api/models/mistral3/
- Model card de referencia de Ministral 3 (Mistral AI): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Codigo de KerasHub (licencia Apache 2.0): https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Sitio de Mistral AI: https://mistral.ai/
