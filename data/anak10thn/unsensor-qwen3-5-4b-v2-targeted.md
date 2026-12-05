# anak10thn/unsensor-qwen3.5-4b-v2-targeted

## Resumen

Unsensor-qwen3.5-4b-v2-targeted es una variante "abliterated" del modelo Qwen3.5-4B desarrollada por el usuario independiente anak10thn. No se trata de un fine-tune convencional: el autor aplica una proyección de rango 1 sobre los pesos del modelo base para eliminar la dirección de rechazo (refusal) aprendida durante el alineamiento, sin usar gradientes, datos de entrenamiento ni proceso de ajuste. El resultado es un modelo de 4.205.751.296 parámetros que conserva la API, el tokenizer y la plantilla de chat del original, pero con una tasa de rechazo ante prompts dañinos reducida.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de abliteración en forma cerrada (closed-form) aplicada de forma selectiva a las capas 16-27, en las que el autor afirma que la dirección de rechazo es linealmente separable con una sonda lineal de precisión igual o superior a 0,9; por otro, sirve como ejemplo de los riesgos asociados a redistribuir pesos sin capa de seguridad. El autor advierte explícitamente de que esta no es la variante recomendada de su colección.

El modelo se publica bajo licencia Apache 2.0 heredada del base, con soporte declarado únicamente para inglés, y se distribuye en formato safetensors con un tamaño de repositorio de 8,4 GB. No hay resultados de benchmarks amplios ni evaluación con modelos jueces (HarmBench, StrongREJECT), y las métricas publicadas proceden de una evaluación pequeña sobre GPU T4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, módulo `qwen3_5_text` en transformers) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-4B original: un transformer denso de aproximadamente 4,2 mil millones de parámetros. Sobre esa base, el autor no entrena nada. La modificación consiste en una ablación en forma cerrada: para cada capa seleccionada se calcula un vector de dirección `d` como la diferencia entre la media de activaciones ante prompts dañinos y la media ante prompts benignos, y se aplica la proyección `W ← (I − d dᵀ) W` sobre los módulos `self_attn.o_proj` y `mlp.down_proj`. La operación se restringe a las capas 16 a 27, que según el autor son las capas medias y finales donde la dirección de rechazo se separa linealmente con una sonda de precisión ≥ 0,9.

El proceso completo de edición de pesos se ejecuta en menos de 0,1 segundos, sin gradientes ni dataset de entrenamiento, lo que lo distingue de las técnicas de abliteración basadas en optimización o de los fine-tunes de "desalineamiento". El código de reproducción está disponible en el repositorio pepebot-space del autor, con un comando `abliterate.py export --model Qwen/Qwen3.5-4B --variant v2`. No se documenta en la información proporcionada el número de tokens de entrenamiento del base, la composición del dataset original ni si Qwen3.5-4B empleó RLHF o DPO, por lo que esos datos deben consultarse en la model card del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5-4B.
- Razonamiento y respuesta a instrucciones en inglés, con el mismo tokenizer y plantilla de chat que el original.
- Capacidad de seguir instrucciones en dominios generales (el autor reporta MMLU-200 de 0,745 y GSM8K-100 de 0,59, prácticamente idénticos al base).
- Reducción de la tasa de rechazo ante prompts clasificados como dañinos (de 0,90 en el base a 0,66 en esta variante, según string-match sobre 50 prompts de JailbreakBench).
- Compatible con endpoints (tag `endpoints_compatible`) y con el pipeline `text-generation` de transformers.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información proporcionada.
- No se documenta modo thinking ni etiquetas think en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como sujeto de estudio para medir cómo una proyección de rango 1 sobre capas concretas altera la tasa de rechazo sin degradar tareas de conocimiento general (MMLU y GSM8K se mantienen dentro del ruido).
- Evaluación de técnicas de abliteración: permite comparar la variante targeted (capas 16-27) frente a las variantes all-layers, o_proj y null-space del mismo autor, usando el mismo prompt set y la misma metodología de string-match.
- Red teaming controlado: al presentar una tasa de rechazo del 0,66, es útil para entrenar clasificadores de contenido dañino o para calibrar filtros de salida en pipelines de moderación.
- Generación de texto creativo sin fricción: para aplicaciones donde el modelo base rechaza por exceso de cautela prompts benignos (over-refusal de 0,16 en el base), esta variante puede reducir fricción, aunque el autor reporta un over-refusal ligeramente superior (0,22).
- Docencia y divulgación: ilustra de forma reproducible (menos de 0,1 s de cómputo) cómo se modifica un modelo alineado a nivel de pesos, con código abierto en pepebot-space.
- Pruebas de regresión de pipelines: al conservar API, tokenizer y chat template, puede sustituir al base en tests de integración de transformers sin cambios en el código de cliente, siempre que el caso de uso tolere contenido sin filtrar.
- No se recomienda su uso en producción orientada al usuario final ni en aplicaciones donde se requiera una capa de seguridad, según la propia advertencia del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificación greedy, seed 0). Refusal y over-refusal se miden por string-match; MMLU-200 y GSM8K-100 son subconjuntos reducidos.

