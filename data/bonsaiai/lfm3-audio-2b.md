# bonsaiai/LFM3-Audio-2B

## Resumen

LFM3-Audio-2B es un modelo multimodal de audio a texto desarrollado originalmente por Liquid AI, que combina un modelo de lenguaje LFM3 con un codificador de audio capaz de procesar clips de hasta 30 segundos y generar respuestas en texto. La versión aquí descrita es una conversión realizada por bonsaiai (repositorio `bonsaiai/LFM3-Audio-2B`) orientada a la ejecución en NPUs de consumo, no en GPU convencionales.

El repositorio empaqueta los pesos cuantizados en formatos específicos para distintas unidades de procesamiento neuronal: AMD XDNA2 (Ryzen AI Strix Point y posteriores), Apple Neural Engine (Mac con Core AI), Qualcomm Hexagon (Snapdragon X y X2) y una variante GGUF para Hexagon vía ggml. Con 1.728.801.600 parámetros en los metadatos del Hub y un tamaño de repositorio de 28,4 GB que incluye múltiples exportaciones, el modelo está pensado para despliegue en local en equipos con 8 GB de memoria y NPUs integradas.

Su relevancia actual radica en que demuestra la viabilidad de ejecutar modelos de audio-lenguaje de ~1,7B parámetros en hardware de consumo sin GPU dedicada, con descargas que van desde 2,51 GB (Apple Neural Engine) hasta 5,59 GB (Qualcomm Hexagon), y sin necesidad de conversión previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje LFM3 (Liquid AI) con codificador de audio; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128.000 tokens en las exportaciones AMD (`c128000`); 64.512 en la variante reducida (`c64512`); clips de audio de hasta 30 segundos |
| Tipos de cuantizacion | 8 bits en tablas (texto); q4 en exportaciones AMD; LUT8 agrupado con q8/q128 en Core AI; GGUF en Hexagon vía ggml |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-1.0 (licencia propia de Liquid AI) |
| Formato de pesos | safetensors (tablas), exportaciones IRON para AMD, Core AI para Apple, paquetes QNN para Qualcomm, GGUF para ggml-hexagon |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM3-Audio-2B (commit `2d6c1f99c129b3ef07a8d168bc0ff08e2bdb93f1`), un modelo de la familia LFM3 de Liquid AI que incorpora un codificador de audio para tareas de audio-texto-a-texto. La información disponible no detalla la arquitectura interna del transformer (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento (tokens, composición del dataset, uso de RLHF o DPO).

La contribución de este repositorio es exclusivamente de despliegue: conversión de los pesos originales a formatos ejecutables en NPUs. Las exportaciones incluyen el codificador de audio (`lfm3-audio-encoder-r1-3000.coreai`) y el modelo de lenguaje con tablas cuantizadas en 8 bits (`lfm3-r1-lut8-grouped-p8192-c128000-q8-q128-last.coreai`). Para AMD se ofrecen exportaciones IRON con cuantización q4 y distintas longitudes de contexto (128.000, 64.512 y la variante base). Para Qualcomm se distribuyen contextos precompilados por el driver del HTP (v73 para Snapdragon X, v81 para Snapdragon X2), evitando compilación en el dispositivo.

## Capacidades

- Generación de texto a partir de audio: transcripción, descripción y respuesta conversacional sobre clips de hasta 30 segundos.
- Procesamiento de audio-texto-a-texto (pipeline `audio-text-to-text`).
- Conversación multi-turno (etiqueta `conversational`).
- Respuestas en texto; la síntesis de voz (TTS) se delega a `bonsaiai-audio tts`, no al modelo.
- Ejecución en NPUs de consumo sin GPU dedicada.
- Compatible con endpoints (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, matemáticas avanzadas ni multilingüismo en la información disponible.

## Casos de uso

- Transcripción y resumen de notas de voz en local: el modelo procesa clips de hasta 30 segundos y devuelve texto, adecuado para aplicaciones de dictado o actas de reunión en equipos con NPU integrada y 8 GB de memoria.
- Asistentes de voz en portátiles con Ryzen AI: la exportación XDNA2 (descarga de 2,79 GB, 3,5 GB en ejecución) permite integrar un asistente conversacional de audio sin GPU dedicada en Linux.
- Aplicaciones de accesibilidad en macOS: la exportación Core AI (2,51 GB de descarga, 2,6 GB en ejecución) se ejecuta en el Neural Engine de cualquier Mac con Core AI, útil para subtitulado o lectura de mensajes de voz.
- Procesamiento de audio en Windows on Arm: los paquetes QNN v73/v81 (5,59 GB) y la variante ggml-hexagon permiten desplegar el modelo en Snapdragon X/X2 sin compilación previa en el dispositivo.
- Clasificación y etiquetado de audio conversacional: el modelo puede generar descripciones textuales de clips cortos para pipelines de moderación o indexación de contenido.
- Prototipado de interfaces voz-texto en dispositivos de borde: al ejecutarse en NPU con 8 GB de RAM, es adecuado para demos y pruebas de concepto en hardware de consumo antes de escalar a servidores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria en ejecución: 3,5 GB en AMD Ryzen AI NPU (XDNA2), 2,6 GB en Apple Neural Engine, 3,3 GB en Qualcomm Hexagon NPU (QNN y ggml-hexagon).
- Memoria mínima de máquina: 8 GB según la tabla del repositorio.
- Descarga por plataforma: 2,79 GB (AMD XDNA2), 2,51 GB (Apple Core AI), 5,59 GB (Qualcomm QNN v73/v81 y ggml-hexagon).
- Hardware soportado: AMD Ryzen AI NPU (Strix Point y posteriores, Linux verificado; Windows vía XRT no verificado), Apple Neural Engine (macOS 27 o posterior, chips M1 a M5 y variantes c/s/d), Qualcomm Hexagon NPU (Snapdragon X con qnn-v73, Snapdragon X2 con qnn-v81, Windows on Arm).
- No requiere GPU dedicada; no hay datos de ejecución en A100, H100 o RTX 4090 porque el formato no es compatible con transformers, llama.cpp ni ONNX.
- Despliegue: exclusivamente mediante la librería `bonsaiai` (`bonsaiai-chat -m LFM3-Audio-2B`). Descarga selectiva con `hf download bonsaiai/LFM3-Audio-2B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en NPU de consumo |
|---|---|---|---|---|
| bonsaiai/LFM3-Audio-2B | 1.728.801.600 | Hasta 128.000 tokens (exportacion AMD); audio de 30 s | lfm-open-1.0 | Si (AMD XDNA2, Apple ANE, Qualcomm Hexagon) |
| LiquidAI/LFM3-Audio-2B (original) | No disponible en la informacion | No disponible | lfm-open-1.0 | No documentada en la informacion |
| Alternativas de audio-texto de tamano similar | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría, por lo que la comparativa se limita al modelo base original y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Los archivos solo funcionan con la librería `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX. `config.json` es la lista de contenidos de bonsaiai, no una configuración de transformers.
- Licencia lfm-open-1.0: uso comercial permitido únicamente por debajo de 10 millones de dólares de ingresos anuales del grupo completo. Por encima de ese umbral se requiere licencia adicional.
- Los pesos aquí incluidos son derivados cuantizados del modelo original y quedan sujetos a la misma licencia.
- Clips de audio limitados a 30 segundos; no se especifica manejo de audio más largo.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información específica en la model card proporcionada.
- La exportación para Windows en AMD vía XRT no está verificada (solo Linux está comprobado).
- El repositorio ocupa 28,4 GB en total, pero cada máquina descarga solo la carpeta de su NPU (entre 2,51 y 5,59 GB).
- No hay benchmarks publicados que permitan estimar la calidad frente al modelo original sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
