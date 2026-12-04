# microsoft/Sico-GUI-4B

## Resumen

Sico-GUI-4B es un agente de interfaz grafica (GUI agent) multimodal especializado en Android, desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Se trata de un ajuste fino de Qwen3.5-4B sobre siete rondas de un proceso de co-evolucion datos-modelo, una metodologia de bucle cerrado en la que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion.

Con 4.000 millones de parametros y una longitud de contexto de 262.144 tokens, el modelo se posiciona como la variante intermedia de una familia que incluye tambien los tamanos 0.8B, 2B y 9B. Su relevancia radica en que demuestra que un modelo de tamano contenido, entrenado con datos sintetizados a partir de trayectorias reales, puede superar ampliamente a su base en tareas de automatizacion movil: alcanza un 54,3 % de exito en AndroidWorld frente al 37,4 % de Qwen3.5-4B sin ajustar.

La licencia MIT y su integracion con vLLM lo hacen directamente desplegable en produccion para escenarios de automatizacion de dispositivos Android, testing de aplicaciones y asistentes moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers/vLLM) |

## Arquitectura y entrenamiento

Sico-GUI-4B es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. La salida se estructura en un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo parte de Qwen3.5-4B y se ajusta durante siete rondas de co-evolucion datos-modelo, un proceso en el que cada ronda acopla dos dinamicas: por un lado, un modelo mas fuerte explora el entorno y produce trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; por otro, ese grafo actualizado genera tareas de correccion y cobertura, ademas de datos sinteticos de capacidad para la siguiente ronda.

El entrenamiento se realizo entre octubre y noviembre de 2026 con un coste computacional de 6 a 8 GPU NVIDIA H20 durante 3,4 dias en total a lo largo de las siete rondas. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el propio bucle de co-evolucion: cada iteracion del modelo genera datos que alimentan la siguiente, de modo que el modelo y el corpus de entrenamiento mejoran de forma conjunta.

## Capacidades

- Automatizacion de interfaz Android: interpreta capturas de pantalla y emite acciones estructuradas (click con coordenadas, escritura de texto, desplazamiento, navegacion y respuesta).
- Razonamiento multi-paso: genera un bloque de razonamiento y un resumen de cada paso antes de la accion, lo que permite encadenar decisiones con contexto acumulado.
- Llamada a herramientas estructurada: produce acciones JSON dentro de etiquetas XML de tool call, con `action_type` y `coordinate` entre otros campos.
- Comprension visual de interfaces: procesa imagenes de pantalla como entrada multimodal junto al texto de la tarea.
- Memoria de historial: incorpora resumenes de pasos anteriores para mantener coherencia en tareas largas.
- Modo thinking: el chat template admite `enable_thinking`, activable mediante `--default-chat-template-kwargs`.
- Multilingue: limitado a ingles segun la model card.
- Integracion con endpoints compatibles con OpenAI a traves de vLLM.

## Casos de uso

- Automatizacion de tareas en dispositivos Android: el modelo puede encadenar acciones sobre la interfaz (activar Wi-Fi, navegar por menus, rellenar formularios) observando capturas de pantalla y emitiendo comandos estructurados, lo que permite construir asistentes que operan el telefono sin intervencion humana.
- Testing automatizado de aplicaciones moviles: integrado en pipelines de CI/CD, puede recorrer flujos de usuario de extremo a extremo sobre emuladores Android, validando que las pantallas y acciones responden segun lo esperado gracias a su capacidad de razonar sobre cada paso.
- Asistentes de accesibilidad: usuarios con dificultades motoras pueden delegar secuencias de acciones complejas (configurar ajustes, enviar mensajes, gestionar notificaciones) describiendo la tarea en lenguaje natural.
- Automatizacion de tareas repetitivas de back-office en movil: por ejemplo, registrar datos en aplicaciones empresariales o actualizar estados en herramientas internas, aprovechando el contexto de 262.144 tokens para mantener el historial de una sesion larga.
- Generacion de trayectorias sinteticas para entrenamiento: el propio modelo puede desplegarse para explorar aplicaciones y producir datos de interaccion que alimenten nuevas rondas de ajuste, siguiendo el paradigma de co-evolucion datos-modelo del proyecto Sico.
- Investigacion en agentes GUI: sirve como linea base reproducible (licencia MIT, checkpoints publicos) para comparar estrategias de razonamiento, prompting y arquitecturas de agente en el benchmark AndroidWorld.
- Prototipado de agentes de computer-use en movil: equipos que necesiten validar rapidamente un flujo de automatizacion pueden servirlo con vLLM y un endpoint compatible con OpenAI sin reentrenar.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Las puntuaciones de Sico-GUI son la media de tres ejecuciones del checkpoint final; las de Base, la media de tres ejecuciones.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; en bf16 un modelo de 4B requiere aproximadamente 8 GB solo para pesos, mas el coste de las imagenes y la cache KV, por lo que se recomienda una GPU con al menos 16-24 GB para contexto largo.
- GPU recomendadas: el entrenamiento uso 6-8 NVIDIA H20; para inferencia se puede emplear A100, H100 o GPUs consumer de gama alta con memoria suficiente.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB o mas (por ejemplo RTX 4090, RTX 4080) en bf16 con contexto moderado; no confirmado en la informacion disponible.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion validada por el autor); el modelo se sirve con `vllm serve` y expone un endpoint compatible con OpenAI. No se confirma soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de despliegue: el autor recomienda usar la plantilla de system prompt del harness de Sico con `scale_factor=1000` y limitar las entradas multimodales por prompt (`--limit-mm-per-prompt '{"image": 5, "video": 1}'`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B | 4B | 262.144 | 54,3 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 37,4 % | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros agentes GUI de terceros (por ejemplo, modelos especializados de otros laboratorios) en AndroidWorld.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre trayectorias de aplicaciones Android, puede heredar sesgos de las tareas y apps cubiertas en el SMG.
- Riesgo de alucinacion: al emitir acciones con coordenadas, puede generar pulsaciones sobre elementos inexistentes o incorrectos; requiere validacion o mecanismos de recuperacion en produccion.
- Limitacion de idioma: solo soporta ingles segun la model card.
- Dependencia del system prompt: el modelo esta entrenado contra una plantilla concreta; desviarse de ella puede degradar el rendimiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.
- Caveat de produccion: el modelo esta especializado en Android; no es un asistente general ni un modelo de proposito general para texto, codigo o matematicas.
- Contexto: aunque la ventana es de 262.144 tokens, el ejemplo de despliegue limita `--max-model-len` a 65.536, lo que sugiere que en la practica se opera con contextos menores.
- Datos de benchmarks: solo se publica AndroidWorld; no hay evidencia de rendimiento en otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de agente (model-evolver): https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Benchmark AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
