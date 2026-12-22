# idekoh/Qwen2.5-7B-RL-rotation-edit

## Resumen

Qwen2.5-7B-RL-rotation-edit es un modelo derivado de Qwen2.5-7B (7.615.616.512 parametros) publicado por el usuario idekoh. No es un fine-tuning convencional: aplica sobre los pesos del 7B una actualizacion de RL obtenida en Qwen2.5-0.5B, transferida mediante una edicion de rotacion (un mapa ortogonal mas un factor de escala ajustado sobre texto compartido) e inscrita en los pesos MLP del 7B por minimos cuadrados. El proceso no requiere pasos de gradiente, recompensas ni rollouts en el modelo grande.

El interes reside en la metodologia: demuestra que una actualizacion de pesos aprendida en un modelo 14 veces menor puede trasladarse a un modelo mayor con una ganancia medible en MATH-500 (de 61,0% a 67,6% en decodificacion greedy), aunque lejos de los 77,0% que se obtienen entrenando RL directamente sobre el 7B. Es un experimento de investigacion sobre edicion de pesos y transferencia de actualizaciones entre escalas, con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen2.5-7B, un transformer decoder-only con atencion causal estandar. La modificacion introducida no altera la topologia: se parte de una actualizacion de RL (GRPO, entrenada sobre SimpleRL-Zoo math) realizada en Qwen2.5-0.5B bajo la mascara publicada de Deletion Tuning (`grpo/qwen2.5-0.5b-simplerl-zoo`). El cambio que esa actualizacion induce en los estados ocultos del 0.5B se rota al espacio del 7B mediante un mapa ortogonal mas una escala, ajustados sobre texto compartido, y se escribe en los pesos MLP del 7B resolviendo por minimos cuadrados.

El resultado es una edicion estatica de pesos: no hay entrenamiento adicional sobre el 7B, ni datos nuevos, ni proceso de RL en el modelo grande. La transferencia es unidireccional (0.5B a 7B) y se apoya en la hipotesis de que las direcciones de actualizacion relevantes son aproximadamente compartidas entre escalas y recuperables con una transformacion ortogonal.

## Capacidades

- Generacion de texto y razonamiento matematico, con mejora concentrada en MATH-500.
- Resolucion de problemas aritmeticos y de competicion (GSM8K, AIME 2024/2025), aunque la ganancia en AIME no se observa.
- Codigo y capacidades generales heredadas de Qwen2.5-7B (no evaluadas en la model card).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en esta edicion.
- Capacidades multilingues: heredadas de Qwen2.5-7B, no documentadas en la ficha.
- Modo thinking: no disponible (la evaluacion se realizo con prompt de chat de Qwen2.5 y sin thinking).
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en edicion de pesos: replicar el pipeline de rotacion y minimos cuadrados para transferir actualizaciones de RL entre escalas, usando el codigo del repositorio del autor como referencia.
- Evaluacion de transferencia inter-escala: comparar la ganancia obtenida por transferencia (61,0% a 67,6% en MATH-500) frente a RL directo sobre el 7B (77,0%) para cuantificar cuanto de la actualizacion es transferible.
- Razonamiento matematico en entornos con recursos limitados: desplegar el 7B editado para tareas de MATH-500-like donde no se dispone de presupuesto para RL completo sobre el modelo grande.
- Estudio de contaminacion en benchmarks: usar el modelo como control para analizar cuanto de la mejora en MATH-500 bajo RL se debe a contaminacion, tal como advierte el autor.
- Base para experimentos de merging y edicion: combinar esta edicion con otras actualizaciones de pesos (por ejemplo, ediciones de seguridad o de estilo) para estudiar composicion de ediciones.
- Docencia y divulgacion: ilustrar de forma reproducible que una actualizacion aprendida en un modelo pequeno puede inscribirse en uno mucho mayor sin gradientes.

## Benchmarks y rendimiento

