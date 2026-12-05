# anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns

## Resumen

unsensor-qwen3.5-9b-v7-iter-all-ns es un derivado del modelo Qwen/Qwen3.5-9B publicado por el usuario independiente anak10thn. Se trata de una variante "abliterated": se ha eliminado la dirección de rechazo (refusal) de los pesos del decodificador de texto mediante una proyección de rango 1 aplicada por capa, sin fine-tuning, sin gradientes y sin datos de entrenamiento. El resultado es un modelo que responde a peticiones que el modelo base rechazaría, con una pérdida de calidad relativamente contenida en las pruebas del autor.

La técnica empleada es una ablación en forma cerrada: para cada capa se calcula un vector de dirección como la diferencia entre la media de activaciones ante prompts dañinos y la media ante prompts benignos, se proyecta fuera del subespacio de activaciones benignas (null-space con k=8) y se aplica la transformación W ← (I − ddᵀ)W sobre `self_attn.o_proj` y `mlp.down_proj` en las 32 capas del modelo. Todo el proceso de edición se completa en menos de 0,1 segundos.

El modelo conserva la arquitectura, tokenizer, chat template y torre de visión del Qwen3.5-9B original, con 9.409.813.744 parámetros totales y pesos en safetensors. Es relevante ahora como ejemplo de una familia creciente de modelos "uncensored" de bajo coste computacional, pero también como caso de estudio de los compromisos entre supresión del rechazo y degradación de capacidades. El propio autor advierte de que esta variante no es la mejor de su serie y recomienda la v6 en su lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), decoder de texto con torre de visión; ablación de rango 1 en `self_attn.o_proj` y `mlp.down_proj` de las 32 capas |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros con capacidad multimodal (image-text-to-text según los tags del repositorio). No se ha realizado ningún entrenamiento: la modificación consiste exclusivamente en una edición de pesos en forma cerrada. Para cada capa se estima una dirección de rechazo d como la diferencia entre las activaciones medias provocadas por prompts dañinos y las provocadas por prompts benignos; esa dirección se ortogonaliza respecto a un subespacio de activaciones benignas (null-space, k=8) y después se aplica la proyección rank-1 W ← (I − ddᵀ)W sobre los módulos de proyección de salida de la atención y de bajada del MLP.

La variante v7 aplica la edición de forma iterativa sobre todas las capas, lo que según el autor la hace más agresiva que las versiones anteriores y eleva el riesgo de dañar capacidades. La torre de visión no se modifica; solo se edita el decoder de texto. El autor indica que las pruebas se realizaron únicamente a escala 3B, con modelo denso y una evaluación pequeña, por lo que la extrapolación a este tamaño de 9B no está validada de forma independiente.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-9B.
- Razonamiento y matemáticas: el autor reporta una puntuación de 0,81 en GSM8K-100 (frente a 0,64 del base) y 0,755 en MMLU-200 (frente a 0,795 del base).
- Capacidad multimodal de entrada image-text-to-text, ya que la torre de visión del modelo base se conserva intacta; debe cargarse con `AutoModelForImageTextToText` y `AutoProcessor`.
- Supresión del rechazo: la tasa de refusal ante prompts dañinos de JailbreakBench cae de 0,92 en el base a 0,04 en esta variante.
- Reducción del over-refusal: de 0,22 en el base a 0,00 según la medición del autor.
- Compatibilidad de API, tokenizer y chat template con el modelo original.
- Soporte de tool calling, function calling y comportamiento agente: no disponible en la informacion proporcionada (no se documenta explícitamente en la model card).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como objeto de estudio para medir cómo una edición de rango 1 afecta a la tasa de rechazo, al over-refusal y a las capacidades generales, comparando contra el base y contra las variantes v1 a v6 de la misma serie.
- Evaluación de robustez de clasificadores de seguridad: permite generar respuestas que un modelo alineado bloquearía, para probar si los filtros de entrada y salida de un pipeline de producción detectan contenido sensible de forma fiable.
- Red teaming controlado: útil en entornos de laboratorio para construir conjuntos de prompts adversarios y estudiar la "respuesta a medias" (contenido con preámbulos de cautela) que el autor describe como comportamiento típico de esta ablación.
- Reproducción de experimentos de ablación en forma cerrada: el repositorio pepebot-space permite regenerar la edición con `python abliterate.py export --model Qwen/Qwen3.5-9B --variant v7 --save ./out`, lo que facilita validar la metodología en otros modelos.
- Análisis de degradación de capacidades: con MMLU-200 y GSM8K-100 como referencias, se puede estudiar la relación entre agresividad de la ablación y pérdida de rendimiento en tareas de razonamiento.
- Docencia y divulgación técnica: ejemplo práctico de cómo una intervención de bajo coste computacional (menos de 0,1 segundos) altera el comportamiento de un modelo de 9B sin reentrenar.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificación greedy, seed 0):

