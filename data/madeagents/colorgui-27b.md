# MadeAgents/ColorGUI-27B

## Resumen

ColorGUI-27B es un modelo de accion vision-lenguaje (vision-language action model) desarrollado por MadeAgents para automatizacion de interfaces graficas moviles (GUI) en dispositivos reales. Se obtiene mediante post-entrenamiento a partir de Qwen3.8-27B e interpreta capturas de pantalla de Android, razona sobre instrucciones del usuario e historial de interaccion, y genera acciones ejecutables con coordenadas y argumentos para tareas multi-paso.

El modelo esta disenado para interacciones de horizonte largo: mantiene el progreso de la tarea y las restricciones del usuario a traves de distintas pantallas y aplicaciones, detecta acciones erroneas o ineficaces y se recupera de errores. Su entrenamiento combina RL offline a nivel de decision con mas de 150.000 muestras curadas y RL online sobre dispositivos reales con aproximadamente 1.500 tareas verificables en 27 aplicaciones y 12 aplicaciones mock.

Con 27.356.728.560 parametros y licencia Apache 2.0, es relevante ahora porque los agentes GUI moviles en produccion requieren modelos capaces de operar directamente sobre pantallas reales con recuperacion de errores, no solo de describir imagenes. El modelo reporta una tasa de exito del 76,70% en el benchmark interno de MadeAgents con su harness, por encima de los modelos comparados en ese mismo setup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language, derivada de Qwen3.8-27B (tag `qwen3_5` en el Hub); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible en metadatos; los ejemplos de la model card incluyen instrucciones en chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 54,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que es un modelo vision-lenguaje para accion GUI post-entrenado desde Qwen3.8-27B. El tag `qwen3_5` del Hub sugiere una base de la familia Qwen3.5, pero no se publican capas, atencion, tipo de vision encoder ni dimensiones del modelo.

El post-entrenamiento consta de dos fases. Primero, RL offline a nivel de decision directamente desde el backbone, con mas de 150.000 muestras curadas que cubren pasos correctos verificados, correcciones localizadas de fallos y recuperacion a partir de historiales erroneos; las senales de recompensa son reglas y juicios semanticos por grupos, sin ejecucion adicional de la aplicacion. Despues, RL online en dispositivos reales con rollouts completos sobre aproximadamente 1.500 tareas verificables en 27 aplicaciones reales y 12 aplicaciones mock con trazas, con retroalimentacion basada en resultado que mejora conjuntamente la generacion de acciones y la compresion de memoria. Los datos de post-entrenamiento se recogieron de mas de 100 aplicaciones reales en mas de 20 dispositivos Android fisicos, con filtrado automatico de trayectorias y anotacion humana dirigida.

## Capacidades

- GUI grounding y generacion de acciones: identifica elementos de interfaz movil y produce acciones con coordenadas de pantalla y argumentos adecuados.
- Interaccion de horizonte largo: mantiene el progreso de la tarea y las restricciones del usuario a traves de multiples pantallas y aplicaciones.
- Reflexion y recuperacion de errores: detecta acciones incorrectas o ineficaces y adapta las decisiones siguientes a la interfaz observada.
- Finalizacion de tareas e interaccion con el usuario: decide cuando detenerse, devolver una respuesta o solicitar informacion adicional o intervencion manual.
- Compresion de memoria: el RL online optimiza conjuntamente la generacion de acciones y la compresion de memoria del historial.
- Entrada multimodal: interpreta capturas de pantalla como entrada junto con instrucciones en lenguaje natural.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles de forma explicita; los casos de ejemplo muestran instrucciones en chino e ingles.

## Casos de uso

- Automatizacion de tareas en Android real: el modelo recibe capturas de pantalla y una instruccion en lenguaje natural y emite acciones ejecutables (toques, entradas de texto, navegacion) sobre la interfaz. Es adecuado porque fue post-entrenado con RL online sobre dispositivos fisicos y aplicaciones reales, no solo sobre entornos simulados.
- Agentes de comparacion de precios y compras: en el ejemplo de la model card, el modelo ordena supermercados por distancia en Ele.me y visita tres tiendas para comparar precios de huevos. La capacidad de mantener el progreso entre pantallas y aplicaciones lo hace util para flujos de comparacion multi-app.
- Consulta de estado de cuentas y membresias: en el ejemplo de Ctrip, el modelo navega al centro de membresia y a la pantalla de puntos para responder el nivel actual y los puntos que faltan para el siguiente. Sirve para tareas de consulta que requieren localizar datos dentro de una app.
- Recuperacion de errores en flujos de automatizacion: cuando una accion falla o no produce el efecto esperado, el modelo reflexiona sobre la captura resultante y adapta la siguiente accion. Es util en pipelines de automatizacion donde la interfaz cambia con frecuencia.
- Orquestacion de tareas multi-aplicacion: el benchmark interno incluye mas de 100 tareas cross-app, lo que respalda su uso en flujos que cruzan varias aplicaciones (por ejemplo, copiar datos de una app a otra).
- Agentes con intervencion humana: el modelo decide cuando pedir informacion adicional o intervencion manual, lo que permite integrarlo en asistentes donde ciertas acciones requieren confirmacion del usuario.
- Evaluacion y desarrollo de agentes GUI: el modelo y su harness (ColorGUI Harness) se pueden usar como referencia para medir politicas de agentes moviles en tareas verificables.

