# bonsaiai/LFM3-Audio-2B

## Resumen

LFM3-Audio-2B es un modelo multimodal audio-texto desarrollado originalmente por Liquid AI, que combina un encoder de audio con un modelo de lenguaje de 2.000 millones de parámetros para transcribir, comprender y responder en texto a entradas de voz de hasta 30 segundos. La versión aquí descrita, publicada por bonsaiai, no es un modelo nuevo en sentido estricto: es una conversión cuantizada del original pensada para ejecutarse exclusivamente en unidades de procesamiento neuronal (NPU) de hardware de consumo, mediante la librería propia `bonsaiai`.

El interés de esta conversión radica en que permite llevar un modelo de audio y lenguaje a NPUs integradas en portátiles y equipos de sobremesa —AMD Ryzen AI con XDNA2, Apple Neural Engine y Qualcomm Hexagon— sin necesidad de GPU dedicada. Los pesos se distribuyen en formatos propietarios por arquitectura de NPU, con cuantización a 8 bits en tablas y un consumo en ejecución declarado de 2,6 GB de memoria, lo que lo sitúa en el rango de equipos con 8 GB de RAM.

La relevancia es doble: por un lado, demuestra la viabilidad de inferencia de modelos de audio en NPUs de consumo; por otro, su licencia lfm-open-1.0 impone un límite de uso comercial (solo por debajo de 10 millones de dólares de facturación anual del grupo), un dato crítico para cualquier integración en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje transformer con encoder de audio (LFM3 de Liquid AI), convertido a formatos de NPU |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el audio de entrada se limita a clips de hasta 30 segundos) |
| Tipos de cuantizacion | 8 bits en tablas (tablas de embeddings y pesos en formato q8); exportaciones específicas por NPU |
| Idiomas soportados | no disponible |
| Licencia | lfm-open-1.0 (uso comercial solo por debajo de 10 M USD de facturación anual del grupo) |
| Formato de pesos | Formatos propietarios de bonsaiai: exportación IRON para AMD XDNA2, Core AI para Apple Neural Engine, paquetes QNN para Qualcomm Hexagon; tablas safetensors auxiliares |

## Arquitectura y entrenamiento

El modelo base LFM3-Audio-2B de Liquid AI combina un encoder de audio con un modelo de lenguaje de 2.000 millones de parámetros. La model card de esta conversión no detalla la arquitectura interna del transformer ni la composición del dataset de entrenamiento, el número de tokens utilizados, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones técnicas del modelo original más allá de su naturaleza multimodal audio-texto.

La aportación técnica de esta versión de bonsaiai es la conversión y el empaquetado para NPUs: los pesos se reorganizan en tablas cuantizadas a 8 bits (`speech-tables.safetensors` de 0,67 GB y `tables.safetensors` de 0,52 GB), y el modelo se exporta a tres backends de hardware distintos —IRON para AMD XDNA2, Core AI para Apple Neural Engine y QNN para Qualcomm Hexagon—. La compilación para Apple se realiza en el primer arranque si no existe una carpeta precompilada para el chip concreto (h13g a h17g y variantes). El repositorio no incluye los pesos originales en safetensors estándar ni una configuración de transformers.

## Capacidades

- Comprensión de audio y respuesta en texto: procesa clips de hasta 30 segundos y genera respuestas textuales.
- Conversión de voz a texto y respuesta conversacional sobre el contenido del audio.
- Ejecución en NPU sin GPU dedicada, con descarga selectiva según el hardware de la máquina.
- Soporte de múltiples backends de NPU: AMD Ryzen AI (XDNA2), Apple Neural Engine y Qualcomm Hexagon (qnn-v73 y qnn-v81).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.
- La síntesis de voz no está incluida en este modelo; la model card remite a `bonsaiai-audio tts` para la salida de habla.

## Casos de uso

- Transcripción y resumen de notas de voz en aplicaciones de escritorio: el modelo procesa clips de hasta 30 segundos y devuelve texto, adecuado para dictado y actas breves en equipos con NPU.
- Asistentes de voz locales en portátiles con Ryzen AI o Snapdragon X: al ejecutarse en NPU con 2,6 GB de memoria, permite interacción por voz sin enviar audio a la nube.
- Accesibilidad en macOS: integración en aplicaciones que conviertan audio en texto en tiempo real sobre Apple Neural Engine, con compilación Core AI por chip.
- Procesamiento de audio en el borde (edge computing): despliegue en dispositivos con Qualcomm Hexagon para tareas de comprensión de voz sin conectividad.
- Análisis de grabaciones cortas en flujos de trabajo internos: por ejemplo, clasificación o extracción de información de mensajes de voz en herramientas de productividad.
- Prototipado de interfaces voz-texto en investigación: al no requerir GPU, facilita experimentos en equipos de consumo con NPUs integradas.
- En general, cualquier escenario donde el audio de entrada sea breve (≤30 s) y la salida esperada sea texto, y donde el hardware objetivo sea una NPU soportada por bonsaiai.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecución: 2,6 GB declarados por el autor para todas las plataformas NPU soportadas.
- Máquina mínima: 8 GB de memoria.
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): Linux verificado; Windows mediante XRT no verificado. Descarga de 2,79 GB (exportación IRON de 3,05 GB en el repositorio).
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27 o posterior): descarga de 2,51 GB; compilación Core AI por chip en el primer arranque (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Qualcomm Hexagon NPU (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2): Windows on Arm; descarga de 2,79 GB (paquetes de 4,31 GB en el repositorio).
- No requiere GPU dedicada; no es compatible con transformers, llama.cpp ni ONNX.
- Despliegue exclusivamente mediante la herramienta `bonsaiai` (comando `bonsaiai-chat -m LFM3-Audio-2B`), que descarga automáticamente la carpeta correspondiente a la NPU de la máquina.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrada | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| LFM3-Audio-2B (bonsaiai) | 2B | no disponible (audio ≤30 s) | Audio y texto | NPU (AMD, Apple, Qualcomm) | lfm-open-1.0 (límite 10 M USD) |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | Audio y texto | GPU/CPU (transformers) | lfm-open-1.0 |
| Whisper (variantes) | 39M–1,55B | no disponible | Audio | GPU/CPU | MIT |
| Qwen2-Audio | 7B–8B | no disponible | Audio y texto | GPU | Apache 2.0 |

La comparación con Whisper y Qwen2-Audio se ofrece como referencia de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada. La diferencia principal de esta conversión frente al modelo original es el backend de ejecución (NPU frente a GPU) y el formato de pesos.

## Limitaciones y advertencias

- Licencia lfm-open-1.0: el uso comercial solo se permite por debajo de 10 millones de dólares de facturación anual del grupo; por encima, se requiere licencia adicional de Liquid AI.
- Los archivos solo funcionan con la librería `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` incluido no es un config de transformers.
- El audio de entrada está limitado a clips de hasta 30 segundos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; se recomienda validación empírica antes de producción.
- La ruta Windows para AMD (mediante XRT) no está verificada por el autor.
- El rendimiento real en NPU (latencia, throughput, precisión tras la cuantización a 8 bits) no está publicado.
- Al ser una conversión cuantizada, puede presentar degradación respecto al modelo original en tareas de audio complejas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/LFM3-Audio-2B
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia lfm-open-1.0: https://huggingface.co/LiquidAI/LFM3-Audio-2B/blob/main/LICENSE
- Librería bonsaiai: https://github.com/shibukawa/bonsaiai
