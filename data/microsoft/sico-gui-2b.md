# microsoft/Sico-GUI-2B

## Resumen

Sico-GUI-2B es un modelo multimodal de tipo vision-lenguaje desarrollado por Microsoft dentro del proyecto Sico, orientado a actuar como agente de interfaz grafica (GUI agent) en dispositivos Android. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Se trata de un fine-tune de Qwen3.5-2B con 2.213.241.664 parametros y una ventana de contexto de 262.144 tokens.

El modelo forma parte de la familia Sico-GUI, publicada en cuatro tamanos (0.8B, 2B, 4B y 9B), y se entrena mediante un bucle cerrado de coevolucion datos-modelo: las interacciones del modelo generan nuevas trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion y producen datos de entrenamiento para la siguiente ronda. Sico-GUI-2B concreta siete rondas de este proceso, con un coste total de 3,2 dias sobre 8 GPU NVIDIA H20.

Su relevancia practica reside en la relacion calidad-tamano: con solo 2B parametros alcanza un 41,1 % de tasa de exito en AndroidWorld (116 tareas), frente al 12,1 % de su modelo base Qwen3.5-2B, una mejora de +29 puntos. La licencia MIT y su compatibilidad con vLLM lo hacen desplegable en infraestructura modesta para automatizacion de moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 2.213.241.664 (2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un transformer decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. Genera como salida un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-2B y conserva su ventana de contexto de 262.144 tokens, lo que permite mantener historiales de interaccion largos.

El entrenamiento se articula en siete rondas de coevolucion datos-modelo entre octubre y diciembre de 2026, con un total de 3,2 dias sobre 8 GPU NVIDIA H20. En cada ronda, un modelo mas potente explora la aplicacion y genera trayectorias que actualizan el grafo de maquina de estados (SMG) de cada app; a partir de ahi se sintetizan tareas de correccion y cobertura y datos de capacidad para la siguiente ronda, sobre los que se hace fine-tune con los datos acumulados. El modelo se entrena contra un system prompt especifico del harness de Sico, con un factor de escala por defecto de 1000 para las coordenadas de pantalla.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de capturas de pantalla.
- Control de interfaz Android mediante acciones estructuradas: tap, type, scroll, navigate y answer.
- Tool calling / function calling con salida JSON etiquetada en XML.
- Razonamiento multi-paso con resumen de historial entre pasos (agente GUI end-to-end).
- Modo thinking activable mediante `enable_thinking` en la plantilla de chat.
- Entrada multimodal con soporte de hasta 5 imagenes y 1 video por prompt en la configuracion de vLLM indicada.
- Capacidad multilingue limitada al ingles.
- Integracion con endpoints compatibles con la API de OpenAI.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y ejecuta secuencias de taps, escritura y scroll para completar flujos como activar el Wi-Fi, enviar un mensaje o cambiar ajustes, sin intervencion manual.
- Testing automatizado de aplicaciones moviles: se puede usar como agente que recorre flujos de UI y verifica que las pantallas responden, aprovechando su tasa de exito del 41,1 % en AndroidWorld como referencia de robustez.
- Asistentes de accesibilidad: un usuario con dificultades motoras dicta una tarea en lenguaje natural y el modelo opera el telefono emitiendo las acciones necesarias sobre la interfaz.
- RPA movil en entornos empresariales: integrado via endpoint compatible con OpenAI, automatiza tareas repetitivas en apps corporativas (registro de gastos, consulta de inventario) con contexto de hasta 262.144 tokens para historiales largos.
- Investigacion en agentes GUI: al ser un fine-tune abierto con licencia MIT y pesos safetensors, sirve como base para experimentar con coevolucion datos-modelo y grafos de maquina de estados en dominios moviles.
- Prototipado de computer-use en bajo coste: con 2B parametros en bf16 cabe en GPU de consumo, lo que permite iterar sobre prompts y acciones en local antes de escalar a los modelos 4B o 9B de la familia.
- Generacion de datos de entrenamiento: las trayectorias que produce el agente pueden reutilizarse para enriquecer el SMG de nuevas apps y alimentar rondas posteriores del bucle de coevolucion.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas), media de tres ejecuciones del checkpoint final:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,5 GB solo para pesos; con cache KV y overhead de vLLM, prever 8-12 GB segun la longitud de contexto configurada.
- GPU recomendadas: NVIDIA H20 (usada en entrenamiento), A100, H100 para despliegues con contexto largo; RTX 4090 o similar para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM en bf16; con cuantizacion (no documentada) el margen seria mayor.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion validada por el autor), endpoint compatible con OpenAI en `http://localhost:8000/v1`; llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (exito) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-2B | 2B | 262.144 | 41,1 % | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |
| Qwen3.5-2B (base) | 2B | 262.144 | 12,1 % | no disponible | Hugging Face |

No se dispone de datos de otros agentes GUI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para Android y en ingles; el rendimiento en otras plataformas o idiomas no esta validado.
- Requiere el system prompt especifico del harness de Sico (con `scale_factor=1000`) para obtener los resultados reportados; otros prompts pueden degradar la tasa de exito.
- Riesgo de alucinacion en la interpretacion de pantallas y en la seleccion de acciones, especialmente en interfaces no vistas durante el entrenamiento.
- La tasa de exito del 41,1 % implica que mas de la mitad de las tareas de AndroidWorld no se completan; no es adecuado para automatizaciones criticas sin supervision.
- Sesgos no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- La cuantizacion no esta documentada; el despliegue en vLLM se valida solo en bf16 con la version indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- System prompt template: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
