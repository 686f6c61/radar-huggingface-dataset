# alexanderbarracuda/nemotron-speech-streaming-en-0.6b-560ms-onnx-fp16

## Resumen

`alexanderbarracuda/nemotron-speech-streaming-en-0.6b-560ms-onnx-fp16` es una conversión no oficial a precisión media (FP16) en formato ONNX del modelo de reconocimiento automático del habla en streaming en inglés `nvidia/nemotron-speech-streaming-en-0.6b` de NVIDIA, con pasos de audio de 560 ms. La conversión la ha realizado un tercero (`alexanderbarracuda`) y no está avalada ni verificada por NVIDIA ni por los autores del export ONNX original. Su propósito es reducir el consumo de memoria para ejecutar el modelo en tarjetas gráficas NVIDIA mediante el proveedor CUDA de ONNX Runtime.

El modelo base es un sistema de ASR en streaming de 0,6 mil millones de parámetros, pensado para transcripción incremental de audio en tiempo real, con procesamiento por bloques de 560 ms. Esta variante mantiene la misma interfaz de entrada y salida que el export original (nombres de ficheros, tensores y cachés), por lo que el código escrito para aquel funciona sin cambios.

La relevancia de esta versión concreta es práctica: el peso del encoder pasa de 2,44 GB a 1,22 GB al convertirlo a 16 bits, lo que facilita su despliegue en GPUs con menos VRAM manteniendo, según el autor, resultados idénticos a la versión de precisión completa en 100 grabaciones cortas de conversación en inglés. El repositorio ocupa 1,3 GB y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de ASR en streaming; el repo contiene encoder, decoder y joiner en ONNX, estructura compatible con un esquema tipo transducer) |
| Parametros totales | 0,6 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa audio en bloques de 560 ms) |
| Tipos de cuantizacion | FP16 (encoder); decoder, joiner y tokens sin cambios respecto al export original |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (etiquetada como `other` en el repo) |
| Formato de pesos | ONNX (encoder FP16; decoder y joiner sin cambios) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base. El repositorio incluye tres grafos ONNX —`encoder.onnx`, `decoder.onnx` y `joiner.onnx`— junto con `tokens.txt`, lo que corresponde a un esquema de reconocimiento del habla de tipo transducer (encoder, decoder y joiner), habitual en modelos de ASR en streaming. El encoder procesa el audio en pasos de 560 ms; no se incluyen otros tamaños de paso en este repositorio.

La conversión a FP16 afecta únicamente a los pesos y operaciones aritméticas del encoder, transformados con `onnxconverter-common`. Las operaciones que solo calculan longitudes y máscaras se mantienen en 32 bits, con conversiones explícitas en los puntos de contacto entre ambos. Las entradas y salidas del encoder, incluidas las cachés, siguen siendo de 32 bits. `decoder.onnx`, `joiner.onnx` y `tokens.txt` son copias sin modificar del export original. No se ha reentrenado ningún componente. El script `convert_fp16.py` reproduce byte a byte los ficheros publicados con las versiones de dependencias indicadas. Para los datos de entrenamiento, composición del dataset y posibles fases de ajuste (RLHF, DPO u otras) del modelo base, se remite a la model card de NVIDIA, que no se detalla en la información disponible.

## Capacidades

- Reconocimiento automático del habla en inglés en modo streaming, con procesamiento por bloques de 560 ms.
- Adecuado para transcripción incremental de audio en tiempo real, ya que el modelo va consumiendo el audio por tramos y devolviendo texto parcial.
- Interfaz compatible con el export ONNX de `csukuangfj2`, por lo que reutiliza el mismo código de integración.
- Ejecución pensada para GPU a través del proveedor CUDA de ONNX Runtime.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales distintas del audio.
- No se indica soporte de otros idiomas distintos del inglés.

## Casos de uso

