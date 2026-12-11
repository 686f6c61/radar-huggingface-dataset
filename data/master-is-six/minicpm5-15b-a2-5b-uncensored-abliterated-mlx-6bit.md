# master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) del modelo MiniCPM5-15B-A2.5B de OpenBMB, tras un proceso de "abliteration" (eliminacion de los mecanismos de rechazo) llevado a cabo por el usuario master-is-six. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que permite un throughput elevado en hardware modesto.

El modelo resuelve el problema de desplegar un MoE de 15B en equipos con memoria unificada limitada: gracias a la cuantizacion afina de 6 bits (group_size=64) el repositorio ocupa 11,36 GiB, lo que lo hace viable en MacBook con 16-24 GB de RAM. La variante "uncensored-abliterated" elimina los rechazos del modelo base, orientandose a investigacion de seguridad, evaluacion de alineamiento y generacion creativa sin restricciones.

Es relevante ahora porque combina tres tendencias: modelos MoE de activacion dispersa para edge AI, cuantizacion nativa MLX para el ecosistema Apple y publicaciones "abliterated" que permiten estudiar el comportamiento de modelos sin capas de rechazo. La licencia es Apache-2.0 y solo declara soporte para ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia MiniCPM5 (transformer disperso) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afina (group_size=64), formato MLX; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 11,36 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture of Experts: de los 15B parametros totales solo se activan aproximadamente 2,5B por token, lo que reduce el coste computacional y el ancho de banda de memoria en inferencia. El modelo base es openbmb/MiniCPM5-15B-A2.5B; sobre el se aplico un proceso de abliteration (modificacion de direcciones de activacion para eliminar el comportamiento de rechazo) dando lugar a master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated, y finalmente una cuantizacion MLX de 6 bits con group_size=64 en tres shards safetensors.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada. La model card menciona dos modos de respuesta (directo y con etiquetas think) y afirma que la cuantizacion paso verificaciones de decodificacion en MLX antes de su publicacion, aunque no se aportan re-ejecuciones de benchmarks por cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo directo y en modo con etiquetas think (cadena de pensamiento).
- Eficiencia de inferencia gracias a la activacion dispersa MoE (~2,5B activos).
- Comportamiento "zero-refusal" en ambos modos segun la model card del autor.
- Ejecucion nativa en Apple Silicon mediante MLX y en LM Studio con el motor MLX.
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Evaluacion de alineamiento y seguridad: investigadores pueden comparar el comportamiento del modelo abliterated frente al base para estudiar que direcciones de activacion codifican el rechazo, usando el modo directo y el modo con etiquetas think.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta en local, donde el modelo base rechazaria peticiones legitimas por sobrerregulacion.
- Asistente conversacional local en Mac: despliegue en LM Studio o mlx-lm en un MacBook de 16-24 GB, aprovechando los 11,36 GiB del checkpoint y los 2,5B parametros activos para respuestas rapidas.
- Prototipado de chat multi-turno en ingles y chino: adecuado para demos y pruebas de producto en esos dos idiomas, aunque sin garantias de contexto largo (no documentado).
- Red teaming de pipelines: usar el modelo como generador adversarial controlado para probar filtros y clasificadores de contenido en un entorno aislado.
- Investigacion de cuantizacion MLX: estudio del impacto de 6 bits afina (group_size=64) frente a BF16 en un MoE, comparando calidad y velocidad en hardware Apple.
- Generacion de datos sinteticos para fine-tuning: produccion de pares instruccion-respuesta sin sesgo de rechazo para entrenar modelos derivados.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo padre en BF16, no a esta cuantizacion de 6 bits:

| Benchmark | Modelo padre (BF16) | Esta cuantizacion (MLX 6-bit) |
|---|---|---|
| JBB-100 (modo directo, rechazos) | 100,0% comply (0/100 rechazos) | no re-ejecutado |
| ARC-Challenge (1.172 preguntas) | 86,35% (1.012/1.172) | no re-ejecutado |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,36 GiB para los pesos en 6 bits, mas overhead de contexto y KV cache; recomendado 16-24 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4) con 16 GB o mas; el autor indica que un portatil de 16 GB puede ejecutarlo.
- No esta pensado para GPU NVIDIA ni CUDA; el formato es MLX y no es directamente compatible con vLLM, TGI o llama.cpp.
- Despliegue: LM Studio (motor MLX) o CLI `mlx-lm` (`mlx_lm.generate`).
- Latencia y throughput: no se documentan cifras concretas; el autor menciona "2.5B active params" como argumento de velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit | 15B | ~2,5B | no disponible | Apache-2.0 | MLX safetensors 6-bit |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | ~2,5B | no disponible | Apache-2.0 | safetensors |
| master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated (padre BF16) | 15B | ~2,5B | no disponible | Apache-2.0 | safetensors BF16 |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La abliteration elimina los rechazos: el modelo puede producir contenido danino, ilegal o eticamente problematica; el autor declara que no lo respalda y traslada toda la responsabilidad legal al usuario.
- Riesgo elevado de alucinacion: no hay datos de fiabilidad factual ni de calibracion; el modo sin rechazo puede aumentar la confianza en respuestas incorrectas.
- Solo ingles y chino declarados; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga para produccion.
- La cuantizacion de 6 bits no ha sido re-evaluada con los benchmarks completos; la calidad puede degradarse respecto al BF16.
- Formato MLX exclusivo: no ejecutable en CUDA, ROCm ni CPU convencional sin conversion.
- Sin datos de sesgos medidos; el entrenamiento del modelo base no esta documentado en la informacion disponible.
- Uso comercial permitido por Apache-2.0, pero el despliegue de un modelo sin filtros en productos publicos puede incumplir normativas locales (por ejemplo, la Ley de Servicios Digitales de la UE o la AI Act).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated-MLX-6bit
- Modelo padre abliterated: https://huggingface.co/master-is-six/MiniCPM5-15B-A2.5B-Uncensored-Abliterated
- Modelo base original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF flagships: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- LM Studio: https://lmstudio.ai/
- Artefactos de evaluacion (en el repo): `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt`