## Benchmarks y rendimiento

La model card reporta resultados en un benchmark interno de 1.000 tareas escritas manualmente en mas de 80 aplicaciones, con mas de 100 tareas cross-app, evaluadas con humanos en dispositivos Android reales. Las metricas son tasa de exito (Success Rate), eficiencia (Efficiency) y completitud (Completion).

| Setup | Modelo | Success Rate | Efficiency | Completion |
|---|---|---:|---:|---:|
| Basic setup | Qwen3.8-Max | 33,30% | **0,808** | 0,580 |
| Basic setup | Kimi-K3.1-Pro | 59,10% | 0,662 | 0,834 |
| Basic setup | Seed-2.0-pro-260215 | 66,90% | 0,765 | 0,789 |
| Basic setup | Seed-2.1-pro-260628 | 73,50% | 0,715 | 0,841 |
| Basic setup | Seed-2.1-pro-260915 | 69,70% | 0,675 | 0,835 |
| ColorGUI Harness | Qwen3.8-27B | 50,90% | 0,759 | 0,695 |
| ColorGUI Harness | Qwen3.8-Max | 69,40% | 0,773 | 0,810 |
| ColorGUI Harness | ColorGUI-4B | 60,80% | 0,792 | 0,763 |
| ColorGUI Harness | ColorGUI-27B | **76,70%** | 0,784 | **0,880** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados anteriores corresponden al benchmark interno del autor y no son directamente comparables con benchmarks publicos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 27.356.728.560 parametros en safetensors (54,7 GB de repo), una carga en precision completa requiere del orden de 55 GB de VRAM, pero no se documentan cuantizaciones ni requisitos oficiales.
- GPU recomendadas: no disponibles. Por tamano de pesos, cabria esperar el uso de GPU de centro de datos (A100 80 GB, H100) para precision completa, pero el autor no lo especifica.
- Cabe en GPU consumer: no disponible. No se publican variantes cuantizadas (GGUF, AWQ, GPTQ) que permitan estimarlo.
- Opciones de despliegue: no disponibles. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros motores en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Success Rate (benchmark interno, harness) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColorGUI-27B | 27.356.728.560 | no disponible | 76,70% | Apache 2.0 | Hugging Face (MadeAgents/ColorGUI-27B) |
| ColorGUI-4B | no disponible | no disponible | 60,80% | no disponible | Coleccion MadeAgents/colorgui en Hugging Face |
| Qwen3.8-27B | 27B (backbone) | no disponible | 50,90% | no disponible en esta ficha | Hugging Face (Qwen/Qwen3.8-27B) |
| Qwen3.8-Max | no disponible | no disponible | 69,40% | no disponible | no disponible en esta ficha |
| Kimi-K3.1-Pro | no disponible | no disponible | 59,10% (basic setup) | no disponible | no disponible en esta ficha |

La comparativa se limita al benchmark interno del autor: ColorGUI-27B supera a su backbone Qwen3.8-27B en 25,8 puntos de tasa de exito bajo el mismo harness y a Qwen3.8-Max en 7,3 puntos. No hay datos de benchmarks publicos independientes para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica. En tareas GUI, el modelo puede generar coordenadas o acciones incorrectas; la model card incluye recuperacion de errores como capacidad, pero no reporta tasas de fallo por tipo.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y los idiomas soportados no se detallan; los ejemplos estan en chino e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del backbone Qwen3.8-27B en esta ficha; conviene revisar la licencia de la base.
- Caveats para produccion: los resultados son de un benchmark interno del autor con su propio harness (ColorGUI Harness), no de evaluaciones independientes; el modelo esta especializado en GUI movil Android y no se documentan capacidades generales de texto, codigo o matematicas. El numero de descargas (7) y likes (1) indica un modelo muy reciente y poco adoptado, con poca validacion externa.
- Dependencia del harness: la tasa de exito de 76,70% se obtiene con el ColorGUI Harness; con un setup basico no se reportan resultados de ColorGUI-27B, por lo que el rendimiento fuera de ese entorno es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/MadeAgents/ColorGUI-27B
- GitHub: https://github.com/MadeAgents/ColorGUI
- Coleccion de modelos: https://huggingface.co/collections/MadeAgents/colorgui
- Backbone Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Technical report (arXiv): https://arxiv.org/abs/2612.18323
