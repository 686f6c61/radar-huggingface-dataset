# MadeAgents/ColorGUI-4B

## Resumen

ColorGUI-4B es un modelo vision-language de accion (VLA) orientado a la automatizacion de interfaces graficas moviles en dispositivos reales, desarrollado por MadeAgents. Se obtiene mediante post-entrenamiento a partir de Qwen3.5-4B y su proposito es interpretar capturas de pantalla de movil, razonar sobre la instruccion del usuario y el historial de interaccion, y emitir acciones GUI ejecutables (coordenadas y argumentos) en tareas de varios pasos.

El modelo destaca por su enfoque en interaccion de largo horizonte, reflexion y recuperacion de errores, y gestion del fin de tarea o solicitud de intervencion humana. Su pipeline de post-entrenamiento combina cold-start SFT con RL offline a nivel de decision sobre mas de 150.000 muestras curadas, recolectadas en mas de 100 aplicaciones reales y mas de 20 dispositivos Android fisicos.

Es relevante porque demuestra que un modelo de ~5.170 millones de parametros totales puede competir con modelos mucho mayores en tareas de automatizacion movil cuando se le acompana de un harness adecuado, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language action model basado en Qwen3.5-4B (transformer multimodal) |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ColorGUI-4B parte de Qwen3.5-4B, un modelo vision-language de ~5,17 mil millones de parametros, y se somete a un post-entrenamiento en dos fases. La primera es un cold-start SFT con demostraciones curadas que establece las capacidades basicas de interaccion GUI y los protocolos de uso de herramientas. La segunda es un RL offline a nivel de decision sobre mas de 150.000 muestras, donde senales basadas en reglas y juicios semanticos por grupos distinguen la calidad de respuestas candidatas sin necesidad de ejecutar la aplicacion.

Los datos de post-entrenamiento provienen de trayectorias de interaccion recogidas en mas de 100 aplicaciones reales sobre mas de 20 dispositivos Android fisicos. El pipeline incluye filtrado automatico de trayectorias, anotacion humana dirigida y curacion de datos a nivel de decision para cubrir grounding de UI, seleccion de acciones, recuperacion de errores, terminacion y solicitud de intervencion al usuario. Las muestras incluyen pasos correctos verificados, correcciones localizadas de fallos y recuperacion a partir de historiales erroneos.

## Capacidades

- Grounding de interfaz grafica: interpreta capturas de pantalla moviles y localiza elementos con coordenadas de pantalla.
- Generacion de acciones GUI ejecutables con coordenadas y argumentos adecuados.
- Razonamiento multimodal: combina la instruccion del usuario, el estado visual de la pantalla y el historial de interaccion.
- Interaccion de largo horizonte: mantiene el progreso de la tarea y las restricciones del usuario a lo largo de multiples pantallas y aplicaciones.
- Reflexion y recuperacion de errores: detecta acciones incorrectas o ineficaces y adapta las decisiones posteriores.
- Gestion del fin de tarea: decide cuando detenerse, devolver una respuesta o pedir informacion adicional o intervencion manual.
- Soporte de tool calling y protocolos de uso de herramientas (establecido en la fase de cold-start SFT).
- Capacidades multilingues: no disponibles en los metadatos; los casos de ejemplo de la model card incluyen instrucciones en chino.

## Casos de uso

- Automatizacion de tareas moviles de varios pasos: el modelo recibe capturas de pantalla sucesivas y emite acciones para completar flujos como consultar el estado de una membresia en una app o comparar precios entre tiendas, manteniendo el progreso entre pantallas.
- Agentes GUI para pruebas de aplicaciones: puede ejecutar recorridos sobre apps Android reales para validar flujos de usuario, detectar regresiones de interfaz y registrar trayectorias de interaccion.
- Asistentes personales en movil: interpreta instrucciones en lenguaje natural y las traduce en secuencias de toques, desplazamientos y entradas de texto sobre la interfaz.
- Recuperacion de errores en flujos automatizados: cuando una accion no produce el efecto esperado, el modelo reflexiona sobre la pantalla observada y corrige la siguiente decision, lo que reduce la necesidad de reiniciar la tarea.
- Comparacion y extraccion de informacion entre aplicaciones: tareas cross-app que requieren abrir varias apps, buscar datos y sintetizar una respuesta, como comparar precios de productos en distintas tiendas.
- Automatizacion de back-office movil: ejecucion de tareas repetitivas en apps empresariales (formularios, consultas, envios) con capacidad de solicitar intervencion humana cuando el modelo detecta que no puede continuar.
- Investigacion en agentes GUI: base para experimentos de RL offline a nivel de decision y para evaluar tecnicas de harness y co-evolucion modelo-harness.

