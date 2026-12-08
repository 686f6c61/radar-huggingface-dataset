# balllvin/Qwen4-35B-OBLITERATED-MLX

## Resumen

Qwen4-35B-A3B-OBLITERATED-MLX es una conversión nativa a formato MLX (BF16) del checkpoint OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B. La publica el usuario balllvin con el objetivo de ofrecer pesos ejecutables en Apple Silicon mediante oMLX y mlx_vlm, preservando los pesos base sin alinear y sin el adaptador BS. El pipeline declarado es image-text-to-text, de modo que incluye torre de visión además del modelo de lenguaje.

La arquitectura subyacente es un transformer híbrido tipo MoE con 35B parámetros totales y 3B activos, combinando 30 capas Gated DeltaNet con 10 capas QSA y un componente PLE de 20,5B. El repositorio ocupa 111,9 GB y los safetensors suman 55.964.637.075 parámetros reales, lo que refleja el empaquetado BF16 junto con embeddings n-grama fragmentados en 128 shards.

Su relevancia es acotada pero específica: cubre el nicho de ejecución local en Mac con Apple Silicon de modelos grandes sin censura, algo poco habitual en el ecosistema MLX. No obstante, se trata de un modelo derivado de un checkpoint no oficial de Qwen4, con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (30 capas Gated DeltaNet + 10 capas QSA, componente PLE de 20,5B) |
| Parametros totales | 35B (55.964.637.075 según safetensors) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo en este repo; la familia incluye variantes FP8 (8-bit) y NVFP4 (4-bit, W4A16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna 30 capas Gated DeltaNet (atención lineal con estado recurrente) con 10 capas QSA (atención completa), más un componente PLE de 20,5B parámetros. La variante MoE activa 3B parámetros por token sobre un total de 35B, lo que reduce el coste de inferencia manteniendo capacidad. Esta conversión MLX conserva los pesos BF16 del language_model.model, los módulos switch_mlp y un ngram_embedding fragmentado en 128 shards, además de la torre de visión.

Sobre el entrenamiento no se dispone de información en la documentación proporcionada: no se detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La naturaleza "abliterated" implica una modificación post-entrenamiento orientada a eliminar las direcciones de rechazo del modelo, y la model card reporta 0/40 rechazos en la puerta de seguridad de referencia. El checkpoint deriva de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (commit f0e908cc) mediante un finetune, y esta versión MLX preserva los pesos base sin el adaptador BS.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida.
- Razonamiento y matemáticas: capacidad esperable por herencia de la familia Qwen4, aunque no se documentan evaluaciones específicas.
- Generación de código: no confirmada explícitamente en la model card.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüe: limitado a inglés según el campo language.
- Modo "uncensored": el modelo está ablacionado para eliminar rechazos, con 0/40 rechazos en la medición del autor.
- Ejecución nativa en Apple Silicon vía oMLX / mlx_vlm.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un checkpoint ablacionado frente a su versión original, comparando tasas de rechazo y respuestas ante prompts sensibles en un entorno controlado.
- Prototipado local en Mac: con oMLX y al menos 96 GB de RAM unificada, se puede servir el modelo BF16 en un Mac Studio para experimentar con un MoE de 35B sin depender de GPUs NVIDIA.
- Experimentos multimodales: la torre de visión permite probar tareas de image-text-to-text en local, útil para validar pipelines de VLM antes de migrar a infraestructura cloud.
- Evaluación de arquitecturas híbridas: las capas Gated DeltaNet y QSA hacen del modelo un banco de pruebas para estudiar eficiencia de atención lineal frente a atención completa en cargas de contexto largo.
- Generación de contenido sin restricciones en entornos de investigación: útil para estudiar sesgos y comportamientos límite, siempre con revisión humana y sin exposición directa a usuarios finales.
- Base para fine-tuning específico: al ser Apache 2.0 y estar en formato MLX, sirve como punto de partida para adaptaciones LoRA en Apple Silicon orientadas a dominios concretos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la métrica de la puerta de rechazo de seguridad (0/40 rechazos en baseline), sin datos de MMLU, HumanEval, GSM8K ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM/RAM estimada: el autor indica que la versión BF16 sin cuantizar requiere al menos 96 GB de RAM unificada en Apple Silicon. El repo ocupa 111,9 GB, por lo que el espacio en disco debe cubrir ese tamaño más margen.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (por ejemplo, Mac Studio con M2/M3 Ultra). No está pensado para GPUs NVIDIA en este formato; para esas plataformas existen las variantes FP8 y NVFP4 del mismo autor.
- Cabe en GPU de consumo: no en el formato BF16; las variantes NVFP4 (4-bit) reducen sustancialmente el requisito y podrían acercarse a equipos de gama alta, aunque no se especifican cifras exactas.
- Opciones de despliegue: oMLX (`omlx serve balllvin/Qwen4-35B-A3B-OBLITERATED-MLX --port 8000`) y mlx_vlm. Para GPUs NVIDIA, las variantes FP8 (vLLM/SGLang) y NVFP4 (W4A16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-MLX (este) | 35B | 3B | no disponible | Apache 2.0 | MLX BF16, repo con 0 descargas |
| Qwen4-35B-A3B-OBLITERATED (base) | 35B | 3B | no disponible | Apache 2.0 | BF16 original, sin adaptador |
| Qwen4-35B-A3B-OBLITERATED-FP8 | 35B | 3B | no disponible | Apache 2.0 | FP8 para vLLM/SGLang |
| Qwen4-35B-A3B-OBLITERATED-NVFP4 | 35B | 3B | no disponible | Apache 2.0 | NVFP4 W4A16 |

Las alternativas más directas son las otras variantes de la misma familia publicadas por balllvin, que difieren únicamente en el formato y la cuantización. No se dispone de datos de rendimiento para comparar con modelos de otros autores de tamaño o tarea equivalente.

## Limitaciones y advertencias

- Modelo ablacionado: la eliminación de los mecanismos de rechazo implica un riesgo elevado de generar contenido dañino, ilegal o inexacto sin filtro. No apto para exposición directa a usuarios finales sin capas de seguridad adicionales.
- Sesgos conocidos: no documentados, pero heredados del checkpoint base y potencialmente amplificados por la ablación.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks publicados no puede estimarse su fiabilidad factual.
- Idioma: únicamente inglés según el campo language; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no se especifica en la información disponible, lo que impide planificar cargas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es un checkpoint no oficial de Qwen4; conviene verificar la procedencia y los términos del modelo original antes de usarlo en producción.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día; sin validación comunitaria ni evidencia de estabilidad.
- Hardware: el formato BF16 exige al menos 96 GB de memoria unificada, lo que restringe su uso a equipos Apple de gama alta.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-MLX
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante FP8: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-FP8
- Variante FP8 MLX: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-FP8-MLX
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-NVFP4
- Variante NVFP4 MLX: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-NVFP4-MLX
- Adaptador BS LoRA: https://huggingface.co/balllvin/Qwen4-35B-A3B-OBLITERATED-bscode-adapted
