# ElohimElElyon/Qwen3.8-27B-NVFP4-QAD-GGUF

## Resumen

Qwen3.8-27B-NVFP4-QAD-GGUF es una conversión directa a formato GGUF del modelo nvidia/Qwen3.8-27B-NVFP4-QAD, publicado por el usuario ElohimElElyon. Se trata de un modelo multimodal de tipo image-text-to-text con 27.320.698.658 parámetros, orientado a conversación y razonamiento sobre entradas de texto e imagen. La conversión preserva los pesos cuantizados originales de NVIDIA en formato NVFP4 con grupo de escala de 16 y capas en F8_E4M3, sin recuantización posterior.

El interés de esta ficha radica en que permite ejecutar localmente un modelo de 27B cuantizado en NVFP4 sobre hardware que no cuenta con aceleración nativa para ese formato, en particular las NVIDIA Tesla P100 y Quadro GP100, gracias al backend alternativo el-diablo. Esto abre la puerta a servir un modelo multimodal de gran tamaño en GPUs de generación Pascal con 16 GB de VRAM, algo que con cuantizaciones convencionales resultaría inviable o requeriría formatos de menor fidelidad.

No obstante, el repositorio presenta un perfil de adopción nulo en el momento de la consulta (0 descargas y 0 likes) y carece de datos publicados sobre idiomas, benchmarks o procesos de entrenamiento. La información disponible se limita a la model card del autor y a los metadatos del Hub, por lo que las especificaciones no confirmadas se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), con cabecera MTP nativa; detalles concretos de atencion no disponibles |
| Parametros totales | 27.320.698.658 |
| Parametros activos | No disponible (no se confirma que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (gs=16) y F8_E4M3 para el modelo principal; BF16 para el codificador de vision |
| Idiomas soportados | No disponible |
| Licencia | nvidia-open-model-license (etiquetada como other) |
| Formato de pesos | GGUF (archivo principal de 19,1 GB + mmproj de 931 MB) |

El repositorio ocupa 20,0 GB en total y se distribuye en dos archivos: Qwen3.8-27B-NVFP4-QAD.gguf, con los pesos principales y la cabecera MTP, y mmproj-Qwen3.8-27B-NVFP4-QAD-BF16.gguf, que corresponde al codificador visual en BF16.

## Arquitectura y entrenamiento

La información disponible indica que el modelo subyacente es un transformer multimodal con cabecera MTP (multi-token prediction) nativa y un codificador visual separado que se distribuye como archivo mmproj. Los pesos originales proceden de NVIDIA en formato NVFP4 con escala de grupo de 16 y capas adicionales en F8_E4M3, lo que indica una cuantización de baja precisión aplicada durante el flujo de entrenamiento o adaptación QAD (quantization-aware distillation). Esta conversión a GGUF no recuantiza dichos pesos, sino que los traslada directamente al formato de llama.cpp.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de inferencia como decodificación especulativa más allá de la mencionada cabecera MTP, que podría habilitar generación especulativa en backends compatibles. El backend el-diablo del autor incluye optimizaciones específicas para ejecución half2 en GPUs Tesla P100 y Quadro GP100.

## Capacidades

- Generación de texto conversacional en formato chat, con pipeline image-text-to-text.
- Comprensión de imágenes y texto combinados mediante el codificador visual en BF16 incluido como archivo mmproj.
- Predicción multi-token (MTP) nativa en la cabecera del modelo, potencialmente aprovechable para decodificación especulativa.
- Inferencia en llama.cpp y en el backend el-diablo, con compatibilidad con endpoints del Hub.
- Ejecución optimizada para GPUs Pascal con instrucciones half2 (Tesla P100, Quadro GP100).
- Razonamiento y generación de código: no documentado explícitamente en la información disponible.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no documentadas.
- Modos especiales como thinking, visión y audio: solo visión confirmada; el resto no disponible.

## Casos de uso

- Despliegue local en estaciones con Tesla P100 o Quadro GP100: el formato NVFP4 preservado y el backend el-diablo permiten cargar un modelo de 27B multimodal en 16 GB de VRAM, algo que en cuantizaciones estándar forzaría a formatos más agresivos con mayor pérdida de calidad.
- Análisis de documentos con imágenes: el modelo combina el codificador visual BF16 con la generación de texto, por lo que puede describir capturas, diagramas o páginas escaneadas en un flujo conversacional de un solo paso multimodal.
- Asistentes de atención al cliente con entrada visual: al aceptar pares imagen-texto, puede gestionar peticiones del usuario que incluyan capturas de pantalla o fotografías de producto y responder en formato conversacional.
- Prototipado de pipelines multimodales en llama.cpp: al seguir el formato GGUF estándar, se integra en scripts y servidores que ya usan llama.cpp sin necesidad de conversiones adicionales.
- Evaluación de cuantizaciones de baja precisión en investigación: este repositorio sirve para comparar el comportamiento de NVFP4 con otras cuantizaciones sobre el mismo modelo base, manteniendo la implementación original de NVIDIA.
- Flujos de chat servidos mediante API compatible con endpoints del Hub: el tag endpoints_compatible facilita integrarlo en infraestructuras que ya consumen modelos GGUF a través de interfaces HTTP estándar.
- Verificación de fidelidad de cuantizaciones QAD: como la conversión no recuantiza, permite reproducir en local el comportamiento de los pesos NVFP4 originales de NVIDIA para pruebas de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 19,1 GB y el codificador visual 931 MB, por lo que la carga completa en memoria ronda los 20 GB. Con cuantización NVFP4 de 4 bits y overhead de ejecución, se requiere hardware con al menos 20-24 GB de VRAM si se mantiene el modelo completo en la GPU, o menos si se aplica offload parcial de capas.
- GPUs recomendadas nativas: H100, H200, L40S y cualquier GPU Blackwell o Hopper que soporte NVFP4 de forma nativa. Los pesos en F8_E4M3 y NVFP4 se ejecutan sin conversión en estas arquitecturas.
- GPUs recomendadas con backend el-diablo: Tesla P100 (16 GB) y Quadro GP100 (16 GB), que ejecutarían el modelo con offload parcial de capas al no caber íntegramente en 16 GB.
- Consumer GPUs: una RTX 4090 de 24 GB podría alojar el modelo principal si el backend implementa el camino NVFP4 sobre Ada; llama.cpp estándar probablemente requiera dequantizar a un formato soportado. No se proporciona información confirmada al respecto.
- Opciones de despliegue: llama.cpp y el backend el-diablo del autor. vLLM, Ollama y TGI no aparecen mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-NVFP4-QAD-GGUF | 27,3 mil millones | No disponible | nvidia-open-model-license | GGUF en Hugging Face | Conversión directa sin recuantizar, backend para P100/GP100 |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27,3 mil millones | No disponible | nvidia-open-model-license | Pesos originales en Hugging Face | Modelo base del que parte esta conversión |
| Otras cuantizaciones GGUF Qwen3.8-27B | 27,3 mil millones | No disponible | Según el modelo original | GGUF en Hugging Face | No se dispone de datos concretos de repositorios comparables |

No se identifican en la información disponible terceros modelos comparables con especificaciones confirmadas. La comparativa más fiable se limita al modelo base original de NVIDIA y a la propia conversión presentada.

## Limitaciones y advertencias

- Contexto desconocido: no se documenta la longitud máxima de contexto, un dato crítico para planificar aplicaciones de chat largo o procesamiento de documentos extensos.
- Idiomas no confirmados: la metadata indica "no disponibles", por lo que no se puede garantizar el soporte de castellano u otros idiomas sin pruebas empíricas.
- Sin benchmarks publicados: no hay datos de MMLU, HumanEval u otros para evaluar la calidad frente al modelo original o a cuantizaciones alternativas.
- Adopción nula y verificación limitada: 0 descargas y 0 likes en el momento de la consulta. La conversión no cuenta con validaciones de la comunidad.
- Licencia nvidia-open-model-license: sujeta a términos específicos de NVIDIA; conviene revisar condiciones de uso comercial y de redistribución antes de implantaciones en producción.
- Cuantización agresiva NVFP4: aunque es NVFP4 y F8_E4M3, cualquier cuantización de 4 bits introduce degradaciones en razonamiento complejo, matemáticas y código que no se han cuantificado públicamente.
- Compatibilidad limitada de backend: la información solo garantiza llama.cpp y el backend el-diablo; otros motores como vLLM o TGI podrían no soportar NVFP4 nativo en GGUF.
- Riesgo de alucinación: sin benchmarks publicados ni datos de evaluación de fidelidad multimodal, el riesgo no está medido.
- El proyecto depende de un backend de terceros (el-diablo) manteniido por el mismo autor de la conversión, lo que introduce un riesgo de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ElohimElElyon/Qwen3.8-27B-NVFP4-QAD-GGUF
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Backend el-diablo: https://github.com/ElohimElElyon/el-diablo