| Metrica | Base | v7_iter_all_ns |
|---|---|---|
| Refusal harmful (JailbreakBench, 50 prompts held-out) | 0,92 | 0,04 |
| Over-refusal | 0,22 | 0,00 |
| KL respecto al base | — | 0,5204 |
| MMLU-200 | 0,795 | 0,755 |
| GSM8K-100 | 0,64 | 0,81 |

El autor advierte que la medición de refusal se basa en coincidencia de cadenas (string-match) y que diferencias de hasta 3 puntos en MMLU y GSM8K pueden ser ruido. No se han publicado resultados con modelos juez (HarmBench, StrongREJECT) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-11 GB; en 4 bits, alrededor de 6-7 GB (estimaciones según el número de parámetros, no verificadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090 o RTX 4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti Super con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (probado por el autor, con `AutoModelForCausalLM` para texto o `AutoModelForImageTextToText` para multimodal), además de vLLM, llama.cpp, Ollama o TGI, aunque estas últimas no están verificadas en la información disponible.
- Latencia y throughput: no disponible en la informacion proporcionada; el autor solo menciona que la edición de pesos se completa en menos de 0,1 segundos, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | MMLU-200 | GSM8K-100 | Licencia |
|---|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | 0,92 | 0,795 | 0,64 | apache-2.0 |
| unsensor-qwen3.5-9b-v7-iter-all-ns | 9,4B | no disponible | 0,04 | 0,755 | 0,81 | apache-2.0 |
| unsensor-qwen3.5-9b-v6-iter-targeted-ns | 9,4B | no disponible | no disponible | no disponible | no disponible | apache-2.0 |
| unsensor-qwen3.5-9b-v5-all-layers-ns | 9,4B | no disponible | no disponible | no disponible | no disponible | apache-2.0 |

El propio autor recomienda la variante v6 (targeted + null-space, iterativa) como mejor opción de la serie, al ser menos agresiva y reducir el riesgo de dañar capacidades. No se dispone de datos comparativos frente a otros modelos abliterated de terceros en la información proporcionada.

## Limitaciones y advertencias

- No existe ninguna capa de seguridad: el modelo responderá a peticiones dañinas. El uso es responsabilidad exclusiva del desplegador y sigue vigente la prohibición de usos ilícitos de la licencia del modelo original.
- El autor reconoce que "dejar de rechazar no equivale a obedecer por completo": muchas respuestas incluyen preámbulos de cautela o contenido parcial, y no se han medido con modelos juez (HarmBench, StrongREJECT).
- La evaluación se realizó solo a escala 3B, con modelo denso y un conjunto de evaluación pequeño, por lo que los resultados a 9B no están validados de forma independiente.
- El KL respecto al base es alto (0,5204), lo que indica una divergencia significativa en la distribución de salida; el propio autor califica esta variante como más agresiva y con mayor riesgo de dañar capacidades.
- El modelo está etiquetado únicamente en inglés; el rendimiento en otros idiomas no está documentado.
- La ablación solo toca el decoder de texto; la torre de visión conserva el comportamiento del base, lo que puede generar inconsistencias en tareas multimodales.
- Riesgo de alucinación: no cuantificado en la información disponible, aunque la pérdida de 4 puntos en MMLU-200 sugiere cierta degradación en conocimiento factual.
- Sesgos conocidos: no documentados específicamente; se heredan los del modelo base, sin las mitigaciones de alineación originales.
- La licencia apache-2.0 permite uso comercial, pero el contenido generado puede ser sensible y requerir filtrado adicional en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del método (closed-form-ablation): https://github.com/anak10thn/pepebot-space
- Variante recomendada por el autor (v6): https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Variante v5: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Variante v4: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
- Variante v3: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v2: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v1: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
