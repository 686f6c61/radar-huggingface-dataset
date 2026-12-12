# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX es una distribucion cuantizada en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, adaptada por el usuario Jakevin para ejecucion en Apple Silicon. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura MoE (mixture of experts) que combina pesos de lenguaje en precision mixta optimizados para ancho de banda con un codificador visual BF16 sin cuantizar. El modelo base ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo) para reducir las negativas de seguridad, orientandose a uso exclusivo en investigacion.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de variantes comunitarias sobre modelos Qwen: cuantizacion agresiva por capas (4/6/8 bits segun el tensor), preservacion del codificador visual en BF16 y una receta de precision mixta denominada Speed-D3. El repositorio ocupa 30,5 GB y declara 55.964.573.296 parametros totales en safetensors, aunque la nomenclatura comercial del modelo (35B-A3B) sugiere un modelo MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token; la discrepancia entre el recuento de safetensors y la etiqueta del modelo no se aclara en la informacion disponible.

El modelo esta pensado para despliegue local en Macs con memoria unificada amplia (mediciones sobre M4 Pro con picos de 29-31 GB), con soporte tanto de texto como de imagen mediante una pull request especifica de mlx-lm. Su licencia Apache-2.0 y su naturaleza "uncensored" lo situan en un nicho de investigacion y experimentacion mas que en produccion comercial convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes Gated DeltaNet, QSA, hyper-connections y tabla PLE de n-gramas (qwen4_moe) |
| Parametros totales | 55.964.573.296 (segun safetensors); etiqueta comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta: 4-bit (expertos enrutados y compartidos), 6-bit (Gated DeltaNet, QSA, lm_head), 8-bit (hyper-connections, in_proj_a/b, embed_tokens), 3-bit (tabla PLE de 20B n-gramas), BF16/F32 (routers, norms, conv1d, indexador QSA, vision tower) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 30.503 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `qwen4_moe`, un transformer con mezcla de expertos que incorpora componentes poco habituales: capas Gated DeltaNet (atención lineal con estado recurrente), modulos QSA con proyecciones q/k/v/o, hyper-connections (`hc_*`) y una tabla PLE (probablemente "per-layer embeddings" o n-gram embeddings) de 20.000 millones de parametros. Los expertos enrutados y compartidos se cuantizan a 4 bits con `group_size=64` y `mode=affine`, mientras que los routers, normalizaciones, conv1d y el indexador QSA se mantienen en BF16/F32 para preservar la estabilidad del enrutamiento. El codificador visual completo (`model.vision_tower.*`, 333 tensores) permanece en BF16 sin cuantizar, anadiendo 0,89 GB al payload.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La adaptacion de Jakevin aplica una abliteration con "L20 alpha=1.5" sobre los pesos de lenguaje (overlay BF16), dejando intacto el codificador visual. La receta Speed-D3 se centra en reducir los bytes activos por token durante la decodificacion de texto (2555,7 MB medidos) para maximizar el ancho de banda efectivo en Apple Silicon. No se incluyen pesos MTP (multi-token prediction) en esta variante VL, a diferencia de otras variantes de la familia.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y respuesta image-text-to-text mediante el codificador visual BF16.
- Razonamiento de multiples pasos y conversacion multi-turno (segun la model card, con etiquetas think mencionadas en el ecosistema Qwen; el modo "thinking off" se usa en las pruebas de rechazo).
- Capacidad de ejecucion tanto con el fork `mlx-lm#2141` (imagen + texto) como con `mlx-lm` estandar (solo texto, ignorando el vision tower).
- No requiere `trust_remote_code`.
- Reduccion de rechazos de seguridad: 0 de 32 en la prueba de spot-check de rechazos ante prompts daninos (thinking off, greedy).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original, gracias a que comparte pesos con la variante no censurada y mantiene el codificador visual intacto.
- Descripcion y analisis de imagenes en local: con el codificador BF16 y el fork mlx-lm#2141, se pueden procesar fotos y generar descripciones detalladas en una Mac, sin enviar datos a la nube.
- Prototipado de asistentes multimodales en Apple Silicon: util para validar pipelines image-text-to-text antes de migrar a despliegues en GPU, dado que el modelo corre con `mlx_lm.generate` y una unica dependencia.
- Evaluacion de tecnicas de cuantizacion mixta: la receta Speed-D3 (4/6/8 bits por capa mas PLE a 3 bits) sirve como caso de estudio para medir el impacto de la precision por tensor en perplejidad y velocidad (PPL 7,5229 frente a referencia 7,2751).
- Generacion de texto en ingles y chino en entornos con memoria unificada limitada: con picos de unos 30 GB, encaja en Macs de 32 GB o superiores para tareas de redaccion, resumen o traduccion entre ambos idiomas.
- Experimentacion con arquitecturas MoE hibridas: los componentes Gated DeltaNet y QSA permiten estudiar el comportamiento de mecanismos de atencion lineal combinados con expertos enrutados en inferencia local.
- Docencia y demostraciones de modelos "uncensored": para ilustrar en clase las diferencias entre modelos alineados y abliterated, siempre con las advertencias eticas correspondientes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la propia model card sobre Apple M4 Pro, no benchmarks academicos estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion disponible).

