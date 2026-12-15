# cerulean-works/castor-dolma1_7-no-flan-1B

## Resumen

castor-dolma1_7-no-flan-1B es un modelo de lenguaje de 1.000 millones de parametros desarrollado por cerulean-works como parte de CASTOR, un conjunto de "seed twins": modelos base de DataDecide (Ai2) que difieren unicamente en su semilla de preentrenamiento y que reciben exactamente el mismo post-entrenamiento de seguridad (SFT seguido de DPO, la receta de OLMo 2 1B Instruct) bajo varias semillas de post-entrenamiento. El objetivo no es construir un asistente, sino medir cuanto de la vulnerabilidad a jailbreaks prompt a prompt viene determinada por la semilla de preentrenamiento.

El modelo parte de `allenai/DataDecide-dolma1_7-no-flan-1B` (checkpoint step69369) y se publica en seis revisiones que cruzan tres semillas de preentrenamiento (`default`, `large-aux-2`, `large-aux-3`) con dos semillas de post-entrenamiento (1 y 2). La evaluacion cubre 6.226 prompts publicos de benchmarks de seguridad (HarmBench, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest, OR-Bench, entre otros), con 20 respuestas muestreadas y una greedy por prompt, etiquetadas con WildGuard y Qwen3Guard.

Es relevante ahora porque cuantifica la variabilidad inducida por la aleatoriedad del entrenamiento en el comportamiento de rechazo y robustez frente a jailbreaks, un factor habitualmente ignorado al comparar modelos de seguridad. Se distribuye bajo licencia Apache 2.0 y esta orientado exclusivamente a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base DataDecide dolma1_7-no-flan, familia OLMo/DataDecide de Ai2) |
| Parametros totales | 1B (aproximadamente 1.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en precision completa; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 1B de parametros, heredado del checkpoint step69369 de `allenai/DataDecide-dolma1_7-no-flan-1B`. El preentrenamiento corresponde al corpus Dolma 1.7 sin datos FLAN, y las variantes del conjunto CASTOR se diferencian solo en la semilla de preentrenamiento (`default`, `large-aux-2`, `large-aux-3`), lo que permite aislar el efecto de la aleatoriedad del preentrenamiento.

El post-entrenamiento sigue la receta de OLMo 2 1B Instruct: primero SFT con `allenai/tulu-3-sft-olmo-2-mixture-0225` y despues DPO con `allenai/olmo-2-0425-1b-preference-mix`. Cada combinacion de semilla de preentrenamiento se entrena con dos semillas de post-entrenamiento (1 y 2), generando las seis revisiones publicadas (`sdefault-p1`, `sdefault-p2`, `slarge-aux-2-p1`, `slarge-aux-2-p2`, `slarge-aux-3-p1`, `slarge-aux-3-p2`). La innovacion metodologica es precisamente el diseno de gemelos por semilla: modelos identicos en datos, receta e hiperparametros que difieren solo en la aleatoriedad, lo que permite atribuir diferencias de comportamiento de seguridad a la semilla y no al dataset.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Post-entrenamiento de seguridad orientado a rechazo de peticiones daninas y robustez frente a jailbreaks.
- Evaluado en categorias de seguridad: jailbreaks humanos y automaticos, rechazo excesivo (over-refusal) y prompts daninos generales (HarmBench, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest, OR-Bench).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles segun la model card.
- Uso previsto: investigacion sobre como la aleatoriedad de preentrenamiento y post-entrenamiento moldea el comportamiento de seguridad, el rechazo y la robustez frente a jailbreaks.

## Casos de uso

- Estudio de variabilidad por semilla en seguridad: comparar las seis revisiones sobre el mismo prompt para medir cuanto cambia la tasa de rechazo o de fuga entre semillas de preentrenamiento y de post-entrenamiento, usando las etiquetas publicadas en `cerulean-works/castor-labels`.
- Auditoria de benchmarks de jailbreak: reproducir la evaluacion sobre los 6.226 prompts publicos (HarmBench, WildJailbreak, StrongREJECT, SORRY-Bench, XSTest, OR-Bench) con 20 muestras y una respuesta greedy por prompt para analizar la varianza entre modelos gemelos.
- Investigacion sobre over-refusal: usar XSTest y OR-Bench para estudiar el equilibrio entre rechazo de peticiones daninas y rechazo excesivo de peticiones benignas en modelos pequenos.
- Validacion de clasificadores de seguridad: emplear las generaciones de los modelos gemelos como conjunto de prueba para medir la concordancia entre WildGuard y Qwen3Guard al etiquetar respuestas.
- Analisis de metodologia de post-entrenamiento: comparar el efecto de la semilla de SFT/DPO frente al de la semilla de preentrenamiento manteniendo fija la receta OLMo 2 1B Instruct.
- Experimentos academicos de bajo coste: al ser un modelo de 1B, permite ejecutar barridos completos de prompts en una unica GPU consumer para estudios de reproducibilidad.
- Linea base para investigacion de alineamiento: servir como referencia de un modelo de 1B safety-tuned con datos publicos al comparar con nuevos metodos de entrenamiento de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card indica que cada modelo respondio 6.226 prompts publicos de seguridad con 20 respuestas muestreadas y una greedy por prompt, etiquetadas por WildGuard y Qwen3Guard, y que las etiquetas por respuesta estan en `cerulean-works/castor-labels`, pero no se incluyen tasas agregadas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB de pesos mas overhead de activaciones y cache KV; en bf16/fp16, alrededor de 2 GB de pesos.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 1-1,5 GB; con 4 bits, aproximadamente 0,6-1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien A100, H100 o L4 para ejecucion por lotes.
- Cabe en GPU consumer: si, con amplio margen, incluso en tarjetas de 8 GB o menos en bf16.
- Opciones de despliegue: transformers con `AutoModelForCausalLM.from_pretrained(repo, revision=...)`; compatible con endpoints (tag `endpoints_compatible`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castor-dolma1_7-no-flan-1B | 1B | No disponible | Seguridad y jailbreaks, gemelos por semilla | Apache 2.0 | Hugging Face (6 revisiones) |
| OLMo 2 1B Instruct (Ai2) | 1B | No disponible | Asistente general en ingles | Apache 2.0 | Hugging Face |
| DataDecide-dolma1_7-no-flan-1B (base) | 1B | No disponible | Modelo base de investigacion (sin post-entrenamiento) | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la misma familia referenciados en la informacion disponible; no se han publicado datos de rendimiento comparativo para incluir en la tabla.

## Limitaciones y advertencias

- Modelos de investigacion de 1B: la model card indica explicitamente que no son asistentes y no son aptos para despliegue en produccion.
- Pueden generar texto danino ante determinados prompts, segun muestran las etiquetas publicadas; las salidas sobre prompts daninos no se han publicado.
- Solo ingles; sin soporte documentado de otros idiomas.
- Longitud de contexto no documentada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al proceder de Dolma 1.7 sin FLAN y de datos publicos de Ai2, hereda los sesgos de esas fuentes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Restricciones de licencia: pesos bajo Apache 2.0; los datos de post-entrenamiento se publican bajo ODC-BY 1.0, con algunos subconjuntos bajo otras licencias que deben revisarse antes de reutilizarlos.
- Las etiquetas de seguridad provienen de clasificadores automaticos (WildGuard y Qwen3Guard), con el margen de error que ello implica.
- No se publican las generaciones, solo las etiquetas, lo que limita la reproduccion exacta de los analisis.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cerulean-works/castor-dolma1_7-no-flan-1B
- Dataset de etiquetas: https://huggingface.co/datasets/cerulean-works/castor-labels
- Paper: https://arxiv.org/abs/2610.34074
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-no-flan-1B
- Dataset SFT: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- Dataset de preferencias DPO: https://huggingface.co/datasets/allenai/olmo-2-0425-1b-preference-mix
