# bonsaiai/LFM3-VL-2B

## Resumen
LFM3-VL-2B es un modelo de vision-lenguaje (image-text-to-text) de Liquid AI, de aproximadamente 1728,8 millones de parametros, que combina un modelo de texto LFM3 con un codificador de vision que procesa imagenes de 512x512. Esta ficha cubre la conversion publicada por bonsaiai (repo `bonsaiai/LFM3-VL-2B`), que no es un checkpoint en transformers, llama.cpp u ONNX, sino un paquete derivado y cuantizado pensado para ejecutarse directamente sobre NPUs (AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon).

El problema que resuelve es la inferencia local de un modelo multimodal en hardware con acelerador neuronal y poca memoria (8 GB de máquina), evitando la conversion previa en el dispositivo: el repositorio incluye exportaciones-antes-de-tiempo (QNN), paquetes Core AI, exports IRON para AMD y un GGUF para Hexagon via ggml. Es relevante ahora porque permite desplegar un modelo vision-texto de 2B en portatiles con NPU sin GPU dedicada, con descargas que van de 2,65 GB (Mac) a 5,69 GB (Windows on Arm).

El repositorio ocupa 25,1 GB y agrupa multiples variantes por arquitectura de NPU; las tablas de pesos del modelo de texto estan en 8 bits, y solo se descarga la carpeta correspondiente a la NPU de la maquina. La licencia es `lfm-open-1.0`, que restringe el uso comercial a grupos con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LiquidAI/LFM3-VL-2B; conversion cuantizada para NPUs con codificador de vision) |
| Parametros totales | 1.728.801.600 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada; las exportaciones AMD usan etiquetas de tamano de contexto `c64512` y `c128000` (indicativas de 64.512 y 128.000 posiciones) |
| Tipos de cuantizacion | tablas de 8 bits para el modelo de texto; exportaciones AMD etiquetadas `q4`; Core AI con `lut8` y `q8`/`q128`; paquetes QNN precompilados |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (licencia del modelo base; la conversion se distribuye bajo la misma) |
| Formato de pesos | formato propietario de bonsaiai (IRON, Core AI, paquetes QNN), GGUF via ggml-hexagon y tablas en safetensors para `any/`; no es compatible con transformers, llama.cpp ni ONNX |
| Entrada de imagen | 512x512 |
| Hardware objetivo | AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (Core AI), Qualcomm Hexagon (qnn-v73/v81 y ggml-hexagon) |
| Memoria minima de maquina | 8 GB |
| Tamano de descarga | 2,65 GB (Core AI), 2,76 GB (AMD XDNA2), 5,69 GB (Hexagon) |

## Arquitectura y entrenamiento
El modelo base, LiquidAI/LFM3-VL-2B, es un modelo vision-lenguaje de Liquid AI de unos 1.728,8 millones de parametros que combina un modelo de texto LFM3 con un codificador de vision que acepta imagenes de 512x512. La model card de la conversion no detalla el tipo exacto de bloque del modelo de texto (transformer, hibrido o SSM), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO: todos esos datos figuran en la ficha del modelo base y no en la del repositorio convertido.

La contribucion tecnica de `bonsaiai/LFM3-VL-2B` es la conversion y empaquetado para NPUs: exportaciones IRON para AMD XDNA2 con variantes cuantizadas en 4 bits (`amd-npu2-q4`) y distintos tamanos de contexto (`c64512`, `c128000`), exportaciones Core AI compiladas-antes-de-tiempo por chip (`coreai-h13g` M1, `coreai-h14g` M2, `coreai-h15g` M3, `coreai-h16g` M4, `coreai-h17g` M5 y variantes c/s/d), contextos precompilados por el driver QNN para Hexagon v73 y v81, y un paquete `ggml-hexagon` que lleva un GGUF. Las tablas de pesos compartidas por todos los NPUs (`any/tables.safetensors`, 0,52 GB) evitan descargar el checkpoint original.

Las exportaciones AMD suman tres variantes (`c128000/v7` de 5,43 GB, `c64512/v7` de 3,95 GB y `q4/v6` de 3,01 GB); Core AI incluye exportaciones separadas de texto (`lfm3-r1-lut8-grouped-...`, 1,75 GB) y vision (`lfm3-vision-r1-512x512.coreai`, 0,38 GB), más un módulo `dflash2` (`dflash2-lut8-dcde2473-dv2.coreai`, 0,47 GB).

