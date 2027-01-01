# Lmoore78/Muse-Glimmer-1.5-30B-ExecuTorch

## Resumen
Muse-Glimmer-1.5-30B-ExecuTorch es una conversión a formato ExecuTorch del modelo multimodal Muse Glimmer 1.5 30B, publicado por el usuario Lmoore78 y derivado de meta-models/Muse-Glimmer-1.5-30B. El pipeline declarado es image-text-to-text, por lo que el modelo está orientado a tareas de entrada de imagen y texto con salida textual conversacional. El repositorio pesa 126,3 GB y contiene checkpoints empaquetados para el runtime ExecuTorch, con variantes cuantizadas orientadas a Apple silicon, NVIDIA y AMD.

El valor principal de esta ficha es documentar la disponibilidad del formato ExecuTorch para el modelo base, su licencia Apache 2.0 y las limitaciones de información de esta conversión concreta: no se publican idiomas soportados, resultados de benchmarks, número de parámetros activos ni detalles de entrenamiento del modelo base. La ficha debe interpretarse como una referencia práctica del artefacto cuantizado y de sus checkpoints asociados, no como una evaluación empírica de rendimiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo indica 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 y NVFP4, segun los checkpoints documentados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ExecuTorch; checkpoints separados para metal, CUDA y nativo |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. El pipeline declarado image-text-to-text y la existencia de checkpoints con y sin visión indican que el modelo combina texto e imagen, pero no se especifican el tipo de transformer, número de parámetros activos, ventana de contexto ni detalles del entrenamiento.

La conversión publicada por Lmoore78 contiene checkpoints para Apple silicon con cuantización INT4, para NVIDIA x86-64 con INT4, para NVIDIA Blackwell con NVFP4 y para AMD GPU con INT4. También se documenta una variante `native-int4/` ejecutable en CPU Linux x86-64 mediante el wheel ROCm de muse-inference. No se han publicado datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones técnicas específicas.

## Capacidades
- Generación de texto conversacional con soporte de entrada multimodal de imagen y texto.
- Variantes con soporte de visión (`text-vision`) y variantes solo de texto (`text`).
- Integración con el runtime ExecuTorch y con el paquete muse-inference.
- Soporte de despliegue en Apple silicon, NVIDIA GPU, NVIDIA Blackwell y AMD GPU.
- Ejecución en CPU Linux x86-64 mediante la variante `native-int4/` y el wheel ROCm de muse-inference.
- Capacidades de tool calling, agentes, razonamiento multi-paso o multilingües: no disponible en la información proporcionada.

## Casos de uso
- Descripción y análisis de imágenes en aplicaciones locales: usar los checkpoints `text-vision` para procesar entradas de imagen y texto y generar respuestas conversacionales sin depender de servicios externos.
- Prototipos en Apple silicon: aprovechar los checkpoints `metal-int4-text-vision/` y `metal-int4-text/` para ejecutar inferencia local en equipos Apple con memoria unificada.
- Despliegue en servidores NVIDIA x86-64: utilizar los checkpoints `cuda-int4-text-vision/` o `cuda-int4-text/` para integrar el modelo en servicios de inferencia sobre GPU NVIDIA.
- Inferencia en NVIDIA Blackwell: emplear los checkpoints NVFP4 (`cuda-nvfp4-text-vision/`, `cuda-nvfp4-text/`) en RTX 5090 o DGX Spark para reducir el uso de memoria frente a formatos de mayor precisión.
- Ejecución en entornos AMD o CPU Linux: usar `native-int4/` con el wheel ROCm de muse-inference para probar el modelo en AMD GPU o en CPU x86-64 sin GPU.
- Evaluación comparativa de formatos: descargar los distintos checkpoints y medir latencia, memoria y calidad de salida en el hardware objetivo antes de un despliegue productivo.
- Integración mediante muse-inference: resolver automáticamente la descarga y selección del checkpoint adecuado según el hardware mediante la API del paquete.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 126,3 GB, repartido entre múltiples checkpoints cuantizados.
- Apple silicon: checkpoints INT4 para texto y visión o solo texto.
- NVIDIA GPU x86-64: checkpoints INT4 para texto y visión o solo texto.
- NVIDIA Blackwell: checkpoints NVFP4 para RTX 5090 y DGX Spark.
- AMD GPU: checkpoint `native-int4/`, también ejecutable en CPU Linux x86-64 con el wheel ROCm de muse-inference.
- VRAM estimada, GPU concretas mínimas y si cabe en GPU de consumo: no disponible.
- Opciones de despliegue documentadas: ExecuTorch y muse-inference; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos checkpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Vision | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ExecuTorch | no disponible (nombre indica 30B) | no disponible | ExecuTorch cuantizado | Si, en variantes `text-vision` | apache-2.0 |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | safetensors, segun el enlace al modelo original | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | no disponible | no disponible | INT4 | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | no disponible | no disponible | GGUF | no disponible | no disponible |

## Limitaciones y advertencias
- La ficha se basa únicamente en metadatos y en la model card del repositorio; no hay evaluación independiente de calidad, seguridad ni rendimiento.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no puede verificarse.
- No hay datos sobre sesgos, tasas de alucinación ni limitaciones de contexto.
- El modelo base y esta conversión tienen licencia Apache 2.0 según los metadatos, pero no se detallan restricciones adicionales ni condiciones de atribución más allá de la licencia citada.
- El soporte nativo de Muse Glimmer 1.5 en motores upstream no está confirmado; la model card remite a una guía de inicio temporal y a muse-inference.
- El repositorio ocupa 126,3 GB e incluye varios checkpoints; conviene descargar solo el directorio correspondiente al hardware objetivo.
- La ejecución en CPU mediante `native-int4/` depende del wheel ROCm de muse-inference y puede no ser adecuada para cargas de producción de baja latencia.
- Los campos de benchmarks, contexto y arquitectura están sin documentar; cualquier decisión de producción debe validarse con pruebas propias.

## Enlaces
- Hugging Face: https://huggingface.co/Lmoore78/Muse-Glimmer-1.5-30B-ExecuTorch
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- muse-inference: https://github.com/meta-models/muse-inference#readme
