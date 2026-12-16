# bonsaiai/LFM3-VL-2B

## Resumen

LFM3-VL-2B es un modelo multimodal de tipo image-text-to-text de 2B parámetros desarrollado originalmente por Liquid AI, del que bonsaiai publica una conversión cuantizada y empaquetada para su ejecución directa en NPUs (unidades de procesamiento neuronal) de AMD, Apple y Qualcomm. El repositorio no contiene los pesos en formato estándar de transformers, llama.cpp u ONNX, sino artefactos propietarios del runtime bonsaiai listos para ejecutarse sin conversión previa en el dispositivo.

El modelo base (LiquidAI/LFM3-VL-2B) combina un modelo de lenguaje de Liquid AI con un codificador de visión que procesa imágenes de 512x512. Esta versión de bonsaiai almacena las tablas del modelo de texto en 8 bits y ofrece carpetas específicas por plataforma: `amd-xdna2` para Ryzen AI (Strix Point y posteriores), `coreai` para Apple Neural Engine en macOS 27+, y `qnn-v73`/`qnn-v81` más `ggml-hexagon` para NPUs Hexagon de Qualcomm en Windows on Arm.

La relevancia de esta ficha radica en que muestra un patrón emergente: distribuciones de modelos pensadas exclusivamente para inferencia local en NPU, con requisitos de memoria reducidos (2,6-4,1 GB en ejecución) y descargas entre 2,65 y 5,69 GB según plataforma. Es una alternativa orientada a portátiles y equipos de escritorio con NPU integrada, no a servidores GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base Liquid AI con codificador de visión; el repositorio solo publica artefactos de despliegue) |
| Parámetros totales | 1.728.801.600 (~1,73B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Tablas de texto en 8 bits (q8); exportaciones específicas por NPU (q4 en AMD XDNA2, q8-q128 en Core AI) |
| Idiomas soportados | No disponibles |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones USD de ingresos anuales del grupo) |
| Formato de pesos | Artefactos propietarios bonsaiai (no safetensors estándar, no GGUF estándar salvo `ggml-hexagon`, no ONNX) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base ni sus datos de entrenamiento; remite expresamente a la model card de LiquidAI/LFM3-VL-2B. Lo que sí detalla es la estructura de despliegue: un codificador de visión que trabaja con imágenes de 512x512 (export `lfm3-vision-r1-512x512.coreai`, 0,38 GB) y un modelo de texto con tablas cuantizadas a 8 bits (`any/tables.safetensors`, 0,52 GB) más tokenizador (0,01 GB).

