# idekoh/Qwen2.5-32B-RL-rotation-edit

## Resumen

Qwen2.5-32B-RL-rotation-edit es una edición de pesos del modelo base Qwen2.5-32B de Alibaba, publicada por el autor idekoh. No se trata de un fine-tuning convencional: el autor toma el desplazamiento de pesos producido por un entrenamiento de RL (GRPO) realizado sobre un modelo mucho más pequeño, Qwen2.5-0.5B, y lo transfiere al modelo de 32B mediante una rotación ortogonal más un factor de escala ajustados sobre texto compartido, aplicando después el cambio a los pesos MLP del 32B por mínimos cuadrados. El proceso no requiere pasos de gradiente, ni recompensa, ni rollouts sobre el modelo grande.

La relevancia de la ficha es doble: por un lado, demuestra una técnica de edición de pesos que permite reaprovechar actualizaciones de RL entrenadas en modelos pequeños (hasta 64 veces más pequeños) en modelos grandes; por otro, ofrece un modelo de 32B con licencia Apache-2.0 que mejora los resultados del base en MATH-500 (75,6% frente a 68,0%) y GSM8K (94,3% frente a 92,8%) bajo decodificación greedy, aunque sin mejora en AIME (6 de 60 frente a 7 de 60). El repositorio ocupa 65,5 GB y contiene 32.763.876.352 parámetros en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), edición de pesos sobre Qwen2.5-32B |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor usa bfloat16 en el ejemplo de uso) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B, un transformer decoder-only denso de 32.763.876.352 parámetros. Sobre esa base no se ejecuta entrenamiento adicional: el autor entrena un modelo Qwen2.5-0.5B con GRPO bajo la máscara publicada por Deletion Tuning (repositorio Jacklu0831/deletion-tuning-masks, ruta `grpo/qwen2.5-0.5b-simplerl-zoo`, entrenada sobre matemáticas de SimpleRL-Zoo) y extrae el desplazamiento que ese RL induce en los estados ocultos del 0.5B.

Ese desplazamiento se traslada al 32B mediante un mapa ortogonal más un factor de escala, ajustados sobre texto compartido entre ambos modelos, y se escribe en los pesos MLP del 32B resolviendo por mínimos cuadrados. El proceso completo se realiza con cero pasos de gradiente, sin recompensa y sin rollouts en el modelo de 32B. La innovación técnica principal es, por tanto, el método de transferencia de ediciones de pesos entre modelos de distinta escala (hasta 64x), documentado en el blog del autor y en el artículo Deletion Tuning.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados de Qwen2.5-32B (no se detallan idiomas en la información disponible).
- Razonamiento matemático: mejoras medidas en MATH-500 (75,6%) y GSM8K (94,3%) bajo decodificación greedy con prompt de chat de Qwen2.5, sin modo thinking y con 4.096 tokens.
- Razonamiento de competición (AIME 2024 y 2025): 6 de 60 problemas resueltos, sin mejora respecto al base (7 de 60).
- Generación de código y matemáticas: capacidades heredadas del base Qwen2.5-32B, no evaluadas específicamente en la información proporcionada.
- Soporte de tool calling y function calling: heredado de Qwen2.5-32B, no verificado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: heredado del base, no verificado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de visión, audio ni modo thinking en la model card.

## Casos de uso

- Investigación en edición de pesos: el modelo sirve como caso de estudio reproducible para validar técnicas de transferencia de actualizaciones de RL entre modelos de distinta escala, usando el código del repositorio next-token-diffs para replicar las evaluaciones.
- Evaluación de métodos de RL a bajo coste: permite estudiar si una actualización entrenada en un modelo de 0,5B produce mejoras medibles en un modelo 64 veces mayor, sin coste de entrenamiento sobre el 32B.
- Razonamiento matemático en producción: con 75,6% en MATH-500 y 94,3% en GSM8K bajo decodificación greedy, puede usarse como modelo de referencia para tareas de matemáticas de nivel escolar y de competición moderada.
- Generación de código y asistencia técnica: al heredar las capacidades de Qwen2.5-32B, puede integrarse en pipelines de generación de código, revisión y documentación, aunque estas capacidades no se han evaluado específicamente en la ficha.
- Servicio de chat multi-turno: el modelo base Qwen2.5-32B está diseñado para conversación con prompt de chat; el modelo editado conserva ese formato, como indica el ejemplo de uso con AutoTokenizer y AutoModelForCausalLM.
- Base para comparativas de contaminación en benchmarks: dado que el propio autor advierte que las subidas en MATH-500 pueden deberse a contaminación, el modelo es útil como referencia para estudiar ese fenómeno en modelos Qwen2.5.
- Despliegue en entornos con licencia permisiva: la licencia Apache-2.0 permite uso comercial, a diferencia de otros modelos de razonamiento con licencias más restrictivas.