## Capacidades
- Generacion de texto y razonamiento conversacional (`pipeline_tag: image-text-to-text`, tag `conversational`).
- Comprension de imagenes de 512x512 (descripcion, respuesta a preguntas sobre la imagen).
- Conversaciones multi-turno mediante la aplicacion `bonsaiai-chat`.
- Ejecucion en dispositivo sobre NPU sin conversion previa por parte del usuario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo razonamiento, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Asistente visual local sin conexion en portatiles con NPU: `bonsaiai-chat -m LFM3-VL-2B` permite hacer preguntas sobre imagenes en un equipo de 8 GB de RAM con Ryzen AI o Apple Silicon, sin GPU dedicada ni acceso a la nube.
- Herramientas de accesibilidad en macOS: la exportacion Core AI se compila para el Neural Engine del chip (M1-M5), de modo que se pueden describir capturas de pantalla o documentos escaneados en tiempo real y con consumo energetico contenido.
- Automatizacion documental en Windows on Arm: los paquetes QNN v73/v81 de Snapdragon X y X2 llevan contextos precompilados por el driver, utiles para extraer informacion de formularios o recibos en flujo de escritorio sin instalar CUDA.
- Prototipado de aplicaciones multimodal en edgeline: el GGUF para `ggml-hexagon` (1,48 GB) se apoya en la pila ggml, lo que facilita integrar el modelo en herramientas existentes para dispositivos Qualcomm.
- Asistencia a tecnicos de campo con tableta ARM: carga de 5,69 GB en almacenamiento y 2,7-4,1 GB de memoria en ejecucion permiten ejecutar un VLM conversacional en equipos portables sin conectividad.
- Evaluacion de modelos cuantizados en investigacion de IA en el borde: las multiples variantes por NPU y de precision (q4, q8, lut8) permiten comparar precisión frente a rendimiento en dispositivos reales.
- Chatbot de primera linea en atención al cliente con soporte de imagenes: el modelo puede gestionar turnos de conversacion con pequenas capturas o documentos, aunque el contexto exacto debe comprobarse con las variantes `c64512`/`c128000` de AMD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Memoria en ejecucion: 2,7 GB en Core AI (macOS 27 o posterior), 3,5 GB en AMD XDNA2 (Linux comprobado; Windows via XRT no comprobado aun), 4,1 GB en Qualcomm Hexagon (QNN y ggml).
- Memoria minima de la maquina segun el catalogo: 8 GB en todos los casos.
- Descarga: 2,65 GB en Core AI, 2,76 GB en AMD XDNA2, 5,69 GB en Hexagon (QNN o ggml).
- Hardware compatible: AMD Ryzen AI XDNA2 (Strix Point y posteriores), Apple Neural Engine de chips M1-M5 (carpetas `coreai-<chip>`; pantallas sin carpeta compilan `coreai` en el primer uso), Qualcomm Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2).
- GPUs: no se menciona soporte en AMD, NVIDIA o Apple GPU dedicada; los pesos son especificos para NPU y no incluyen exportacion CUDA/Metal.
- No cabe en una GPU de consumo en el formato distribuido, porque los ficheros no son cargables por transformers ni llama.cpp; el GGUF de `ggml-hexagon` esta orientado al HTP, no a GPU.
- Opciones de despliegue: `bonsaiai-chat -m LFM3-VL-2B` y descarga selectiva con `hf download bonsaiai/LFM3-VL-2B --include "amd-xdna2/*"`; vLLM, TGI, Ollama y llama.cpp no son compatibles segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| bonsaiai/LFM3-VL-2B | 1.728.801.600 | no disponible (exportaciones `c64512` y `c128000`) | NPU: XDNA2, ANE, Hexagon | lfm-open-1.0 | Conversion cuantizada para NPUs; no ejecutable en transformers |
| LiquidAI/LFM3-VL-2B (base) | ~2B (modelo base) | no disponible | transformers y ecosistema HF | lfm-open-1.0 | Fuente original; requiere conversion para NPU |
| Otros VLM de ~2B con soporte NPU | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- El repositorio no es un checkpoint de transformers, llama.cpp ni ONNX: `config.json` es la lista de contenidos de bonsaiai, no un config de transformers, y solo funciona con la herramienta bonsaiai.
- Las variantes estan atadas a arquitecturas concretas de NPU; un fichero de `amd-xdna2`, `coreai` o `qnn-v73/v81` no sirve en otra plataforma.
- La cuantizacion en 8 bits del texto y en 4 bits en algunas exportaciones AMD introduce perdida de precision respecto al modelo base; no hay benchmarks publicados en esta ficha para cuantificarla.
- Licencia `lfm-open-1.0`: el uso comercial solo se permite a grupos con ingresos anuales inferiores a 10 millones de dolares; esto incluye el paquete convertido por ser derivado de los pesos.
- La imagen se procesa a 512x512, por lo que el detalle de imagenes grandes u OCR fino puede ser limitado.
- No hay datos sobre sesgos, idiomas soportados ni riesgo de alucinacion en la informacion proporcionada, aunque el modelo base de texto puede generar contenido incorrecto en tareas de lectura de imagen.
- No consta la longitud de contexto real de cada variante: las etiquetas `c64512` y `c128000` son la unica indicacion disponible.
- La compatibilidad con Windows en AMD XDNA2 via XRT no esta comprobada aun segun la model card.
- El repo completo pesa 25,1 GB; hay que descargar solo la carpeta de la NPU correspondiente para no agotar espacio.

## Enlaces
- Hugging Face (conversion): https://huggingface.co/bonsaiai/LFM3-VL-2B
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Repositorio de la herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
