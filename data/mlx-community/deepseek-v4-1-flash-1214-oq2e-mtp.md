# mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp

## Resumen

DeepSeek-V4.1-Flash-1214-oQ2e-mtp es un checkpoint cuantizado en formato MLX del modelo multimodal de mezcla de expertos DeepSeek-V4.1-Flash-1214, publicado por la comunidad mlx-community para ejecucion en Apple Silicon. El modelo base, desarrollado por DeepSeek, es una arquitectura MoE multimodal con 552B parametros de backbone, atencion dispersa comprimida (CSA2), memoria condicional Engram y decodificacion especulativa DSpark, orientada a tareas de codigo agentico, razonamiento de largo horizonte y matematicas de investigacion.

Esta version aplica cuantizacion mixta oQ2e (oQ con refinamiento de redondeo oQe en los expertos enrutados), que asigna bits por sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia. El resultado es un checkpoint de 763.205B pesos logicos almacenados en 291.754 GiB (313.268 GB), con una media efectiva de 3.284 bits por peso incluyendo las tablas Engram y 2.688 bits por peso sin ellas. Es relevante porque permite servir un modelo de esta escala en hardware Apple con memoria unificada, algo inviable con los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con layout Causal Encoder-Decoder, Compressed Sparse Attention 2 (CSA2), memoria condicional Engram y decodificacion especulativa DSpark (MTP) |
| Parametros totales | 763.205B logicos en el checkpoint cuantizado (552B de backbone en el modelo base; 95.072.364.338 segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta oQ2e: affine 2-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, MXFP8 grupo 32, BF16, FP32 y Engram affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 552B parametros de backbone y un layout Causal Encoder-Decoder. Incorpora Compressed Sparse Attention 2 (CSA2) para reducir el coste de atencion, tablas de memoria condicional Engram (196.614B pesos logicos en este checkpoint) y un cabezal MTP de DSpark (14.225B pesos logicos) que habilita decodificacion especulativa. El checkpoint incluye el modelo de lenguaje, las tablas Engram, el codificador de vision (0.485B), el alineador multimodal y los pesos MTP de DSpark.

La cuantizacion oQ2e asigna bits segun la sensibilidad medida por capa y aplica redondeo por grupos con una matriz de importancia (512 muestras x 512 tokens) y un reajuste por minimos cuadrados ponderados de escala y sesgo. Por debajo de oQ4, las tablas Engram se mantienen a 4 bits y quedan fuera del presupuesto de bits, ya que oMLX puede servirlas desde SSD en lugar de memoria. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Codigo con enfoque agentico, segun la model card del modelo base.
- Razonamiento de largo horizonte y matematicas de investigacion.
- Llamada a herramientas en paralelo (parallel tool calling), que reduce el tiempo total de tarea.
- Decodificacion especulativa mediante el cabezal MTP de DSpark.
- Memoria condicional Engram para recuperacion de contexto.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de codigo en produccion: el modelo base esta optimizado para coding-agent y soporta llamada a herramientas en paralelo, lo que permite orquestar varias acciones en un mismo turno y reducir la latencia de tareas encadenadas.
- Razonamiento matematico de investigacion: el modelo base reporta mejores resultados en research-math, adecuado para asistencia en derivaciones y verificacion de pasos.
- Tareas de largo horizonte: la memoria condicional Engram y la atencion CSA2 estan disenadas para mantener coherencia en tareas extensas de varios pasos.
- Analisis de imagenes y texto: el pipeline image-text-to-text y el codificador de vision permiten describir, extraer y razonar sobre contenido visual junto con texto.
- Despliegue local en Apple Silicon: el checkpoint MLX de 291.754 GiB permite ejecutar el modelo en equipos Mac con memoria unificada suficiente, sirviendo las tablas Engram desde SSD.
- Evaluacion de cuantizacion: util para comparar el impacto de oQ2e frente a otras precisiones del mismo modelo base en tareas de codigo y matematicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 291.754 GiB de almacenamiento de pesos en el checkpoint; el modelo de lenguaje ocupa 168.911 GiB, las tablas Engram 114.444 GiB (servibles desde SSD en oMLX), vision 0.904 GiB y el cabezal MTP 7.495 GiB.
- GPU recomendadas: no disponible; el formato MLX esta orientado a Apple Silicon con memoria unificada.
- Cabe en GPU consumer: no disponible; el tamano del checkpoint excede la memoria de cualquier GPU consumer convencional.
- Opciones de despliegue: MLX y oMLX (con soporte para servir tablas Engram desde SSD); no disponible para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-oQ2e-mtp (este) | 763.205B logicos cuantizados | no disponible | MIT | Hugging Face, MLX |
| DeepSeek-V4.1-Flash-1214 (base) | 552B backbone | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash | no disponible | no disponible | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a 2 bits en el 71.224% de los pesos logicos puede degradar la precision frente al modelo base en tareas sensibles.
- El checkpoint requiere 291.754 GiB de almacenamiento, lo que limita su despliegue a equipos con gran capacidad de disco y memoria unificada.
- Las tablas Engram (25.762% de los pesos logicos) se mantienen a 4 bits y dependen de oMLX para servirse desde SSD.
- No hay datos publicados de benchmarks, sesgos, alucinacion ni idiomas soportados en la informacion disponible.
- La licencia MIT se hereda del modelo base; conviene verificar el archivo LICENSE del repositorio.
- El modelo fue creado y actualizado en diciembre de 2026 y no registra descargas ni likes, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/DeepSeek-V4.1-Flash-1214-oQ2e-mtp
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- oQ (oMLX): https://github.com/jundot/omlx
- Commit oMLX d1fe085: https://github.com/jundot/omlx/commit/d1fe085c
- PR oQe Quantization: https://github.com/jundot/omlx/pull/4385
- PR oQe rounding refinement: https://github.com/jundot/omlx/pull/5292
