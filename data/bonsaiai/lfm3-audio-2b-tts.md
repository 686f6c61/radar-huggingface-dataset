# bonsaiai/LFM3-Audio-2B-TTS

## Resumen

LFM3-Audio-2B-TTS es una conversión del modelo de texto a voz LiquidAI/LFM3-Audio-2B, publicada por el usuario bonsaiai, orientada específicamente a la ejecución en unidades de procesamiento neuronal (NPU) de distintos fabricantes: AMD XDNA2 (Ryzen AI), Apple Neural Engine y Qualcomm Hexagon. No es un modelo nuevo entrenado desde cero, sino una redistribución cuantizada y empaquetada del checkpoint original de LiquidAI (commit `2d6c1f99c129b3ef07a8d168bc0ff08e2bdb93f1`), preparada para que el runtime bonsaiai la ejecute sin necesidad de conversión previa.

El paquete contiene el modelo de texto en tablas de 8 bits, el depthformer y el decodificador de códec en fp16, y genera audio WAV a 24 kHz a partir de texto. Su relevancia radica en que demuestra la viabilidad de ejecutar TTS de 2B parámetros en hardware de consumo con NPU integrada (8 GB de memoria mínima), sin depender de GPU dedicada ni de la nube.

La licencia es la del modelo original, lfm-open-1.0, que restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares. El repositorio ocupa 13,9 GB en total, aunque cada máquina descarga únicamente la carpeta correspondiente a su NPU (entre 2,67 y 5,48 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LiquidAI/LFM3-Audio-2B; el paquete incluye modelo de texto, depthformer y decodificador de códec) |
| Parametros totales | 2B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Tablas de 8 bits para el modelo de texto; fp16 para depthformer y decodificador de códec |
| Idiomas soportados | No disponibles |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones USD de ingresos anuales del grupo) |
| Formato de pesos | Exportaciones específicas por NPU: IRON (AMD), Core AI (Apple), QNN (Qualcomm), ggml-hexagon (GGUF), safetensors (tablas compartidas) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LiquidAI/LFM3-Audio-2B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la estructura del paquete de conversión: el modelo de texto se almacena en tablas cuantizadas a 8 bits, mientras que el depthformer (componente de generación de profundidad/estructura acústica) y el decodificador del códec de audio se mantienen en fp16. Las tablas compartidas (`speech-tables.safetensors`, 0,67 GB) contienen los embeddings y el tokenizador, de modo que ninguna máquina necesita descargar el checkpoint original completo.

La innovación técnica principal de este repositorio no está en el modelo en sí, sino en el empaquetado multiplataforma para NPUs: exportaciones IRON para AMD XDNA2 (3,20 GB), Core AI para Apple Neural Engine (compilable en el dispositivo o precompilado por chip: h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d), paquetes QNN para Qualcomm Hexagon v73 y v81 (3,92 GB cada uno) y un paquete ggml-hexagon en formato GGUF (1,57 GB). Los paquetes QNN incluyen los contextos ya compilados por el driver del HTP, evitando compilación en tiempo de ejecución.

## Capacidades

