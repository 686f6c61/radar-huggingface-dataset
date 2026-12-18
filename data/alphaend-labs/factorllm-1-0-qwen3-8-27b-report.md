# alphaend-labs/factorllm-1.0-qwen3.8-27b-report

## Resumen

FactorLLM 1.0 Report es un ajuste fino (fine-tuning) de Qwen3.8-27B orientado a la minería de factores cuantitativos: convertir una idea de investigación financiera en una expresión de factor ejecutable y explicar su construcción. Lo desarrolla alphaend-labs y se distribuye bajo licencia Apache-2.0. El modelo conserva la arquitectura, el tokenizador y la plantilla de chat de su base, Qwen3.8-27B, con 27.356.728.560 parámetros en pesos completos (bf16) y un repositorio de 54,7 GB en formato safetensors.

Es relevante porque aborda una tarea muy específica del sector quant (generación de expresiones de factor compatibles con Qlib) con un ajuste fino ligero: LoRA de rango 8 sobre todas las capas lineales, fusionado en los pesos base, entrenado únicamente con 200 ejemplos supervisados y sin etapa de refuerzo. Existen tres variantes con la misma receta (library, report y distill) que difieren solo en el origen de los 200 ejemplos de entrenamiento; esta es la variante "report", construida a partir de preguntas derivadas de informes de investigación financiera.