## Benchmarks y rendimiento

Resultados publicados por el autor bajo decodificación greedy (prompt de chat de Qwen2.5, sin thinking, 4.096 tokens, una muestra):

| Benchmark | Qwen2.5-32B | Este modelo |
|---|---|---|
| MATH-500 | 68,0% | 75,6% |
| GSM8K | 92,8% | 94,3% |
| AIME 2024 y 2025 (60 problemas) | 7 de 60 | 6 de 60 |

El autor advierte que las puntuaciones de MATH-500 en modelos Qwen2.5 suben bajo RL incluso con recompensas espurias (Shao et al., 2025), lo que se ha atribuido a contaminación (Wu et al., 2025), por lo que la mejora en MATH-500 debe interpretarse con cautela. No hay un Qwen2.5-32B entrenado directamente con la máscara de Deletion Tuning para comparar, ya que esa máscara solo se publicó para el 0.5B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 32,8B, en bfloat16 se necesitan aproximadamente 65,5 GB de pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits rondaría los 33 GB y en 4 bits unos 17 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas en la información disponible. El ejemplo de uso emplea `device_map="auto"` con `torch_dtype="bfloat16"`, lo que sugiere despliegue multi-GPU para bfloat16.
- Cabe en GPU de consumo: no confirmado; con cuantización de 4 bits podría caber en GPUs de 24 GB como la RTX 4090, pero no hay datos del autor que lo verifiquen.
- Opciones de despliegue: el autor muestra uso con transformers (`AutoModelForCausalLM`, `AutoTokenizer`). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-32B (base) | 32,76B | no disponible | 68,0% | 92,8% | Apache-2.0 | Hugging Face |
| Qwen2.5-32B-RL-rotation-edit | 32,76B | no disponible | 75,6% | 94,3% | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B (usado para el RL) | 0,5B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de 32B en la información proporcionada. La comparativa principal es contra su propio modelo base, del que hereda arquitectura, tokenizador y licencia.

## Limitaciones y advertencias

- Riesgo de alucinación: no evaluado en la información disponible; el modelo hereda el comportamiento del base Qwen2.5-32B.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base.
- La mejora en MATH-500 puede estar influida por contaminación del benchmark, según advierte el propio autor citando a Shao et al. (2025) y Wu et al. (2025).
- No hay mejora en AIME (6 de 60 frente a 7 de 60), lo que sugiere que la ganancia se concentra en benchmarks de matemáticas escolares y no en razonamiento de competición.
- No existe un Qwen2.5-32B entrenado directamente con la máscara de Deletion Tuning para comparar, por lo que no se puede aislar el efecto de la transferencia frente a un RL nativo en el 32B.
- Restricción de licencia: el modelo se publica como Apache-2.0, pero la edición se calcula a partir de la máscara de Deletion Tuning (Jacklu0831/deletion-tuning-masks, `grpo/qwen2.5-0.5b-simplerl-zoo`), cuyo campo de licencia es "other" sin términos declarados; esto puede afectar al uso comercial de la edición.
- Idiomas soportados no declarados en la model card; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Longitud de contexto no declarada en la información disponible; debe consultarse la ficha de Qwen2.5-32B.
- El repositorio tiene 65,5 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El modelo tiene 22 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idekoh/Qwen2.5-32B-RL-rotation-edit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Blog del autor: https://kohsukeide.github.io/blog/posts/weight-edit-files/
- Repositorio de código y evaluaciones: https://github.com/KohsukeIde/next-token-diffs
- Máscaras de Deletion Tuning: https://huggingface.co/Jacklu0831/deletion-tuning-masks
- Artículo Deletion Tuning: https://arxiv.org/abs/2611.10866
- Artículo sobre recompensas espurias en RL: https://arxiv.org/abs/2506.10947
- Artículo sobre contaminación en MATH-500: https://arxiv.org/abs/2507.10532
