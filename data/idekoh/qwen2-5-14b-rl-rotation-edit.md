# idekoh/Qwen2.5-14B-RL-rotation-edit

## Resumen

Qwen2.5-14B-RL-rotation-edit es una variante editada de Qwen2.5-14B publicada por el usuario idekoh. No se trata de un fine-tuning convencional: el autor parte de un ajuste por RL (GRPO bajo la máscara de Deletion Tuning entrenada sobre SimpleRL-Zoo math) realizado en Qwen2.5-0.5B y lo transfiere al modelo de 14B mediante una edición de pesos por rotación, con cero pasos de gradiente, sin recompensa y sin rollouts. Técnicamente, el cambio en los estados ocultos del 0.5B se rota al espacio del 14B (un mapa ortogonal más un factor de escala ajustado sobre texto compartido) y se escribe en los pesos MLP del 14B por mínimos cuadrados.

El interés es metodológico: demuestra que una edición de pesos aprendida en un modelo pequeño puede trasladarse a un modelo hasta 64 veces mayor sin reentrenar. Sobre Qwen2.5-14B, el autor reporta mejoras en MATH-500 (66,0% a 74,0%) y GSM8K (91,3% a 92,6%), aunque advierte que la ganancia en MATH-500 debe interpretarse con cautela por la contaminación conocida de ese benchmark en la familia Qwen2.5. El modelo tiene 14.770.033.664 parámetros, se distribuye en formato safetensors bajo licencia Apache-2.0 y el repositorio ocupa 29,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivada de Qwen2.5-14B con edición de pesos MLP |
| Parametros totales | 14.770.033.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-14B, no confirmada) |
| Tipos de cuantizacion | No disponible (solo se documenta carga en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen2.5-14B, un transformer decoder-only con atención completa y MLP. Sobre esa base, el autor aplica una edición de pesos: toma el delta de un ajuste RL (GRPO con la máscara liberada de Deletion Tuning, entrenada sobre SimpleRL-Zoo math) realizado en Qwen2.5-0.5B, calcula el cambio que ese ajuste induce en los estados ocultos del 0.5B, lo transporta al espacio del 14B mediante un mapa ortogonal más una escala ajustados sobre texto compartido, y lo escribe en los pesos MLP del 14B resolviendo por mínimos cuadrados. No hay pasos de gradiente, ni recompensa, ni rollouts sobre el 14B.

Los datos de entrenamiento del ajuste original corresponden a SimpleRL-Zoo math con la máscara GRPO de Deletion Tuning (`grpo/qwen2.5-0.5b-simplerl-zoo`). No se documentan el número de tokens, la composición del dataset ni detalles de RLHF/DPO. La innovación destacable es precisamente el método de transferencia de ediciones entre modelos de distinto tamaño, descrito en el blog del autor y en la cita asociada.

## Capacidades

- Generación de texto y razonamiento matemático, con mejora reportada en MATH-500 y GSM8K frente al Qwen2.5-14B base.
- Resolución de problemas de matemáticas de competición (AIME 2024 y 2025), aunque con resultados muy bajos (2 de 60 problemas).
- Capacidades heredadas de Qwen2.5-14B: generación de código, comprensión lectora y conversación multi-turno (no verificadas específicamente en esta edición).
- Soporte de tool calling / function calling: heredado del modelo base, no documentado en la model card.
- Capacidades multilingües: no documentadas.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en edición de pesos y transferencia de conocimiento entre modelos: el modelo sirve como caso reproducible para estudiar si una edición RL aprendida en un modelo pequeño se traslada a uno grande sin reentrenar, usando el código de evaluación publicado.
- Evaluación de razonamiento matemático: adecuado para experimentos controlados sobre MATH-500 y GSM8K comparando el efecto de la edición por rotación frente al modelo base y frente a RL directo en el 14B.
- Estudio de contaminación de benchmarks: útil para analizar cómo las ganancias en MATH-500 pueden aparecer por artefactos de contaminación, dado que el autor lo advierte explícitamente.
- Generación de texto general en entornos de investigación: puede desplegarse como un Qwen2.5-14B estándar con `transformers` en bfloat16 para tareas de chat y razonamiento.
- Reproducción de pipelines de evaluación: los comandos de evaluación están en el repositorio `next-token-diffs`, por lo que encaja en flujos de validación de métodos de edición.
- Base para experimentos de fusión y edición de modelos: el enfoque de rotación más mínimos cuadrados puede reutilizarse como referencia para trasladar otras ediciones a modelos mayores.
- No se recomienda como modelo de producción para matemáticas de competición: los resultados en AIME (2 de 60) son inferiores al base (3 de 60).

## Benchmarks y rendimiento

Resultados reportados por el autor bajo decodificación greedy (prompt de chat de Qwen2.5, sin thinking, 4.096 tokens, una muestra):

| Benchmark | Qwen2.5-14B | Este modelo | RL en Qwen2.5-14B |
|---|---|---|---|
| MATH-500 | 66,0% | 74,0% | 79,2% |
| GSM8K | 91,3% | 92,6% | 94,2% |
| AIME 2024 y 2025 (60 problemas) | 3 de 60 | 2 de 60 | 7 de 60 |

El autor advierte que la ganancia en MATH-500 debe leerse con cautela por la contaminación conocida de ese benchmark en la familia Qwen2.5 (Shao et al., 2025; Wu et al., 2025). No hay más benchmarks publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 14.770.033.664 parámetros ocupan aproximadamente 29,5 GB de pesos, por lo que se necesita al menos una GPU de 40 GB o varias GPU para inferencia cómoda con caché KV.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en bfloat16; requeriría cuantización a 8 o 4 bits, no documentada en la model card.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `torch_dtype="bfloat16"` (único método documentado). No se documentan vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-14B (base) | 14,77B | no disponible | 66,0% | 91,3% | Apache-2.0 | Hugging Face |
| Este modelo | 14,77B | no disponible | 74,0% | 92,6% | Apache-2.0 | Hugging Face |
| RL directo en Qwen2.5-14B | 14,77B | no disponible | 79,2% | 94,2% | no disponible | no disponible |
| Qwen2.5-0.5B (origen de la edición) | 0,5B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes de Qwen2.5 citadas en la model card; no se proporcionan datos de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- La ganancia en MATH-500 puede estar influida por contaminación del benchmark en la familia Qwen2.5, según advierte el propio autor.
- Los resultados en AIME 2024 y 2025 empeoran ligeramente respecto al base (2 de 60 frente a 3 de 60), por lo que la mejora no es uniforme en razonamiento matemático.
- La edición se calcula a partir de Qwen2.5-0.5B y de la máscara `grpo/qwen2.5-0.5b-simplerl-zoo`, cuyo campo de licencia es "other" sin términos declarados; esto introduce una incertidumbre legal sobre el uso comercial, pese a que el modelo resultante declara Apache-2.0.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto específica de esta edición.
- No se han publicado benchmarks fuera de los tres reportados, ni resultados con decodificación no greedy o múltiples muestras.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el comportamiento típico de Qwen2.5-14B.
- Para producción, el modelo está pensado como artefacto de investigación sobre edición de pesos, no como un checkpoint optimizado para despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/idekoh/Qwen2.5-14B-RL-rotation-edit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B
- Blog del autor: https://kohsukeide.github.io/blog/posts/weight-edit-files/
- Repositorio de código y evaluación: https://github.com/KohsukeIde/next-token-diffs
- Máscaras de Deletion Tuning: https://huggingface.co/Jacklu0831/deletion-tuning-masks
- Paper Deletion Tuning: https://arxiv.org/abs/2611.10866
- Paper Shao et al., 2025: https://arxiv.org/abs/2506.10947
- Paper Wu et al., 2025: https://arxiv.org/abs/2507.10532
