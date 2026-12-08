# bonsaiai/LFM3-Audio-2B-TTS

## Resumen

LFM3-Audio-2B-TTS es una conversión del modelo LiquidAI/LFM3-Audio-2B de Liquid AI orientada a la síntesis de voz (text-to-speech) sobre unidades de procesamiento neuronal (NPU) locales. El repositorio lo publica bonsaiai, un runtime especializado que ejecuta modelos directamente en aceleradores de hardware en lugar de en GPUs convencionales. El modelo base tiene 2.000 millones de parámetros y produce audio WAV a 24 kHz a partir de texto.

La relevancia de esta ficha radica en su enfoque de despliegue: no es un modelo transformable a llama.cpp, ONNX o transformers, sino un paquete de artefactos precompilados para la NPU XDNA2 de AMD (Ryzen AI, Strix Point y posteriores) y para el Neural Engine de Apple vía Core AI. Esto permite ejecutar TTS en portátiles y equipos de escritorio sin GPU dedicada, con un consumo de memoria en ejecución de entre 2,4 y 2,9 GB según la plataforma.

Conviene subrayar que este repositorio no aporta información propia sobre capacidades, calidad o benchmarks del modelo: remite explícitamente a la model card del modelo original de Liquid AI. Lo que contiene es la cuantización y exportación necesarias para que bonsaiai lo ejecute en NPU sin conversión previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en esta ficha (modelo base LFM3-Audio-2B de Liquid AI; incluye text model, depthformer y codec decoder) |
| Parametros totales | 2.000 millones (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Text model en tablas de 8 bits (lut8); depthformer y codec decoder en fp16 |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Artefactos propios de bonsaiai: export IRON para AMD XDNA2, export Core AI para Apple Neural Engine, tablas safetensors (`any/speech-tables.safetensors`) |
| Tamano del repositorio | 5,9 GB |
| Salida de audio | WAV a 24 kHz |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo base LFM3-Audio-2B de Liquid AI combina un modelo de texto, un depthformer y un decodificador de codec de audio. En esta conversión, el modelo de texto se almacena en tablas de 8 bits (lut8, con parámetros q1 y q64 y tamaño de código 2048), mientras que el depthformer y el decodificador de codec se mantienen en fp16. Los artefactos se dividen en carpetas por plataforma: `amd-xdna2` contiene la exportación IRON para la NPU de AMD (3,20 GB), y `coreai` contiene las exportaciones Core AI (modelo principal de 1,75 GB, depthformer de 0,17 GB y codec de 0,07 GB). La carpeta `any` aloja las tablas de embeddings y el tokenizador compartidos por todas las NPU (0,67 GB).

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. Tampoco se detalla ninguna innovación técnica de decodificación más allá de la propia cuantización y exportación a NPU. El commit del modelo base referenciado es `2d6c1f99c129b3ef07a8d168bc0ff08e2bdb93f1`.

## Capacidades

- Síntesis de voz a partir de texto, con salida en formato WAV a 24 kHz.
- Ejecución en NPU sin conversión previa por parte del usuario: el runtime bonsaiai localiza el repositorio y descarga solo los artefactos que la NPU de la máquina puede ejecutar.
- Soporte de dos plataformas de aceleración: AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores) en Linux, y Apple Neural Engine vía Core AI en macOS 27 y posteriores.
- Compilación anticipada por chip en Apple (`coreai-h13g` para M1, `h14g` para M2, `h15g` para M3, `h16g` para M4, `h17g` para M5, con variantes c/s/d); los Mac sin carpeta específica compilan `coreai` la primera vez.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en la documentación proporcionada.

## Casos de uso

- Lectura por voz de documentos en local: el modelo genera audio WAV a 24 kHz a partir de texto y se ejecuta en la NPU del propio equipo, lo que permite convertir artículos, informes o apuntes en audio sin enviar el contenido a servicios en la nube.
- Accesibilidad en portátiles sin GPU: al requerir entre 2,4 y 2,9 GB de memoria en ejecución, puede integrarse en lectores de pantalla o asistentes de accesibilidad en equipos Ryzen AI o Mac con Neural Engine.
- Asistentes de voz embebidos en aplicaciones de escritorio: la ejecución en NPU libera la CPU y la GPU para el resto de la aplicación, lo que resulta adecuado para interfaces conversacionales que necesitan síntesis de voz continua.
- Generación de audiolibros o pódcast de forma privada: el procesamiento completamente local evita la exposición de textos confidenciales y permite procesar lotes de contenido sin coste por token de API.
- Prototipado de interfaces de voz en investigación: la disponibilidad de artefactos precompilados para dos familias de NPU facilita experimentar con TTS en hardware de consumo sin configurar cadenas de conversión.
- Integración en pipelines de automatización de escritorio: mediante el comando `bonsaiai-audio tts -m LFM3-Audio-2B-TTS`, se puede invocar la síntesis desde scripts para generar avisos hablados, resúmenes o notificaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión remite explícitamente a la model card del modelo original de Liquid AI para conocer su calidad y rendimiento.

## Requisitos de hardware

- Memoria en ejecución: 2,9 GB en AMD Ryzen AI NPU (XDNA2) y 2,4 GB en Apple Neural Engine.
- Descarga por plataforma: 3,2 GB en AMD XDNA2 y 2,67 GB en Apple Core AI.
- Memoria mínima de la máquina: 8 GB en ambos casos.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores), en Linux (verificado); Windows mediante XRT (no verificado todavía).
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; se ofrecen compilaciones por chip para M1 a M5 y sus variantes c/s/d.
- No requiere GPU dedicada: el diseño está orientado a la NPU del equipo.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-audio tts -m LFM3-Audio-2B-TTS`); no es compatible con transformers, llama.cpp ni ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos TTS que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio solo funciona con el runtime bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es una configuración de transformers.
- La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de USD (considerando todo el grupo); por encima de ese umbral no se permite el uso comercial.
- Los artefactos son derivados cuantizados del modelo base y quedan sujetos a la misma licencia.
- La ejecución en Windows mediante XRT no está verificada; solo Linux está comprobado en la plataforma AMD.
- En Apple, los Mac sin compilación específica por chip deben compilar `coreai` la primera vez, lo que añade un paso inicial.
- No se dispone de información sobre sesgos, riesgo de alucinación, cobertura idiomática ni limitaciones de contexto del modelo base en esta ficha.
- La calidad y fidelidad de la síntesis dependen del modelo original de Liquid AI; esta conversión no aporta métricas propias de evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B-TTS
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
