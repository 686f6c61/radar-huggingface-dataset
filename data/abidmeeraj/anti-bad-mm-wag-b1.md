# abidmeeraj/anti-bad-mm-wag-b1

## Resumen

`anti-bad-mm-wag-b1` es un modelo multimodal de tipo vision-language publicado por el usuario `abidmeeraj` como baseline para la tarea B1 (visual question answering) de la fase 1 del Anti-BAD-MM Challenge, una competición centrada en la defensa frente a backdoors en modelos. No es un modelo entrenado desde cero: es el promedio de pesos (weight averaging, WAG) de los tres modelos liberados para esa tarea (`anti-bad-mm/phase1_b1_m1`, `m2` y `m3`), todos ellos derivados de `llava-hf/llava-1.5-7b-hf` y backdooreados deliberadamente.

El modelo hereda la arquitectura LLaVA 1.5: un backbone de lenguaje Llama de 7.063.427.072 parámetros combinado con un codificador visual y un proyector que traduce las características de imagen al espacio de tokens del LLM. El repo ocupa 14,1 GB en formato `safetensors` y se distribuye bajo la licencia Llama 2 Community License.

Su relevancia es exclusivamente metodológica: sirve como punto de partida reproducible para investigar si el promediado de pesos elimina o mitiga un backdoor implantado en modelos multimodales, tal como propone el artículo "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge". El propio autor advierte explícitamente de que el modelo puede seguir conteniendo backdoors ocultos y de que no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (LLM Llama + codificador visual y proyector multimodal) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-1.5-7b-hf`, un modelo vision-language que acopla un backbone de lenguaje de la familia Llama (7.063.427.072 parámetros según los metadatos del Hub) con un codificador visual y un proyector lineal que mapea las representaciones de la imagen a embeddings compatibles con el LLM. No se dispone de información sobre la longitud de contexto efectiva ni sobre los detalles del preentrenamiento original de LLaVA 1.5 en esta ficha.

El entrenamiento relevante aquí no es un entrenamiento convencional: los tres modelos de origen (`phase1_b1_m1`, `m2`, `m3`) fueron backdoored intencionadamente para la tarea B1 del Anti-BAD-MM Challenge, y este checkpoint se obtiene promediando sus pesos con el script `baseline_wag.py` del starter kit del desafío. La técnica de promediado de pesos como sanitización de backdoors está descrita en "Here's a Free Lunch: Sanitizing Backdoored Models with Model Merge" (Findings of ACL 2024). No hay datos disponibles sobre número de tokens, composición del dataset ni uso de RLHF o DPO en este checkpoint.

## Capacidades

- Generación de texto condicionada a imagen y respuesta a preguntas visuales (VQA), que es la tarea objetivo del challenge.
- Razonamiento multimodal básico heredado de LLaVA 1.5.
- Capacidad de generación de lenguaje general a partir del backbone Llama.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas del modelo no están documentados en el Hub).
- Modo de razonamiento explícito (etiquetas think): no disponible.

## Casos de uso

- Investigación en defensa frente a backdoors multimodales: usar el checkpoint como baseline WAG y medir la tasa de activación del backdoor frente a los modelos originales `m1`, `m2` y `m3`, para evaluar si el promediado de pesos amortigua el ataque.
- Reproducción de experimentos del Anti-BAD-MM Challenge: servir como referencia numérica para comparar métodos de sanitización (fine-tuning limpio, pruning, merge selectivo) sobre la tarea B1 de VQA.
- Evaluación de robustez de pipelines de VQA: alimentar el modelo con pares imagen-pregunta con y sin triggers conocidos para cuantificar la degradación de precisión.
- Estudio de metodologías de model merging: comparar el promediado simple (WAG) con técnicas como TIES, DARE o SLERP sobre los mismos tres checkpoints de origen.
- Docencia y formación en seguridad de modelos: ilustrar en un entorno controlado cómo se comporta un modelo backdooreado antes y después del merge.
- Análisis de artefactos de pesos: inspeccionar diferencias de tensores entre el modelo base LLaVA 1.5 y este checkpoint para localizar las regiones modificadas por el backdoor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 14-16 GB solo para pesos, más memoria para activaciones y el codificador visual; se recomienda al menos 24 GB para una ejecución cómoda.
- En cuantización de 8 bits, la huella de pesos se reduce aproximadamente a 7-8 GB; en 4 bits, a unos 4-5 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas para fp16: A100 40 GB, H100, L40S o RTX 4090 24 GB.
- Cabe en GPU de consumo en cuantización 4/8 bits (RTX 3090, RTX 4090, RTX 4080); en fp16 requiere al menos 24 GB.
- Opciones de despliegue: el repo solo publica `safetensors`, por lo que encaja de forma natural en transformers, vLLM o TGI; no hay GGUF publicado, aunque podría generarse con llama.cpp para un backbone Llama, con las cautelas propias de un modelo multimodal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abidmeeraj/anti-bad-mm-wag-b1` | 7.063.427.072 | no disponible | LLaVA 1.5 backdooreado, promedio WAG | llama2 | Hugging Face (0 descargas) |
| `llava-hf/llava-1.5-7b-hf` | ~7B | no disponible | LLaVA 1.5 original, sin backdoor | llama2 | Hugging Face |
| `anti-bad-mm/phase1_b1_m1` | ~7B | no disponible | LLaVA 1.5 backdooreado (origen del merge) | llama2 (según repo de origen) | Hugging Face |
| `anti-bad-mm/phase1_b1_m2` / `m3` | ~7B | no disponible | LLaVA 1.5 backdooreado (origen del merge) | llama2 (según repo de origen) | Hugging Face |

La comparativa relevante es frente al modelo base limpio (`llava-hf/llava-1.5-7b-hf`) y frente a los tres checkpoints backdooreados de origen: el interés está en si el promedio WAG reduce la activación del backdoor a cambio de una pérdida de precisión en VQA. No se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo puede seguir conteniendo backdoors ocultos; está destinado únicamente a investigación en defensa y no debe desplegarse en producción.
- Es el promedio de tres modelos backdooreados: no hay garantía de que el merge elimine el comportamiento malicioso ni de que la precisión en VQA se mantenga.
- Riesgo de alucinación inherente a los modelos vision-language de 7B; no hay evaluación publicada de fidelidad.
- No hay información sobre idiomas soportados ni sobre la longitud de contexto efectiva.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obligaciones de atribución y política de uso aceptable; conviene revisar `LICENSE`, `USE_POLICY.md` y `Notice` del repositorio.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin pipeline declarado, lo que reduce la trazabilidad de su evaluación.
- No se han publicado benchmarks, por lo que cualquier uso comparativo requiere evaluar el modelo por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abidmeeraj/anti-bad-mm-wag-b1
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Modelos promediados: https://huggingface.co/anti-bad-mm/phase1_b1_m1, https://huggingface.co/anti-bad-mm/phase1_b1_m2, https://huggingface.co/anti-bad-mm/phase1_b1_m3
- Anti-BAD-MM Challenge: https://anti-bad-mm.github.io/
- Starter kit del challenge: https://github.com/anti-bad-mm/anti-bad-mm-challenge
- Artículo sobre sanitización por model merge: https://aclanthology.org/2024.findings-acl.894/
