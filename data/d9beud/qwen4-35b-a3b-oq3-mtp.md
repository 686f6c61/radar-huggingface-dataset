# d9beuD/Qwen4-35B-A3B-oQ3-mtp

## Resumen

Qwen4-35B-A3B-oQ3-mtp es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, orientado a tareas multimodales de imagen y texto (pipeline image-text-to-text). Esta versión cuantizada reduce el peso del checkpoint original a aproximadamente 31 GB con un tamaño efectivo de en torno a 4,34 bits por peso, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada moderada.

La relevancia de esta ficha radica en que el modelo conserva componentes clave del original: la cabeza de predicción multi-token (MTP) para decodificación especulativa, el codificador de visión y la tabla de embeddings de n-gramas. Sin embargo, no es un modelo autónomo: depende de oMLX v0.8.5 o superior para servirse, ya que las librerías estándar mlx-lm y mlx-vlm todavía no soportan la arquitectura qwen4_moe.

El número de parámetros reportado en el campo safetensors del repositorio es de 56.823.261.843, superior al que sugiere el nombre comercial "35B-A3B" (que indica aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token). Esta discrepancia debe tenerse en cuenta al planificar el despliegue. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo tipo qwen4_moe) con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors del repo); el nombre comercial sugiere ~35B |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 3, precisión mixta: 3 bits (57,2 %), 4 bits (37,9 %), 5 bits (0,9 %), 6 bits (1,7 %), 8 bits (2,3 %); group size 64 por defecto (algunos módulos usan 32 o 128); tamaño efectivo ~4,34 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con un codificador de visión integrado, lo que habilita entradas de imagen y texto. Esta versión cuantizada mantiene la arquitectura intacta y añade la cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificación especulativa para acelerar la generación. También conserva la tabla de embeddings de n-gramas del modelo original.

La cuantización se realizó con oQ (oMLX v0.8.5) aplicando un mapa de sensibilidad por capas medido sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp, con 128 muestras de 256 tokens del conjunto de calibración `code_multilingual`. No se midió sobre el checkpoint bf16 completo porque no cabe en memoria en un Mac de 128 GB. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la inferencia.
- Codificación de chat oficial de Qwen4 (tokenizer custom, requiere `trust_remote_code=True`).
- Compatibilidad con plantilla de chat Jinja y tokenizer rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo está pensado para ejecutarse en oMLX v0.8.5 o superior en equipos con al menos 48 GB de memoria unificada, lo que permite desplegar un MoE multimodal de gran tamaño sin GPU dedicada.
- Prototipado de asistentes multimodales: al incluir codificador de visión, puede recibir imágenes y texto para tareas de descripción, respuesta a preguntas visuales o extracción de información, siempre que se sirva a través del motor Qwen4 de oMLX.
- Investigación sobre cuantización: el reparto por bits (57,2 % en 3 bits, 37,9 % en 4 bits) y el mapa de sensibilidad por capas lo convierten en un caso de estudio útil para analizar el impacto de la precisión mixta en modelos MoE.
- Evaluación de decodificación especulativa: la cabeza MTP preservada permite medir la ganancia de throughput de la decodificación especulativa frente a la generación autoregresiva estándar en oMLX.
- Desarrollo de pipelines con tokenizer custom: útil para validar integraciones que requieren `trust_remote_code=True` y el encoding oficial de Qwen4, o la capa de compatibilidad Jinja.
- Pruebas de compatibilidad de tooling: sirve para verificar el soporte de la arquitectura qwen4_moe en oMLX y detectar carencias en mlx-lm y mlx-vlm, que aún no la soportan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Pesos aproximados de 31 GB; se necesita un Mac con más de 31 GB de memoria unificada (el autor sugiere, por ejemplo, 48 GB).
- No cabe en GPUs de consumo con 24 GB de VRAM ni en configuraciones estándar de RTX 4090, dado el tamaño del checkpoint y el formato MLX.
- GPU dedicadas (A100, H100) no aplican de forma directa: el formato es MLX safetensors y el motor de referencia es oMLX para Apple Silicon.
- Despliegue recomendado: oMLX v0.8.5 o superior, que sirve qwen4_moe mediante su motor Qwen4 (texto, imagen y decodificación especulativa MTP).
- mlx-lm y mlx-vlm estándar no soportan esta arquitectura todavía.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3-mtp (este) | 56.823.261.843 según safetensors; ~35B nominales | no disponible | MLX safetensors, ~4,34 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | ~35B nominales | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | ~35B nominales | no disponible | MLX safetensors, mayor precisión | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a ~4,34 bits por peso puede degradar la calidad respecto al checkpoint bf16 original, especialmente en tareas sensibles a la precisión numérica.
- El mapa de sensibilidad se midió sobre una variante oQ4e y no sobre el modelo completo, lo que puede introducir desviaciones en la asignación de bits por capa.
- Dependencia estricta de oMLX v0.8.5 o superior; mlx-lm y mlx-vlm no soportan la arquitectura qwen4_moe.
- Requiere `trust_remote_code=True` para cargar el tokenizer custom, lo que implica ejecutar código del repositorio.
- El modelo es una cuantización de terceros, no una publicación oficial de Qwen; no hay garantías de soporte ni de mantenimiento.
- No hay información sobre sesgos, riesgo de alucinación, limitaciones idiomáticas ni resultados de evaluación.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base y de las dependencias (oMLX, tokenizer).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de calibración: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- README del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp/blob/main/README-tokenizer.md
- Carpeta de compatibilidad de tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp/tree/main/tokenizer-compat
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3-mtp/blob/main/LICENSE