- Generación de voz (text-to-speech) a partir de texto, con salida en WAV a 24 kHz.
- Ejecución nativa en NPU sin conversión previa por parte del usuario.
- Compatibilidad con cuatro backends de hardware: AMD Ryzen AI (XDNA2, Strix Point y posteriores), Apple Neural Engine (macOS 27 o superior), Qualcomm Hexagon v73/v81 (Windows on Arm) y Hexagon vía ggml (cualquier HTP).
- Descarga selectiva por carpeta: el runtime bonsaiai detecta el NPU de la máquina y descarga solo los artefactos necesarios.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz local en portátiles con NPU: en un portátil con Ryzen AI o Snapdragon X, el modelo genera audio TTS sin GPU dedicada, con 2,9 a 3,5 GB de memoria en ejecución, adecuado para asistentes de escritorio que deben funcionar sin conexión.
- Lectura de contenido en aplicaciones de accesibilidad: integración en lectores de pantalla o herramientas de lectura de documentos en macOS con Apple Neural Engine, aprovechando la compilación Core AI por chip para reducir la latencia de arranque.
- Generación de locuciones para vídeo y podcast en flujos de edición local: el modelo produce WAV a 24 kHz directamente desde texto, lo que permite generar narraciones sin enviar guiones a servicios en la nube.
- Prototipado de interfaces de voz en Windows on Arm: los paquetes QNN v73/v81 ya compilados permiten desplegar TTS en dispositivos Snapdragon X sin cadena de compilación adicional.
- Automatización de avisos y notificaciones habladas en aplicaciones de escritorio: con 8 GB de memoria mínima de máquina, el modelo cabe en equipos de gama media y puede generar mensajes cortos bajo demanda.
- Evaluación de TTS en entornos con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo con el runtime bonsaiai, el texto de entrada no sale de la máquina, lo que resulta adecuado para datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria mínima de máquina: 8 GB en todos los backends documentados.
- Memoria en ejecución: 2,9 GB (AMD Ryzen AI XDNA2), 2,4 GB (Apple Neural Engine), 3,5 GB (Qualcomm Hexagon QNN y ggml-hexagon).
- Descarga necesaria: 3,2 GB (AMD), 2,67 GB (Apple), 5,48 GB (Qualcomm).
- GPU dedicadas: no aplica; el paquete está diseñado exclusivamente para NPUs. No funciona con transformers, llama.cpp ni ONNX según la model card.
- Hardware compatible: AMD Ryzen AI XDNA2 (Strix Point y posteriores) en Linux (Windows vía XRT no verificado); Apple Neural Engine en macOS 27 o superior; Qualcomm Hexagon v73 (Snapdragon X) y v81 (Snapdragon X2) en Windows on Arm; cualquier HTP de Hexagon mediante ggml.
- Despliegue: exclusivamente mediante el runtime bonsaiai (`bonsaiai-audio tts -m LFM3-Audio-2B-TTS`). Descarga manual de una carpeta con `hf download bonsaiai/LFM3-Audio-2B-TTS --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-Audio-2B-TTS (bonsaiai) | 2B (no verificado) | No disponible | NPU (AMD, Apple, Qualcomm) | lfm-open-1.0 | Conversión cuantizada del modelo de LiquidAI; solo runtime bonsaiai |
| LiquidAI/LFM3-Audio-2B (original) | 2B | No disponible | GPU/CPU (transformers) | lfm-open-1.0 | Modelo base sin cuantizar; referencia de calidad y capacidades |
| Otros TTS open source de tamano similar | No disponible | No disponible | Variable | Variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo funciona con el runtime bonsaiai; no es compatible con transformers, llama.cpp ni ONNX, lo que limita su integración en pipelines estándar.
- La licencia lfm-open-1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares (considerando todo el grupo empresarial); por encima de ese umbral se requiere licencia adicional de LiquidAI.
- Al ser una conversión cuantizada (tablas de 8 bits en el modelo de texto), la calidad de la voz puede diferir de la del modelo original en fp16/bf16; no se publican métricas comparativas.
- No se documentan los idiomas soportados; la model card original de LiquidAI no está incluida en la información disponible.
- El soporte de Windows para AMD XDNA2 (vía XRT) está marcado como no verificado; solo Linux está comprobado.
- En Apple, un Mac sin carpeta `coreai-<chip>` debe compilar `coreai` la primera vez, lo que añade latencia inicial.
- No se dispone de datos sobre sesgos, tasas de alucinación o fidelidad de la síntesis; se recomienda evaluar con muestras propias antes de producción.
- El recuento de parámetros de 2B proviene del nombre del modelo base y no ha sido verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B-TTS
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Runtime bonsaiai: https://github.com/shibukawa/bonsaiai
