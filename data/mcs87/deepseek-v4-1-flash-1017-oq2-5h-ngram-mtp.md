# mcs87/DeepSeek-V4.1-Flash-1017-oQ2.5h-ngram-mtp

## Resumen

DeepSeek-V4.1-Flash-1017-oQ2.5h-ngram-mtp es un checkpoint cuantizado y empaquetado de forma híbrida del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario mcs87 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de un ensamblaje de dos piezas: un backbone cuantizado en formato oQh (procedente de Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp) y unas tablas Engram de n-gramas en FP8 (procedentes de mlx-community/DeepSeek-V4.1-Flash-1017-oQ2e-ngram-mtp). El objetivo es ofrecer una versión ejecutable en hardware Apple Silicon mediante la librería MLX y el runtime oMLX.

El modelo resuelve el problema de servir un modelo de gran tamaño (253.697 millones de parámetros según los safetensors, con 422,59 GB de pesos activos en el índice) en una máquina de 256 GiB de RAM, recurriendo a una estrategia de offload a SSD para las tablas Engram. El backbone permanece residente en memoria (204,61 GB medidos tras la carga) mientras las tablas de n-gramas se leen desde disco durante la decodificación.

Es relevante ahora porque demuestra una técnica de despliegue híbrida (pesos residentes + tablas en SSD + decodificación especulativa MTP) que permite ejecutar modelos de escala frontier en estaciones de trabajo Apple de gama alta, algo que hasta hace poco requería clústeres con GPUs dedicadas. La licencia es MIT, lo que facilita su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con tablas Engram de n-gramas y decodificación especulativa MTP (multi-token prediction); tag `deepseek_v41` |
| Parametros totales | 253.697.021.138 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQh (backbone), FP8 `F8_E4M3` con escalas `F8_E8M0` (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con tablas Engram en ficheros `engram-fp8-layer1.safetensors` y `engram-fp8-layer14.safetensors` |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1017, del que no se detallan en la información disponible los datos de entrenamiento ni el proceso de alineación (RLHF/DPO). Lo que sí documenta la model card es la composición del empaquetado: 61 shards de backbone en cuantización oQh (219,83 GB) más dos tablas Engram en FP8 (101,38 GB cada una, capas 1 y 14). El índice `model.safetensors.index.json` declara 2.282 claves y 422,59 GB de pesos activos.

La innovación técnica principal es el uso de tablas Engram de n-gramas como capas adicionales, almacenadas en FP8 y no residentes en memoria: en una máquina de 256 GiB, oMLX activa el modo `Engram mode: SSD offload` y lee filas de tabla desde disco durante la decodificación (medido entre 65 y 96 MB/s y 4.200-6.100 IOPS). El backbone residente tras la carga se midió en 204,61 GB. Además se emplea decodificación especulativa MTP con una tasa de aceptación de borradores del 77,8 % y 3,18 tokens por ciclo. La procedencia está verificada byte a byte mediante hardlinks APFS a los packs de origen.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento image-text-to-text (pipeline declarado en la model card), es decir, entrada multimodal de imagen y texto.
- Decodificación especulativa MTP integrada, con 3,18 tokens por ciclo y 77,8 % de aceptación de borradores.
- Soporte de tablas Engram de n-gramas para recuperación léxica durante la generación.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo Apple Silicon de gama alta: el modelo está pensado para ejecutarse con oMLX 0.8.6+ en máquinas de 256 GiB (por ejemplo, M5 Ultra), con el backbone residente y las tablas Engram en SSD, lo que permite disponer de un modelo de 253.000 millones de parámetros sin GPU dedicada.
- Experimentación con decodificación especulativa MTP: el checkpoint incluye MTP habilitado (`mtp_enabled: true`) y reporta métricas de aceptación, por lo que sirve para estudiar el rendimiento de esta técnica en hardware Apple.
- Investigación sobre tablas Engram y offload a SSD: permite medir el impacto del streaming de tablas de n-gramas desde disco (65-96 MB/s, 4.200-6.100 IOPS) en la latencia de decodificación.
- Tareas image-text-to-text en local: al declarar el pipeline multimodal, puede emplearse para descripción de imágenes y preguntas sobre imágenes en entornos sin conexión a servicios en la nube.
- Evaluación de calidad de cuantización: la model card publica divergencias KL frente al modelo fuente (0,28 en FLORES, 0,084 en Aya, 0,068 en Code), útil para validar la fidelidad de la cuantización oQh + FP8.
- Reproducción de pipelines de cuantización híbrida: el empaquetado documenta la procedencia byte a byte mediante hardlinks, lo que facilita auditar y replicar la composición de packs similares.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de rendimiento de inferencia y de fidelidad de cuantización medidas en un M5 Ultra con 256 GiB y oMLX 0.8.6rc1:

| Metrica | Valor |
|---|---|
| Carga (residente real) | 204,61 GB |
| Tamano estimado en ficheros | 443,44 GB |
| Decodificacion (400 tokens de salida) | 60,8 tok/s |
| Tasa mediana de decodificacion por peticion | 82,7 tok/s |
| Prefill en frio (prompt de 12k tokens) | ~3.200 tok/s |
| Aceptacion de borradores MTP | 77,8 % |
| Tokens por ciclo MTP | 3,18 |
| KL vs fuente (FLORES) | 0,28 |
| KL vs fuente (Aya) | 0,084 |
| KL vs fuente (Code) | 0,068 |
| Lectura de tablas Engram desde SSD | 65-96 MB/s, 4.200-6.100 IOPS |

## Requisitos de hardware

- RAM: mínimo práctico de ~205 GiB residentes para el backbone, más margen para prompt y KV cache; máquina de referencia de 256 GiB.
- Almacenamiento: el repositorio ocupa 422,3 GB; se recomienda SSD rápido, ya que las tablas Engram se leen desde disco durante la decodificación.
- GPU: no se emplean GPUs dedicadas; el modelo está diseñado para Apple Silicon (medido en M5 Ultra). No hay datos para A100, H100 ni RTX 4090.
- ¿Cabe en GPU consumer? No: los 204,61 GB residentes exceden la VRAM de cualquier GPU consumer.
- Despliegue: exclusivamente mediante MLX/oMLX 0.8.0 o superior (probado con 0.8.6rc1) con soporte oQh; versiones anteriores no pueden cargarlo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Configuración requerida: `mtp_enabled: true` y `deepseek_v41_engram_ssd_offload: true`.
- Latencia y throughput: 60,8 tok/s de decodificación a 400 tokens de salida y ~3.200 tok/s de prefill en frío sobre 12k tokens (mediciones del autor).

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a los packs de origen citados en la model card:

| Modelo | Rol | Precision | Tamano | Licencia |
|---|---|---|---|---|
| mcs87/DeepSeek-V4.1-Flash-1017-oQ2.5h-ngram-mtp | Pack híbrido (backbone + Engram FP8) | oQh + FP8 | 422,59 GB activos | MIT |
| Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp | Backbone de origen | oQh | 219,83 GB | no disponible |
| mlx-community/DeepSeek-V4.1-Flash-1017-oQ2e-ngram-mtp | Tablas Engram de origen | FP8 | 101,38 GB por capa | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | Modelo base sin cuantizar | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia estricta de oMLX 0.8.0 o superior con soporte oQh; versiones anteriores no cargan el checkpoint.
- El rendimiento depende críticamente de la velocidad del SSD: las tablas Engram se leen desde disco durante la decodificación (65-96 MB/s medidos), lo que puede convertirse en cuello de botella con almacenamiento lento.
- Requiere ~205 GiB de RAM residentes más margen para prompt y KV cache; no es viable en equipos de consumo convencionales.
- La cuantización introduce divergencia respecto al modelo fuente: KL de 0,28 en FLORES es notablemente superior a la de Aya (0,084) y Code (0,068), lo que sugiere mayor pérdida en tareas multilingües.
- No se documentan sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto del modelo base en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base DeepSeek-V4.1-Flash-1017 antes de un uso comercial en producción.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades multimodales concretas ni su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mcs87/DeepSeek-V4.1-Flash-1017-oQ2.5h-ngram-mtp
- Backbone de origen: https://huggingface.co/Jundot/DeepSeek-V4.1-Flash-1017-oQ2.5h-mtp
- Tablas Engram de origen: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1017-oQ2e-ngram-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
