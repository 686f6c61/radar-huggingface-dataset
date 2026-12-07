# microsoft/Sico-GUI-4B

## Resumen

Sico-GUI-4B es un modelo multimodal de tipo vision-lenguaje desarrollado por Microsoft dentro del proyecto Sico, orientado a actuar como agente de interfaz grafica (GUI agent) en dispositivos Android. Observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo en nombre del usuario. Se trata de un ajuste fino del modelo base Qwen3.5-4B, con 4.539.265.536 parametros reales segun los pesos en safetensors, y una ventana de contexto de 262.144 tokens.

La propuesta central del proyecto es la "coevolucion datos-modelo": un bucle cerrado en el que las interacciones del modelo generan nuevas trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, produciendo nuevas tareas y datos de entrenamiento para la siguiente ronda. Sico-GUI-4B es el resultado de siete rondas de este proceso, entrenadas entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias en total.

El modelo se publica bajo licencia MIT, lo que facilita su adopcion comercial, y forma parte de una familia de cuatro tamanos (0.8B, 2B, 4B y 9B). Su relevancia actual reside en que demuestra que un modelo de solo 4B parametros, mediante entrenamiento iterativo guiado por datos, puede alcanzar tasas de exito competitivas en tareas de automatizacion movil, un dominio tradicionalmente reservado a modelos mucho mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto → texto) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque de llamada a herramienta con accion JSON (etiquetado XML) |
| Periodo de entrenamiento | Octubre 2026 – noviembre 2026 |
| Computo de entrenamiento | 8 × NVIDIA H20, 3,4 dias en total en 7 rondas |
| Fecha de publicacion | 4 de diciembre de 2026 |
| Tamano del repositorio | 9,1 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Sico-GUI-4B es un transformer decoder-only multimodal que procesa conjuntamente imagenes (capturas de pantalla) y texto para generar acciones. Hereda la arquitectura de Qwen3.5-4B y anade la capacidad de recibir capturas como entrada visual. La salida se estructura en dos bloques: un bloque de razonamiento con resumen del paso y un bloque de llamada a herramienta que contiene una accion JSON etiquetada en XML. El modelo se entrena contra un system prompt especifico del harness de Sico, renderizado con un `scale_factor=1000` por defecto, que conviene reutilizar para obtener el mejor rendimiento.

El entrenamiento sigue el paradigma de coevolucion datos-modelo en siete rondas. En cada ronda, un modelo mas potente explora nuevas trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion; a partir de ahi se generan tareas de correccion y cobertura, se sintetizan datos de capacidad y se ajusta el modelo sobre los datos acumulados. El computo total fue de 3,4 dias sobre 8 GPU NVIDIA H20. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON dentro de un bloque de llamada a herramienta.
- Razonamiento de multiples pasos: produce un bloque de razonamiento y un resumen de paso antes de cada accion, lo que facilita la trazabilidad de la decision.
- Comprension de capturas de pantalla como entrada visual, combinada con la tarea del usuario y el historial de pasos previos.
- Soporte de tool calling / function calling mediante el formato de accion JSON etiquetado en XML.
- Capacidad de agente multi-paso orientada a completar tareas de extremo a extremo en el telefono.
- Modo de pensamiento (thinking) activable mediante `enable_thinking` en el chat template.
- Soporte de multiples imagenes por prompt (hasta 5 imagenes y 1 video en la configuracion de vLLM reportada).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el modelo puede encadenar acciones como abrir una aplicacion, navegar por menus y rellenar formularios, gracias a su ventana de 262.144 tokens que le permite mantener el historial completo de pasos de una tarea larga.
- Testing automatizado de aplicaciones moviles: integrado en pipelines de CI, puede ejecutar flujos de usuario definidos en texto y verificar que la interfaz responde correctamente, emitiendo acciones deterministas en formato JSON.
- Asistencia a usuarios con movilidad reducida: el modelo traduce una instruccion en lenguaje natural ("activa el Wi-Fi") en una secuencia de acciones concretas sobre la pantalla, actuando como capa de accesibilidad.
- Agentes de atencion al cliente en movil: puede gestionar conversaciones multi-turno y ejecutar acciones en la app del cliente (consultar un pedido, cambiar una direccion) combinando comprension de texto e imagen de la pantalla.
- Extraccion y respuesta de informacion desde la interfaz: la accion `answer` permite al modelo leer datos visibles en pantalla y devolverlos como respuesta estructurada, util para tareas de scraping asistido sobre apps.
- Prototipado de agentes de computer-use: al ser un modelo de 4B con licencia MIT, sirve como base para experimentacion en investigacion de agentes GUI sin restricciones de uso comercial.
- Generacion de datos sinteticos de interaccion: el propio bucle de coevolucion puede replicarse para producir trayectorias de entrenamiento etiquetadas a partir de ejecuciones del modelo.

## Benchmarks y rendimiento

Tasa de exito (%) en AndroidWorld (116 tareas). Las puntuaciones de Sico-GUI son la media de tres ejecuciones del checkpoint final; las de Base, la media de tres ejecuciones.

| Modelo | Qwen3.5 (Base) | Sico-GUI | Δ |
|:---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| **Sico-GUI-4B** | **37,4** | **54,3** | **+17,0** |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9 GB para los pesos (tamano del repo 9,1 GB), mas memoria para el contexto y las imagenes; se recomienda al menos 16-24 GB para margen operativo.
- GPU recomendadas: NVIDIA H20 (usadas en entrenamiento), A100, H100 para despliegue a gran escala; RTX 4090 (24 GB) es suficiente para bf16 en consumer.
- Cabe en GPU de consumo: si, en RTX 4090 y modelos con 24 GB o mas; en GPUs de 16 GB requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: vLLM 0.24.0 (version validada, con Transformers 5.12.1), que expone un endpoint compatible con OpenAI en `http://localhost:8000/v1`. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Configuracion de servido reportada: `--max-model-len 65536 --limit-mm-per-prompt '{"image": 5, "video": 1}' --default-chat-template-kwargs '{"enable_thinking": true}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (TSR) | Licencia | Disponibilidad |
|:---|---:|---:|---:|:---|:---|
| Sico-GUI-4B | 4B | 262.144 | 54,3 % | MIT | Hugging Face |
| Sico-GUI-2B | 2B | no disponible | 41,1 % | MIT | Hugging Face |
| Sico-GUI-9B | 9B | no disponible | 61,5 % | MIT | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 37,4 % | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de modelos comparables de otros fabricantes en el dominio de agentes GUI para Android.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre trayectorias de apps Android, puede heredar sesgos de cobertura de aplicaciones y regiones.
- Riesgo de alucinacion: al emitir acciones estructuradas, puede generar acciones invalidas o incorrectas sobre la interfaz; se recomienda validacion y mecanismos de recuperacion en produccion.
- Limitacion de idioma: solo se declara soporte de ingles (`language: en`).
- Dependencia del system prompt: el modelo esta entrenado contra un system prompt especifico del harness de Sico con `scale_factor=1000`; usarlo con otro prompt puede degradar el rendimiento.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar las condiciones del modelo base Qwen3.5-4B.
- Caveat de produccion: el modelo esta especializado en Android y no es un asistente general; su uso fuera del dominio GUI puede dar resultados pobres.
- La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion de riesgos de contaminacion.

## Enlaces

- Hugging Face: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Plantilla de system prompt: https://github.com/microsoft/Sico/blob/main/evolution/model-evolver/sico-gui/prompts/system.j2
- AndroidWorld: https://github.com/google-research/android_world
- vLLM: https://github.com/vllm-project/vllm
