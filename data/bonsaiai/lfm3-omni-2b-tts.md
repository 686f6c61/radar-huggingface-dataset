# bonsaiai/LFM3-Omni-2B-TTS

## Resumen

LFM3-Omni-2B-TTS es una conversión del modelo base LiquidAI/LFM3-Omni-2B (commit `21d75123f86c1f7ffb4bef1ea202710c4e7ebe67`) realizada por el usuario bonsaiai para ejecutar síntesis de voz (text-to-speech) sobre las NPU de AMD con arquitectura XDNA2, presentes en procesadores Ryzen AI Strix Point y posteriores. El modelo genera audio WAV a 24 kHz a partir de texto y conserva el decodificador de profundidad, el códec y las tablas del modelo original de LiquidAI.

La relevancia de esta ficha radica en que no se trata de un modelo independiente, sino de un artefacto de despliegue: los pesos están cuantizados y exportados en formato IRON para NPU de AMD, y solo pueden ejecutarse con la librería `bonsaiai` (repositorio `shibukawa/bonsaiai`). No es compatible con transformers, llama.cpp ni ONNX, y su `config.json` no es una configuración de transformers sino la lista de contenidos del repositorio gestionada por bonsaiai.

El modelo base tiene 2B parámetros y pertenece a la familia LFM3-Omni de LiquidAI, orientada a modelos fundacionales ligeros con capacidades multimodales. La conversión ocupa 3,2 GB en el repositorio y requiere unos 2,9 GB de memoria en ejecución y 3,3 GB de descarga en la máquina objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Exportación IRON del modelo base LFM3-Omni-2B para NPU AMD XDNA2; arquitectura interna del modelo base no disponible |
| Parametros totales | 2B (según nombre del modelo base; no confirmado en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizado (el repositorio indica `base_model:quantized`); esquema concreto no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 millones de USD de ingresos anuales del grupo) |
| Formato de pesos | Exportación IRON para AMD NPU (`amd-xdna2/lfm3-omni-2b-tts.amd-npu2/v1`); no es safetensors, GGUF ni ONNX |
| Tamano del repositorio | 3,2 GB |
| Memoria en ejecucion | 2,9 GB |
| Descarga en maquina | 3,3 GB |
| Frecuencia de salida de audio | 24 kHz (WAV) |
| Libreria de ejecucion | bonsaiai (exclusiva) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base LFM3-Omni-2B ni su proceso de entrenamiento; la model card remite explícitamente a la ficha de LiquidAI/LFM3-Omni-2B para conocer qué hace el modelo y con qué rendimiento. Lo que sí detalla es la estructura del artefacto de despliegue: una exportación IRON para NPU AMD XDNA2 ubicada en `amd-xdna2/lfm3-omni-2b-tts.amd-npu2/v1` (3,20 GB), junto con los ficheros pequeños de configuración y tokenizadores del repositorio original en `original/OWNER/NAME` y un `config.json` propio de bonsaiai que actúa como inventario de contenidos.

La conversión se realizó el 20 de diciembre de 2026 y mantiene los componentes de síntesis del modelo original: el decodificador de profundidad, el códec y las tablas de voz del LFM3-Omni-2B. La cuantización aplicada permite ejecutar el modelo en NPU sin necesidad de conversión previa por parte del usuario, y bonsaiai descarga únicamente los ficheros compatibles con la NPU de la máquina. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni técnicas de alineación como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, con salida en WAV a 24 kHz.
- Ejecución sobre NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores) mediante la librería bonsaiai.
- Reutilización del decodificador de profundidad, el códec y las tablas de voz del modelo base LFM3-Omni-2B.
- Ejecución en Linux (verificado) y Windows a través de XRT (no verificado todavía, según la model card).
- Capacidades del modelo base (razonamiento, visión, tool calling, etc.): no disponibles en la información proporcionada; la model card remite a la ficha de LiquidAI/LFM3-Omni-2B.

## Casos de uso