- Transcripción en tiempo real de reuniones y llamadas: el modelo procesa el audio en bloques de 560 ms y devuelve texto incremental, lo que permite mostrar subtítulos en directo con una latencia acotada por el tamaño de bloque.
- Subtitulado y accesibilidad en vídeo en directo: la salida incremental encaja con flujos de generación de subtítulos en streaming, y la versión FP16 reduce el coste de memoria por instancia en servidores con varias GPUs compartidas.
- Atención al cliente con transcripción de voz: se puede integrar en pipelines de telefonía o VoIP para transcribir conversaciones en inglés sobre GPUs de gama media, gracias a la reducción de memoria del encoder (1,22 GB frente a 2,44 GB).
- Dictado y entrada de voz en aplicaciones de escritorio: al requerir ONNX Runtime con CUDA y un peso de encoder de unos 1,22 GB, es viable en estaciones de trabajo con GPU NVIDIA de consumo, sin necesidad de infraestructura de servidor.
- Procesamiento por lotes de grabaciones cortas: el autor verificó el modelo con 100 grabaciones cortas de conversación en inglés (825 palabras), un escenario representativo de transcripción de clips y notas de voz.
- Integración en sistemas de análisis de audio en producción: al mantener los mismos nombres, entradas y salidas que el export original, se puede sustituir la versión de precisión completa por esta en un despliegue existente con ONNX Runtime sin reescribir el código de inferencia.
- Prototipado y evaluación en entornos con VRAM limitada: útil para investigadores que quieran probar el modelo base de NVIDIA en GPUs con menos memoria antes de decidir un despliegue a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente indica que, sobre 100 grabaciones cortas de inglés conversacional (825 palabras), la versión FP16 produjo las mismas palabras que el export de precisión completa en todas ellas, y aclara que se trata de una comprobación de que la conversión no degradó el resultado, no de un benchmark. Para las cifras de precisión del modelo original se remite a la model card de NVIDIA.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder en FP16 ocupa 1,22 GB (frente a 2,44 GB en FP32). El repositorio completo ocupa 1,3 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio de trabajo de ONNX Runtime y las cachés (que permanecen en 32 bits); no se proporciona una cifra exacta de VRAM total en inferencia.
- GPU recomendadas: el autor indica que los ficheros están pensados para GPU mediante el proveedor CUDA de ONNX Runtime; no se especifican modelos concretos de GPU.
- ¿Cabe en GPU de consumo? No se indica de forma explícita, pero con un encoder de 1,22 GB es razonable esperar que quepa en GPUs NVIDIA de consumo con varios GB de VRAM; no hay confirmación en la información disponible.
- Opciones de despliegue: ONNX Runtime con proveedor CUDA. El autor señala que no se ha probado con sherpa-onnx. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de ASR en ONNX.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tamaño de bloque de audio de 560 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / bloque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexanderbarracuda/nemotron-speech-streaming-en-0.6b-560ms-onnx-fp16` | 0,6 B | bloques de 560 ms | ONNX FP16 | NVIDIA Open Model License | Hugging Face, 0 descargas, no oficial |
| `nvidia/nemotron-speech-streaming-en-0.6b` (modelo base) | 0,6 B | bloques configurables según el modelo base (no detallado) | no disponible en esta ficha | NVIDIA Open Model License | Hugging Face, oficial |
| `csukuangfj2/sherpa-onnx-nemotron-speech-streaming-en-0.6b-560ms-2026-04-25` (export ONNX de referencia) | 0,6 B | bloques de 560 ms | ONNX (precisión completa) | NVIDIA Open Model License | Hugging Face, de los autores de sherpa-onnx |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, revisada ni avalada por NVIDIA ni por los autores del export ONNX original, y no se ha probado con sherpa-onnx.
- Solo inglés: el modelo está entrenado y etiquetado únicamente para inglés (`en`).
- Solo bloques de 560 ms: otras granularidades de paso no están incluidas en este repositorio.
- Precisión reducida: el uso de FP16 puede introducir diferencias numéricas en casos no cubiertos por la comprobación del autor (100 grabaciones cortas, 825 palabras); no se han publicado métricas de WER comparativas.
- Licencia: NVIDIA Open Model License, con la obligación adicional de cumplir los términos de Trustworthy AI de NVIDIA; conviene revisar el texto completo antes de un uso comercial. Se distribuye "tal cual", sin garantías.
- Riesgo de alucinación y errores de transcripción: no se documentan en esta ficha; las cifras de precisión y límites del modelo base deben consultarse en la model card de NVIDIA.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción por parte de la comunidad.
- Sesgos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexanderbarracuda/nemotron-speech-streaming-en-0.6b-560ms-onnx-fp16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b
- Export ONNX de referencia (csukuangfj2): https://huggingface.co/csukuangfj2/sherpa-onnx-nemotron-speech-streaming-en-0.6b-560ms-2026-04-25
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- onnxconverter-common (GitHub): https://github.com/microsoft/onnxconverter-common
- NVIDIA Open Model License Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- NVIDIA Trustworthy AI terms: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/
