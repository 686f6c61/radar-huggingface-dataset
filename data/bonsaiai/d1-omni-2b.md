# bonsaiai/d1-Omni-2B

## Resumen

d1-Omni-2B es un modelo multimodal de Liquid AI que combina el modelo de lenguaje d1 con un codificador de audio y un codificador de visión, capaz de responder preguntas sobre imágenes, clips de vídeo y de procesar preguntas formuladas como audio. El repositorio bonsaiai/d1-Omni-2B no es el modelo original, sino una conversión cuantizada del mismo realizada por bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) de AMD (XDNA2, presente en Ryzen AI Strix Point y posteriores) y en el Neural Engine de Apple mediante Core AI.

La relevancia de esta conversión reside en que permite ejecutar un modelo multimodal de 2B parámetros en hardware de consumo con NPU integrada, sin necesidad de GPU dedicada, con un consumo de memoria de aproximadamente 2,8 GB en ejecución y una descarga de entre 2,6 y 2,75 GB según la plataforma. No es un modelo compatible con transformers, llama.cpp ni ONNX: requiere el runtime propietario bonsaiai y su propio formato de pesos.

La licencia heredada del modelo base es lfm-open-1.0, que permite uso comercial solo por debajo de 10 millones de dólares de facturación anual del grupo empresarial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/d1-Omni-2B (transformer multimodal con codificador de audio y vision); conversion NPU propietaria de bonsaiai |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (export AMD NPU2), LUT8 con ventana 512 (export Core AI), export de audio y vision a 512x512 |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de facturacion anual del grupo) |
| Formato de pesos | Propietario bonsaiai: carpetas `amd-xdna2` (IRON), `coreai`/`coreai-<chip>` (Core AI), `any/tables.safetensors`, `any/tokenizer`; no compatible con safetensors estandar, GGUF ni ONNX |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-Omni-2B es un modelo multimodal de 2B parámetros que integra un modelo de lenguaje d1 (familia LFM de Liquid AI) con un codificador de audio y un codificador de visión. Esta conversión concreta descompone el modelo en tres exportaciones independientes para Core AI: el modelo de lenguaje (`d1-lfm3-r1-lut8-s512`, 1,49 GB), el codificador de audio (`lfm3-audio-encoder-r1-3000`, 0,23 GB) y el codificador de visión (`lfm3-vision-r1-512x512`, 0,38 GB). Para AMD se ofrece un único export IRON cuantizado a q4 de 2,75 GB. Las tablas de embeddings y el tokenizador se comparten en la carpeta `any`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La conversión de bonsaiai aplica cuantización (q4 para AMD, LUT8 con ventana 512 para Core AI) y compilación ahead-of-time por chip Apple (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d). La innovación técnica destacable es la exportación a formatos ejecutables directamente sobre NPU sin conversión previa por parte del usuario.

## Capacidades

- Generación de texto y razonamiento conversacional (heredado del modelo d1).
- Comprensión de imágenes y respuesta a preguntas sobre ellas mediante el codificador de visión a 512x512.
- Comprensión de clips de vídeo (preguntas sobre clips).
- Procesamiento de audio: preguntas formuladas como clip de audio mediante el codificador de audio.
- Conversación multimodal multi-turno a través de la CLI `bonsaiai-chat systemone`.
- Ejecución en NPU sin GPU dedicada (AMD XDNA2 y Apple Neural Engine).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente de voz local en portátil con NPU: el codificador de audio permite formular preguntas habladas y recibir respuestas de texto sin enviar audio a la nube, con un consumo de 2,8 GB de memoria en una máquina de 8 GB.
- Descripción y análisis de imágenes en el dispositivo: el codificador de visión a 512x512 permite responder preguntas sobre capturas, fotos o diagramas en un Mac con Neural Engine, útil para herramientas de accesibilidad o anotación local.
- Análisis de clips cortos de vídeo: preguntas sobre fragmentos de vídeo en flujos de vigilancia local o revisión de material audiovisual sin subir el contenido a servidores externos.
- Transcripción y comprensión de reuniones: al procesar audio directamente, puede resumir o responder preguntas sobre grabaciones en equipos sin GPU dedicada.
- Prototipado de aplicaciones multimodales en hardware de consumo: desarrolladores que quieran validar una experiencia de voz+visión en un Ryzen AI o un Mac M-series sin infraestructura cloud.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en NPU local, encaja en escenarios donde el audio o las imágenes no pueden salir del dispositivo (sanidad, legal, industria).
- Integración en herramientas de escritorio: la CLI `bonsaiai-chat systemone` y la resolución automática del repositorio por `models.yaml` facilitan incorporar el modelo a scripts y asistentes de línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,8 GB en ambas plataformas (AMD y Apple).
- Memoria mínima de la máquina para la que bonsaiai selecciona el modelo: 8 GB.
- Descarga: 2,75 GB en AMD Ryzen AI (XDNA2) y 2,62 GB en Apple Neural Engine.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows a través de XRT no verificado todavía. Export IRON q4 de 2,75 GB.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; carpetas `coreai-<chip>` precompiladas para M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g), M5 (h17g) y variantes c/s/d. Un Mac sin carpeta específica compila `coreai` la primera vez.
- No requiere GPU dedicada; no está pensado para A100, H100 ni RTX 4090.
- Despliegue: exclusivamente mediante el runtime bonsaiai (repositorio github.com/shibukawa/bonsaiai); no compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Ejecucion en NPU |
|---|---|---|---|---|---|
| bonsaiai/d1-Omni-2B | 2B | no disponible | texto, vision, audio | lfm-open-1.0 (comercial < 10 M USD) | Si (AMD XDNA2, Apple ANE) |
| LiquidAI/d1-Omni-2B (original) | 2B | no disponible | texto, vision, audio | lfm-open-1.0 | No (requiere conversion) |
| Alternativas de 2B multimodales en NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta conversión y el modelo original ni con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo transformers, llama.cpp ni ONNX: `config.json` es una lista propia de bonsaiai, no una configuración estándar. Solo funciona con el runtime bonsaiai.
- La licencia lfm-open-1.0 restringe el uso comercial a empresas con facturación anual inferior a 10 millones de dólares (considerando todo el grupo). Por encima de ese umbral se requiere licencia adicional de Liquid AI.
- Al ser una conversión cuantizada (q4 en AMD, LUT8 en Core AI), cabe esperar cierta pérdida de calidad frente al modelo original; no se han publicado evaluaciones que cuantifiquen esa degradación.
- El soporte en Windows para AMD XDNA2 está marcado como no verificado; solo Linux está comprobado.
- En Apple, la primera ejecución en un chip sin carpeta precompilada implica una compilación en el dispositivo.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en esta ficha.
- La longitud de contexto no está documentada; conviene consultar la model card del modelo original antes de diseñar flujos con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/d1-Omni-2B
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Licencia: https://huggingface.co/LiquidAI/d1-Omni-2B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
