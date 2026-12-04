# Chungulus/Qwen4-35B-A3B-MLX-4bit-Group32

## Resumen

Qwen4-35B-A3B-MLX-4bit-Group32 es una cuantizacion en 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Chungulus. Se trata de una conversion a formato MLX, el framework de Apple para ejecutar modelos de aprendizaje automatico de forma nativa en chips Apple Silicon (series M1 a M4). El paquete conserva el codificador de vision del modelo original y el drafter MTP (multi-token prediction) nativo, lo que indica que el modelo base es multimodal (image-text-to-text) y que incorpora decodificacion especulativa.

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros nominales y aproximadamente 3 000 millones de parametros activos por token, segun la nomenclatura A3B. El repositorio cuantizado declara 55 964 637 075 parametros totales en sus safetensors, cifra que incluye el codificador de vision y los tensores del drafter MTP ademas de los pesos del modelo de lenguaje. La cuantizacion usa agrupacion de 32 (Group32) con 4 bits por peso, lo que reduce el peso del repositorio a 37,3 GB.

La relevancia de esta publicacion es practica: permite ejecutar un modelo multimodal MoE de gran tamano en equipos Apple Silicon con memoria unificada, algo imposible con los pesos originales en bf16. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El modelo se publico el 4 de diciembre de 2026 y no registra descargas ni interacciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con decodificador MTP para decodificacion especulativa |
| Parametros totales | 55 964 637 075 (safetensors del repositorio cuantizado) |
| Parametros activos | No disponible con precision; la nomenclatura del modelo base indica aproximadamente 3 000 millones (A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con agrupacion de 32 (Group32), formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), con drafter MTP en subdirectorio `mtp-drafter/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) dentro de un transformer multimodal. La nomenclatura A3B indica que, de los 35 000 millones de parametros nominales, solo un subconjunto de aproximadamente 3 000 millones se activa por token, lo que reduce el coste computacional de la inferencia a cambio de un mayor uso de memoria. El pipeline image-text-to-text confirma que el modelo procesa imagenes y texto de forma conjunta, y el paquete cuantizado conserva explicitamente el codificador de vision.

La model card del repositorio cuantizado no aporta informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Si se documenta una innovacion tecnica relevante: la inclusion del drafter MTP nativo en el subdirectorio `mtp-drafter/`, que habilita decodificacion especulativa multi-token para acelerar la generacion. La conversion a MLX aplica cuantizacion de 4 bits con agrupacion de 32 y registra los ajustes de los tensores cuantizados en `config.json`.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de imagenes y texto combinados (image-text-to-text), gracias al codificador de vision conservado.
- Razonamiento y generacion de codigo, segun las capacidades habituales del modelo base Qwen4 (no verificadas en la informacion disponible).
- Decodificacion especulativa mediante el drafter MTP incluido, que acelera la inferencia.
- Ejecucion nativa en Apple Silicon a traves de MLX y MLX-VLM.
- Soporte de tool calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes multimodales en Mac: un desarrollador puede cargar el modelo con `mlx_vlm.generate` y probar interacciones imagen-texto sin depender de servicios en la nube, aprovechando la cuantizacion de 4 bits para ajustarse a la memoria unificada de un Mac con 64 GB o mas.
- Analisis de documentos con imagenes en escritorio: el codificador de vision permite extraer informacion de capturas, diagramas o formularios combinados con instrucciones textuales, en un flujo totalmente local.
- Generacion de codigo asistida en estaciones de trabajo Apple: el modelo puede integrarse en editores o scripts que invoquen MLX-VLM, con la ventaja de mantener el codigo en la maquina del desarrollador.
- Decodificacion especulativa en produccion local: el drafter MTP incluido permite acelerar la generacion en tareas de texto largo, util para resumenes o redaccion iterativa en un portatil.
- Evaluacion e investigacion de modelos MoE cuantizados: investigadores pueden comparar el comportamiento del modelo en 4 bits frente a los pesos originales en bf16, midiendo degradacion de calidad y velocidad en hardware Apple.
- Despliegue de demos offline: para presentaciones o entornos sin conectividad, el paquete de 37,3 GB cabe en un disco externo y se ejecuta con MLX sin infraestructura de servidor.
- Fine-tuning ligero o adaptacion posterior: aunque la model card no lo documenta, el formato safetensors MLX permite partir de estos pesos para experimentos de ajuste en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos, y tampoco se aportan datos de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio pesa 37,3 GB en 4 bits; se recomienda un minimo de 48 GB de memoria unificada para dejar margen al codificador de vision, al drafter MTP y al contexto.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No es compatible con GPU NVIDIA ni AMD mediante MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (por ejemplo, Mac Studio con 64 GB o MacBook Pro con 48 GB o mas). No cabe en GPUs de consumo con 24 GB de VRAM en formato MLX.
- Opciones de despliegue: MLX y MLX-VLM (rama con soporte de Qwen4). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La presencia del drafter MTP sugiere mejoras en velocidad de generacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-Group32 | 55,96 mil millones (repo cuantizado); ~3 mil millones activos | No disponible | Apache 2.0 | Hugging Face, formato MLX | Cuantizacion 4 bits para Apple Silicon |
| Qwen/Qwen4-35B-A3B (original) | 35 mil millones nominales; ~3 mil millones activos | No disponible | Apache 2.0 | Hugging Face | Pesos originales en bf16, mayor requisito de memoria |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No se dispone de informacion sobre modelos comparables en la busqueda realizada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto a los pesos originales en bf16, especialmente en tareas de razonamiento matematico o codigo; no se aportan evaluaciones que cuantifiquen esta perdida.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia de la comunidad sobre su correcto funcionamiento.
- La model card advierte de que el tokenizer original requiere Python desde el checkpoint fuente fijado, lo que puede complicar la reproducibilidad si ese checkpoint cambia o desaparece.
- Uso restringido a MLX: no se puede desplegar en servidores con GPU NVIDIA sin reconvertir los pesos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo base Qwen4 suele ser multilingue, pero no se confirma en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribucion al modelo base Qwen/Qwen4-35B-A3B.
- El uso de `--trust-remote-code` en el comando de ejemplo implica ejecutar codigo del repositorio; conviene revisar los ficheros antes de confiar en ellos en entornos de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-4bit-Group32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fuente fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte de Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Framework MLX: https://github.com/ml-explore/mlx