El modelo está pensado para prompts, razonamiento y respuestas en chino, y mantiene el modo de razonamiento (etiquetas think) de Qwen3.8. Su utilidad práctica debe evaluarse con cautela: las mejoras frente al modelo base son desiguales y los backtests se limitan a un único mercado (CSI300) y un único periodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5/Qwen3.8, según tags del Hub), multimodal image-text-to-text en la base |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 32768`); corte de entrenamiento de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizaciones estándar de vLLM/transformers, no documentadas por el autor) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (la del modelo base Qwen3.8-27B) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica un ajuste fino supervisado con LlamaFactory: LoRA de rango 8 en todas las capas lineales, fusionado posteriormente en los pesos base en bf16. El entrenamiento usa un corte de 8.192 tokens, batch size 1 con 4 pasos de acumulación de gradiente, learning rate de 1e-4 con schedule coseno y 10 % de warmup, durante 3 épocas. Antes del ajuste, el checkpoint base reescribió las respuestas de entrenamiento para acercarlas a su propio estilo de salida. No hay etapa de RLHF ni de refuerzo, y los datos de entrenamiento no se publican.

Los 200 ejemplos de esta variante provienen de un pool de minería de factores a partir de informes completos: cada ejemplo contiene una pregunta de investigación derivada de un informe financiero, una derivación paso a paso y una respuesta con justificación de diseño, expresión de factor y explicación. Los ítems del benchmark quedan excluidos del conjunto de entrenamiento. La innovación técnica es de dominio más que de arquitectura: el modelo aprende a producir expresiones de factor compatibles con Qlib y a razonar sobre su construcción, manteniendo el modo de pensamiento y la plantilla de chat de Qwen3.8.

## Capacidades

- Generación de texto y razonamiento en chino con modo de pensamiento (etiquetas think) heredado de Qwen3.8.
- Minería de factores cuantitativos: transforma una idea de investigación en una expresión de factor ejecutable y explica su construcción.
- Generación de expresiones compatibles con Qlib, verificables mediante el motor Alpha-Kernel del proyecto.
- Derivación paso a paso: el modelo produce justificación de diseño, expresión y explicación en una misma respuesta.
- Capacidad multimodal image-text-to-text heredada de la base (según los tags del Hub), aunque el ajuste fino se centra en texto financiero.
- No se documenta soporte explícito de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- Multilingüe limitado: los prompts, el razonamiento y las respuestas están en chino.

## Casos de uso

- Investigación quant asistida: un analista plantea una hipótesis ("diseña un factor de momentum ponderado por volumen a partir del ROC de Alpha158") y el modelo devuelve la derivación, la expresión Qlib y la explicación del diseño. Es adecuado porque el ajuste fino se entrenó exactamente con ese formato de pregunta-respuesta.
- Generación de bibliotecas de factores: alimentar el modelo con preguntas derivadas de informes propios para obtener candidatos de factor que luego se validan con backtests en Qlib y el motor Alpha-Kernel.
- Documentación y explicabilidad de factores: el modelo obtiene la puntuación más alta de explicabilidad (77,5) entre la base y las tres variantes, por lo que sirve para redactar la justificación de un factor existente o nuevo.
- Prototipado de estrategias en CSI300: usar los factores generados como entradas adicionales a un modelo LightGBM entrenado con datos Qlib (2016-2020) para medir su aporte incremental frente a Alpha158.
- Formación y revisión de analistas: el modo de pensamiento permite inspeccionar la cadena de derivación de un factor, útil para auditar por qué se propone una expresión concreta.
- Evaluación comparativa interna: servir como referencia en pipelines de evaluación de modelos financieros junto a los benchmarks Easy/Medium/Hard del proyecto factorllm-benchmark.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FactorLLM-Benchmark (100 preguntas Easy y 100 Medium de precisión en %, 50 preguntas Hard abiertas juzgadas por DeepSeek-v4-pro de 0 a 100, y backtests de los factores extraídos en CSI300 con Qlib, LightGBM entrenado en 2016-2020 y el motor Alpha-Kernel):

| Modelo | Easy | Medium | Completeness | Explainability | Valid factors | Full IC | Full Rank IC | ARR (%) | IR | MDD (%) | Mean single-factor Rank IC |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 46 | 87 | 97,5 | 71,8 | 47/50 | 0,0158 | 0,0438 | 4,77 | 0,66 | 14,4 | 0,0186 |
| Report (este modelo) | 46 | 85 | 95,9 | 77,5 | 43/50 | 0,0162 | 0,0422 | 3,79 | 0,56 | 12,1 | 0,0195 |

Añadiendo un factor cada vez a Alpha158, frente a una línea base Alpha158 de 10 semillas (Rank IC 0,0310, ARR 2,09 %):

| Modelo | ΔRank IC | Rank IC lift | ΔARR (% ± SE) | ARR lift |
|---|---|---|---|---|
| Qwen3.8-27B (base) | +0,0005 | 66 % | +0,06 ± 0,13 | 43 % |
| Report (este modelo) | +0,0005 | 60 % | -0,10 ± 0,16 | 42 % |

Cada cifra proviene de una sola ejecución; las diferencias de ARR de uno o dos puntos en la biblioteca completa y todas las diferencias incrementales de ARR caen dentro del ruido de semilla de LightGBM. Este modelo obtiene la mayor puntuación de explicabilidad y el mayor Rank IC medio por factor individual entre la base y las tres variantes.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 55-60 GB solo para pesos, más KV cache; el repositorio ocupa 54,7 GB. Con cuantización de 8 bits bajaría a unos 28-30 GB y en 4 bits a unos 15-17 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S con cuantización de 8 bits; GPUs consumer de 24 GB (RTX 4090) solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM (el autor documenta `vllm serve` con `--max-model-len 32768 --reasoning-parser qwen3`), transformers con `AutoModelForCausalLM` y `device_map="auto"`, y cuantizaciones estándar compatibles con esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor recomienda hasta 16.384 tokens nuevos por respuesta, lo que implica generaciones largas y coste de inferencia elevado.
- Parámetros de muestreo recomendados: temperatura 1,0, top_p 0,95, top_k 20.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| factorllm-1.0-qwen3.8-27b-report | 27,36 B | 32.768 tokens | Minería de factores desde informes financieros, chino | Apache-2.0 | Hugging Face (alphaend-labs) |
| factorllm-1.0-qwen3.8-27b-library | 27,36 B (base Qwen3.8-27B) | 32.768 tokens (mismo despliegue) | Minería de factores desde ejemplos de biblioteca; misma receta | Apache-2.0 | Hugging Face (alphaend-labs) |
| factorllm-1.0-qwen3.8-27b-distill | 27,36 B (base Qwen3.8-27B) | 32.768 tokens (mismo despliegue) | Minería de factores desde ejemplos destilados; misma receta | Apache-2.0 | Hugging Face (alphaend-labs) |
| Qwen3.8-27B (base) | 27 B | no disponible | Modelo generalista multimodal con modo de pensamiento | Apache-2.0 | Hugging Face (Qwen) |

Las tres variantes FactorLLM comparten receta y solo cambian el origen de los 200 ejemplos. Según la model card, la variante report destaca en explicabilidad (77,5) y en Rank IC medio por factor (0,0195), mientras que la base mantiene ventaja en precisión Medium (87 frente a 85), número de factores válidos (47/50 frente a 43/50) y ARR de la biblioteca completa (4,77 % frente a 3,79 %). No se dispone de datos de otros modelos de minería de factores de terceros para comparar.

## Limitaciones y advertencias

- Entrenado con solo 200 ejemplos: las ganancias sobre el modelo base son desiguales entre métricas y ninguna variante mejora a la base en todas las mediciones.
- Los backtests usan un único mercado (CSI300), un único periodo y un único protocolo de cartera; no demuestran rentabilidad en trading real. No es asesoramiento financiero.
- Las puntuaciones de las preguntas Hard provienen de un único juez LLM (DeepSeek-v4-pro) que además es uno de los modelos evaluados, sin estudio de acuerdo con anotadores humanos.
- Algunas respuestas pueden truncarse por el límite de salida o no contener ningún factor extraíble.
- Idioma: prompts, razonamiento y respuestas en chino; el rendimiento fuera del chino no está evaluado.
- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinación: inherente a los modelos de lenguaje; las expresiones de factor generadas deben validarse con Qlib o Alpha-Kernel antes de usarse.
- Licencia Apache-2.0, permisiva para uso comercial, heredada de Qwen3.8-27B; no se publican los datos de entrenamiento.
- Las diferencias de ARR de uno o dos puntos y las diferencias incrementales de ARR están dentro del ruido de semilla de LightGBM, por lo que no deben interpretarse como mejoras reales.
- La variante report obtiene menos factores válidos (43/50) que la base (47/50) y peor ARR y MDD en la biblioteca completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-report
- Variante library: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-library
- Variante distill: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-distill
- Benchmark y código de evaluación: https://github.com/alphaend-labs/factorllm-benchmark
- Motor Alpha-Kernel: https://github.com/alphaend-labs/alpha-kernel
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
