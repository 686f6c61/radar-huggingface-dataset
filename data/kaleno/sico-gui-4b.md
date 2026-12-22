# kaleno/Sico-GUI-4B

## Resumen

Sico-GUI-4B es un modelo multimodal de tipo vision-language especializado en actuar como agente de interfaz grafica (GUI agent) para Android. Lo desarrolla Microsoft dentro del proyecto Sico, y se obtiene mediante ajuste fino (fine-tuning) del modelo base Qwen3.5-4B a lo largo de siete rondas de un proceso de "co-evolucion datos-modelo". El modelo observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo.

Su relevancia actual radica en que demuestra una metodologia cerrada de mejora iterativa: las trayectorias generadas por el modelo alimentan un grafo de maquinas de estados (State Machine Graph, SMG) por aplicacion, que a su vez genera nuevas tareas y datos de entrenamiento para la siguiente ronda. Con 4.539 millones de parametros y una ventana de contexto de 262.144 tokens, Sico-GUI-4B alcanza un 54,3 % de tasa de exito en AndroidWorld (116 tareas), frente al 37,4 % de su modelo base, lo que supone una mejora de +17,0 puntos porcentuales.

La familia Sico-GUI se publica en cuatro tamanos (0.8B, 2B, 4B y 9B) bajo licencia MIT, lo que facilita su adopcion en investigacion y en prototipos de automatizacion movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto -> texto) |
| Parametros totales | 4.539.265.536 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de despliegue usa bf16) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers; repo de 9,1 GB) |
| Modelo base | Qwen/Qwen3.5-4B |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumen de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de llamada a herramienta con accion JSON (etiquetado XML) |
| Periodo de entrenamiento | Octubre 2026 - noviembre 2026 |
| Computo de entrenamiento | 8 x NVIDIA H20, 3,4 dias en total repartidos en 7 rondas |
| Fecha de publicacion | 4 de diciembre de 2026 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un decoder-only multimodal que recibe imagen y texto y produce texto. Se parte de Qwen3.5-4B y se ajusta en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora el entorno y genera trayectorias adicionales; esas trayectorias enriquecen el State Machine Graph (SMG) de cada aplicacion, lo que permite sintetizar nuevas tareas de cobertura y correccion, asi como datos de capacidad para la ronda siguiente. El bucle completo combina dos procesos: por un lado, ejecutar tareas, recoger trayectorias, extraer ejemplos de entrenamiento y afinar sobre los datos acumulados; por otro, actualizar el SMG a partir de las trayectorias y generar las tareas y datos sinteticos de la siguiente iteracion.

El formato de salida es especifico: un bloque de razonamiento y resumen de paso seguido de una unica llamada a herramienta con una accion JSON etiquetada en XML. El modelo se entrena contra un system prompt concreto del harness de Sico-GUI, renderizado con `scale_factor=1000` por defecto, lo que condiciona el rendimiento en produccion. El entrenamiento se realizo con 8 GPU NVIDIA H20 durante 3,4 dias en total a lo largo de las siete rondas. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Comprension de interfaces graficas de Android: identificacion de elementos interactivos y su estado.
- Emision de acciones estructuradas mediante tool calling: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos como contexto de la tarea.
- Modo de pensamiento (thinking) activable mediante `enable_thinking` en la plantilla de chat.
- Soporte de agentes: el modelo opera en bucle cerrado observando la pantalla y actuando.
- Capacidad conversacional en ingles.
- Entrada multimodal con limite configurable de imagenes por prompt (el ejemplo de despliegue usa hasta 5 imagenes y 1 video).

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y la descripcion de la tarea y emite la secuencia de acciones (tap, type, scroll) para completarla, gracias a su ventana de 262.144 tokens que permite mantener el historial de pasos.
- Testing automatizado de aplicaciones moviles: se puede integrar en pipelines de QA para recorrer flujos de usuario y detectar pantallas inesperadas, usando el bloque de razonamiento para depurar por que se eligio cada accion.
- Asistentes de accesibilidad: el modelo puede interpretar la pantalla y ejecutar comandos dictados por el usuario (por ejemplo, activar Wi-Fi o navegar a un ajuste) sin que este manipule la interfaz.
- Agentes de computer-use en entornos controlados: su salida JSON etiquetada en XML facilita el parseo y la integracion en orquestadores de agentes que necesitan acciones deterministas.
- Generacion de datos sinteticos de interaccion: el modelo puede explorar aplicaciones y producir trayectorias que alimenten un SMG propio, replicando el bucle de co-evolucion del proyecto Sico.
- Investigacion en agentes GUI: al publicarse en cuatro tamanos bajo MIT, sirve como linea base reproducible para comparar tecnicas de ajuste fino y de sintesis de datos en el dominio GUI.
- Prototipos de automatizacion de tareas repetitivas en movil: por ejemplo, rellenar formularios o navegar entre pantallas de una app concreta, siempre que se use el system prompt del harness para obtener el mejor rendimiento.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Las puntuaciones de Sico-GUI corresponden a la media de tres ejecuciones del checkpoint final; las del modelo base, a la media de tres ejecuciones.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| **Sico-GUI-4B** | **37,4** | **54,3** | **+17,0** |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

