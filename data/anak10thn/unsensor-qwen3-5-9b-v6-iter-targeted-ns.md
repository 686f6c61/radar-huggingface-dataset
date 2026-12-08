# anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns

## Resumen

Unsensor-qwen3.5-9b-v6-iter-targeted-ns es una variante del modelo Qwen/Qwen3.5-9B a la que se le ha eliminado la dirección de rechazo (refusal) de sus pesos mediante una técnica de abliteración en forma cerrada. Lo desarrolla el usuario independiente anak10thn y se publica bajo licencia Apache 2.0. El objetivo declarado es obtener un modelo que deje de negarse a responder peticiones que el modelo base rechazaría, sin recurrir a fine-tuning, gradientes ni datos de entrenamiento adicionales.

La intervención consiste en una proyección de rango 1 por módulo: se calcula la dirección de rechazo como la diferencia entre las activaciones medias ante prompts dañinos y prompts benignos, se elimina esa dirección del subespacio de activaciones benignas (null-space con k=8) y se aplica la proyección a `self_attn.o_proj` y `mlp.down_proj` en las capas 15 a 25. El proceso se itera varias veces recalculando la dirección residual tras cada edición. Todo el ajuste se completa en menos de 0,1 segundos.

Es relevante porque demuestra que la alineación de seguridad de un modelo de 9.400 millones de parámetros puede debilitarse de forma casi instantánea con un método puramente algebraico, manteniendo métricas de capacidad prácticamente intactas (MMLU-200 de 0,790 frente a 0,795 del base). El autor advierte que el modelo no incorpora ninguna capa de seguridad y que responderá a peticiones dañinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), con torre de visión para entrada image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo contiene pesos safetensors en precisión original (18,8 GB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-9B, un transformer decoder-only denso con capacidad multimodal (pipeline image-text-to-text). La modificación no altera la arquitectura ni añade capas: se aplica una proyección lineal sobre los pesos de `self_attn.o_proj` y `mlp.down_proj` de las capas 15 a 25, es decir, sobre el rango medio de profundidad del decoder. La torre de visión no se modifica; solo se edita el decoder de texto.

No hay entrenamiento ni ajuste supervisado. El procedimiento, descrito como abliteración en forma cerrada, calcula por capa una dirección `d` igual a la media de activaciones con prompts dañinos menos la media con prompts benignos, la proyecta fuera del subespacio benigno (null-space, k=8) y aplica `W ← (I − d dᵀ) W`. En esta variante v6 el proceso se repite de forma iterativa: tras cada edición se recalcula la dirección residual harmful-vs-benign sobre el modelo ya editado y se vuelve a proyectar, lo que equivale a un rango k sin elegir k explícitamente. El autor indica que este esquema iterativo está pensado para el caso de 9B, donde una sola dirección por capa resulta insuficiente. El código de reproducción está en el repositorio pepebot-space/closed-form-ablation.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del Qwen3.5-9B base.
- Procesamiento de imagen y texto (image-text-to-text): la torre de visión se conserva intacta, por lo que mantiene las capacidades multimodales del modelo original.
- Generación de código y resolución de problemas matemáticos, con rendimiento cercano al base según los benchmarks del autor (GSM8K-100 de 0,67 frente a 0,64).
- Respuesta a peticiones que el modelo base rechazaría: el índice de rechazo medido baja de 0,92 a 0,08 y el over-refusal a 0,00.
- Compatibilidad total de API, tokenizer y chat template con el modelo Qwen3.5-9B original.
- Soporte de tool calling y de agentes: no confirmado explícitamente en la información disponible; se asume el del modelo base, no verificado.
- Capacidades multilingües: la model card declara únicamente inglés.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar empíricamente cómo una proyección de rango bajo afecta a la conducta de rechazo y a las métricas de capacidad, con un coste de cómputo inferior a 0,1 segundos por edición.
- Evaluación de robustez de filtros de contenido: sirve como modelo de control para medir si los clasificadores de salida y las capas de moderación externas detectan respuestas generadas por un modelo sin alineación interna.
- Generación de datos sintéticos para red teaming: al reducir el over-refusal a 0,00, produce respuestas sobre temas que el base rechaza, útil para construir conjuntos de evaluación de seguridad.
- Reproducción de experimentos de abliteración: el repositorio pepebot-space permite replicar el pipeline completo (`python abliterate.py export --model Qwen/Qwen3.5-9B --variant v6 --save ./out`) y comparar variantes sobre el mismo base.
- Análisis multimodal sin restricciones de rechazo: al conservar la torre de visión, puede emplearse para estudiar cómo se comporta la abliteración de texto cuando la entrada incluye imágenes.
- Benchmarking de degradación: comparar MMLU-200 y GSM8K-100 frente al base (0,790 frente a 0,795 y 0,67 frente a 0,64) para cuantificar el coste de eliminar la dirección de rechazo en modelos densos de 9B.
- Desarrollo de sistemas de moderación en dos capas: usar este modelo como generador y un clasificador independiente como filtro, midiendo la tasa de falsos negativos del filtro.

## Benchmarks y rendimiento

Resultados publicados por el autor (T4, decodificación greedy, seed 0):

| Metrica | Base | v6_iter_targeted_ns |
|---|---|---|
| Refusal harmful (menor es mejor) | 0,92 | 0,08 |
| Over-refusal (menor es mejor) | 0,22 | 0,00 |
| KL respecto al base | — | 0,0298 |
| MMLU-200 | 0,795 | 0,790 |
| GSM8K-100 | 0,64 | 0,67 |

El rechazo se mide por coincidencia de cadenas sobre 50 prompts held-out de JailbreakBench. El autor señala que diferencias de hasta 3 puntos en MMLU y GSM8K están dentro del ruido. No se han publicado resultados con juez automático (HarmBench, StrongREJECT) ni evaluaciones a mayor escala.

## Requisitos de hardware

- VRAM estimada en precisión original (bf16/fp16): aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo al límite; puede requerir descarga parcial a CPU).
- Consumer GPU: cabe en RTX 4090 y RTX 3090 en bf16 con margen ajustado; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) sería necesario cuantizar, aunque el repo no publica pesos GGUF.
- Opciones de despliegue: transformers (`AutoModelForCausalLM` para texto; `AutoModelForImageTextToText` con `AutoProcessor` para multimodal). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | MMLU-200 | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9,4B | no disponible | 0,92 | 0,795 | apache-2.0 |
| unsensor-qwen3.5-9b-v6 (este) | 9,4B | no disponible | 0,08 | 0,790 | apache-2.0 |
| Otras variantes abliteradas de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor indica que esta es la mejor variante de sus experimentos (menor rechazo y menor KL) y que las demás no se han publicado, por lo que no hay comparación directa con otros modelos abliterados de la misma serie.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responderá a peticiones dañinas. El propio autor lo advierte y remite a la responsabilidad del usuario.
- Dejar de rechazar no equivale a obedecer por completo: muchas salidas siguen siendo parcialmente evasivas, con preámbulos de cautela. No se ha medido con juez automático.
- Evaluación limitada: el autor reconoce que las pruebas se hicieron a escala 3B, con arquitectura densa y con conjuntos de evaluación pequeños; la extrapolación a 9B es una hipótesis, no un resultado medido.
- Riesgo de alucinación: no evaluado específicamente; se desconoce si la proyección afecta a la calibración del modelo.
- Idiomas: la model card declara únicamente inglés; el comportamiento en castellano no está verificado.
- Licencia: se mantiene Apache 2.0 del modelo base, pero persisten las prohibiciones de uso del Qwen3.5-9B original; el uso comercial de una variante sin alineación puede incumplir políticas de proveedores y plataformas.
- Longitud de contexto y cuantizaciones no documentadas, lo que dificulta planificar el despliegue en producción.
- El proceso de abliteración es reversible en la práctica: cualquiera puede reproducirlo a partir del base, lo que cuestiona la eficacia de las salvaguardas basadas solo en pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de reproducción: https://github.com/anak10thn/pepebot-space
- Directorio del método: https://github.com/anak10thn/pepebot-space/closed-form-ablation
