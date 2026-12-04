# d9beuD/Qwen4-35B-A3B-oQ5-mtp

## Resumen

Qwen4-35B-A3B-oQ5-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto, y esta cuantizacion preserva tanto el codificador de vision como la cabeza de prediccion multi-token (MTP) para decodificacion especulativa. El resultado ocupa unos 42 GB en disco, con un peso efectivo de aproximadamente 5,89 bits por parametro, lo que permite ejecutarlo en un Mac con memoria unificada de 64 GB o superior.

La relevancia de esta ficha radica en que el modelo base no cabe en bf16 en equipos de consumo, y esta version cuantizada hace viable la inferencia local en hardware Apple Silicon. La cuantizacion es de tipo mixto: el 94,9 % de los parametros estan a 5 bits, el 3,8 % a 8 bits y el 1,2 % a 6 bits, siguiendo un mapa de sensibilidad por capas medido sobre una cuantizacion previa a 4 bits. El modelo se distribuye con licencia Apache 2.0, heredada del modelo original.

Conviene senalar que se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: no aporta datos nuevos de entrenamiento ni benchmarks propios, y su calidad depende enteramente del checkpoint base Qwen/Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE multimodal, con cabeza MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ nivel 5: 94,9 % a 5 bits, 3,8 % a 8 bits, 1,2 % a 6 bits; group size 64 (algunos modulos 32 o 128); ~5,89 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidad de entrada imagen-texto, identificado en la model card como tipo `qwen4_moe`. Incluye un codificador de vision, una tabla de embeddings N-gram y una cabeza de prediccion multi-token (MTP) con una capa oculta, que habilita decodificacion especulativa. Esta cuantizacion conserva todos esos componentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base.

La innovacion tecnica de esta version es el esquema de cuantizacion de precision mixta de oQ. El mapa de sensibilidad por capas se midio sobre d9beuD/Qwen4-35B-A3B-oQ4e-mtp, una cuantizacion a 4 bits, con 128 muestras de 256 tokens del conjunto de calibracion `code_multilingual`, en lugar de sobre el checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. La tokenizacion emplea el codificador de chat oficial de Qwen4 (archivos `tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`) y requiere `trust_remote_code=True`.

## Capacidades

- Generacion de texto y razonamiento en el marco del modelo base Qwen4-35B-A3B.
- Procesamiento de entrada imagen-texto (pipeline `image-text-to-text`), con codificador de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la generacion.
- Uso de la tabla de embeddings N-gram incluida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo permite ejecutar un MoE multimodal de 56,8 mil millones de parametros en un Mac con 64 GB o mas de memoria unificada, algo imposible con el checkpoint bf16.
- Prototipado de asistentes multimodales: al aceptar entrada imagen-texto, sirve para construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos.
- Desarrollo y pruebas de pipelines de decodificacion especulativa: la cabeza MTP preservada permite medir la ganancia de velocidad frente a decodificacion autoregresiva estandar en un entorno MLX.
- Experimentacion con cuantizacion de precision mixta: util para investigadores que quieran evaluar como afecta el esquema oQ de 5 bits al rendimiento del modelo base en tareas concretas.
- Generacion de codigo asistida en local: el conjunto de calibracion `code_multilingual` sugiere orientacion a codigo; el modelo puede usarse como asistente de programacion en un equipo de sobremesa sin GPU dedicada.
- Evaluacion offline y entornos sin conectividad: al ejecutarse localmente en MLX, encaja en escenarios donde no se permite enviar datos a servicios en la nube.
- Fine-tuning o destilacion posteriores: el checkpoint cuantizado puede servir como referencia de comportamiento o como base para experimentos de ajuste en hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K ni otras) ni comparaciones con el modelo base en bf16.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 42 GB de pesos; se necesita un Mac con memoria unificada superior a esa cifra (por ejemplo, 64 GB).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o mas. No se mencionan GPUs NVIDIA (A100, H100, RTX 4090) porque el formato MLX no es compatible con ellas.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 64 GB o mas de memoria unificada; no en GPUs de consumo NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: oMLX v0.8.5 o posterior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, entrada de imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura todavia. Requiere `trust_remote_code=True` para el tokenizador.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ5-mtp (este) | 56,8 B totales | no disponible | MLX safetensors, ~5,89 bits | Apache 2.0 | Cuantizacion oQ nivel 5, incluye vision y MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,8 B totales | no disponible | safetensors bf16 | Apache 2.0 | Checkpoint original; no cabe en Mac de 128 GB en bf16 |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Cuantizacion mas agresiva; sirvio de base para el mapa de sensibilidad |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado: puede degradar la calidad respecto al checkpoint bf16 original, especialmente en tareas sensibles a la precision numerica.
- El mapa de sensibilidad se midio sobre una cuantizacion a 4 bits y no sobre el modelo completo en bf16, lo que introduce incertidumbre sobre la optimalidad de la asignacion de bits.
- Requiere oMLX v0.8.5 o posterior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- El tokenizador exige `trust_remote_code=True`, lo que implica ejecutar codigo Python remoto; conviene auditar los archivos antes de usarlo en produccion.
- Solo es ejecutable en hardware Apple Silicon con MLX; no hay soporte para CUDA ni para GPUs NVIDIA.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos del checkpoint original Qwen/Qwen4-35B-A3B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia para el mapa de sensibilidad: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- README del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/tree/main/tokenizer-compat
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ5-mtp/blob/main/LICENSE