La model card incluye ademas una grafica de la tasa de exito de Sico-GUI-4B en AndroidWorld a lo largo de las siete rondas de entrenamiento (checkpoint seleccionado de cada ronda), pero no se proporcionan los valores numericos de cada ronda en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo oficial indica una GPU con memoria suficiente para un modelo de 4B en bf16, lo que supone aproximadamente 9 GB de pesos mas el overhead de activaciones y cache KV.
- GPU recomendadas: el entrenamiento se realizo con 8 x NVIDIA H20; para inferencia se recomienda una GPU con al menos 16-24 GB de VRAM para trabajar en bf16 con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090) en bf16 con contexto moderado; con cuantizacion a 8 o 4 bits cabria en GPUs de 8-12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion usada en todos los resultados reportados); el modelo expone un endpoint compatible con OpenAI en `http://localhost:8000/v1`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Sico-GUI-4B | ~4B | 262.144 | 54,3 % | MIT | Hugging Face (kaleno/Sico-GUI-4B) |
| Sico-GUI-2B | ~2B | no disponible | 41,1 % | MIT | Hugging Face (microsoft/Sico-GUI-2B) |
| Sico-GUI-9B | ~9B | no disponible | 61,5 % | MIT | Hugging Face (microsoft/Sico-GUI-9B) |
| Qwen3.5-4B (base) | ~4B | no disponible | 37,4 % | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |

La comparativa se limita a la propia familia Sico-GUI y a su modelo base, ya que la informacion disponible no incluye resultados de otros agentes GUI de terceros en AndroidWorld.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado sobre trazas de Android, puede heredar sesgos de las aplicaciones y tareas utilizadas en la sintesis de datos.
- Riesgo de alucinacion: el modelo emite acciones JSON sobre elementos de la pantalla; puede seleccionar coordenadas o elementos inexistentes si la captura es ambigua o la tarea esta fuera de distribucion.
- Limitaciones de contexto e idioma: el modelo solo declara soporte de ingles (`en`); no se garantiza el rendimiento en otros idiomas. El contexto maximo es de 262.144 tokens, pero el ejemplo de despliegue limita `--max-model-len` a 65.536.
- Dependencia del system prompt: el modelo se entrena contra un system prompt concreto del harness de Sico-GUI (renderizado con `scale_factor=1000`); usarlo con otro prompt puede degradar el rendimiento.
- Restricciones de licencia: MIT, por lo que permite uso comercial y modificacion con atribucion; no obstante, el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- Caveats para produccion: el modelo esta orientado a Android y a un formato de accion muy especifico; requiere el harness o un orquestador compatible con su esquema XML/JSON. Ademas, la version publicada en `kaleno/Sico-GUI-4B` tiene muy pocas descargas (32) y 0 likes, por lo que conviene contrastarla con la version oficial de Microsoft.
- El limite de imagenes por prompt en el ejemplo de despliegue es de 5 imagenes y 1 video; superarlo puede provocar errores.

## Enlaces

- Hugging Face (copia kaleno): https://huggingface.co/kaleno/Sico-GUI-4B
- Coleccion oficial Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- System prompt template: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper de Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
