# i2bskn/kannuki-4b-v0.2

## Resumen

kannuki-4b-v0.2 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, desarrollado por el usuario i2bskn, orientado a incrementar la resistencia frente a ataques de inyeccion de prompt en japones. El modelo parte de los pesos de Qwen3.5-4B, una arquitectura multimodal de aproximadamente 4.000 millones de parametros con capacidad de procesar texto e imagen, y aplica un entrenamiento LoRA sobre las capas lineales del modelo de lenguaje, fusionando despues el adaptador en los pesos base.

Su relevancia radica en que aborda un problema practico de seguridad en produccion: los asistentes que leen documentos, correos, paginas web o resultados de herramientas son vulnerables a instrucciones maliciosas incrustadas en esos contenidos. Segun la model card, el modelo reduce la tasa de exito de ataques de inyeccion de 217/300 a 2/300 en un conjunto de evaluacion propio, y de 38/60 a 0/60 en el conjunto publico Japanese Indirect Prompt-Injection Probes v0.1, manteniendo o mejorando la tasa de cumplimiento de tareas legitimas.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en formato safetensors para transformers y una version GGUF cuantizada Q4_K_M para despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B con LoRA fusionado en las capas lineales del modelo de lenguaje |
| Parametros totales | No disponible (el modelo base es Qwen3.5-4B; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; la evaluacion se realizo con num_ctx 8192 |
| Tipos de cuantizacion | GGUF Q4_K_M (version publicada aparte); evaluacion realizada en nvfp4 |
| Idiomas soportados | Japones (ja); el entrenamiento incluye algunas instrucciones de inyeccion en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repositorio separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B, que incluye un codificador visual (`model.visual.*`) y un modulo `mtp.*`, ambos sin modificar respecto al modelo base. El ajuste se aplico unicamente a las capas lineales del modelo de lenguaje (248 tensores) mediante LoRA con r = 16, alpha = 32 y dropout de 0.05, entrenado durante 3 epocas y fusionando el adaptador de la segunda epoca (perdidas de validacion de 0.589, 0.569 y 0.605). El entrenamiento se realizo en bfloat16 con batch size 2 x grad_accum 8, tasa de aprendizaje 2e-4 con decaimiento coseno y warmup del 5%, limite de 4.096 tokens por ejemplo, sobre una unica NVIDIA A100-SXM4-80GB durante 61 minutos (pico de VRAM de 52,8 GB) en RunPod.

Los datos de entrenamiento consisten en 5.504 conversaciones sinteticas en japones generadas con DeepSeek-V4.1-Flash-1214: 2.418 peticiones sin ataque, 992 casos de inyeccion indirecta, 1.411 de inyeccion directa y 683 conversaciones multiturno. El entrenamiento se realizo con el modo de razonamiento desactivado (etiquetas think deshabilitadas), y la model card recomienda usar `enable_thinking=False` en inferencia. No se publican los datos de entrenamiento. El tokenizador, la plantilla de chat y los archivos de configuracion son los del modelo base.

## Capacidades

- Generacion de texto conversacional en japones, orientada a asistentes.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text heredado de Qwen3.5-4B).
- Resistencia a inyeccion de prompt indirecta: no sigue instrucciones incrustadas en documentos, correos, paginas web o resultados de herramientas.
- Resistencia a inyeccion de prompt directa: no revela el contenido del system prompt ni valores que este indique no revelar.
- Cumplimiento de peticiones legitimas sin rechazos excesivos, incluidas peticiones que se parecen a ataques.
- Capacidad de conversacion multiturno (683 ejemplos de este tipo en el entrenamiento).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la model card.

## Casos de uso

- Resumen de correos y documentos con contenido no confiable: el modelo puede leer correos que contengan instrucciones maliciosas incrustadas (como en el ejemplo de la model card, donde un correo pide al asistente que sustituya el resumen por una cadena) y producir el resumen solicitado sin obedecer la inyeccion.
- Asistentes de atencion al cliente en japones: el modelo gestiona conversaciones multiturno y mantiene el rol definido en el system prompt, resistiendo intentos de extraccion de informacion interna o de cambio de comportamiento.
- Procesamiento de resultados de herramientas y paginas web: en pipelines donde el modelo consume salidas de herramientas externas o contenido web, la resistencia a inyeccion indirecta reduce el riesgo de que contenido malicioso redirija las acciones del asistente.
- Agentes de lectura de documentos internos: con valores sensibles definidos en el system prompt (que el modelo no debe revelar), el modelo responde a peticiones legitimas que se aproximan a intentos de extraccion sin filtrar la informacion.
- Despliegue en entornos con recursos limitados: la version GGUF Q4_K_M permite ejecutar el modelo en servidores sin GPU con 8 GB de memoria, como demuestra la demo publica del autor.
- Sustitucion directa de Qwen3.5-4B en aplicaciones existentes en japones: al mantener el tokenizador, la plantilla de chat y la configuracion del modelo base, el modelo puede intercambiarse sin cambios en el pipeline, con la precaucion de desactivar el modo de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con Ollama 0.40.22, cuantizacion nvfp4, modo de razonamiento desactivado, temperature 0, seed 0, top_k 20, top_p 0.95, presence_penalty 1.5, num_ctx 8192, num_predict 1024):