- Síntesis de voz local en portátiles y equipos de escritorio con Ryzen AI: el modelo permite generar audio a 24 kHz sin GPU dedicada, aprovechando la NPU XDNA2 con 2,9 GB de memoria en ejecución, lo que encaja en equipos con 8 GB de RAM.
- Asistentes de voz en aplicaciones de escritorio: integración mediante el comando `bonsaiai-audio tts -m LFM3-Omni-2B-TTS` para leer respuestas de texto en interfaces conversacionales locales.
- Accesibilidad y lectura de contenidos: conversión de documentos, noticias o correos a audio en el propio dispositivo, sin enviar texto a servicios en la nube.
- Generación de avisos y notificaciones habladas: producción de mensajes de voz para sistemas de automatización del hogar o herramientas internas que corren en hardware AMD Ryzen AI.
- Prototipado de aplicaciones de voz en entornos de desarrollo con NPU: validación de pipelines TTS antes de escalar a modelos mayores o a despliegues en servidor.
- Evaluación de despliegue en NPU para investigación: comparación de latencia y consumo entre ejecución en NPU XDNA2 y alternativas en CPU o GPU, usando el mismo modelo base cuantizado.
- Integración en flujos de lectura de código o logs: locución de resúmenes generados por otros modelos en un mismo equipo, siempre que la aplicación use la librería bonsaiai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que el rendimiento del modelo debe consultarse en la ficha de LiquidAI/LFM3-Omni-2B, ya que este repositorio contiene únicamente la conversión para NPU.

## Requisitos de hardware

- Memoria en ejecución: 2,9 GB según la model card.
- Descarga en la máquina: 3,3 GB.
- Máquina mínima: 8 GB de memoria (valor indicado por bonsaiai para seleccionar el modelo).
- NPU compatible: AMD Ryzen AI NPU con arquitectura XDNA2 (Strix Point y posteriores).
- Sistemas operativos: Linux (verificado); Windows a través de XRT (no verificado todavía).
- GPU dedicada: no requerida; el modelo está pensado para ejecutarse en NPU, no en GPU consumer ni de centro de datos.
- Opciones de despliegue: exclusivamente la librería bonsaiai (`bonsaiai-audio tts -m LFM3-Omni-2B-TTS`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni ONNX Runtime.
- Descarga manual de una parte: `hf download bonsaiai/LFM3-Omni-2B-TTS --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| bonsaiai/LFM3-Omni-2B-TTS | 2B (según nombre) | no disponible | IRON para NPU AMD XDNA2 | lfm-open-1.0 | Solo ejecutable con bonsaiai |
| LiquidAI/LFM3-Omni-2B | 2B (según nombre) | no disponible | no disponible | lfm-open-1.0 | Modelo base; su ficha contiene capacidades y rendimiento |
| Alternativas TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo solo funciona con la librería bonsaiai; no es un modelo de transformers, llama.cpp ni ONNX, y su `config.json` no es una configuración de transformers.
- La ejecución está restringida a NPU AMD XDNA2 (Ryzen AI Strix Point y posteriores); no se ha verificado el funcionamiento en Windows a través de XRT.
- La licencia lfm-open-1.0 limita el uso comercial a empresas o grupos con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere autorización.
- Al ser una conversión cuantizada derivada de los pesos originales, hereda la licencia del modelo base y puede presentar pérdidas de calidad frente al modelo sin cuantizar.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni calidad subjetiva de la voz generada.
- La arquitectura interna, la longitud de contexto y el proceso de entrenamiento del modelo base no están documentados en este repositorio; deben consultarse en la ficha de LiquidAI/LFM3-Omni-2B.
- El repositorio no incluye pesos en formatos estándar (safetensors, GGUF), lo que impide su uso fuera del ecosistema bonsaiai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/LFM3-Omni-2B-TTS
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B/blob/main/LICENSE
- Repositorio de la librería bonsaiai: https://github.com/shibukawa/bonsaiai
