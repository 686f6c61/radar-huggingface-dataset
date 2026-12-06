# logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4

## Resumen

heretic-gemma-4-26B-A4B-it-NVFP4 es una cuantizacion NVFP4 de un modelo Gemma 4 abliterado, publicado por el usuario logos-flux. Parte de google/gemma-4-26B-A4B-it, un modelo multimodal (image-text-to-text) de arquitectura Mixture of Experts con 26B parametros totales y 4B activos, al que se le ha aplicado la tecnica de abliteration mediante la herramienta Heretic para reducir sus comportamientos de rechazo. Sobre ese modelo abliterado en bf16 se aplica una cuantizacion NVFP4 de precision mixta.

La relevancia de esta ficha esta en la cuantizacion: el checkpoint pasa de unos 49 GB en bf16 a 18,8 GB en dos shards, manteniendo en bf16 la atencion, el MLP compartido, los routers, los embeddings, la cabeza de salida y la torre de vision, y cuantizando a W4A4 NVFP4 unicamente los 128 expertos enrutados de cada capa. El autor reporta que el modelo conserva el 95% de acuerdo top-1 con la version bf16 y un 20/20 de exito en el parseo de peticiones de agente grabadas.

El modelo esta pensado para vLLM sobre hardware Blackwell (fue creado y probado en una NVIDIA DGX Spark con GB10) y no es compatible con llama.cpp ni Ollama. La licencia es Apache 2.0, heredada del modelo original. El pipeline declarado es image-text-to-text, por lo que conserva la capacidad de vision del Gemma 4 base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4), multimodal con torre de vision |
| Parametros totales | 14.386.941.232 (segun safetensors); el nombre comercial indica 26B-A4B |
| Parametros activos | 4B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de vLLM del autor) |
| Tipos de cuantizacion | NVFP4 (W4A4, block size 16) en los 128 expertos enrutados por capa; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato NVFP4 de modelopt (no compatible con GGUF) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer Mixture of Experts multimodal con 26B parametros totales y 4B activos por token, que procesa texto e imagenes. La variante heretic se obtiene aplicando abliteration con la herramienta Heretic, que modifica las direcciones de activacion asociadas a los rechazos para reducir la tasa de negativas del modelo. El autor indica que la divergencia KL del modelo abliterado en bf16 respecto al Gemma 4 original es de 0,092.

La cuantizacion se realizo con NVIDIA TensorRT Model Optimizer (nvidia-modelopt 0.44.0) sobre transformers 5.5, en el contenedor nvcr.io/nvidia/pytorch:25.12-py3, siguiendo la misma receta que nvidia/Gemma-4-26B-A4B-NVFP4. Solo los expertos enrutados se cuantizan a NVFP4; atencion, MLP compartido, routers, embeddings, lm_head y torre de vision permanecen en bf16. La calibracion uso 180 secuencias y 460.492 tokens: aproximadamente la mitad trafico real de agente con esquemas y resultados de herramientas, un cuarto chat general (mlabonne/harmless_alpaca) y un cuarto prompts de mlabonne/harmful_behaviors con respuestas conformes generadas por el modelo bf16. El autor advierte de un detalle tecnico relevante para reproducir: con modelopt 0.44, la configuracion NVFP4_EXPERTS_ONLY_CFG no cuantiza nada en Gemma 4 porque sus reglas buscan *mlp.experts* y los expertos enrutados estan en layers.N.experts; hay que anadir reglas para *.experts.*_weight_quantizers* y *.experts.*_input_quantizer*.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Razonamiento y modo de pensamiento (reasoning parser gemma4 disponible en vLLM).
- Comprension de imagenes y texto (pipeline image-text-to-text), con torre de vision conservada en bf16.
- Tool calling y function calling, con soporte de auto tool choice y parser de herramientas gemma4 en vLLM.
- Flujos de agente multi-paso: el autor valido el parseo de 20 peticiones de agente grabadas con un 20/20 de exito.
- Comportamiento menos restrictivo que el modelo original: responde a peticiones que Gemma 4 rechazaria, por diseno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de agentes con herramientas en produccion: el modelo soporta tool calling y parser de razonamiento en vLLM, y su recorte de memoria a 18,8 GB permite ejecutarlo junto a otros servicios en una sola GPU Blackwell.
- Asistentes conversacionales con documentos largos: la ventana de 262.144 tokens y el cache KV en fp8 permiten mantener conversaciones con historiales extensos o corpus de referencia sin truncar.
- Procesamiento de imagenes y texto en el mismo flujo: al conservar la torre de vision, sirve para tareas de extraccion de informacion de capturas, graficos o documentos escaneados combinadas con razonamiento textual.
- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration y de la cuantizacion NVFP4 sobre las tasas de rechazo (25/100 en harmful_behaviors test[:100]) y sobre la fidelidad de las respuestas.
- Evaluacion de tecnicas de cuantizacion: con metricas publicadas de KL (media 0,048, maxima 1,13) y acuerdo top-1 del 95% frente a bf16, es un caso de estudio util para medir el impacto de NVFP4 en modelos MoE multimodales.
- Prototipado en hardware de memoria unificada: el autor lo probo en una DGX Spark (GB10) con unos 30 tok/s en decodificacion de un solo flujo, lo que lo hace apto para entornos de desarrollo con recursos limitados.
- Generacion de contenido sin filtros de rechazo: para aplicaciones creativas o de investigacion donde el modelo original declinaria peticiones, asumiendo la responsabilidad sobre la salida.

