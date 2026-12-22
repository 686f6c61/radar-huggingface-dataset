# deegoo/echo-vision-1

## Resumen

Echo Vision 1 es un modelo vision-language multimodal en formato GGUF, desarrollado por deegoo, especializado en localizacion de elementos de interfaz grafica (GUI grounding) y comprension de pantallas de escritorio. Se construye fusionando un adaptador LoRA propio de grounding de escritorio (rango 32, 252 tensores de atencion y FFN fusionados) directamente sobre el modelo base openbmb/MiniCPM-o-4_5, de modo que el usuario carga un unico GGUF junto con un proyector de vision (mmproj) en llama.cpp sin necesidad de configurar el LoRA por separado.

El modelo resuelve el problema de la automatizacion local de escritorio: dado un screenshot y una descripcion textual de un elemento, devuelve coordenadas normalizadas en una rejilla de 000 a 999 para hacer clic sobre el. Con 8.189.195.264 parametros (aproximadamente 8,2 mil millones) y un repositorio de 14,8 GB, esta pensado para ejecutarse en GPUs de consumo de 8 a 16 GB de VRAM, lo que lo hace relevante para agentes de computer-use que necesitan privacidad y baja latencia sin depender de APIs en la nube.

La ficha se basa exclusivamente en la informacion publicada en la model card y los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer multimodal (derivada de MiniCPM-o-4_5; detalles internos no disponibles) |
| Parametros totales | 8.189.195.264 (aproximadamente 8,2 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuracion de referencia de llama.cpp (`-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M; proyector de vision mmproj en F16 |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un solo archivo de modelo mas un archivo mmproj separado) |

## Arquitectura y entrenamiento

Echo Vision 1 parte de openbmb/MiniCPM-o-4_5, un modelo multimodal de tipo image-text-to-text. Sobre ese modelo base se entrena un adaptador LoRA de rango 32 orientado a grounding de escritorio, con 252 tensores de atencion y FFN, que posteriormente se fusiona en los pesos del modelo para producir un unico checkpoint GGUF. El resultado se distribuye junto con un proyector de vision independiente (mmproj-F16.gguf, 1,02 GB) que es obligatorio para ambas cuantizaciones.

Los datos de ajuste fino provienen de un conjunto de datasets de grounding de GUI, todos con licencias permisivas: GroundCUA (MIT), VideoCUA (MIT), GroundGUI_RL (MIT), GUI-360 (MIT), OmniAct (MIT), Roboflow UI (MIT), Aria-UI (Apache-2.0), OS-Atlas (Apache-2.0), Multimodal-Mind2Web (CC-BY-4.0), pares sinteticos propios de Windows UI Automation (win / pc_*, MIT) y agentsea/wave-ui (incluyendo muestras js0nwu/webui). No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Como innovacion practica, el modelo incorpora un esquema de "zoom-pass": si la primera prediccion de clic tiene baja confianza o el control es pequeno, se recorta una ventana a resolucion nativa alrededor de la primera coordenada y se vuelve a consultar con el mismo prompt, lo que mejora la precision en interfaces densas.

## Capacidades

- Localizacion de elementos de interfaz (GUI grounding): devuelve coordenadas normalizadas en una rejilla 000-999 a partir de una descripcion textual del elemento y una imagen de pantalla.
- Comprension general de pantallas y vision: descripcion de pantallas, VQA visual y respuestas coherentes sobre contenido de escritorio.
- Modo de razonamiento controlable: la plantilla de chat admite el parametro `enable_thinking` (false para descripciones rapidas de una frase).
- Compatibilidad con endpoints OpenAI: expone `/v1/chat/completions` con mensajes de imagen mas texto mediante llama-server.
- Soporte multimodal image-text-to-text con imagen redimensionada a 1280 px de ancho y JPEG q90 en el prompt de grounding.
- Capacidad de refinamiento iterativo mediante recorte a resolucion nativa (zoom-pass) para controles pequenos.
- Idiomas: ingles y espanol.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio local en Windows: el modelo recibe un screenshot y una descripcion de control ("boton Guardar", "campo de busqueda") y devuelve coordenadas para que un agente ejecute el clic. Su precision del 77,8 % en un solo pase y 83,3 % con zoom-pass sobre 72 objetivos reales lo hace adecuado para flujos de automatizacion con confirmacion humana.
- Agentes de computer-use con privacidad: al ejecutarse en llama.cpp sobre GPU de consumo (8-16 GB), las capturas de pantalla no salen del equipo, lo que encaja en entornos corporativos con requisitos de confidencialidad.
- Asistentes de accesibilidad: descripcion de pantallas y localizacion de controles para usuarios con dificultades visuales, usando el modo de vision general con `enable_thinking` desactivado para respuestas rapidas.
- Testing automatizado de interfaces: generacion de coordenadas de clic para suites de pruebas de UI que validan que los elementos interactivos son localizables y clicables en distintas resoluciones.
- Soporte remoto y documentacion visual: analisis de capturas de pantalla para explicar al usuario donde pulsar en una aplicacion, combinando VQA y grounding.
- Integracion en pipelines de automatizacion RPA: exposicion como endpoint OpenAI-compatible en llama-server (`--host 127.0.0.1 --port 8081`) para que scripts existentes de RPA consuman el modelo sin cambiar su cliente HTTP.
- Prototipado de agentes en macOS y Linux: aunque el ajuste se centra en Windows, la model card indica uso en clientes llama.cpp compatibles en Windows, macOS y Linux para grounding visual generico.

## Benchmarks y rendimiento

Evaluacion local sobre 72 objetivos reales de escritorio Windows 11, en AMD Radeon RX 7800 XT (16 GB VRAM) con llama.cpp Vulkan (`-dev Vulkan0 -ngl 99 -fa on -ctk q8_0 -ctv q8_0 -c 8192 -np 2`), decodificacion determinista a temperatura cero, con tolerancia de +-4 px dentro del bounding box real:

| Variante | Tamano | Tiempo de carga | Precision un pase (72) | Latencia mediana un pase | Precision zoom-pass (72) | Latencia mediana zoom-pass | Integridad vision general |
|---|---:|---:|---:|---:|---:|---:|---|
| Echo Vision 1 (Q8_0) | 8,11 GB | 5,16 s | 56/72 (77,8 %) | 345 ms (p90 365 ms) | 60/72 (83,3 %) | 1.142 ms (p90 1.286 ms) | Preservada |
| Echo Vision 1 (Q4_K_M) | 4,68 GB | 5,23 s | 51/72 (70,8 %) | 220 ms (p90 236 ms) | 58/72 (80,6 %) | 825 ms (p90 965 ms) | Preservada |
| Referencia: GUI-Owl-1.5-8B (Q6_K, zoom) | 7,34 GB | no disponible | no disponible | no disponible | 57/72 (79,2 %) | ~1.500 ms | no disponible |

Conclusiones declaradas por el autor: la fusion en Q8_0 conserva practicamente el 100 % de la precision del LoRA en F16 (+7,0 pp en un pase frente a Q4_K_M, +2,7 pp con zoom-pass), igualando al LoRA F16 sin fusionar (83,3 %) con unos 10,6 GB de VRAM. Q4_K_M es la opcion compacta para GPUs de 8 GB (80,6 % con zoom a 825 ms de mediana).

## Requisitos de hardware

- VRAM estimada para inferencia (configuracion `-c 8192 -np 2 -ctk q8_0 -ctv q8_0`): aproximadamente 10,6 GB con Q8_0 mas mmproj-F16; aproximadamente 7,1 GB con Q4_K_M mas mmproj-F16.
- GPU recomendadas: Q8_0 para GPUs con 12 GB o mas de VRAM (RX 7800 XT de 16 GB, RTX 4070 Ti, 4080, 4090); Q4_K_M para GPUs de 8-10 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (Q4_K_M) y de 12-16 GB (Q8_0).
- Opciones de despliegue: llama.cpp (llama-server) con backend Vulkan o CUDA; compatible con endpoints OpenAI (`/v1/chat/completions`) y con `--jinja` para la plantilla de chat. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: en RX 7800 XT, 345 ms de mediana por pase (Q8_0) y 220 ms (Q4_K_M) en un solo pase; con zoom-pass, 1.142 ms (Q8_0) y 825 ms (Q4_K_M). Tiempo de carga de 5,16-5,23 s. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo Vision 1 (Q8_0) | ~8,2 B | 8192 (config. referencia) | 77,8 % un pase / 83,3 % zoom (72 objetivos) | Apache-2.0 | GGUF en Hugging Face, llama.cpp |
| Echo Vision 1 (Q4_K_M) | ~8,2 B | 8192 (config. referencia) | 70,8 % un pase / 80,6 % zoom (72 objetivos) | Apache-2.0 | GGUF en Hugging Face, llama.cpp |
| GUI-Owl-1.5-8B (Q6_K, zoom) | ~8 B | no disponible | 79,2 % zoom (72 objetivos) | no disponible | referenciado en la model card |
| openbmb/MiniCPM-o-4_5 (modelo base) | ~8 B (familia MiniCPM-o) | no disponible | no disponible | Apache-2.0 | Hugging Face, pesos originales |

La comparativa directa con GUI-Owl-1.5-8B solo esta disponible en precision con zoom-pass (83,3 % frente a 79,2 %) y latencia mediana (~1.142 ms frente a ~1.500 ms). No hay datos publicados de otros benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

## Limitaciones y advertencias

- Entrenado principalmente con interfaces de escritorio de 1080p-1440p; las barras de herramientas muy densas en 4K (por ejemplo, ScreenSpot-Pro) requieren zoom-pass a resolucion nativa o resolucion previa mediante arbol de accesibilidad (UIA).
- Solo devuelve coordenadas de punto; nunca ejecuta entrada del sistema operativo. Debe combinarse con puertas de seguridad a nivel de aplicacion y confirmacion humana para acciones destructivas o irreversibles.
- No esta destinado a decisiones visuales de alto riesgo en ambitos medico, legal o de seguridad critica.
- Riesgo de alucinacion en descripciones de pantallas y en la localizacion de elementos ausentes no cuantificado en la informacion disponible; la evaluacion de grounding mide aciertos dentro de +-4 px sobre objetivos existentes.
- Sesgos conocidos no documentados en la model card.
- Cobertura de idiomas limitada a ingles y espanol.
- Licencia Apache-2.0 en el checkpoint y en el modelo base verificado (commit fb09628e); el autor recomienda revisar igualmente la declaracion y licencia del repositorio upstream. Los datasets de ajuste tienen licencias MIT, Apache-2.0 y CC-BY-4.0.
- La evaluacion se realizo en una unica GPU (RX 7800 XT, Vulkan) con 72 objetivos; el rendimiento en otras GPU, backends (CUDA) o resoluciones puede variar.
- El uso de la plantilla de chat requiere `--jinja` en llama-server y el parametro `enable_thinking` para el modo de vision general rapido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deegoo/echo-vision-1
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Repositorio MiniCPM-V (licencia y codigo): https://github.com/OpenBMB/MiniCPM-V
- Licencia del modelo base: https://github.com/OpenBMB/MiniCPM-V/blob/main/LICENSE
- Dataset agentsea/wave-ui: https://huggingface.co/datasets/agentsea/wave-ui
- Dataset js0nwu/webui: https://huggingface.co/datasets/js0nwu/webui
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios adicionales del modelo.