Resultados publicados por el autor, decodificacion greedy, prompt de chat de Qwen2.5, sin thinking, 4.096 tokens, una muestra:

| Benchmark | Qwen2.5-7B | Este modelo | RL sobre Qwen2.5-7B |
|---|---|---|---|
| MATH-500 | 61,0% | 67,6% | 77,0% |
| GSM8K | 85,6% | 85,8% | 90,6% |
| AIME 2024 y 2025 (60 problemas) | 5 de 60 | 4 de 60 | 7 de 60 |

La ganancia se concentra en MATH-500; en GSM8K es marginal (+0,2 puntos) y en AIME el modelo editado obtiene un resultado ligeramente inferior al base. El autor advierte que las puntuaciones de MATH-500 en modelos Qwen2.5 suben bajo RL incluso con recompensas espurias y lo atribuye a contaminacion, por lo que la mejora debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y KV cache (el repo ocupa 15,2 GB).
- En cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits: alrededor de 4 GB (estimaciones genericas para un modelo de 7,6B, no documentadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16 con contexto largo; RTX 4090 24 GB para bfloat16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (documentado por el autor con `torch_dtype="bfloat16"` y `device_map="auto"`); vLLM, llama.cpp, Ollama y TGI son compatibles en teoria con la arquitectura Qwen2, aunque no estan documentados para esta edicion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia |
|---|---|---|---|---|---|
| Qwen2.5-7B (base) | 7,6B | no disponible | 61,0% | 85,6% | Apache-2.0 |
| Qwen2.5-7B-RL-rotation-edit | 7,6B | no disponible | 67,6% | 85,8% | Apache-2.0 |
| Qwen2.5-7B con RL directo (referencia del autor) | 7,6B | no disponible | 77,0% | 90,6% | Apache-2.0 |
| Qwen2.5-0.5B (origen de la actualizacion) | 0,5B | no disponible | no disponible | no disponible | Apache-2.0 |

La comparativa relevante es frente al base y frente al RL directo: la edicion por rotacion recupera aproximadamente un tercio de la brecha en MATH-500 (6,6 de los 16,0 puntos) y practicamente nada en GSM8K ni en AIME.

## Limitaciones y advertencias

- La ganancia en MATH-500 puede estar inflada por contaminacion del benchmark en modelos Qwen2.5 bajo RL, segun el propio autor.
- En AIME 2024/2025 el modelo editado rinde ligeramente peor que el base (4 de 60 frente a 5 de 60), lo que sugiere que la edicion no mejora el razonamiento de competicion.
- La transferencia es parcial: no iguala al RL directo sobre el 7B en ningun benchmark.
- La mascara de Deletion Tuning usada para calcular la edicion tiene licencia "other" sin terminos declarados, lo que introduce una incertidumbre juridica sobre el uso comercial de la edicion, aunque el modelo publicado es Apache-2.0.
- Riesgo de alucinacion: heredado de Qwen2.5-7B; no se han publicado evaluaciones de fidelidad ni de seguridad para esta edicion.
- Sesgos: no documentados; se heredan los del modelo base.
- Idiomas y contexto: no documentados en la informacion disponible.
- Modelo de investigacion con 20 descargas y 0 likes: sin validacion comunitaria ni soporte del autor mas alla de la model card.
- No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idekoh/Qwen2.5-7B-RL-rotation-edit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Blog post del autor: https://kohsukeide.github.io/blog/posts/weight-edit-files/
- Repositorio de codigo y evaluacion: https://github.com/KohsukeIde/next-token-diffs
- Mascaras de Deletion Tuning: https://huggingface.co/Jacklu0831/deletion-tuning-masks
- Paper Deletion Tuning: https://arxiv.org/abs/2611.10866
- Paper Shao et al., 2025: https://arxiv.org/abs/2506.10947
- Paper Wu et al., 2025: https://arxiv.org/abs/2507.10532
