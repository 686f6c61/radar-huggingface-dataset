# fritskarl/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp

## Resumen

Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX del modelo Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled, publicado por el usuario fritskarl. El modelo base es un MoE (Mixture of Experts) de la familia Qwen3.5/3.6 con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B del identificador), destilado con razonamiento estilo Claude 4.7 Opus. Esta version concreta es solo texto (sin adaptador de vision) e incluye soporte MTP (multi-token prediction).

La relevancia de esta ficha radica en que ofrece una variante cuantizada a 4 bits pensada para ejecucion en Apple Silicon mediante MLX, lo que reduce el peso del repositorio a 20,9 GB y facilita el despliegue local en equipos con memoria unificada. La cuantizacion se ha realizado con oQ (oMLX v0.5.0.dev3) en precision mixta, con grupo de 64 y 4 bits.

No se dispone de informacion sobre licencia, idiomas soportados ni pipeline en los metadatos de Hugging Face, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (transformer MoE, segun tag) |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, precision mixta oQ, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors |
| Tamano del repo | 20,9 GB |
| Libreria | mlx |
| MTP (multi-token prediction) | Si (incluido en esta build) |
| Vision | No (version text-only, sin adaptador de vision) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5_moe, una arquitectura de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Esta build concreta es una cuantizacion de 4 bits en precision mixta realizada con oQ (oMLX v0.5.0.dev3), con group size de 64 y formato MLX safetensors. Incluye MTP (multi-token prediction), una tecnica que permite predecir varios tokens por paso para acelerar la decodificacion.

El modelo base lleva el sufijo "Claude-4.7-Opus-Reasoning-Distilled", lo que indica que se ha destilado con datos de razonamiento de un modelo de la familia Claude 4.7 Opus. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo solo texto (sin vision).
- Razonamiento: el sufijo Reasoning-Distilled indica entrenamiento para tareas de razonamiento multi-paso, presumiblemente con etiquetas think.
- Codigo y matematicas: capacidades esperables en un modelo Qwen destilado con razonamiento, aunque no hay datos verificados en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: probable por la naturaleza Reasoning-Distilled, pero no confirmado en la model card.
- Capacidades multilingues: no disponible.
- MTP (multi-token prediction) para acelerar la generacion.
- Capacidad de vision: no (esta build es text-only).

## Casos de uso

- Ejecucion local en Apple Silicon: gracias al formato MLX safetensors y a la cuantizacion de 4 bits, el modelo puede cargarse en equipos Mac con memoria unificada suficiente (el repo pesa 20,9 GB), lo que lo hace adecuado para prototipado y uso personal sin GPU dedicada.
- Razonamiento asistido en local: el entrenamiento con destilacion de razonamiento permite usar el modelo para tareas de analisis multi-paso (descomposicion de problemas, explicaciones paso a paso) en entornos donde no se quiere enviar datos a la nube.
- Generacion de codigo en prototipos: con 35B totales y 3B activos, el coste por token es bajo, lo que permite generar codigo y revisar fragmentos en local con latencia moderada.
- Evaluacion de tecnicas de cuantizacion: esta build es util para investigadores que quieran medir el impacto de la cuantizacion oQ 4-bit con MTP frente al modelo base sin cuantizar.
- Aceleracion con MTP: en aplicaciones interactivas (chat, autocompletado) el soporte de multi-token prediction puede reducir la latencia percibida.
- Base para fine-tuning o destilacion adicional: al ser un MoE con solo 3B activos, es un punto de partida razonable para experimentos de adaptacion en dominios concretos con requisitos de computo moderados.
- Despliegue en pipelines de texto sin vision: al ser text-only, encaja en tareas de procesamiento de lenguaje (resumen, extraccion, clasificacion) donde no se necesita entrada multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 20,9 GB en disco; en inferencia se necesita al menos esa cantidad de memoria (unificada en Apple Silicon o VRAM en GPU), mas overhead de contexto y KV cache.
- GPU recomendadas: no hay datos especificos; al ser formato MLX, el destino natural es Apple Silicon (M-series con memoria unificada de 32 GB o superior). No se indica soporte para CUDA.
- Cabe en consumer GPU: en GPUs NVIDIA consumer no se garantiza, ya que el formato es MLX safetensors; en Mac con 32 GB o mas de memoria unificada es viable.
- Opciones de despliegue: MLX (libreria indicada en los metadatos). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build concreta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp (esta build) | 35B totales / 3B activos | no disponible | no disponible | MLX safetensors 4-bit | Cuantizacion oQ, MTP, text-only |
| Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled (base) | 35B totales / 3B activos | no disponible | no disponible | safetensors | Modelo original sin cuantizar; incluye vision |
| Otros MoE Qwen de la familia 3.x | no disponible | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que consultar la licencia del modelo base (lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled) antes de usarlo en produccion.
- Version text-only: no incluye adaptador de vision, por lo que no admite entradas de imagen.
- Cuantizacion de 4 bits: la precision mixta oQ puede degradar ligeramente la calidad frente al modelo base sin cuantizar; no hay benchmarks publicados que cuantifiquen la perdida.
- Recuento de parametros sin verificar: el tamano de 35B/3B proviene del nombre del modelo y no ha sido verificado; no se deben inferir requisitos de VRAM a partir de ese dato sin comprobacion.
- Formato MLX: no es directamente portable a entornos CUDA/vLLM sin conversion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay datos especificos de evaluacion de fiabilidad.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Repositorio con 441 descargas y 0 likes: ecosistema de uso reducido, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/fritskarl/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp
- Modelo base: https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Herramienta de cuantizacion oQ: https://github.com/jundot/omlx
- Perfil del autor: https://huggingface.co/fritskarl
- X del autor: https://x.com/FritsKarl
- Patrocinio / builds personalizadas: https://fritskarl.com/sponsor/
