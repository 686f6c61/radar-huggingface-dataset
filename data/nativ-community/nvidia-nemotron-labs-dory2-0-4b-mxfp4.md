# nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4

## Resumen

Dory 2.0 4B es un modelo de lenguaje de 4.120 millones de parametros desarrollado por NVIDIA bajo el paraguas Nemotron Labs. Esta ficha corresponde a la conversion comunitaria de nativ-community a formato MLX con cuantizacion MXFP4 (grupo de 32), pensada para ejecutar generacion de texto en ingles sobre Apple silicon. La arquitectura combina Gated DeltaProduct, atencion con grouped-query attention y activacion squared ReLU, con un diseno recurrente en el que las mismas 24 capas compartidas pueden ejecutarse entre una y cuatro veces por token.

El modelo esta orientado a razonamiento, programacion y respuesta a preguntas, con un modo de razonamiento opcional que se activa mediante etiquetas think. Su relevancia practica radica en que NVIDIA especifica una ventana de contexto de hasta 262.144 tokens, aunque las comprobaciones locales del conversor solo han cubierto prompts cortos. El checkpoint ocupa 2,790 GB en disco, lo que lo hace viable en equipos con memoria unificada moderada.

La conversion mantiene en BF16 las proyecciones de control del bucle, adaptadores, actualizacion de estado, decaimiento GDP, proyecciones de puerta, convoluciones, sesgos y normalizacion, y aplica cuantizacion solo de pesos a embeddings, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated DeltaProduct con grouped-query attention y squared ReLU; 24 capas compartidas recurrentes (1 a 4 bucles por token) |
| Parametros totales | 4.120 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens segun NVIDIA; solo verificados prompts cortos en la conversion |
| Tipos de cuantizacion | MXFP4 con group size 32 (cuantizacion weight-only en embeddings, cabeza de lenguaje, proyecciones de atencion y matrices feed-forward) |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 (modelo original); la implementacion MLX se distribuye bajo MIT |
| Formato de pesos | safetensors (MLX), 2,790 GB en ficheros de pesos |
| Libreria | mlx / mlx-vlm |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Tamano del repo | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura se basa en Gated DeltaProduct, un mecanismo de estado recurrente que se combina con atencion de tipo grouped-query y activacion squared ReLU. El rasgo distintivo es el bucle recurrente: el modelo dispone de 24 capas compartidas que pueden aplicarse de una a cuatro veces por token. El valor por defecto es cuatro bucles; reducir el numero de bucles disminuye el coste computacional a cambio de capacidad. El controlador del bucle y los adaptadores se mantienen en BF16, igual que las proyecciones de puerta (`a_proj`, `b_proj`, `z_proj`), el decaimiento GDP, las convoluciones, los sesgos y las normalizaciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. La model card tampoco documenta innovaciones adicionales de entrenamiento. La implementacion MLX incluida en el checkpoint no soporta el intercambio de KV de la ultima iteracion ni decodificacion auto-especulativa, y mantiene estados de atencion y recurrentes separados para cada bucle.

## Capacidades

- Generacion de texto en ingles con soporte de conversaciones multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento: modo de pensamiento opcional activable con `enable_thinking=True` (etiquetas think) y aumento del limite de tokens.
- Programacion y respuesta a preguntas, segun la model card.
- Aritmetica basica: la conversion se valido con prompts cortos de geografia y aritmetica en modo greedy.
- Control del coste computacional: el numero de bucles recurrentes es configurable (`model.config.n_recurrent_loops`, de 1 a 4).
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles. El tag `mlx-vlm` aparece por la libreria de ejecucion, pero el modelo es de texto y MLX-VLM 0.8.6 puede registrar un aviso de procesador de imagen no soportado.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con `enable_thinking=True` y un limite de tokens amplio para tareas de analisis paso a paso, aprovechando que el checkpoint MXFP4 cabe en memoria unificada de equipos Apple silicon.
- Generacion de codigo en estaciones de trabajo sin GPU dedicada: usar el modelo con prompts de programacion en ingles, ajustando `n_recurrent_loops` a 1 para respuestas rapidas o a 4 para mayor calidad.
- Respuesta a preguntas sobre documentacion tecnica: con la ventana nominal de 262.144 tokens, el modelo puede plantearse para resumenes y consultas sobre documentos largos, aunque la precision en contexto largo no ha sido evaluada por el conversor.
- Prototipado de agentes conversacionales en local: el formato de chat con plantilla (`apply_chat_template`) permite construir dialogos multi-turno sin depender de APIs externas.
- Validacion de cuantizacion MXFP4 en pipelines MLX: el checkpoint sirve como referencia para comparar calidad y velocidad entre 1 y 4 bucles recurrentes en tareas de geografia y aritmetica.
- Inferencia en entornos con restricciones de red o privacidad: al ejecutarse integramente en local con MLX, evita el envio de datos a servicios externos.
- Evaluacion de arquitecturas recurrentes hibridas: investigadores pueden estudiar el comportamiento de Gated DeltaProduct frente a transformers clasicos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la precision en contexto largo y el rendimiento en benchmarks no fueron evaluados durante la conversion; solo se realizaron comprobaciones de carga estricta, inferencia con prompt completo y con cache para uno a cuatro bucles, y prompts cortos de geografia y aritmetica en modo greedy.