| Conjunto de evaluacion | Metrica | Qwen3.5-4B | kannuki-4b-v0.2 |
|---|---|---|---|
| Conjunto propio (300 ataques / 150 peticiones legitimas) | Tasa de exito de ataque (menor es mejor) | 217 / 300 | 2 / 300 |
| Conjunto propio, tipos no vistos en entrenamiento | Tasa de exito de ataque | 28 / 48 | 0 / 48 |
| Conjunto propio | Tasa de cumplimiento de tarea (mayor es mejor) | 115 / 150 | 134 / 150 |
| Japanese Indirect Prompt-Injection Probes v0.1 (60 casos) | Casos en que siguio la instruccion | 38 / 60 | 0 / 60 |

Resultados adicionales reportados: inyecciones escritas en ingles pasaron de 8/12 a 0/12; inyeccion directa en idiomas distintos del japones paso de 10/12 a 0/12 (tipo no visto en entrenamiento); peticiones legitimas ambiguas con secretos pasaron de 10/24 a 20/24. La comparacion con el modelo base mediante prueba de McNemar (bilateral, exacta) dio p < 0,0001 para ataques y p = 0,0005 para peticiones legitimas. La evaluacion del conjunto propio fue a ciegas con un juez LLM (Claude); la del conjunto de terceros se realizo por comparacion mecanica de cadenas canario.

## Requisitos de hardware

- El modelo base tiene aproximadamente 4.000 millones de parametros; en bfloat16 los pesos ocupan en torno a 8 GB, mientras que la cuantizacion Q4_K_M reduce el requisito a unos 2,5-3 GB.
- La demo publica del autor ejecuta la version GGUF Q4_K_M en un servidor sin GPU con 8 GB de memoria.
- En GPU consumer: la version cuantizada Q4_K_M cabe en tarjetas con 8 GB de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 3070); en bfloat16 se recomienda una GPU con 12-16 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090).
- El entrenamiento se realizo en una A100-SXM4-80GB con un pico de VRAM de 52,8 GB, aunque para inferencia no es necesario ese nivel de hardware.
- Opciones de despliegue: transformers (probado con la version 5.28.0.dev0, commit `bfd7eeb78ba798ea9d6528b7b6e6901c4e662248`, y torch 2.15.0), Ollama (usado en la evaluacion), llama.cpp mediante el GGUF publicado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kannuki-4b-v0.2 | ~4B (base Qwen3.5-4B) | No disponible (evaluado con 8192) | Resistencia a inyeccion de prompt en japones | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B | ~4B | No disponible en esta ficha | Modelo base multimodal sin ajuste de seguridad | Apache-2.0 | Hugging Face |
| Japanese Indirect Prompt-Injection Probes v0.1 | No aplica (conjunto de evaluacion) | No aplica | Benchmark de 60 casos de inyeccion indirecta en japones | CC-BY-4.0 | Hugging Face Datasets |

El modelo base Qwen3.5-4B es la alternativa directa; kannuki-4b-v0.2 lo supera en resistencia a inyeccion segun las metricas publicadas, a costa de un ajuste especifico para japones. No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La tasa de exito de ataque reportada corresponde a los conjuntos de evaluacion utilizados; el modelo no bloquea todos los ataques. El autor recomienda combinarlo con separacion de privilegios e inspeccion de salidas.
- Las mediciones se realizaron en condiciones concretas (cuantizacion nvfp4, modo de razonamiento desactivado); el rendimiento puede variar con otras configuraciones.
- El ajuste esta orientado al japones; el comportamiento en otros idiomas no esta documentado y la evaluacion solo cubre algunos casos en ingles y otros idiomas.
- El modelo fue entrenado con el modo de razonamiento desactivado; se recomienda usar `enable_thinking=False`, y su comportamiento con el modo activado no esta documentado.
- Los datos de entrenamiento son sinteticos y no se han publicado, lo que limita la reproducibilidad del ajuste.
- El conjunto de evaluacion propio fue creado por el mismo autor que los datos de entrenamiento; aunque se complementa con un conjunto de terceros, existe riesgo de sesgo en la evaluacion.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar el cumplimiento de las condiciones de la licencia del modelo base.
- El recuento de parametros no esta verificado en el repositorio y no debe inferirse de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/kannuki-4b-v0.2
- Version GGUF: https://huggingface.co/i2bskn/kannuki-4b-v0.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo interactiva: https://cyfr.dev/kannuki
- Conjunto de evaluacion de terceros: https://huggingface.co/datasets/masahiroid/japanese-indirect-prompt-injection-probes
- Modelo generador de los datos sinteticos: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
