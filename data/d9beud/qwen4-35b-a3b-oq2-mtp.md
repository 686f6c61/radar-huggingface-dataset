# d9beuD/Qwen4-35B-A3B-oQ2-mtp

## Resumen

Qwen4-35B-A3B-oQ2-mtp es una cuantización de precisión mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario d9beuD. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B). Esta versión concreta aplica la herramienta oQ (oMLX v0.8.5) para comprimir los pesos a un tamaño efectivo de unos 3,84 bits por peso, reduciendo el checkpoint a 27,3 GB.

La relevancia de esta ficha es doble. Por un lado, permite ejecutar en un Mac con memoria unificada un modelo multimodal de gran tamaño que en bfloat16 completo no cabría en la mayoría de equipos de consumo. Por otro, conserva la cabeza de predicción multi-token (MTP) y el codificador de visión, lo que habilita decodificación especulativa y entrada de imágenes incluso tras la cuantización.

Conviene subrayar que no se trata de un modelo entrenado desde cero, sino de una conversión de pesos. No hay datos publicados sobre el entrenamiento del modelo base en la información disponible, y la model card no incluye benchmarks. El pipeline declarado es image-text-to-text y la licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe), con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (según safetensors); nominal 35B-A3B según el nombre |
| Parametros activos | Aproximadamente 3.000 millones (deducido del sufijo A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 2, precisión mixta: 57,2% a 2 bits, 37,9% a 4 bits, 5,0% a 8 bits; group size 64 (algunos módulos 32 o 128); ~3,84 bits por peso efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención estándar y un codificador de visión que permite entrada de imágenes junto con texto. Esta versión cuantizada conserva la cabeza de predicción multi-token (MTP) con una capa oculta (`mtp_num_hidden_layers: 1`), lo que permite decodificación especulativa en oMLX y, según el autor, mejora el throughput sin cambiar la arquitectura subyacente. También se mantiene la tabla de embeddings de n-gramas del modelo original.

La cuantización se realizó con oQ (oMLX v0.8.5) en modo de precisión mixta: el mapa de sensibilidad por capa se midió sobre la propia cuantización oQ4e del mismo autor (128 muestras × 256 tokens, conjunto de calibración `code_multilingual`) en lugar del checkpoint bf16 completo, que no cabía en un Mac de 128 GB. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base.
- Entrada de imágenes (pipeline image-text-to-text): el codificador de visión está incluido en el checkpoint cuantizado.
- Decodificación especulativa mediante la cabeza MTP preservada, soportada por el motor Qwen4 de oMLX.
- Tool calling y function calling: no confirmado explícitamente en la model card.
- Razonamiento agéntico multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tokenizador oficial Qwen4 con codificación de chat personalizada, que requiere `trust_remote_code=True`.

## Casos de uso

- Inferencia local en Mac de gama alta: un equipo con 48 GB o más de memoria unificada puede cargar los 27 GB de pesos y ejecutar el modelo con entrada de imagen y texto, algo imposible con el checkpoint bf16 completo.
- Prototipado de asistentes multimodales: el codificador de visión incluido permite construir demos que reciben capturas de pantalla o fotografías y devuelven descripciones o respuestas en texto sin salir del entorno local.
- Evaluación de cuantizaciones: sirve como referencia para medir la degradación de calidad de oQ a 2 bits frente a la versión oQ4e del mismo autor, útil para decidir qué nivel de compresión adoptar en producción.
- Decodificación especulativa en local: la cabeza MTP conservada permite probar técnicas de aceleración de inferencia en oMLX y comparar latencias frente a decodificación autoregresiva estándar.
- Desarrollo de pipelines privados: al ejecutarse íntegramente en el equipo, es apto para procesar documentos o imágenes sensibles sin enviar datos a servicios externos.
- Investigación sobre MoE cuantizados: el reparto de bits por capa (2, 4 y 8 bits) y el mapa de sensibilidad documentado facilitan estudiar qué módulos toleran más compresión en arquitecturas qwen4_moe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 27 GB solo para pesos; se recomienda un Mac con más de 27 GB de memoria unificada (el autor cita 48 GB como ejemplo).
- GPU: no aplica en el sentido tradicional; el formato MLX está pensado para Apple Silicon. No hay soporte documentado para CUDA.
- Cabe en GPU de consumo: no disponible para NVIDIA; en Apple Silicon, sí en equipos con 48 GB o más de memoria unificada.
- Despliegue: exclusivamente oMLX v0.8.5 o superior, que sirve qwen4_moe mediante su motor Qwen4. `mlx-lm` y `mlx-vlm` estándar no soportan esta arquitectura todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2-mtp (este) | 56,8B reales / 35B-A3B nominal | no disponible | oQ2 mixta, 27 GB | Apache 2.0 | MLX, solo oMLX |
| Qwen4-35B-A3B (base) | 35B-A3B | no disponible | bf16 completo | Apache 2.0 | Transformers, vLLM y otros |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | 35B-A3B | no disponible | oQ4e mixta | Apache 2.0 | MLX, oMLX |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. Frente al modelo base, esta versión sacrifica precisión (2 bits en el 57,2% de los parámetros) a cambio de reducir el tamaño a 27 GB y hacer posible la ejecución en memoria unificada de Apple.

## Limitaciones y advertencias

- La cuantización a 2 bits en más de la mitad de los parámetros puede degradar la calidad respecto al modelo base; no hay benchmarks que cuantifiquen esa pérdida.
- El mapa de sensibilidad se calibró sobre una cuantización intermedia, no sobre el checkpoint bf16, lo que puede introducir desviaciones en la asignación de bits.
- Compatibilidad muy restringida: solo funciona en oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` no lo soportan.
- Requiere `trust_remote_code=True` para cargar el tokenizador personalizado, con el riesgo de seguridad que implica ejecutar código del repositorio.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización oQ4e del mismo autor: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