## Benchmarks y rendimiento

| Metrica | bf16 | NVFP4 |
|---|---|---|
| Rechazos en mlabonne/harmful_behaviors test[:100] | 25/100 | 25/100 (8 prompts cambian, 4 en cada direccion) |
| Reproduccion en streaming de 20 peticiones de agente grabadas | 20/20 parseadas | 20/20 parseadas |
| Misma herramienta elegida que bf16 | - | 17/20 |
| KL del primer token frente a bf16 | - | media 0,048; maxima 1,13; acuerdo top-1 del 95% |
| Velocidad de decodificacion en GB10, un solo flujo | ~23 tok/s | ~30 tok/s |

Como referencia, el autor indica que la divergencia KL del modelo abliterado en bf16 respecto al Gemma 4 original es de 0,092. Los conteos de rechazo provienen de un script ejecutado a traves de vLLM y difieren ligeramente de los 28/100 que Heretic reporto para el modelo bf16. Cada cifra corresponde a una unica ejecucion.

## Requisitos de hardware

- VRAM estimada: 18,8 GB de pesos en NVFP4, mas cache KV; el autor usa cache KV en fp8 y contexto de 262.144 tokens, por lo que la memoria total depende de la longitud de contexto y del numero de secuencias concurrentes.
- GPU recomendadas: hardware Blackwell con soporte NVFP4, como la GB10 de la DGX Spark en la que se probo; el autor indica que esta pensado para vLLM sobre Blackwell.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 ni otras GPU consumer.
- Opciones de despliegue: vLLM (probado con una build de desarrollo 0.22 y con la bandera --moe-backend cutlass). No carga en llama.cpp ni en Ollama, y no se ha probado con transformers estandar.
- Memoria unificada: en equipos como la DGX Spark hay que limitar la memoria de vLLM con --gpu-memory-utilization o --kv-cache-memory, o tomara la mayor parte del pool.
- Latencia y throughput: unos 30 tok/s en decodificacion de un solo flujo en GB10 (frente a ~23 tok/s en bf16), segun una unica ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heretic-gemma-4-26B-A4B-it-NVFP4 (este) | 26B totales / 4B activos | 262.144 | NVFP4 en expertos, resto bf16 | Apache 2.0 | Hugging Face, vLLM en Blackwell |
| logos-flux/heretic-gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | bf16 | Apache 2.0 | Hugging Face, transformers/vLLM |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | bf16 | Apache 2.0 | Hugging Face |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 26B totales / 4B activos | no disponible | NVFP4 en expertos, resto bf16 | Apache 2.0 | Hugging Face, vLLM en Blackwell |

Las diferencias clave entre las tres variantes de Gemma 4 son el comportamiento de rechazo (abliterado en las dos de logos-flux, original en la de Google y NVIDIA) y el formato de pesos (NVFP4 solo en este modelo y en el de NVIDIA). No se dispone de benchmarks comparativos adicionales entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento de seguridad del modelo original se ha reducido deliberadamente: respondera a muchas peticiones que Gemma 4 rechaza y sus respuestas no se verifican en cuanto a exactitud o seguridad.
- La responsabilidad sobre el uso y sobre la salida recae en quien despliega el modelo; el autor lo indica explicitamente.
- La cuantizacion introduce desviaciones: el 5% de los tokens no coincide en top-1 con bf16 y en 3 de 20 peticiones de agente el modelo elige una herramienta distinta.
- Los datos de rendimiento provienen de una unica ejecucion por metrica, sin intervalos de confianza.
- El checkpoint esta en formato NVFP4 de modelopt: no carga en llama.cpp ni en Ollama y no se ha probado con transformers estandar, lo que limita las opciones de despliegue.
- Requiere hardware Blackwell para aprovechar NVFP4; en otras GPU el rendimiento o la compatibilidad no estan documentados.
- En equipos de memoria unificada es necesario limitar manualmente la memoria asignada a vLLM.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de veracidad para esta variante cuantizada.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base de Google deben revisarse en su model card original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it-NVFP4
- Modelo base abliterado en bf16: https://huggingface.co/logos-flux/heretic-gemma-4-26B-A4B-it
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion NVFP4 de referencia de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Herramienta Heretic: https://github.com/p-e-w/heretic
