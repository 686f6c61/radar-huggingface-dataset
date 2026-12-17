# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-GGUF es un repositorio de cuantizacion en formato GGUF publicado por el usuario 1bit-MONSTER, que re-aloja sin modificar los ficheros generados por bartowski a partir del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. El modelo base es un destilado de razonamiento de DeepSeek-R1 sobre la arquitectura Qwen2.5 de 1.5B, con 1.777.088.000 parametros en pesos completos y licencia MIT. La relevancia de este repo concreto no radica en una mejora tecnica, sino en que incluye mediciones de rendimiento y de fidelidad de la cuantizacion Q4_K_M sobre hardware Strix Halo (AMD Ryzen AI Max+ 395) con el motor propio del autor, 1bit engine.

El unico fichero publicado es `DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf`, y el propio autor advierte de que esa cuantizacion queda por debajo de su umbral de calidad: mide 87,3 % de coincidencia en top-1 y una KLD media de 0,0446 frente al fichero f16 de referencia de bartowski, cuando su criterio para anunciar una cuantizacion es del 95 %. Para uso en produccion recomienda explicitamente un GGUF Q8_0 o superior del mismo modelo.

El contexto de uso es, por tanto, inferencia local de razonamiento en equipos con GPU integrada o consumer, donde el tamano de 1.1 GB del repo permite cargar el modelo con facilidad, a costa de una perdida de fidelidad medible frente a cuantizaciones mas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5 (modelo base: DeepSeek-R1-Distill-Qwen-1.5B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.777.088.000 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado en este repo); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | No disponibles |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-Distill-Qwen-1.5B es un destilado de razonamiento: se parte de la familia Qwen2.5 de 1.5B parametros y se afina con trazas de razonamiento generadas por DeepSeek-R1, de modo que el modelo produce cadenas de pensamiento antes de la respuesta final, delimitadas con etiquetas think. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO sobre el destilado.

Este repositorio no entrena ni modifica el modelo: re-aloja los bytes de bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF en la revision `9cc28b17e86fa2415fcb070f8ee5ec27c965aa61`, sin reconvertir ni recuantizar. La unica aportacion tecnica es la medicion de calidad de la cuantizacion (perplejidad y divergencia KL con `llama-perplexity --kl-divergence`, 8 ventanas de 512 tokens sobre wikitext-2, en CPU) y las pruebas de rendimiento con llama.cpp sobre Strix Halo.

## Capacidades

- Generacion de texto con modo de razonamiento explicito: el modelo emite una cadena de pensamiento antes de la respuesta, usando etiquetas think.
- Razonamiento multi-paso y resolucion de problemas de matematicas y logica, herencia directa del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y explicaciones tecnicas, limitada por el tamano de 1.5B parametros.
- Conversacion multi-turno (etiqueta `conversational` en el repo).
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponibles; el modelo es exclusivamente de texto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en equipos con GPU integrada: el fichero Q4_K_M ocupa aproximadamente 1 GB y se ejecuta con llama.cpp o el motor 1bit sobre Strix Halo a 176 tok/s de generacion, lo que permite prototipar cadenas de razonamiento sin depender de la nube.
- Asistente de resolucion de problemas matematicos en escritorio: el modelo produce trazas de razonamiento paso a paso utiles para explicar resultados, adecuado en entornos educativos donde no se quiere enviar datos a un servicio externo.
- Generacion de codigo en editores locales: con 1.5B parametros y decodificacion rapida, sirve para autocompletado y explicaciones de fragmentos cortos integrado en plugins que hablan con un servidor llama.cpp local.
- Clasificacion y extraccion de informacion con justificacion: el modo de razonamiento permite obtener la traza que lleva a una etiqueta, util para auditar decisiones en pipelines de datos.
- Evaluacion comparativa de cuantizaciones: este repo incluye metricas de KLD y top-1 frente a f16, por lo que es un punto de partida practico para medir el impacto de Q4_K_M en tareas de razonamiento antes de decidir el nivel de cuantizacion en produccion.
- Prototipado de agentes con razonamiento multi-paso en entornos de recursos limitados: el modelo puede encadenar pasos intermedios, aunque la ausencia de datos sobre tool calling obliga a validar esa integracion antes de usarla.
- Servicio de chat ligero en Raspberry Pi o mini-PC con CPU: al ser GGUF Q4_K_M de 1 GB, es viable con llama.cpp en CPU, con latencias mayores que en GPU pero sin requisitos de VRAM dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas proporcionadas son de fidelidad de cuantizacion y de velocidad de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 frente a f16 | 87,3 % | Q4_K_M vs f16 de bartowski @9cc28b17, 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD media frente a f16 | 0,0446 | Misma medicion con `llama-perplexity --kl-divergence` |
| Umbral de calidad del autor | 95 % top-1 | El fichero Q4_K_M no lo alcanza |
| pp512 (prefill) | 7.032 ± 90 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| tg128 (generacion) | 176 ± 0,7 tok/s | Mismo entorno, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (Vulkan, backend retirado) | 1.643 tok/s | Medicion anterior de 2026-09 |
| tg128 (Vulkan, backend retirado) | 86,7 tok/s | Medicion anterior de 2026-09 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el fichero Q4_K_M (el repo completo ocupa 1.1 GB); con Q8_0 o f16 el requisito sube a unos 2-3 GB.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) usando el backend HRX de su motor; cualquier GPU consumer con 2 GB o mas de VRAM puede ejecutar la cuantizacion Q4_K_M.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp (ruta GGUF), el motor 1bit engine del autor (`1bit serve -m DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf --device hrx`), y en general cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: 7.032 tok/s de prefill y 176 tok/s de generacion en Strix Halo con el backend HRX; 1.643 tok/s y 86,7 tok/s respectivamente con el antiguo backend Vulkan. No hay datos para CPU ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF (Q4_K_M) | 1.777.088.000 | No disponible | 87,3 % top-1 y KLD 0,0446 vs f16; 176 tok/s en Strix Halo | MIT | Hugging Face, 516 descargas |
| bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF | 1.777.088.000 | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face (origen de los bytes re-alojados) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.777.088.000 | No disponible | No disponible en la informacion proporcionada | MIT | Hugging Face (modelo base en safetensors) |

La comparativa se limita a las tres variantes del mismo modelo base presentes en la informacion; no se proporcionan datos de modelos alternativos de otros autores ni de otras familias.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: Q4_K_M mide 87,3 % de coincidencia top-1 frente al 95 % que el autor exige; recomienda usar Q8_0 o superior para calidad.
- Riesgo de alucinacion: inherente a un modelo de 1.5B parametros destilado para razonamiento; las trazas de pensamiento no garantizan correccion factual.
- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo base hereda los sesgos de los datos de entrenamiento de Qwen2.5 y DeepSeek-R1, no detallados aqui.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, por lo que deben verificarse en la model card del modelo base antes de usarlo en produccion.
- Restricciones de licencia: licencia MIT heredada del modelo base, permisiva para uso comercial; debe conservarse la atribucion a deepseek-ai y a bartowski.
- Caveat de produccion: el repositorio es un espejo sin modificaciones de los bytes de bartowski; no hay garantia de mantenimiento ni de actualizaciones, y las mediciones de rendimiento corresponden a un unico entorno (Strix Halo con el motor 1bit), por lo que no son extrapolables a otras GPU o runtimes.
- Soporte de tool calling y function calling no confirmado en la informacion disponible; validar antes de integrarlo en pipelines de agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
