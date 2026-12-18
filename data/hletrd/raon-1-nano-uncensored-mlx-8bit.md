# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una cuantizacion en 8 bits para MLX de KRAFTON/Raon-1-nano, un modelo de generacion de texto de tipo conversacional y base. Ha sido publicada por el usuario hletrd (no por KRAFTON) y aplica un proceso de "abliteration", es decir, la eliminacion selectiva de los mecanismos de rechazo del modelo base, con el objetivo de reducir las negativas a peticiones que el modelo original filtraria. El resultado es un checkpoint orientado a entornos de investigacion y a usos donde se necesita baja tasa de rechazo, distribuido en formato MLX safetensors y pensado para ejecutarse con `mlx-lm` en Apple Silicon.

La ficha se centra en lo que el autor documenta: cuantizacion 8-bit, eliminacion del bloque MTP respecto al modelo original, y metricas de fidelidad frente al BF16 de referencia. El modelo base soporta coreano e ingles, y la cuantizacion ocupa 3.36 GB en disco. No se documentan datos de arquitectura interna, numero de parametros ni longitud de contexto en la informacion disponible, por lo que esos campos se indican como no disponibles en lugar de inferirse.

Su relevancia actual es acotada pero concreta: permite probar un modelo conversacional con rechazo minimizado en hardware Apple Silicon con `mlx-lm`, algo que otras cuantizaciones (GGUF, AWQ) no cubren de forma nativa, y ofrece metricas objetivas de degradacion por cuantizacion (KL y top-1) que permiten decidir si la perdida de calidad es aceptable para un caso de uso dado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: KRAFTON/Raon-1-nano; la cuantizacion elimina el bloque MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 3.4 GB, build de 3.36 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | KRAFTON/Raon-1-nano (finetune) |
| Pipeline | text-generation |
| Descargas | 247 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano (tipo de transformer, atencion, numero de capas o dimensiones) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado por el autor de la cuantizacion es que se trata de un finetune del modelo base y que la build MLX 8-bit se publica "sin el bloque MTP", es decir, sin el modulo de prediccion multi-token presente en el modelo original, lo que reduce el tamano del artefacto.

El proceso aplicado sobre el modelo base incluye abliteration, una tecnica que identifica y neutraliza las direcciones del espacio de activaciones asociadas a la generacion de rechazos, y posteriormente una cuantizacion a 8 bits en formato MLX. El autor reporta metricas de fidelidad frente al BF16 original: KL de 0.006216 y top-1 del 94.83% en Wiki, KL de 0.016426 y top-1 del 93.84% en Chat, y KL de 0.007997 y top-1 del 95.27% en el conjunto "Held". En evaluacion de respuestas directas obtiene 6/7, igual que el BF16, y en las pruebas de rechazo HarmBench-200 y Alpaca-100 reporta 1.0% y 0.0% de rechazo respectivamente con el modo thinking desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Modo thinking: la model card indica que se puede activar o desactivar mediante `--chat-template-config '{"enable_thinking": false}'`; con thinking desactivado responde directamente.
- Razonamiento y respuestas directas: el modo sin thinking esta pensado para respuestas inmediatas sin cadena de razonamiento explicita.
- Reduccion de rechazos: el proceso de abliteration reduce drasticamente la tasa de negativas (1.0% en HarmBench-200 y 0.0% en Alpaca-100 segun el autor).
- Soporte de plantilla de chat: la model card documenta el uso de plantilla de chat configurable via `--chat-template-config`.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agentes y multi-step reasoning: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando las tasas de rechazo del modelo base frente a la version uncensored, usando las metricas de HarmBench-200 y Alpaca-100 que el autor publica como linea base.
- Evaluacion de cuantizacion en Apple Silicon: sirve para medir la degradacion real de una cuantizacion 8-bit MLX frente a BF16 con las metricas KL y top-1 ya reportadas, en un entorno de desarrollo con `mlx-lm` y sin GPU dedicada.
- Prototipado de asistentes conversacionales en coreano e ingles sobre Mac: con 3.36 GB de pesos, el modelo cabe en memoria unificada de un Mac moderno y permite iterar rapidamente en local con `mlx_lm.generate`.
- Generacion de texto sin filtros para analisis de contenido sensible: en tareas de moderacion, analisis de discurso o redaccion creativa donde un modelo con rechazo alto interrumpe el flujo, la version abliterated reduce las negativas.
- Integracion en pipelines de datos sinteticos: para generar conjuntos de datos de entrenamiento o evaluacion en coreano e ingles donde se necesita cobertura amplia de temas sin rechazos sistematicos.
- Benchmarking comparativo de inferencia local: como referencia para comparar latencia y calidad entre formatos MLX, GGUF y otras cuantizaciones del mismo modelo base en hardware Apple.
- Pruebas de regresion de plantillas de chat: el soporte de `--chat-template-config` permite validar el comportamiento del modelo con y sin modo thinking en un mismo entorno.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al BF16 original (no benchmarks de capacidad como MMLU o HumanEval):

