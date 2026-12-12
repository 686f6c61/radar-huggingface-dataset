# bonsaiai/gpt-oss-20b

## Resumen

`bonsaiai/gpt-oss-20b` es una conversión del modelo `openai/gpt-oss-20b` (mezcla de expertos de 21B de parámetros totales y 3,6B activos) realizada por el usuario bonsaiai para ejecutarlo en unidades de procesamiento neuronal (NPU) en lugar de GPU. El repositorio no contiene el modelo original en formato transformers ni GGUF, sino un conjunto de exportaciones específicas para el motor de inferencia bonsaiai, con pesos adaptados a AMD XDNA2 (Ryzen AI, Strix Point y posteriores) y al Apple Neural Engine mediante Core AI.

El interés de esta ficha radica en que demuestra una vía poco habitual de despliegue de modelos de lenguaje de gran tamaño: en lugar de cuantizar para GPU de consumo, redistribuye los expertos del MoE entre la NPU y la CPU, mantiene los expertos en su cuantización MXFP4 de 4 bits original y usa tablas de 8 bits para la atención y de 6 bits para la capa de salida. El resultado es un paquete de 45,2 GB en el repositorio que se descarga de forma selectiva (entre 12,44 y 19,64 GB según la plataforma) y que puede ejecutarse en máquinas con 16 GB de memoria.

