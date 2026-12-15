# bonsaiai/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen, con 35.000 millones de parámetros totales y 3.000 millones activos por token, que incorpora una tabla de embeddings n-gram. Esta ficha corresponde a la conversión que el proyecto bonsaiai ha publicado en Hugging Face para ejecutar el modelo sobre NPUs (AMD XDNA2, Apple Neural Engine y Qualcomm Hexagon), no a los pesos originales en formato transformers.

El repositorio contiene exportaciones cuantizadas específicas para cada acelerador, con los expertos comprimidos a 2, 3 o 4 bits según la memoria disponible de la máquina (16, 24 o 48 GB), y una ventana de contexto de 131.072 tokens. La relevancia de esta publicación radica en que permite ejecutar un MoE de 35B en equipos de consumo con NPU integrada, sin necesidad de GPU dedicada ni de convertir los pesos manualmente.

El modelo base es Qwen/Qwen4-35B-A3B, con licencia Apache 2.0, y esta conversión se distribuye bajo la misma licencia. La librería de ejecución es bonsaiai, no compatible con transformers, llama.cpp ni ONNX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención dispersa e indexador, más tabla de embeddings n-gram |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Expertos en 2, 3 y 4 bits; cachés KV en 4 y 8 bits; tabla n-gram en 4 bits; MXFP4 en 4 bits para Core AI desde 48 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Exportaciones propietarias de bonsaiai (IRON para AMD, Core AI para Apple, QNN para Qualcomm) y safetensors para tablas y tokenizer |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 256 expertos por capa, de los cuales se activan 48 en cada paso en la configuración de 16 GB de memoria. Incorpora atención dispersa con un indexador que se ejecuta en CPU, y una tabla de embeddings n-gram que se mapea desde disco en 4 bits. El razonamiento se controla mediante el parámetro `reasoning_effort` con valores `low`, `high` y `xhigh`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La model card de esta conversión remite a la ficha del modelo original para detalles sobre entrenamiento y rendimiento.

## Capacidades

- Generación de texto con razonamiento explícito configurable mediante `reasoning_effort` (low, high, xhigh).
- Razonamiento multi-paso y modo de pensamiento previo a la respuesta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodal: no disponibles en la información proporcionada.
- Ejecución sobre NPU con expertos descargados bajo demanda desde disco cuando no caben en memoria.

## Casos de uso

- Asistente conversacional local en portátiles con NPU AMD Ryzen AI o Apple Silicon: el modelo cabe en 16 GB de memoria con expertos en 2 bits y contexto de 131.072 tokens, lo que permite mantener conversaciones largas sin conexión a la nube.
- Razonamiento de documentos extensos en equipos de sobremesa con Snapdragon X: la ventana de 131.072 tokens permite procesar contratos, informes o código fuente completos en una sola pasada sobre la NPU Hexagon.
- Prototipado de agentes en macOS: la exportación Core AI se compila en el Neural Engine del chip del usuario, con cachés en 4 bits en máquinas de 16 GB, adecuado para pruebas de flujos multi-paso sin GPU dedicada.
- Generación de código asistida en entornos de desarrollo con NPU: el modelo puede integrarse en editores o pipelines locales aprovechando la ventana larga para incluir el contexto del repositorio.
- Investigación sobre cuantización de MoE en NPU: el repositorio ofrece variantes en 2, 3 y 4 bits de los expertos, útil para comparar calidad y latencia entre niveles de compresión.
- Despliegue en Windows on Arm: los paquetes QNN v73 y v81 incluyen tablas, configuración y tokenizer, de modo que la máquina no descarga el checkpoint original ni compila nada.
- Evaluación de atención dispersa y embeddings n-gram: la combinación de indexador en CPU y tabla n-gram en disco permite estudiar el equilibrio entre memoria y calidad en contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria mínima de máquina: 16 GB para las configuraciones de 2 bits; 24 GB para 3 bits; 48 GB para 4 bits.
- AMD Ryzen AI NPU (XDNA2, Strix Point y posteriores): 9,1 GB en ejecución, 29,01 GB de descarga; carpetas `amd-xdna2` con exportaciones IRON de 17,85 a 28,36 GB.
- Apple Neural Engine con Core AI (macOS 27 o posterior): 8,6 GB en ejecución, 27,14 GB de descarga; carpetas `coreai` y `coreai-<chip>` para M1 a M5 y variantes c/s/d.
- Qualcomm Hexagon NPU (qnn-v73 para Snapdragon X, qnn-v81 para Snapdragon X2): 9,1 GB en ejecución, 29,01 GB de descarga; paquetes de 3,50 a 6,01 GB.
- No cabe en GPU de consumo convencional mediante esta distribución: los formatos son específicos de NPU y requieren la librería bonsaiai.
- Opciones de despliegue: `bonsaiai-chat -m Qwen4-35B-A3B`, con descarga selectiva mediante `hf download bonsaiai/Qwen4-35B-A3B --include "amd-xdna2/*"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bonsaiai, NPU) | 35B | 3B | 131.072 | Apache 2.0 | Exportaciones NPU (AMD, Apple, Qualcomm) |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | 131.072 | Apache 2.0 | Pesos originales en Hugging Face |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los archivos solo funcionan con la librería bonsaiai; no son compatibles con transformers, llama.cpp ni ONNX, y `config.json` no es una configuración de transformers.
- El rendimiento y la calidad con expertos en 2 bits pueden degradarse respecto a los pesos originales; no se han publicado benchmarks que lo cuantifiquen.
- Los expertos que no caben en memoria se leen desde disco, lo que introduce latencia dependiente del almacenamiento.
- La atención y el indexador se ejecutan en CPU en la configuración AMD, lo que puede limitar el throughput en contextos largos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que indique la ficha del modelo original.
- Soporte de tool calling y agentes no confirmado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la conversión deriva de los pesos originales y hereda sus términos.
- La carpeta `coreai` se compila en el Mac la primera vez si no existe una variante `coreai-<chip>` para el chip del usuario.
- Los paquetes QNN requieren un driver HTP que acepte los contextos precompilados; en caso contrario, el modelo se compila en la máquina.

## Enlaces

- Repositorio de la conversión: https://huggingface.co/bonsaiai/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Librería de ejecución: https://github.com/shibukawa/bonsaiai