| Metrica | Valor |
|---|---|
| Payload safetensors | 30,503 GB (30.502.821.110 bytes, 8 shards) |
| Bytes activos por token (decodificacion de texto) | 2555,7 MB |
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5100 tokens) | 7,5229 (referencia 7,2751) |
| KL media frente a referencia | 0,101258 |
| Same Top-1 | 86,39% |
| Prefill (512 tokens de texto) | 656,11 tok/s |
| Decodificacion (128 tokens de texto) | 43,75 tok/s |
| Verificacion VL (mlx-lm#2141) | carga estricta 8,74 s; decodificacion 53,78 tok/s; pico de memoria MLX 31,431 GB |
| Compatibilidad texto con mlx-lm estandar | carga 8,57 s; 47,27 tok/s; pico de memoria 29,852 GB |
| Spot-check de rechazos (32 prompts, thinking off, greedy) | 0/32 (0,0%) |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 30,5 GB de payload mas overhead; picos medidos de 29,852 GB (texto) y 31,431 GB (vision) en MLX.
- GPU recomendadas: Apple Silicon con memoria unificada de 32 GB o mas; las mediciones se realizaron en un M4 Pro. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: solo en el ecosistema Apple Silicon con 32 GB o mas; no esta pensado para GPUs NVIDIA de consumo por su formato MLX.
- Opciones de despliegue: `mlx-lm` (fork de la PR #2141 para imagen + texto, o version estandar para solo texto). Para llama.cpp existe la variante GGUF de la misma familia; vLLM y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: 656,11 tok/s en prefill y 43,75 tok/s en decodificacion de texto en M4 Pro; 53,78 tok/s en verificacion VL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Rendimiento medido |
|---|---|---|---|---|---|---|
| Este modelo (Balanced-VL MLX) | 55.964.573.296 (safetensors) | no disponible | Si (BF16) | MLX safetensors, 30,53 GB | Apache-2.0 | PPL 7,5229; 43,75 tok/s texto |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | no disponible | no disponible | Si (BF16) | MLX, 27,64 GB | Apache-2.0 | PPL 7,79; 47,0 tok/s texto |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | no disponible | no disponible | Si (mmproj) | GGUF, 19,52 GB + 0,90 GB | Apache-2.0 | 55,6 tok/s; PPL 7,79 |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | no disponible | no disponible | No (texto + MTP) | MLX, 15,83 GB RAM | Apache-2.0 | PPL 7,58; 50,0 tok/s |

La comparativa con modelos de otros autores (por ejemplo, alternativas MoE de Mistral o DeepSeek) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration reduce los rechazos de seguridad (0/32 en spot-check), lo que implica riesgo de generar contenido danino, ofensivo o ilegal; la model card lo restringe a uso en investigacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la perplejidad de 7,5229 frente a la referencia 7,2751 indica una degradacion leve pero medible por la cuantizacion.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- La discrepancia entre los 55.964.573.296 parametros de safetensors y la etiqueta 35B-A3B no se explica en la informacion disponible; conviene verificar la configuracion real antes de dimensionar el despliegue.
- Requiere el fork mlx-lm#2141 para funcionalidad de vision; con mlx-lm estandar solo funciona como modelo de texto.
- Formato MLX exclusivo para Apple Silicon; no es portable a CUDA sin conversion.
- Aunque la licencia es Apache-2.0, el uso comercial de una variante abliterated puede contravenir politicas de proveedores o normativas locales; se recomienda revision legal.
- Sin pesos MTP en esta variante, por lo que no se beneficia de las aceleraciones de decodificacion especulativa de otras versiones de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Variante solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Variante Fast-VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX <16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pull request mlx-lm con soporte vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Coleccion de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
