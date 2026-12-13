# bonsaiai/d1-Omni-2B

## Resumen

d1-Omni-2B es un modelo multimodal de Liquid AI que combina un modelo de lenguaje d1 con un codificador de audio y un codificador de visión, permitiendo responder a preguntas sobre imágenes, clips de vídeo y preguntas formuladas mediante audio. Esta ficha concreta, publicada por bonsaiai, no contiene los pesos originales en formato transformers ni GGUF, sino una conversión cuantizada empaquetada específicamente para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD, Apple y Qualcomm.

El repositorio es relevante porque demuestra el despliegue de un modelo de 2B parámetros, multimodal y con licencia abierta, sobre aceleradores de consumo integrados en portátiles y equipos de sobremesa modernos, sin necesidad de GPU dedicada. La conversión cubre tres ecosistemas de NPU: AMD XDNA2 (Ryzen AI, Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI) y Qualcomm Hexagon (Snapdragon X y X2).

Conviene subrayar que este artefacto no es utilizable con transformers, llama.cpp ni ONNX: requiere el runtime propietario bonsaiai. Para conocer el comportamiento del modelo base (calidad, benchmarks, arquitectura interna completa) hay que remitirse a la model card original de LiquidAI/d1-Omni-2B, ya que esta ficha solo documenta el empaquetado para NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en esta ficha (modelo base d1 de Liquid AI con codificador de audio y codificador de vision) |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion propietaria para NPU (export AMD IRON, Core AI, QNN); no se especifica el esquema numerico exacto |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de facturacion anual del grupo) |
| Formato de pesos | empaquetados bonsaiai para NPU (AMD XDNA2, Apple Core AI, Qualcomm QNN); tablas en safetensors; no compatible con transformers, llama.cpp ni ONNX |

## Arquitectura y entrenamiento

La informacion disponible en este repositorio no detalla la arquitectura interna del modelo base. Por la model card se deduce que d1-Omni-2B es un modelo multimodal compuesto por un modelo de lenguaje d1 de Liquid AI, un codificador de audio (empaquetado como `lfm3-audio-encoder-r1-3000`) y un codificador de vision (empaquetado como `lfm3-vision-r1-512x512`). El nombre del export de lenguaje (`d1-lfm3-r1-lut8-s512`) sugiere una variante LFM3 con tablas de busqueda (LUT8) y ventana de 512, pero no se confirma en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal en esta ficha. Toda esta informacion deberia consultarse en la model card del modelo original de Liquid AI.

Lo que si documenta este repositorio es el proceso de conversion: los pesos se han cuantizado y empaquetado por separado para cada plataforma de NPU, incluyendo exports precompilados para cada variante de chip Apple (`coreai-<chip>`) y para dos arquitecturas Hexagon (qnn-v73 y qnn-v81). El paquete `any` contiene las tablas de embeddings y el tokenizer compartidos, de modo que la maquina no descarga el checkpoint original.

## Capacidades

- Generacion de texto y razonamiento mediante el modelo de lenguaje d1 subyacente.
- Comprension de imagenes: responde a preguntas sobre imagenes gracias al codificador de vision empaquetado.
- Comprension de clips de video: la model card menciona explicitamente preguntas sobre clips.
- Entrada de audio: el codificador de audio permite formular preguntas habladas al modelo.
- Multimodalidad combinada: preguntas sobre imagenes o clips y preguntas planteadas como un clip de audio.
- Ejecucion en NPU de consumo sin GPU dedicada.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes de accesibilidad en portatiles: un usuario con discapacidad visual puede dictar preguntas por voz sobre una imagen capturada y recibir una descripcion hablada o escrita, ejecutandose todo en la NPU del equipo sin enviar datos a la nube.
- Analisis de imagenes en local para privacidad: en entornos sanitarios o legales, el modelo puede responder preguntas sobre fotografias o documentos escaneados sin salir del dispositivo, aprovechando el empaquetado para Apple Neural Engine o AMD XDNA2.
- Procesamiento de clips de video en tiempo casi real: revision de grabaciones cortas de camaras de seguridad o videollamadas para responder preguntas concretas ("que persona aparece en el minuto 2"), con latencia baja al ejecutarse en NPU.
- Transcripcion y comprension de audio en dispositivos de reunión: el codificador de audio permite resumir o consultar fragmentos de audio de reuniones en equipos Snapdragon X o Mac, sin depender de servicios externos.
- Prototipado de aplicaciones multimodales en portatiles Copilot+ PC: desarrolladores que quieran validar flujos de vision-lenguaje-audio en hardware Qualcomm Hexagon pueden usar este paquete con el runtime bonsaiai sin convertir pesos.
- Educacion y demostraciones: en aulas o ferias tecnologicas, ejecutar un modelo multimodal de 2B en un portatil con Ryzen AI o Apple Silicon demuestra capacidades de IA local sin infraestructura de GPU.
- Investigacion sobre eficiencia en NPU: comparar el rendimiento del mismo modelo empaquetado para tres plataformas de NPU distintas permite estudiar diferencias de latencia y memoria entre aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion: 2,8 GB en las tres plataformas (AMD XDNA2, Apple Neural Engine, Qualcomm Hexagon).
- Memoria minima de maquina: 8 GB.
- Descarga por plataforma: 2,75 GB en AMD XDNA2, 2,62 GB en Apple Neural Engine, 2,75 GB en Qualcomm Hexagon (qnn-v73 y qnn-v81).
- AMD: NPU Ryzen AI con XDNA2 (Strix Point y posteriores). Linux verificado; Windows a traves de XRT no verificado.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior. Exports precompilados por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d); si no existe carpeta para el chip, se compila `coreai` la primera vez.
- Qualcomm: NPU Hexagon qnn-v73 (Snapdragon X) o qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- GPU dedicada: no necesaria; el modelo esta pensado para NPU integrada.
- Opciones de despliegue: exclusivamente el runtime bonsaiai (`bonsaiai-chat systemone -m d1-Omni-2B`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Despliegue en NPU |
|---|---|---|---|---|---|
| bonsaiai/d1-Omni-2B (esta ficha) | 2B | no disponible | texto, vision, audio | lfm-open-1.0 (comercial bajo 10 M USD) | Si, AMD XDNA2 / Apple ANE / Qualcomm Hexagon via bonsaiai |
| LiquidAI/d1-Omni-2B (original) | 2B | no disponible | texto, vision, audio | lfm-open-1.0 | No empaquetado para NPU; requiere conversion |
| Alternativas de 2B multimodales para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables empaquetados para las mismas NPU en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos en formato estandar: solo funciona con el runtime bonsaiai, lo que limita su portabilidad y crea dependencia de una herramienta concreta.
- La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con facturacion anual agregada inferior a 10 millones de USD; por encima de ese umbral se requiere licencia adicional de Liquid AI.
- Al ser una conversion cuantizada, la calidad puede diferir de la del modelo original; no se documenta la perdida de precision.
- No hay informacion sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en esta ficha; deben consultarse en la model card del modelo base.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Compatibilidad de plataforma limitada: Windows en AMD no verificado; macOS requiere version 27 o superior; Qualcomm solo en Windows on Arm.
- El modelo base es de 2B parametros, por lo que su capacidad de razonamiento complejo y conocimiento factual sera inferior a la de modelos mayores; no es adecuado para tareas que exijan alta precision factual sin verificacion.
- El soporte de tool calling y agentes no esta confirmado en esta informacion.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/bonsaiai/d1-Omni-2B
- Modelo base en Hugging Face: https://huggingface.co/LiquidAI/d1-Omni-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
