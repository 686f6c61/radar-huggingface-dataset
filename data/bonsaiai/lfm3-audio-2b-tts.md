# bonsaiai/LFM3-Audio-2B-TTS

## Resumen

LFM3-Audio-2B-TTS es la conversión para unidades de procesamiento neuronal (NPU) del modelo de síntesis de voz LiquidAI/LFM3-Audio-2B, publicada por el usuario bonsaiai. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado de los pesos originales de Liquid AI cuantizados y exportados para ejecutarse sobre aceleradores de IA integrados en ordenadores de consumo: la NPU XDNA2 de los AMD Ryzen AI (Strix Point y posteriores), el Apple Neural Engine de los Mac con Core AI y la NPU Hexagon de los Qualcomm Snapdragon X y X2 en Windows on Arm.

El modelo base es un sistema de texto a voz de 2.000 millones de parámetros que genera audio WAV a 24 kHz. Esta conversión mantiene el modelo de texto en tablas de 8 bits, mientras que el depthformer y el decodificador del códec se conservan en fp16. El resultado es un paquete de aproximadamente 2,4 a 2,9 GB en ejecución, con descargas de entre 2,67 y 3,2 GB según la plataforma, lo que permite síntesis de voz local en equipos sin GPU dedicada.

Su relevancia radica en que demuestra la viabilidad de ejecutar TTS de calidad en NPUs de portátiles y mini-PC, un segmento donde tradicionalmente el coste energético y la latencia de la inferencia en CPU eran prohibitivos. La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de texto a voz basado en el transformer LFM3-Audio-2B, con depthformer y decodificador de códec; exportado para NPU |
| Parámetros totales | 2.000 millones (modelo base) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Tablas de 8 bits para el modelo de texto; fp16 para depthformer y decodificador del códec |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Exportaciones propietarias de bonsaiai: IRON para AMD XDNA2, Core AI para Apple Neural Engine, paquetes QNN para Qualcomm Hexagon; tablas en safetensors |
| Frecuencia de muestreo de audio | 24 kHz (WAV) |
| Tamaño del repositorio | 12,4 GB |
| Librería de ejecución | bonsaiai (no compatible con transformers, llama.cpp ni ONNX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Audio-2B más allá de que combina un modelo de texto, un depthformer y un decodificador de códec de audio. Esta conversión no aporta datos sobre el entrenamiento original: no se especifican el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo base como decodificación especulativa o atención lineal.

Lo que sí describe la model card es el proceso de conversión: el modelo de texto se compila en tablas de 8 bits, mientras que el depthformer y el decodificador del códec se mantienen en fp16. Cada plataforma recibe una exportación específica: IRON para la NPU AMD XDNA2 (mismos ficheros en Linux y Windows), Core AI para el Apple Neural Engine (compilado en el Mac la primera vez, o precompilado por chip en carpetas `coreai-<chip>`), y paquetes QNN precompilados para los drivers HTP de Qualcomm (qnn-v73 para Snapdragon X y qnn-v81 para Snapdragon X2). La carpeta `any` contiene las tablas de embeddings y el tokenizador compartidos por todas las NPU, de modo que no se descarga el checkpoint original.

## Capacidades

- Síntesis de voz a partir de texto, generando audio WAV a 24 kHz.
- Ejecución local sobre NPU sin GPU dedicada, con consumo de memoria de 2,4 a 2,9 GB.
- Despliegue multiplataforma: AMD Ryzen AI (XDNA2), Apple Silicon (Neural Engine) y Qualcomm Snapdragon X/X2 (Hexagon).
- Descarga selectiva: bonsaiai detecta la NPU de la máquina y descarga solo la exportación correspondiente.
- Soporte de ejecución en Linux (verificado en AMD) y macOS 27 o posterior; Windows on Arm mediante drivers QNN y Windows con XRT para AMD (no verificado según la model card).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad más allá del propio audio generado.

## Casos de uso

- Lectura de documentos en local: convertir artículos, informes o correos en audio para escucharlos sin conexión, aprovechando que el modelo cabe en la memoria de un portátil con NPU y no requiere GPU.
- Asistentes de voz en aplicaciones de escritorio: integrar síntesis de voz en herramientas de productividad para macOS o Windows on Arm, con latencia baja al ejecutarse sobre el Neural Engine o la NPU Hexagon.
- Accesibilidad: generar audio para personas con discapacidad visual a partir de texto seleccionado en el sistema, sin depender de servicios en la nube ni enviar contenido sensible a terceros.
- Sistemas de navegación o avisos por voz en dispositivos embebidos: usar la exportación QNN en equipos Snapdragon para anuncios hablados en tiempo real dentro de aplicaciones de movilidad.
- Prototipado de interfaces conversacionales: validar flujos de voz en un mini-PC con Ryzen AI antes de escalar a infraestructura con GPU, reduciendo el coste de iteración.
- Privacidad en sectores regulados: síntesis de voz para transcripciones médicas o legales en equipos locales, donde el procesamiento en NPU evita el envío de datos a la nube.
- Generación de audiolibros o pódcast de prueba: producir borradores de narración en un Mac con Neural Engine para revisar guiones antes de una producción final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo original (LiquidAI/LFM3-Audio-2B) para conocer su calidad, pero no incluye métricas de MOS, WER ni comparativas de latencia o throughput en NPU.

## Requisitos de hardware

- Memoria en ejecución: 2,4 GB en Apple Neural Engine; 2,9 GB en AMD XDNA2 y Qualcomm Hexagon.
- Descarga e instalación: 2,67 GB en Mac, 3,2 GB en AMD y Qualcomm.
- Memoria mínima de la máquina: 8 GB en las tres plataformas según la model card.
- AMD: NPU Ryzen AI XDNA2 (Strix Point y posteriores); Linux verificado, Windows mediante XRT no verificado.
- Apple: cualquier Mac con Core AI y macOS 27 o posterior; carpetas precompiladas para M1 (h13g), M2 (h14g), M3 (h15g), M4 (h16g) y M5 (h17g), incluidas variantes c/s/d.
- Qualcomm: Snapdragon X (qnn-v73) y Snapdragon X2 (qnn-v81) en Windows on Arm.
- Despliegue: exclusivamente mediante la herramienta bonsaiai (`bonsaiai-audio tts -m LFM3-Audio-2B-TTS`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Audio-2B-TTS (esta ficha) | 2.000 M | no disponible | NPU AMD, Apple, Qualcomm | lfm-open-1.0 | Hugging Face, solo vía bonsaiai |
| LiquidAI/LFM3-Audio-2B | 2.000 M | no disponible | GPU/CPU convencional | lfm-open-1.0 | Hugging Face |
| Alternativas TTS open source de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de rendimiento ni de otros modelos comparables, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia total de la herramienta bonsaiai: los ficheros no funcionan con transformers, llama.cpp ni ONNX, y el `config.json` no es un config de transformers.
- Licencia restrictiva: el uso comercial solo se permite a organizaciones con ingresos anuales inferiores a 10 millones de dólares; por encima de ese umbral es necesario negociar con Liquid AI.
- Idiomas soportados no documentados en esta conversión; no se puede asumir cobertura multilingüe sin consultar la ficha del modelo base.
- No hay información sobre sesgos, riesgo de alucinación en la síntesis ni calidad subjetiva del audio generado.
- Compatibilidad de plataformas parcialmente verificada: Windows con XRT para AMD no está comprobado según la model card.
- El modelo requiere descargar entre 2,67 y 3,2 GB y reservar 8 GB de memoria de máquina, lo que excluye equipos de gama baja.
- Al ser una conversión cuantizada, puede haber degradación de calidad respecto al modelo original en fp16, no cuantificada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B-TTS
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia lfm-open-1.0: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
