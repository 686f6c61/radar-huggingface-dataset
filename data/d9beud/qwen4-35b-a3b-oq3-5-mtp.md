# d9beuD/Qwen4-35B-A3B-oQ3.5-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5-mtp es una cuantización de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5). El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con capacidades multimodales (entrada de imagen y texto) y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. Esta versión comprime los pesos a un tamaño efectivo de aproximadamente 4,47 bits por peso, reduciendo el checkpoint a unos 32 GB.

El interés de esta ficha radica en que permite ejecutar un MoE de gran tamaño en hardware Apple Silicon con memoria unificada moderada (48 GB), algo imposible con el checkpoint bf16 original. La cuantización preserva el codificador de visión, la tabla de embeddings N-gram y la cabeza MTP, lo que mantiene las capacidades multimodales y de decodificación especulativa del modelo original.

Es relevante ahora porque el ecosistema MLX está creciendo como alternativa local a CUDA para inferencia en Mac, y las cuantizaciones de precisión mixta permiten equilibrar calidad y huella de memoria. No obstante, requiere oMLX v0.8.5 o superior: `mlx-lm` y `mlx-vlm` estándar aún no soportan la arquitectura `qwen4_moe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`) con codificador de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, según safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 3.5, 3 bits por defecto, grupo 64 (algunos módulos 32 o 128); mezcla: 8-bit 1,1%, 6-bit 1,7%, 5-bit 0,4%, 4-bit 57,5%, 3-bit 39,2% |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con un codificador de visión integrado que lo habilita para tareas image-text-to-text. Incluye una cabeza de predicción multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificación especulativa y por tanto acelerar la generación. También incorpora una tabla de embeddings N-gram. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

Esta versión concreta no reentrena el modelo: aplica cuantización de precisión mixta con oQ (oMLX v0.8.5), que asigna distintos anchos de bit según la sensibilidad de cada capa. El mapa de sensibilidad se midió sobre otra cuantización (d9beuD/Qwen4-35B-A3B-oQ4e-mtp) con 128 muestras de 256 tokens del conjunto de calibración `code_multilingual`, en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. El resultado es un tamaño efectivo de ~4,47 bits por peso y 32 GB de checkpoint.

## Capacidades

- Generación de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el codificador de visión está incluido.
- Decodificación especulativa mediante la cabeza MTP preservada, que acelera la inferencia.
- Codificación de tokens propia de Qwen4 (tokenizer oficial con `trust_remote_code=True`).
- Soporte de plantilla de chat Jinja y tokenizer rápido en `tokenizer-compat/` para herramientas que no ejecutan el codificador Python.
- Tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).

## Casos de uso

- Inferencia local en Mac con memoria unificada de 48 GB o más: el checkpoint de 32 GB cabe en equipos Apple Silicon de gama alta, permitiendo ejecutar un MoE de ~56,8 mil millones de parámetros sin GPU dedicada.
- Prototipado multimodal en local: al incluir el codificador de visión, se pueden probar tareas de descripción de imágenes, VQA o extracción de información de documentos sin enviar datos a la nube.
- Evaluación de cuantizaciones de precisión mixta: útil para investigadores que comparan la versión oQ3.5 con la variante Hadamard-rotada oQh o con la oQ4e, midiendo la degradación de calidad frente al ahorro de memoria.
- Desarrollo de asistentes conversacionales con contexto largo: el modelo base de la familia Qwen4 está orientado a conversación multi-turno, aunque la longitud exacta de contexto no se confirma.
- Aceleración de generación con MTP: la cabeza de predicción multi-token permite decodificación especulativa en oMLX, reduciendo la latencia en tareas de generación larga.
- Integración en pipelines de investigación con MLX: sirve como banco de pruebas para el motor Qwen4 de oMLX (texto, imagen y MTP) antes de desplegar en entornos mayores.
- Generación de código asistida en local: el conjunto de calibración es `code_multilingual`, lo que sugiere uso previsto en tareas de código, aunque no hay benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: ~32 GB de pesos; se necesita un Mac con más de 32 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada ≥48 GB; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere Apple Silicon de gama alta (M-series Pro/Max/Ultra con 48 GB o más).
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y MTP). `mlx-lm` y `mlx-vlm` estándar no soportan esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3.5-mtp (este) | ~56,8 mil millones | no disponible | oQ 3.5 (~4,47 bits/peso, 32 GB) | Apache 2.0 | MLX, oMLX ≥0.8.5 |
| Qwen4-35B-A3B-oQ3.5h-mtp | no disponible | no disponible | oQ 3.5 con rotación Hadamard | Apache 2.0 | MLX, oMLX |
| Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | oQ 4e (mayor precisión) | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones | no disponible | bf16 | Apache 2.0 | Requiere más memoria |

## Limitaciones y advertencias

- La cuantización a ~4,47 bits/peso puede degradar la calidad frente al checkpoint bf16; el 39,2% de los parámetros está a 3 bits.
- El mapa de sensibilidad se midió sobre otra cuantización (oQ4e), no sobre el modelo completo, lo que puede introducir desviaciones en la asignación de bits.
- Requiere oMLX v0.8.5 o superior; no funciona con `mlx-lm` ni `mlx-vlm` estándar.
- El tokenizer exige `trust_remote_code=True`, lo que implica ejecutar código remoto.
- Solo ejecutable en hardware Apple Silicon; no es portable a CUDA.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero aplicable a cualquier LLM.
- Idiomas soportados no especificados; la cobertura multilingüe es incierta.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del tokenizer oficial.
- El modelo tiene pocas descargas (73) y ningún like, por lo que su validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Hadamard-rotada: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5h-mtp
- Cuantización de referencia para el mapa de sensibilidad: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- README del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad de tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ3.5-mtp/tree/main/tokenizer-compat