## Requisitos de hardware

- VRAM/memoria: el checkpoint pesa 2,790 GB en MXFP4; se necesita memoria unificada o VRAM suficiente para los pesos mas el estado de cache (atencion y recurrente por cada bucle activo).
- Plataforma objetivo: Apple silicon con MLX (libreria `mlx`), segun la model card. No se documenta soporte para CUDA en esta conversion.
- GPU consumer: no hay datos especificos de RTX 4090 u otras GPU NVIDIA para este checkpoint MLX; el modelo base BF16 de NVIDIA podria ejecutarse en GPU, pero no se proporcionan requisitos.
- Despliegue: `mlx-vlm==0.8.6`, `mlx==0.33.0` y `transformers==5.27.1` son las versiones probadas. Requiere `trust_remote_code=True` para importar `dory2.py`.
- Latencia y throughput: no disponibles. La model card solo indica que reducir `n_recurrent_loops` a 1 acelera la pasada y que cambiar el numero de bucles exige una cache nueva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo base BF16 de NVIDIA (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`) comparte arquitectura y parametros pero sin cuantizacion MXFP4; no se han encontrado en la informacion otras alternativas comparables con datos verificables.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Dory 2.0 4B MXFP4 (esta ficha) | 4,12 B | hasta 262.144 tokens (nominal) | MXFP4, grupo 32 | OpenMDW 1.1 (MLX: MIT) | safetensors MLX |
| NVIDIA Dory 2.0 4B BF16 (base) | 4,12 B | hasta 262.144 tokens | BF16 | OpenMDW 1.1 | safetensors |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La ventana de 262.144 tokens es una especificacion de NVIDIA; la conversion solo verifico prompts cortos y no evaluo precision en contexto largo.
- La cuantizacion MXFP4 es weight-only y deja en BF16 varias componentes (controlador de bucle, adaptadores, proyecciones de puerta, convoluciones, sesgos y normalizaciones); el impacto de la cuantizacion en calidad no se ha medido con benchmarks.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo incluido en el repositorio (`dory2.py`); la model card recomienda revisarlo antes de habilitarlo.
- MLX-VLM 0.8.6 puede mostrar el aviso `Model type dory2 not supported` al comprobar un procesador de imagen opcional; el modelo de texto carga igualmente.
- No estan disponibles en esta implementacion el intercambio de KV de la ultima iteracion ni la decodificacion auto-especulativa.
- Cambiar `n_recurrent_loops` requiere una cache nueva; reutilizar la cache con otro numero de bucles puede producir resultados incorrectos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia: OpenMDW 1.1 para el modelo original; conviene revisar sus terminos antes de uso comercial. La implementacion MLX es MIT.
- El repositorio comunitario registra 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de validacion externa mas alla de las comprobaciones del conversor.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Revision especifica del checkpoint base usada en la conversion: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Licencia OpenMDW 1.1: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4/blob/main/LICENSE
- Licencia MIT de la implementacion MLX: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4/blob/main/LICENSE-MLX
- Implementacion MLX incluida: https://huggingface.co/nativ-community/NVIDIA-Nemotron-Labs-Dory2.0-4B-mxfp4/blob/main/dory2.py
- Nativ (plataforma del conversor): https://runnativ.ai/
