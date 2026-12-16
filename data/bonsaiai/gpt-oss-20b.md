# bonsaiai/gpt-oss-20b

## Resumen

`bonsaiai/gpt-oss-20b` es una conversión del modelo `openai/gpt-oss-20b` (un transformer de mezcla de expertos de 21B de parámetros totales y 3,6B activos) preparada por el usuario bonsaiai para ejecutarse en unidades de procesamiento neuronal (NPU) en lugar de GPU. No es un checkpoint de transformers, llama.cpp ni ONNX: es un formato propietario que solo funciona con la herramienta `bonsaiai`, y el `config.json` del repositorio es el índice de ficheros de esa herramienta, no una configuración de transformers.

El repositorio empaqueta exportaciones específicas para tres plataformas de aceleración: AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores), Apple Neural Engine mediante Core AI (macOS 27+) y Qualcomm Hexagon NPU a través de ggml (Windows on Arm). Los expertos se conservan en el formato 4 bits MXFP4 original del checkpoint sin recuantizar, las tablas de atención van en 8 bits y la capa de salida en 6 bits, con una escala por fila.

Su relevancia radica en que permite ejecutar un modelo MoE de 21B en equipos con 16 GB de memoria sin GPU dedicada, descargando únicamente los ficheros que la NPU de la máquina necesita (entre 12,14 GB y 19,64 GB según plataforma). La licencia Apache 2.0 del modelo original se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; formato de ejecución propietario bonsaiai |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | No disponible en la información proporcionada (el nombre del fichero Core AI incluye `c131072`, que sugiere 131.072 tokens, sin confirmación explícita) |
| Tipos de cuantizacion | Expertos en MXFP4 (4 bits, sin recuantizar), tablas de atención en 8 bits, capa de salida en 6 bits, una escala por fila |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias bonsaiai: IRON para AMD XDNA2, Core AI para Apple Neural Engine, ggml-hexagon (GGUF) para Qualcomm Hexagon; safetensors para tablas y tokenizer |

## Arquitectura y entrenamiento

El modelo base es `openai/gpt-oss-20b` (commit `6cee5e81ee83917806bbde320786a8fb61efebee`), un transformer de mezcla de expertos con 21B de parámetros totales y 3,6B activos por token. Esta conversión no modifica la arquitectura: reorganiza los pesos para su ejecución en NPU. Los expertos se mantienen en el formato MXFP4 de 4 bits del checkpoint original, las tablas de atención se almacenan en 8 bits y la capa de salida en 6 bits, con una escala por fila en cada caso.

El modelo razona siempre antes de responder; el modo de esfuerzo bajo se activa con la opción `no_think` (etiquetas think). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card remite a la del modelo original para esos detalles.

La innovación técnica de este repositorio es el empaquetado multiplataforma de NPU: un directorio `any/` con los elementos comunes (tablas de embeddings y tokenizer) y directorios específicos por acelerador. En Apple, el modelo compila en el Mac la primera vez si no existe una carpeta precompilada para el chip concreto (`coreai-<chip>`, con identificadores h13g M1, h14g M2, h15g M3, h16g M4, h17g M5 y sus variantes c/s/d). En Mac con 16 GB, aproximadamente 4 GB de expertos se cargan en memoria (los que usa todo texto y los más frecuentes de la aplicación), y menos si el sistema anda escaso de memoria.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento previo a la respuesta en todos los casos, con modo de esfuerzo bajo mediante `no_think`.
- Mezcla de expertos con 3,6B de parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de 21B.
- Ejecución en NPU sin GPU dedicada en AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada; deben consultarse en la model card de `openai/gpt-oss-20b`.

## Casos de uso

- Asistente conversacional local en portátiles con Ryzen AI: con 16 GB de memoria y 8,3 GB en ejecución sobre la NPU XDNA2, el modelo puede atender conversaciones multi-turno sin GPU dedicada ni conexión a la nube.
- Chat en Mac con Apple Silicon: mediante Core AI y el Neural Engine, con 6,7 GB en ejecución y 12,44 GB de descarga, adecuado para asistentes de escritorio en macOS 27 o posterior.
- Despliegue en equipos Windows on Arm: la exportación ggml-hexagon (12,14 GB de descarga, 15 GB en ejecución) permite ejecutar el modelo en portátiles Snapdragon aprovechando la NPU Hexagon.
- Procesamiento de texto en el borde (edge computing): al no requerir GPU, encaja en dispositivos con NPU y 16 GB de RAM donde interesa privacidad de datos y coste energético bajo.
- Razonamiento con esfuerzo configurable: el modo `no_think` permite respuestas rápidas en tareas simples y razonamiento completo en tareas complejas, útil para clasificación y extracción en pipelines locales.
- Integración en aplicaciones de escritorio mediante la CLI `bonsaiai-chat -m gpt-oss-20b`, que descarga automáticamente solo los ficheros que la NPU de la máquina necesita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite explícitamente a la del modelo original (`openai/gpt-oss-20b`) para conocer su rendimiento.

## Requisitos de hardware

- Memoria mínima de máquina: 16 GB en las tres plataformas soportadas.
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 8,3 GB en ejecución, 19,64 GB de descarga; Linux comprobado, Windows mediante XRT no comprobado todavía.
- Apple Neural Engine (cualquier Mac con Core AI, macOS 27+): 6,7 GB en ejecución, 12,44 GB de descarga; en Mac de 16 GB se cargan unos 4 GB de expertos.
- Qualcomm Hexagon NPU mediante ggml (Windows on Arm): 15 GB en ejecución, 12,14 GB de descarga.
- No requiere GPU dedicada; el modelo está pensado para NPU.
- Despliegue exclusivamente mediante la herramienta `bonsaiai` (repositorio `shibukawa/bonsaiai`); no es compatible con vLLM, llama.cpp, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| bonsaiai/gpt-oss-20b | 21B totales, 3,6B activos (MoE) | No disponible | Apache 2.0 | Exportaciones NPU propietarias (bonsaiai) |
| openai/gpt-oss-20b | 21B totales, 3,6B activos (MoE) | No disponible | Apache 2.0 | Safetensors / transformers, GGUF |
| Alternativas de mismo tamano | No disponible | No disponible | No disponible | No disponible |

La comparación directa es con el modelo original `openai/gpt-oss-20b`: mismos pesos y licencia, pero el original se ejecuta en GPU o CPU con transformers o llama.cpp, mientras que esta versión está empaquetada exclusivamente para NPU mediante bonsaiai. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los ficheros solo funcionan con la herramienta `bonsaiai`; no son compatibles con transformers, llama.cpp ni ONNX, y el `config.json` no es una configuración de transformers.
- El soporte en Windows para AMD XDNA2 mediante XRT no está comprobado todavía.
- En Mac de 16 GB solo se cargan en memoria unos 4 GB de expertos, por lo que el comportamiento puede degradarse si el sistema anda escaso de memoria.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones de idioma; deben consultarse en la del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base.
- La versión de Core AI requiere macOS 27 o posterior.
- El repositorio tiene 57,3 GB totales, pero cada plataforma descarga solo su subconjunto (entre 12,14 GB y 19,64 GB).
- No hay información sobre latencia, throughput ni calidad de la cuantización frente al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bonsaiai/gpt-oss-20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Licencia del modelo base: https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE
- Herramienta bonsaiai: https://github.com/shibukawa/bonsaiai
