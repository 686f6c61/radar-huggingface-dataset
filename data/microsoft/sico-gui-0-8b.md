# microsoft/Sico-GUI-0.8B

## Resumen

Sico-GUI-0.8B es un modelo multimodal de tipo vision-lenguaje desarrollado por Microsoft Research dentro del proyecto Sico, orientado especificamente a la automatizacion de interfaces graficas en Android. El modelo observa la pantalla del telefono mediante capturas de imagen y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Es el miembro mas pequeno de la familia Sico-GUI, que tambien incluye variantes de 2B, 4B y 9B parametros.

El modelo parte de Qwen3.5-0.8B y se afina mediante siete rondas de un proceso que Microsoft denomina "Data-Model Co-Evolution": un bucle cerrado en el que las interacciones del agente generan nuevas trayectorias de entrenamiento y estas, a su vez, refinan el modelo en la siguiente iteracion. Esta aproximacion se valida especificamente en el dominio de agentes GUI moviles.

La relevancia actual del modelo radica en su tamano reducido (0.8B) combinado con una ventana de contexto de 262.144 tokens y una licencia MIT permisiva, lo que lo hace candidato para despliegues en entornos con recursos limitados donde se requiera automatizacion de tareas moviles sin depender de modelos propietarios de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto) |
| Parametros totales | 0.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (via transformers / vLLM) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de tool-call con accion JSON (etiquetado XML) |
| Periodo de entrenamiento | Septiembre 2026 – Noviembre 2026 |
| Computo de entrenamiento | 6–8 x NVIDIA H20, 1,5 dias en total durante 7 rondas |
| Fecha de publicacion | 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

Sico-GUI-0.8B es un modelo decoder-only multimodal que procesa conjuntamente imagenes (capturas de pantalla) y texto (instruccion del usuario e historial de pasos). La salida se estructura en dos partes: un bloque de razonamiento que resume el estado y la decision, seguido de un bloque de tool-call con una accion codificada en JSON y delimitada por etiquetas XML. El modelo se sirve tipicamente con vLLM 0.24.0 y Transformers 5.12.1, y admite modo de razonamiento explicito mediante etiquetas think.

El entrenamiento se basa en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas capaz explora el entorno y genera trayectorias que enriquecen el State Machine Graph (SMG) de cada aplicacion; a partir de ahi se generan tareas de correccion y cobertura, se sintetizan datos de capacidad y se afina el modelo sobre los datos acumulados. El computo total fue de 6 a 8 GPUs NVIDIA H20 durante aproximadamente 1,5 dias. No se especifica el volumen exacto de tokens de entrenamiento ni la composicion detallada del dataset. El modelo esta entrenado contra un system prompt especifico del harness de Sico-GUI, que debe renderizarse con `scale_factor=1000` para obtener el mejor rendimiento.

## Capacidades

- Automatizacion de tareas en Android mediante capturas de pantalla: interpreta la interfaz visual y decide la siguiente accion.
- Emision de acciones estructuradas: tap/click con coordenadas, escritura de texto, scroll, navegacion y respuesta a preguntas.
- Razonamiento multi-paso: mantiene un resumen de los pasos previos y un bloque de razonamiento antes de cada accion.
- Tool calling / function calling mediante bloques de accion JSON con etiquetado XML.
- Modo de pensamiento explicito (etiquetas think) activable via `enable_thinking`.
- Procesamiento multimodal de hasta 5 imagenes y 1 video por prompt (segun la configuracion de vLLM indicada).
- Soporte de contexto largo (262.144 tokens) para historiales extensos de interaccion.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario de extremo a extremo sobre capturas de pantalla, sirviendo como agente de QA que valida recorridos sin scripts manuales.
- Asistentes de accesibilidad: personas con dificultades motoras pueden delegar tareas moviles (activar Wi-Fi, navegar menus, rellenar formularios) describiendo la tarea en lenguaje natural.
- RPA movil en entornos empresariales: automatizacion de procesos repetitivos en aplicaciones corporativas Android (registro de datos, consulta de informes) mediante acciones estructuradas.
- Agente de soporte en dispositivos: guiado paso a paso al usuario a traves de la interfaz, respondiendo preguntas sobre el estado de la pantalla.
- Generacion de datos sinteticos de interaccion: el modelo puede explorar aplicaciones y producir trayectorias que alimenten pipelines de entrenamiento de otros agentes.
- Prototipado rapido de agentes GUI: su tamano de 0.8B y licencia MIT permiten integrarlo en entornos de desarrollo con recursos limitados para validar flujos antes de escalar a las variantes de 2B, 4B o 9B.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Los resultados de Sico-GUI son la media de tres ejecuciones del checkpoint final; los de la base, la media de tres ejecuciones.

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo de 0.8B en bf16 requiere aproximadamente 1,6 GB solo para pesos, mas overhead de KV cache y procesamiento visual.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H20; para inferencia se indica una GPU con memoria suficiente para 0.8B en bf16.
- Cabe en GPU de consumo: previsiblemente si (tarjetas con 8 GB o mas), aunque no se confirma en la documentacion.
- Opciones de despliegue: vLLM 0.24.0 (recomendado, con endpoint compatible con OpenAI), transformers. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Configuracion de servicio recomendada: `--max-model-len 65536`, `--limit-mm-per-prompt '{"image": 5, "video": 1}'`, `--default-chat-template-kwargs '{"enable_thinking": true}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B | 0.8B | 262.144 | 29,0 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta validado.
- Especifico del dominio Android: no esta disenado para escritorio, web ni otras plataformas.
- Requiere el system prompt especifico del harness de Sico-GUI (con `scale_factor=1000`); usarlo con otro prompt puede degradar el rendimiento.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la seleccion de coordenadas, especialmente en interfaces no vistas durante el entrenamiento.
- Tasa de exito del 29 % en AndroidWorld: insuficiente para automatizacion totalmente desatendida en produccion sin supervision o mecanismos de recuperacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B.
- El modelo esta fechado en diciembre de 2026 y cuenta con 0 descargas y 0 likes en el momento de la consulta; la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- System prompt template: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Publicacion Microsoft Research (Agentic Evolution): https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
