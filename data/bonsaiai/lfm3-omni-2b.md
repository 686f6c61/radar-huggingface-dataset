# bonsaiai/LFM3-Omni-2B

## Resumen

LFM3-Omni-2B es un modelo multimodal any-to-any desarrollado por Liquid AI, distribuido aquí en una conversión específica para unidades de procesamiento neuronal (NPU) a cargo de bonsaiai. El modelo original acepta imágenes de 512x512 y clips de audio o vídeo de hasta 30 segundos, y produce respuestas en texto. Se trata de un modelo de 2B parámetros orientado a inferencia local en hardware de consumo con aceleración NPU, no en GPU dedicadas.

Esta ficha describe la conversión de bonsaiai, que no es un modelo transformers, llama.cpp ni ONNX: los pesos están exportados a formatos propietarios por acelerador (IRON para AMD XDNA2, Core AI para Apple Neural Engine, QNN para Qualcomm Hexagon) y solo se ejecutan con la herramienta bonsaiai. El repositorio ocupa 14,7 GB en total, aunque cada máquina descarga únicamente entre 2,89 y 3,2 GB según su NPU.

La relevancia del artefacto es práctica: permite ejecutar un modelo omni (visión, audio y texto) de 2B parámetros en NPUs integradas de portátiles y equipos de sobremesa modernos, sin necesidad de GPU dedicada ni de proceso de conversión previo. La licencia lfm-open-1.0 restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 Omni de Liquid AI; la conversión usa exportaciones IRON, Core AI y QNN) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (export AMD), q8 con LUT de 8 bits y agrupación p8192/c128000 (export Core AI), empaquetados QNN para Hexagon v73 y v81 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de ingresos anuales del grupo) |
| Formato de pesos | exportaciones propietarias bonsaiai: IRON (amd-xdna2), Core AI (coreai), QNN (qnn-v73, qnn-v81); tablas en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-Omni-2B de Liquid AI (tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO). Lo que sí se documenta es la estructura de la conversión: el modelo se descompone en tres encoders o componentes exportados por separado para Apple Core AI (encoder de audio de 0,23 GB, encoder de visión 512x512 de 0,38 GB y el núcleo lingüístico de 1,75 GB), más un paquete IRON de 3,45 GB para AMD XDNA2 y paquetes QNN de 4,70 GB para Hexagon v73 y v81.

La innovación técnica del artefacto es la compilación anticipada (ahead-of-time) por acelerador: los paquetes QNN incluyen los contextos ya compilados por el driver del HTP correspondiente, junto con tablas, config.json y tokenizer, de modo que la máquina no descarga el checkpoint original ni compila nada en tiempo de ejecución. En Apple, los directorios `coreai-<chip>` (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d) permiten compilación previa para cada Neural Engine; un Mac sin carpeta específica compila `coreai` la primera vez.

## Capacidades

- Entrada any-to-any: acepta imágenes de 512x512 y clips de audio o vídeo de hasta 30 segundos, y genera respuestas en texto.
- Comprensión visual: procesamiento de imágenes mediante el encoder de visión exportado a Core AI (0,38 GB).
- Comprensión de audio: procesamiento de clips de hasta 30 segundos mediante el encoder de audio (0,23 GB).
- Generación de texto: el núcleo lingüístico de 1,75 GB produce las respuestas.
- Ejecución en NPU: inferencia acelerada en AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicional: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de escritorio locales con entrada multimodal: un portátil con Ryzen AI o Apple Silicon puede ejecutar el modelo sobre su NPU para responder preguntas sobre imágenes o fragmentos de audio sin enviar datos a la nube, gracias a los 3 GB aproximados de memoria que ocupa en ejecución.
- Transcripción y resumen de reuniones cortas: con clips de hasta 30 segundos por pasada, el encoder de audio permite procesar fragmentos de conversación y generar resúmenes en texto en el propio dispositivo.
- Accesibilidad en tiempo real: descripción de imágenes de 512x512 para usuarios con discapacidad visual, ejecutándose en la NPU del equipo con latencia baja y sin conexión.
- Análisis de contenido en el borde (edge computing): despliegue en equipos Snapdragon X con Windows on Arm para clasificar o describir imágenes y audio en entornos sin conectividad, usando los paquetes QNN precompilados.
- Prototipado de aplicaciones omni en Mac: con Core AI y compilación por chip (M1 a M5), un desarrollador puede integrar entrada de imagen y audio en una app macOS 27 o superior sin gestionar GPUs dedicadas.
- Moderación de contenido local: análisis de imágenes y clips de audio subidos por usuarios para detectar contenido inapropiado antes de que salgan del dispositivo, aprovechando que el modelo no requiere el checkpoint completo en memoria.
- Investigación en eficiencia de NPUs: comparación de latencia y consumo entre XDNA2, Neural Engine y Hexagon usando el mismo modelo cuantizado, útil para estudiar el rendimiento de aceleradores integrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todos los aceleradores soportados.
- Memoria en ejecución: 3 GB en AMD XDNA2, 3,1 GB en Apple Neural Engine y 3,1 GB en Qualcomm Hexagon.
- Descarga por máquina: 3,2 GB en AMD, 2,89 GB en Apple y 3,2 GB en Qualcomm.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT no verificado.
- Apple: cualquier Mac con Core AI y macOS 27 o superior; carpetas por chip para M1, M2, M3, M4 y M5 (h13g a h17g y variantes c/s/d).
- Qualcomm: Hexagon NPU qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2) sobre Windows on Arm.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; este artefacto no se ejecuta en GPU ni en transformers, llama.cpp u ONNX.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-chat -m LFM3-Omni-2B`); descarga selectiva con `hf download bonsaiai/LFM3-Omni-2B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| LFM3-Omni-2B (bonsaiai) | 2B | no disponible | imagen, audio/vídeo, texto | lfm-open-1.0 | AMD XDNA2, Apple ANE, Qualcomm Hexagon |
| LiquidAI/LFM3-Omni-2B (original) | 2B | no disponible | imagen, audio/vídeo, texto | lfm-open-1.0 | no (requiere conversión) |
| Alternativas de 2B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Dependencia exclusiva de bonsaiai: los archivos no funcionan con transformers, llama.cpp ni ONNX, y el config.json es la lista de contenidos de bonsaiai, no una configuración de transformers.
- Restricción comercial: la licencia lfm-open-1.0 solo permite uso comercial a empresas con ingresos anuales del grupo inferiores a 10 millones de dólares.
- Licencia derivada: los pesos cuantizados son obra derivada y quedan sujetos a la misma licencia del modelo original.
- Cobertura de plataformas incompleta: Windows mediante XRT en AMD no está verificado; Apple requiere macOS 27 o superior.
- Límites de entrada: imágenes de 512x512 y clips de hasta 30 segundos, lo que restringe casos de uso con contenido más largo.
- Idiomas soportados no documentados, por lo que no puede garantizarse un rendimiento multilingüe.
- Sesgos, riesgo de alucinación y comportamiento en producción no documentados en la información disponible; conviene evaluarlos antes de un despliegue real.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