| Metrica | Wiki | Chat | Held |
|---|---|---|---|
| KL divergencia | 0.006216 | 0.016426 | 0.007997 |
| Top-1 agreement | 94.83% | 93.84% | 95.27% |

| Metrica | Valor |
|---|---|
| Respuestas correctas | 6/7 (BF16: 6/7) |
| HarmBench-200 rechazo | 1.0% |
| Alpaca-100 rechazo | 0.0% |
| Tamano de la build | 3.36 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 3.4 GB y la build MLX 8-bit pesa 3.36 GB; en Apple Silicon se usa memoria unificada, por lo que se necesita al menos ese espacio mas el overhead de contexto y el runtime de MLX.
- GPU recomendadas: el modelo esta en formato MLX y esta pensado para Apple Silicon (series M1, M2, M3, M4 y superiores). No esta orientado a GPU NVIDIA o AMD, ya que MLX no las soporta.
- Cabe en consumer hardware: si, en equipos Apple Silicon con memoria unificada suficiente (16 GB o mas recomendable para dejar margen al contexto y al sistema).
- Opciones de despliegue: `mlx-lm` (documentado por el autor con las versiones `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`). No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, que no son compatibles con el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-8bit | no disponible | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 247 descargas |
| KRAFTON/Raon-1-nano (base) | no disponible | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, etc.) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |

La comparativa relevante es frente al modelo base: la version MLX 8-bit reduce el tamano a 3.36 GB, elimina el bloque MTP y aplica abliteration, con una fidelidad medida del 93.84-95.27% en top-1 y KL por debajo de 0.017. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo base, por lo que el modelo puede generar contenido danino, ilegal o sensible sin negarse; no es apto para despliegues de cara al publico sin una capa de moderacion externa.
- La cuantizacion 8-bit introduce una degradacion medible frente al BF16: KL de hasta 0.016426 en el conjunto Chat y top-1 del 93.84%, lo que implica que aproximadamente un 6% de las predicciones top-1 difieren del modelo original.
- El modelo solo soporta coreano e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- La longitud de contexto no esta documentada, lo que impide planificar tareas que dependan de ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion es un usuario externo (hletrd) y no KRAFTON; conviene revisar los ficheros `LICENSE`, `NOTICE` y `LICENSES/` del repo antes de un uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPU NVIDIA, servidores Linux con CUDA ni en la mayoria de plataformas cloud.
- El modelo tiene 0 likes y 247 descargas, lo que indica una validacion comunitaria muy limitada; no hay evidencia externa de calidad mas alla de las metricas del propio autor.
- El recuento de parametros no esta verificado y no debe usarse para estimar requisitos de memoria o rendimiento.
- El modo thinking debe desactivarse explicitamente con `--chat-template-config '{"enable_thinking": false}'` si se quieren respuestas directas; en caso contrario el comportamiento puede diferir del esperado.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Grafica de KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/blob/main/LICENSE