La licencia es Apache 2.0, heredada del modelo original de OpenAI, y el modelo conserva el modo de razonamiento previo característico de la familia gpt-oss. No se dispone de información sobre idiomas soportados ni de resultados de benchmarks en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, exportada para NPU (IRON para AMD XDNA2, Core AI para Apple Neural Engine) |
| Parámetros totales | 21B |
| Parámetros activos | 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos en MXFP4 de 4 bits (sin recuantizar), atención en tablas de 8 bits, capa de salida en tablas de 6 bits con una escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai (carpetas `amd-xdna2`, `coreai`, `any`), no safetensors estándar de transformers ni GGUF; incluye `tables.safetensors` y tokenizer aparte |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b`, una mezcla de expertos con 21B de parámetros totales de los que 3,6B están activos por token. Esta conversión no reentrena ni modifica los pesos más allá de la cuantización: los expertos se conservan en su formato MXFP4 de 4 bits original, la atención se almacena en tablas de 8 bits y la capa de salida en tablas de 6 bits, con una escala por fila. La conversión se realizó sobre el commit `6cee5e81ee83917806bbde320786a8fb61efebee` del repositorio original.

La innovación técnica principal es la distribución del cómputo entre la NPU y la CPU. En un Mac con Core AI, los expertos se ejecutan en la CPU y se conectan en memoria: en máquinas de 24 GB o más se cargan todos, mientras que en 16 GB se cargan aproximadamente 4 GB (los expertos que todo texto ejecuta y los que la aplicación usa con más frecuencia), con menos aún si el sistema tiene poca memoria. En AMD XDNA2 el modelo se exporta mediante IRON. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el proceso de alineación (RLHF/DPO) en la información proporcionada, ya que corresponden al modelo original de OpenAI.

## Capacidades

- Generación de texto con razonamiento previo: el modelo siempre razona primero, con un modo de bajo esfuerzo activable mediante `no_think` (etiquetas think).
- Razonamiento multi-paso y descomposición de problemas, heredado del modelo base gpt-oss-20b.
- Generación de código y matemáticas, según las capacidades del modelo original.
- Ejecución local en NPU sin GPU dedicada, lo que permite inferencia en portátiles y equipos de sobremesa con Ryzen AI o Apple Silicon.
- Distribución selectiva de descarga: bonsaiai descarga solo lo que la NPU de la máquina ejecuta.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en portátiles con AMD Ryzen AI: el modelo se ejecuta en la NPU XDNA2 (Strix Point y posteriores) con 8,3 GB de memoria y 19,64 GB de descarga, lo que permite asistentes de texto sin GPU dedicada ni conexión a la nube.
- Asistentes en Mac con Apple Silicon: mediante Core AI y el Apple Neural Engine, el modelo ocupa 6,7 GB en memoria y 12,44 GB de descarga, adecuado para aplicaciones de escritorio que requieren privacidad y bajo consumo.
- Razonamiento previo en aplicaciones de análisis: el modo de razonamiento por defecto del modelo lo hace útil para tareas de descomposición de problemas, con la opción `no_think` para respuestas rápidas de bajo esfuerzo.
- Prototipado de agentes locales: al ejecutarse en NPU con memoria contenida, permite desplegar agentes de texto en equipos de 16 GB sin depender de servicios externos.
- Evaluación de despliegue en hardware heterogéneo: el paquete incluye exportaciones separadas para AMD y Apple, lo que facilita comparar el rendimiento del mismo modelo en dos plataformas NPU.
- Sustitución de GPU en entornos con restricciones energéticas: la ejecución en NPU reduce el consumo frente a GPU dedicadas, útil en estaciones de trabajo compactas.
- Integración en pipelines de generación de texto con la herramienta `bonsaiai-chat`, que localiza el repositorio automáticamente y descarga solo los artefactos necesarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada en ejecución: 8,3 GB en AMD Ryzen AI NPU (XDNA2) y 6,7 GB en Apple Neural Engine.
- Memoria mínima de máquina: 16 GB tanto para AMD como para Apple.
- Descarga necesaria: 19,64 GB en AMD XDNA2 y 12,44 GB en Apple Core AI.
- GPU recomendadas: no aplica; el modelo está diseñado para NPU, no para GPU. No se dispone de información sobre ejecución en A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? No es el objetivo del paquete; requiere el motor bonsaiai y una NPU compatible.
- Plataformas compatibles: AMD Ryzen AI NPU XDNA2 (Strix Point y posteriores) en Linux (verificado) y Windows mediante XRT (no verificado); Apple Neural Engine con macOS 27 o posterior, con carpetas específicas por chip (h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y variantes c/s/d).
- Opciones de despliegue: exclusivamente el motor bonsaiai (comando `bonsaiai-chat -m gpt-oss-20b`); no es compatible con transformers, llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Plataforma de despliegue | Notas |
|---|---|---|---|---|---|
| bonsaiai/gpt-oss-20b | 21B totales, 3,6B activos | no disponible | Apache 2.0 | NPU AMD XDNA2 y Apple Neural Engine (motor bonsaiai) | Conversión cuantizada del gpt-oss-20b de OpenAI |
| openai/gpt-oss-20b | 21B totales, 3,6B activos | no disponible | Apache 2.0 | GPU, CPU y otros motores (transformers, llama.cpp, etc.) | Modelo original del que deriva esta conversión |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- El paquete solo funciona con el motor bonsaiai; no es un modelo transformers, llama.cpp ni ONNX, y el `config.json` incluido es la lista de contenidos de bonsaiai, no una configuración de transformers.
- La ejecución está limitada a NPU AMD XDNA2 (Strix Point y posteriores) y Apple Neural Engine con macOS 27 o posterior; no hay soporte para GPU.
- En Mac con 16 GB de memoria solo se cargan aproximadamente 4 GB de expertos, por lo que el rendimiento puede degradarse respecto a máquinas con 24 GB o más.
- El soporte en Windows mediante XRT no está verificado según la model card.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto en la información proporcionada; estas características dependen del modelo original de OpenAI.
- La licencia Apache 2.0 permite uso comercial, pero cualquier uso debe respetar también los términos del modelo base original.
- El repositorio tiene 511 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.
- La fecha de creación indicada (2026-12-08) es futura respecto a la fecha actual, lo que conviene verificar antes de confiar en los artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bonsaiai/gpt-oss-20b
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Repositorio del motor bonsaiai: https://github.com/shibukawa/bonsaiai
