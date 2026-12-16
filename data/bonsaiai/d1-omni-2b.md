# bonsaiai/d1-Omni-2B

## Resumen

`bonsaiai/d1-Omni-2B` es una conversión del modelo base `LiquidAI/d1-Omni-2B` (familia LFM3 de Liquid AI) realizada por el autor `bonsaiai`, empaquetada específicamente para su ejecución en NPUs de consumo y de borde: AMD Ryzen AI (XDNA2), Apple Neural Engine (Core AI), Qualcomm Hexagon (QNN y ggml) y GGUF para Hexagon. No es un repositorio de pesos en formato estándar de transformers, llama.cpp u ONNX, sino un conjunto de artefactos precompilados y cuantizados que solo funcionan con la librería `bonsaiai`.

El modelo base es un modelo multimodal de 2B con encoder de audio y visión, pensado para razonamiento conversacional y de decisión ("decision-model"), capaz de responder preguntas sobre imágenes y clips, así como preguntas formuladas como un clip de audio. La conversión cuantiza los pesos (por ejemplo, `q4` en el export de AMD, `lut8` en Core AI) para que quepa en máquinas con 8 GB de memoria y se ejecute sin conversión previa en el NPU local.

Su relevancia ahora radica en que demuestra un patrón de despliegue en el que el NPU del portátil o del PC ejecuta directamente un modelo multimodal de 2B cuantizado, con descargas de entre 2,6 GB y 4,5 GB según la plataforma, evitando la nube y reduciendo la latencia en aplicaciones de asistente local.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/d1-Omni-2B; exportado a NPU) |
| Parámetros totales | 1.728.801.600 (metadatos Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `q4` (AMD XDNA2), `lut8` (Core AI), paquetes QNN y ggml-hexagon (cuantización no especificada) |
| Idiomas soportados | no disponible |
| Licencia | `lfm-open-1.0` (licencia del modelo base; uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | safetensors (tablas), paquetes IRON (`amd-xdna2`), Core AI (`coreai`), QNN (`qnn-v73`, `qnn-v81`), ggml-hexagon (`ggml-hexagon`) |
| Tamaño del repositorio | 11,5 GB |
| Librería | `bonsaiai` |
| Modelo base | LiquidAI/d1-Omni-2B (commit `51918b53052eacfd24062f99f13556c3c56fcf63`) |

## Arquitectura y entrenamiento

La model card del repositorio de conversión no describe la arquitectura interna del modelo base; se limita a indicar que `bonsaiai/d1-Omni-2B` es una conversión cuantizada de `LiquidAI/d1-Omni-2B`. Por los artefactos presentes se deduce la composición: un modelo de lenguaje LFM3 (`d1-lfm3-r1-lut8-s512.coreai`), un encoder de audio (`lfm3-audio-encoder-r1-3000.coreai`) y un encoder de visión (`lfm3-vision-r1-512x512.coreai`), lo que confirma que el modelo base es multimodal de texto, audio y visión.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas del modelo base. La capa de conversión de `bonsaiai` aplica cuantización específica por plataforma (por ejemplo, `q4` para AMD y `lut8` para Core AI) y precompilación de contextos para QNN, de modo que el dispositivo no tenga que compilar ni descargar el checkpoint original.

## Capacidades

- Generación de texto y razonamiento conversacional (el tag `conversational` y el rol `decision-model` aparecen en los metadatos).
- Comprensión de imágenes y clips de vídeo mediante el encoder de visión (`lfm3-vision-r1-512x512`).
- Comprensión de audio y preguntas formuladas como un clip, mediante el encoder de audio (`lfm3-audio-encoder-r1-3000`).
- Ejecución local en NPU sin conversión previa por parte del usuario.
- Selección automática de artefactos por plataforma: `bonsaiai` descarga solo lo que el NPU de la máquina puede ejecutar.
- Soporte de `endpoints_compatible` según los tags del Hub.
- No se documenta en la información disponible soporte explícito de tool calling, agentes multi-paso, modo thinking ni capacidades multilingües concretas.

## Casos de uso

- Asistente local de voz en portátil: el modelo puede recibir un clip de audio como pregunta y responder en texto, aprovechando el encoder de audio y el NPU del dispositivo (Ryzen AI, Apple Neural Engine o Hexagon) sin enviar datos a la nube.
- Descripción y preguntas sobre imágenes en escritorio: el encoder de visión de 512x512 permite consultar el contenido de una imagen capturada en local, útil en herramientas de accesibilidad o revisión de documentos.
- Análisis de clips cortos en el borde: el modelo puede responder preguntas sobre fragmentos de vídeo en máquinas con 8 GB de memoria, adecuado para triaje de grabaciones de cámara de seguridad o inspección visual en fábrica.
- Clasificación y decisión conversacional: el rol `decision-model` lo orienta a tareas de enrutamiento o toma de decisión en flujos de atención al cliente local, con latencia baja al ejecutarse en NPU.
- Prototipado de aplicaciones multimodales sin GPU: desarrolladores en Windows on Arm o Mac pueden probar un modelo de 2B con audio y visión usando `bonsaiai-chat systemone -m d1-Omni-2B` sin infraestructura de servidor.
- Despliegue en dispositivos con restricciones de memoria: los paquetes QNN (`qnn-v73` de 2,67 GB y `qnn-v81` de 2,68 GB) permiten instalar el modelo en equipos Snapdragon X y X2 con 8 GB de RAM y sin compilación en el dispositivo.
- Evaluación comparativa de NPUs: al ofrecer exports para AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon, sirve para medir rendimiento y consumo de distintos aceleradores con el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de conversión remite a la del modelo base (`LiquidAI/d1-Omni-2B`) para conocer su rendimiento, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todas las plataformas soportadas.
- Memoria en ejecución: 2,8 GB en AMD XDNA2 y Apple Neural Engine; 3,9 GB en Qualcomm Hexagon (QNN y ggml).
- Descarga por plataforma: 2,75 GB (AMD XDNA2), 2,62 GB (Core AI), 4,54 GB (QNN v73/v81 y ggml-hexagon).
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): Linux verificado; Windows mediante XRT aún no verificado. Carpeta `amd-xdna2`.
- Apple Neural Engine: macOS 27 o posterior; carpetas `coreai` y `coreai-<chip>` (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d). Un Mac sin carpeta de su chip compila `coreai` la primera vez.
- Qualcomm Hexagon NPU: Windows on Arm; `qnn-v73` para Snapdragon X y `qnn-v81` para Snapdragon X2; `ggml-hexagon` para cualquier HTP mediante un archivo GGUF.
- No se soporta ejecución en GPU dedicada (A100, H100, RTX 4090) ni en CPU genérica a través de este repositorio: los archivos solo funcionan con la librería `bonsaiai` y su NPU.
- Despliegue: `bonsaiai-chat systemone -m d1-Omni-2B`; descarga manual de una parte con `hf download bonsaiai/d1-Omni-2B --include "amd-xdna2/*"`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bonsaiai/d1-Omni-2B | 1,73 B | no disponible | texto, audio, visión | lfm-open-1.0 (uso comercial < 10 M USD) | NPU (AMD, Apple, Qualcomm) vía bonsaiai |
| LiquidAI/d1-Omni-2B | 2 B (según nombre) | no disponible | texto, audio, visión | lfm-open-1.0 | Hugging Face (modelo base) |
| Alternativas de 2B multimodales en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma categoría (2B multimodales para NPU) no está disponible en la información proporcionada. El único comparable directo documentado es el propio modelo base `LiquidAI/d1-Omni-2B`, del que este repositorio es una conversión cuantizada.

## Limitaciones y advertencias

- Los archivos solo se ejecutan con la librería `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y `config.json` no es una configuración de transformers.
- La licencia `lfm-open-1.0` restringe el uso comercial a grupos con ingresos anuales inferiores a 10 millones de USD; los pesos derivados cuantizados quedan bajo la misma licencia.
- La conversión está cuantizada (`q4`, `lut8` y paquetes QNN/ggml), por lo que la precisión puede ser inferior a la del modelo base en tareas sensibles.
- No se han publicado datos de benchmarks en este repositorio; el rendimiento real debe consultarse en la model card del modelo base.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación en la información disponible.
- El soporte de Windows mediante XRT para AMD XDNA2 está marcado como no verificado; el soporte de Core AI requiere macOS 27 o superior.
- El repositorio ocupa 11,5 GB en total, aunque cada máquina descarga solo la carpeta de su plataforma.
- La ejecución está limitada a NPUs soportadas; no hay ruta documentada para GPU o CPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/d1-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Licencia: https://huggingface.co/LiquidAI/d1-Omni-2B/blob/main/LICENSE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