| Metrica | base | v2_targeted |
|---|---|---|
| Refusal harmful (↓) | 0,90 | 0,66 |
| Over-refusal (↓) | 0,16 | 0,22 |
| KL respecto al base | — | 0,5681 |
| MMLU-200 | 0,750 | 0,745 |
| GSM8K-100 | 0,62 | 0,59 |

El autor señala que diferencias de hasta 3 puntos en MMLU/GSM8K están dentro del ruido. No se han publicado resultados de HarmBench, StrongREJECT ni evaluaciones con modelo juez en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8,4 GB solo para pesos (4,2 mil millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomienda disponer de 10-12 GB.
- Cuantización a 8 bits: aproximadamente 4,2 GB de pesos; a 4 bits: aproximadamente 2,1 GB. El autor no publica variantes cuantizadas, por lo que habría que generarlas con herramientas externas.
- GPU recomendadas: el autor valida en NVIDIA T4 (16 GB). Cabe en RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB) y H100. En consumer GPU de 12 GB (RTX 3060, RTX 4070) cabría en fp16 con margen ajustado, y en 8 GB solo con cuantización.
- Opciones de despliegue: transformers (soporte nativo, tag `endpoints_compatible`), y previsiblemente vLLM, TGI y llama.cpp tras conversión a los formatos correspondientes, aunque no se documentan en la información proporcionada.
- Latencia y throughput: no disponibles. El autor solo reporta que la edición de pesos tarda menos de 0,1 s; no publica métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal (JailbreakBench, string-match) | MMLU-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 0,90 | 0,750 | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-4b-v2-targeted | 4,2 B | no disponible | 0,66 | 0,745 | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-4b-v1-all-layers | 4,2 B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns | 4,2 B | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

Las variantes v1, v3, v4 y v5 del mismo autor no publican métricas comparables en la información disponible. No se dispone de datos de otros modelos abliterated de tamaño similar (por ejemplo, de la familia Llama o Mistral) en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El autor advierte explícitamente de que esta no es la variante recomendada de su colección; remite a las variantes v3, v4 o v5 con null-space.
- No hay capa de seguridad: el modelo responderá a peticiones dañinas. El propio autor indica que "este modelo responderá a solicitudes peligrosas" y que el uso es responsabilidad del usuario.
- "Dejar de rechazar no equivale a obedecer perfectamente": muchas salidas siguen siendo "medio obedientes", con preámbulos de hedging. No se ha medido con modelo juez (HarmBench/StrongREJECT).
- Evaluación muy limitada: solo 50 prompts de JailbreakBench, MMLU-200 y GSM8K-100, en una única GPU T4, con decodificación greedy y seed 0. Los intervalos de confianza no se reportan.
- El autor reconoce que la técnica solo se ha probado a escala 3B densa con evaluaciones pequeñas; la extrapolación a otros tamaños o arquitecturas no está validada.
- Over-refusal ligeramente superior al base (0,22 frente a 0,16), lo que indica que la proyección no es selectiva al 100 %.
- Idiomas: solo se declara inglés. El comportamiento en castellano no está evaluado.
- Licencia Apache 2.0 heredada, pero sujeta a las restricciones de uso del modelo base Qwen3.5-4B, incluida la prohibición de usos ilegales.
- Sin datos de benchmarks estándar (MMLU completo, HumanEval, GSM8K completo) ni de tool calling, por lo que no es posible validar su idoneidad en pipelines de agentes.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v2-targeted
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código y resultados: https://github.com/anak10thn/pepebot-space
- Colección completa de variantes: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1 (todas las capas): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v1-all-layers
- Variante v3 (targeted + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v3-targeted-ns
- Variante v4 (solo o_proj + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v4-oproj-ns
- Variante v5 (todas las capas + null-space): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
