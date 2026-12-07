# microsoft/Sico-GUI-9B

## Resumen

Sico-GUI-9B es un modelo linguistico multimodal (imagen + texto a texto) desarrollado por Microsoft Sico, disenado especificamente como agente de interfaz grafica (GUI agent) para Android. Observa la pantalla del telefono mediante capturas y actua en nombre del usuario emitiendo acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Es un fine-tune de Qwen3.5-9B sobre siete rondas de co-evolucion datos-modelo.

El modelo se enmarca en el proyecto Sico, que explora el bucle cerrado de co-evolucion entre datos y modelo: las interacciones del modelo generan nuevas trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, produciendo mas tareas y datos de entrenamiento para la siguiente ronda. La familia Sico-GUI se publica en cuatro tamanos: 0.8B, 2B, 4B y 9B.

Con 9.409.813.744 parametros reales y una longitud de contexto de 262.144 tokens, Sico-GUI-9B esta pensado para tareas de automatizacion movil multi-paso que requieren razonamiento sobre el estado de la pantalla y el historial de acciones previas. Se distribuye bajo licencia MIT, lo que facilita su adopcion comercial y su integracion en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto) |
| Parametros totales | 9.409.813.744 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Entradas | Tarea del usuario (texto), captura actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque tool-call con accion JSON (etiquetado XML) |
| Periodo de entrenamiento | Octubre 2026 - noviembre 2026 |
| Computo de entrenamiento | 8 x NVIDIA H20, 4,5 dias en total sobre 7 rondas |
| Fecha de publicacion | 4 de diciembre de 2026 |

## Arquitectura y entrenamiento

Sico-GUI-9B es un transformer decoder-only multimodal derivado de Qwen3.5-9B, adaptado para recibir como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos anteriores, y producir como salida un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON etiquetada en XML. La arquitectura conserva la ventana de contexto de 262.144 tokens del modelo base.

El entrenamiento se realizo en siete rondas de co-evolucion datos-modelo durante octubre y noviembre de 2026, con un coste total de 4,5 dias sobre 8 GPU NVIDIA H20. Cada ronda acopla dos procesos: por un lado, la evolucion del modelo (ejecutar tareas, recoger trayectorias, extraer ejemplos de entrenamiento y hacer fine-tuning sobre los datos acumulados); por otro, la evolucion de los datos (actualizar el grafo de maquina de estados de cada aplicacion a partir de las trayectorias, generar tareas de correccion y cobertura, y sintetizar datos de capacidad para la siguiente ronda). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre capturas de pantalla de Android.
- Ejecucion de acciones GUI estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con historial resumido de acciones previas.
- Soporte de tool calling mediante bloques JSON etiquetados en XML.
- Capacidad de agente autonomo de extremo a extremo para completar tareas moviles.
- Modo de razonamiento activable mediante `enable_thinking` en el chat template.
- Procesamiento de multiples imagenes por peticion (hasta 5 imagenes y 1 video segun la configuracion de vLLM recomendada).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de tareas en Android: el modelo recibe la captura de pantalla y el objetivo del usuario, y emite la secuencia de acciones necesarias para completar la tarea (por ejemplo, activar el Wi-Fi o navegar por menus), aprovechando su contexto de 262.144 tokens para mantener el historial de pasos.
- Testing automatizado de aplicaciones moviles: puede integrarse en pipelines de QA para recorrer flujos de usuario de extremo a extremo sobre emuladores o dispositivos reales, generando trayectorias reproducibles y detectando regresiones en la interfaz.
- Asistentes de accesibilidad: actuaria como capa de interaccion para usuarios con dificultades motoras, traduciendo instrucciones en lenguaje natural a acciones concretas sobre la pantalla del telefono.
- Agentes de atencion al cliente en apps moviles: podria guiar al usuario a traves de flujos de soporte dentro de una aplicacion, completando formularios o localizando opciones de configuracion a partir de instrucciones textuales.
- Extraccion de informacion desde la UI: combinando la captura de pantalla y el razonamiento del modelo, puede responder preguntas sobre el contenido visible (accion answer) sin necesidad de acceso programatico a la app.
- Investigacion en agentes GUI: al publicarse bajo MIT y en cuatro tamanos, sirve como base para experimentos de co-evolucion datos-modelo y para comparar estrategias de automatizacion movil en entornos controlados como AndroidWorld.
- Generacion de datos sinteticos de interaccion: las trayectorias producidas por el modelo pueden reutilizarse para enriquecer grafos de maquina de estados de aplicaciones y generar nuevas tareas de entrenamiento.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Las puntuaciones de Sico-GUI corresponden a la media de tres ejecuciones del checkpoint final; las de Base, a la media de tres ejecuciones.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18-19 GB solo para pesos, mas memoria para el contexto y las imagenes; se recomienda al menos 24 GB para uso comodo.
- GPU recomendadas: NVIDIA H20 (usada en entrenamiento), A100, H100 para despliegue en produccion; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto limitado.
- Cabe en GPU de consumo: si, en RTX 4090 o superiores con bf16 y `--max-model-len` reducido; en GPUs con menos de 24 GB seria necesaria cuantizacion, aunque no se documentan formatos cuantizados en la informacion disponible.
- Opciones de despliegue: vLLM 0.24.0 con Transformers 5.12.1 (configuracion validada por el autor); expone un endpoint compatible con OpenAI en `http://localhost:8000/v1`. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Configuracion de referencia: `vllm serve microsoft/Sico-GUI-9B --max-model-len 65536 --limit-mm-per-prompt '{"image": 5, "video": 1}' --default-chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Sico-GUI-9B | 9B | 262.144 | 61,5 % | MIT | Hugging Face |
| Sico-GUI-4B | 4B | no disponible | 54,3 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-0.8B | 0,8B | no disponible | 29,0 % | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos de otros agentes GUI comparables de terceros (parametros, contexto, rendimiento y licencia) para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado exclusivamente para Android; su comportamiento en otras plataformas (iOS, escritorio, web) no esta validado.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Requiere un system prompt especifico del harness de Sico (renderizado con `scale_factor=1000`) para obtener los mejores resultados; usarlo con otro prompt puede degradar la calidad de las acciones.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz y en la generacion de acciones: una accion incorrecta (por ejemplo, un tap en coordenadas erroneas) puede tener efectos reales en el dispositivo.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-9B puede heredar los sesgos del modelo base.
- Aunque la licencia MIT permite uso comercial, el despliegue en produccion sobre dispositivos de usuarios exige controles adicionales de seguridad y supervision humana.
- La evaluacion se limita a AndroidWorld (116 tareas); el rendimiento en aplicaciones reales fuera de ese conjunto no esta cuantificado.
- No se documentan formatos cuantizados oficiales, lo que limita el despliegue en hardware con menos de 24 GB de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper de Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- AndroidWorld (benchmark): https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
