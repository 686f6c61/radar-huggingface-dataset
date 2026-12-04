# nassimjp/Sico-GUI-0.8B

## Resumen

Sico-GUI-0.8B es un modelo multimodal de tipo vision-lenguaje desarrollado por Microsoft Research dentro del proyecto Sico, orientado especificamente a la automatizacion de interfaces graficas en Android. Parte del modelo base Qwen3.5-0.8B y se ha afinado mediante un bucle cerrado de co-evolucion datos-modelo a lo largo de siete rondas de entrenamiento, en el que las trayectorias generadas por el propio agente alimentan la siguiente iteracion de datos de entrenamiento. El resultado es un agente capaz de observar la pantalla del telefono mediante capturas y emitir acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

El modelo resuelve el problema del control autonomo de dispositivos moviles: recibe una tarea en lenguaje natural, la captura actual de pantalla y un resumen de los pasos previos, y devuelve un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. Con 852.985.920 parametros reales, una ventana de contexto de 262.144 tokens y licencia MIT, se posiciona como la variante mas ligera de una familia que incluye tambien versiones de 2B, 4B y 9B.

Su relevancia actual radica en que demuestra que un modelo de menos de mil millones de parametros, entrenado con un ciclo de mejora iterativa, puede multiplicar por mas de dos su tasa de exito en AndroidWorld respecto al modelo base (de 12,4% a 29,0%), lo que abre la puerta al despliegue de agentes GUI en hardware modesto y con requisitos de latencia ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un transformer decoder-only multimodal que procesa conjuntamente texto e imagenes: recibe la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos anteriores, y genera un bloque de razonamiento y resumen del paso seguido de una unica llamada a herramienta con una accion JSON envuelta en etiquetas XML (tool_call). Deriva del modelo Qwen3.5-0.8B mediante fine-tuning supervisado sobre trayectorias de interaccion recolectadas en Android.

El entrenamiento se desarrollo entre septiembre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 1,5 dias en total repartidos en siete rondas. La innovacion central es el ciclo de co-evolucion datos-modelo: en cada ronda, un modelo mas potente explora nuevas trayectorias, que enriquecen el State Machine Graph (SMG) de cada aplicacion y generan tareas de correccion y cobertura, ademas de datos sinteticos de capacidad para la siguiente iteracion. El modelo se afina sobre el acumulado de datos, de modo que modelo y dataset mejoran de forma conjunta. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Percepcion visual de capturas de pantalla de Android para localizar elementos de interfaz.
- Generacion de acciones estructuradas de GUI: click, type, scroll, navigate y answer.
- Razonamiento multi-paso con bloque de pensamiento previo a cada accion (etiquetas think habilitables mediante `enable_thinking`).
- Llamada a herramientas (tool calling) con salida JSON etiquetada en XML.
- Ejecucion de tareas de extremo a extremo sobre aplicaciones moviles reales.
- Mantenimiento de historial resumido de pasos previos para tareas de larga duracion.
- Procesamiento de multiples imagenes por prompt (hasta 5 imagenes y 1 video en la configuracion de vLLM documentada).
- Soporte de ventana de contexto muy extensa (262.144 tokens) para trayectorias largas.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de tareas de accesibilidad en Android: el modelo puede interpretar la pantalla y ejecutar acciones en nombre de usuarios con dificultades motoras, emitiendo taps y scrolls sobre los elementos correctos gracias a su percepcion visual.
- Testing automatizado de aplicaciones moviles: integrado en pipelines de QA, recorre flujos de usuario de extremo a extremo y valida que las pantallas y acciones se comporten segun lo esperado, reduciendo la necesidad de scripts fragiles.
- Asistentes personales en el telefono: gestiona tareas como activar Wi-Fi, enviar mensajes o navegar menus a partir de una instruccion en lenguaje natural, manteniendo contexto de pasos previos en la ventana de 262.144 tokens.
- RPA movil de bajo coste: al ser un modelo de 0,8B con licencia MIT, puede desplegarse en infraestructura modesta para automatizar procesos repetitivos en flotas de dispositivos Android.
- Generacion de datos de entrenamiento para agentes GUI: sus trayectorias de interaccion pueden reutilizarse para alimentar nuevos ciclos de co-evolucion o para entrenar modelos mayores, tal como propone el propio proyecto Sico.
- Prototipado rapido de agentes computer-use: sirve como banco de pruebas economico para validar prompts de sistema y estrategias de accion antes de escalar a las variantes de 2B, 4B o 9B.
- Investigacion en agentes autonomos: su tamano reducido permite experimentar con tecnicas de razonamiento multi-paso y decodificacion en entornos academicos con pocos recursos.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Los valores de Sico-GUI corresponden a la media de tres ejecuciones del checkpoint final; los del modelo base, a la media de tres ejecuciones.

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de conocimiento general para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,7 GB para los pesos, mas memoria para el procesador visual y la cache KV; con contexto largo la cache crece de forma significativa.
- GPU recomendadas: NVIDIA H20 (usadas en el entrenamiento), A100, H100; tambien cabe en GPUs de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti de 16 GB en bf16.
- Cabe en GPU de consumo: si, gracias a sus 0,8B de parametros; incluso tarjetas de 8 GB pueden alojarlo con contexto moderado.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion de referencia documentada), endpoint compatible con OpenAI; no se documentan otras opciones como llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-0.8B | 0,8B | 262.144 | 29,0% | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1% | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3% | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5% | MIT | Hugging Face |

La comparativa se limita a la propia familia Sico-GUI, ya que la informacion disponible no incluye datos de otros agentes GUI comparables (por ejemplo, modelos computer-use de otros laboratorios) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente para Android y en ingles; no se garantiza su funcionamiento en otras plataformas moviles ni en otros idiomas.
- Requiere un prompt de sistema especifico (plantilla del harness de Sico con `scale_factor=1000`); su uso con otros prompts puede degradar notablemente el rendimiento.
- Riesgo de alucinacion en la localizacion de elementos de interfaz: puede emitir coordenadas o acciones sobre elementos inexistentes o mal identificados.
- Tasa de exito del 29,0% en AndroidWorld: dos de cada tres tareas fracasan, por lo que no es adecuado para automatizaciones criticas sin supervision humana.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-0.8B puede heredar los sesgos del modelo base.
- Limitaciones de contexto: aunque la ventana es de 262.144 tokens, la configuracion de servicio documentada limita `--max-model-len` a 65.536 tokens.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero el autor no ofrece garantias ni soporte.
- Modelo con cero descargas y cero likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Sico-GUI-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de prompt de sistema: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