## Benchmarks y rendimiento

La model card reporta resultados en un benchmark interno con 1.000 tareas escritas manualmente sobre mas de 80 aplicaciones (mas de 100 tareas cross-app), evaluadas por humanos en dispositivos Android reales.

| Configuracion | Modelo | Success Rate | Efficiency | Completion |
|---|---|---:|---:|---:|
| Basic setup | Qwen3.8-Max | 33,30% | 0,808 | 0,580 |
| Basic setup | Kimi-K3.1-Pro | 59,10% | 0,662 | 0,834 |
| Basic setup | Seed-2.0-pro-260215 | 66,90% | 0,765 | 0,789 |
| Basic setup | Seed-2.1-pro-260628 | 73,50% | 0,715 | 0,841 |
| Basic setup | Seed-2.1-pro-260915 | 69,70% | 0,675 | 0,835 |
| ColorGUI Harness | Qwen3.8-27B | 50,90% | 0,759 | 0,695 |
| ColorGUI Harness | Qwen3.8-Max | 69,40% | 0,773 | 0,810 |
| ColorGUI Harness | ColorGUI-4B | 60,80% | 0,792 | 0,763 |
| ColorGUI Harness | ColorGUI-27B | 76,70% | 0,784 | 0,880 |

Success Rate mide el exito end-to-end de la tarea, Completion los hitos alcanzados sobre todas las tareas y Efficiency la eficiencia de ejecucion en tareas exitosas. Valores mas altos son mejores. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (~5,17 mil millones de parametros), en FP16 rondaria los 10-11 GB de pesos, y en cuantizacion de 8 bits aproximadamente 5-6 GB; estos valores son estimaciones genericas y no cifras publicadas por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090) en cuantizacion, y en GPUs de datacenter (A100, H100) en precision completa.
- Cabe en consumer GPU: previsiblemente si en cuantizacion, aunque no hay datos oficiales.
- Opciones de despliegue: no disponible. El formato de pesos es safetensors, compatible con frameworks de inferencia de transformers; no se mencionan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Success Rate (ColorGUI Harness) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColorGUI-4B | ~5,17 mil millones | no disponible | 60,80% | Apache 2.0 | Hugging Face (MadeAgents) |
| ColorGUI-27B | no disponible | no disponible | 76,70% | no disponible | Coleccion MadeAgents en Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 50,90% | no disponible | no disponible |
| Qwen3.8-Max | no disponible | no disponible | 69,40% | no disponible | no disponible |

ColorGUI-4B supera a Qwen3.8-27B en el mismo harness (60,80% frente a 50,90%) pese a tener un tamano mucho menor, y queda por debajo de su hermano ColorGUI-27B (76,70%). No se dispone de datos de contexto ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al tratarse de un modelo de accion GUI, los errores se manifiestan como acciones incorrectas o interpretaciones erroneas de la pantalla, por lo que requiere evaluacion en dispositivo real.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en los metadatos; los ejemplos de la model card estan en chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5-4B y de los datos de post-entrenamiento.
- Caveat de produccion: los resultados reportados dependen del ColorGUI Harness; el rendimiento fuera de ese harness no esta documentado. El modelo esta disenado para entornos Android reales y su comportamiento en otros dominios GUI (escritorio, web) no esta verificado.
- El repositorio tiene un tamano de 31,1 GB, lo que sugiere pesos en precision alta y puede requerir espacio y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/MadeAgents/ColorGUI-4B
- GitHub: https://github.com/MadeAgents/ColorGUI
- Coleccion de modelos: https://huggingface.co/collections/MadeAgents/colorgui
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Technical report (arXiv): https://arxiv.org/abs/2612.18323