Las exportaciones por plataforma son: `amd-xdna2/LFM3-VL-2B.amd-npu2-q4/v6` (3,01 GB, export IRON para NPU de AMD, igual en Linux y Windows), `coreai` (1,75 GB, compilado en el Mac la primera vez o precompilado por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d), `qnn-v73` y `qnn-v81` (4,46 GB cada uno, contextos precompilados por el driver del HTP de Qualcomm) y `ggml-hexagon/chat/v2` (1,48 GB, paquete ggml-hexagon). No se dispone de información sobre tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO).

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes: el codificador de visión procesa entradas de 512x512 píxeles.
- Ejecución en NPU sin conversión previa mediante el runtime bonsaiai (`bonsaiai-chat -m LFM3-VL-2B`).
- Descarga selectiva por plataforma: bonsaiai detecta la NPU de la máquina y descarga solo la carpeta correspondiente.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistentes locales en portátiles con NPU: el modelo se ejecuta en Ryzen AI (Strix Point o posterior), Apple Neural Engine (macOS 27+) o Snapdragon X/X2 con solo 2,6-4,1 GB de memoria en ejecución, lo que permite un asistente multimodal sin GPU dedicada.
- Descripción y etiquetado de imágenes en el dispositivo: el codificador de visión a 512x512 permite clasificar, describir o extraer información de capturas, fotos o documentos escaneados sin enviar datos a la nube.
- Automatización de flujos de trabajo en Windows on Arm: mediante los paquetes `qnn-v73`/`qnn-v81` o `ggml-hexagon`, se integra en aplicaciones nativas de portátiles Snapdragon para tareas de visión por computador en tiempo real.
- Prototipado de aplicaciones de visión en macOS: la exportación Core AI precompilada por chip (M1-M5) reduce el arranque en frío y facilita demos locales de image-to-text.
- Evaluación de modelos multimodales pequeños en entornos de investigación con recursos limitados: 1,73B parámetros y cuantización de 8 bits permiten experimentar con un VLM real en hardware de consumo.
- Aplicaciones de privacidad por diseño: al ejecutarse íntegramente en NPU local, es adecuado para escenarios donde las imágenes no pueden salir del dispositivo (sanidad, legal, documentación interna).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,6 GB en AMD Ryzen AI (XDNA2), 2,7 GB en Apple Neural Engine, 4,1 GB en Qualcomm Hexagon (tanto QNN como ggml-hexagon).
- Memoria mínima de máquina asumida por bonsaiai: 8 GB en todas las plataformas.
- Descarga por plataforma: 2,76 GB (AMD XDNA2), 2,65 GB (Apple Core AI), 5,69 GB (Qualcomm QNN y ggml-hexagon).
- NPUs soportadas: AMD Ryzen AI XDNA2 (Strix Point y posteriores), Apple Neural Engine (todos los Mac con Core AI, macOS 27+), Qualcomm Hexagon qnn-v73 (Snapdragon X) y qnn-v81 (Snapdragon X2), y cualquier HTP vía ggml-hexagon.
- Sistemas operativos: Linux verificado en AMD; Windows mediante XRT no verificado aún; macOS 27+ en Apple; Windows on Arm en Qualcomm.
- Opciones de despliegue: únicamente el runtime bonsaiai (`bonsaiai-chat -m LFM3-VL-2B`); no es compatible con vLLM, llama.cpp, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/LFM3-VL-2B | ~1,73B | No disponible | lfm-open-1.0 (comercial <10M USD) | Solo NPU vía bonsaiai | Conversión cuantizada del base LiquidAI/LFM3-VL-2B |
| LiquidAI/LFM3-VL-2B (base) | ~1,73B | No disponible | lfm-open-1.0 | Transformers y otros runtimes estándar | Modelo original; el repositorio de bonsaiai solo redistribuye artefactos de NPU |
| Otros VLM de ~2B (p. ej. familia Qwen2-VL-2B, SmolVLM) | ~2B | No disponible en esta búsqueda | Variables (Apache 2.0 en varios casos) | GPU/CPU vía transformers, llama.cpp, vLLM | No comparados directamente por falta de datos de benchmarks en la información disponible |

La comparativa directa con alternativas queda limitada porque no se han publicado métricas de rendimiento en la información proporcionada y porque el repositorio de bonsaiai no es un formato estándar, sino un paquete específico de NPU.

## Limitaciones y advertencias

- El repositorio solo funciona con el runtime bonsaiai; no es cargable en transformers, llama.cpp ni ONNX, y `config.json` no es un config de transformers.
- Licencia lfm-open-1.0: el uso comercial está restringido a grupos con ingresos anuales inferiores a 10 millones de USD.
- Los artefactos derivan de pesos cuantizados y heredan la misma licencia.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Longitud de contexto no disponible; no se recomienda para tareas que requieran ventanas largas sin verificar antes.
- El codificador de visión está fijado a 512x512; imágenes de mayor resolución requerirán redimensionado previo.
- Soporte de Windows en AMD mediante XRT marcado como "not checked yet" por el autor.
- Al ser una cuantización del modelo base, puede haber degradación de calidad frente a los pesos originales, especialmente en tareas de razonamiento o generación larga.
- No hay datos de benchmarks que permitan estimar fiabilidad ni riesgo de alucinación en producción.
- El repositorio tiene 254 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 8 de diciembre de 2026) con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-VL-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
