# alphaend-labs/factorllm-1.0-qwen3.8-27b-distill

## Resumen

FactorLLM 1.0 Qwen3.8-27B Distill es una variante ajustada mediante LoRA (rango 8, fusionada en bf16) del modelo Qwen/Qwen3.8-27B, desarrollada por alphaend-labs para el problema de la minería de factores cuantitativos: transformar una idea de investigación en una expresión de factor ejecutable y explicar su construcción. Cuenta con 27.356.728.560 parámetros y un repo de 54,7 GB en formato safetensors; mantiene el soporte de razonamiento mediante etiquetas think del modelo base y un corte de entrenamiento de 8.192 tokens (la ventana de inferencia recomendada en el ejemplo de despliegue es de 32.768 tokens).

Es relevante porque la minería de factores es una tarea de nicho con evaluación empírica dura (backtests reales sobre CSI300 con Qlib y un modelo LightGBM entrenado en 2016–2020), y este ajuste demuestra que 200 ejemplos seleccionados de propuestas filtradas por backtest pueden mejorar métricas de cobertura de factores válidos (48/50 frente a 47/50 del base), ARR (5,28% frente a 4,77%) y ratio de información (0,74 frente a 0,66), aunque las ganancias son desiguales y parte del margen queda dentro del ruido de semilla de LightGBM.

Se publica con licencia Apache-2.0 (heredada de Qwen3.8-27B), prompts y respuestas exclusivamente en chino, y forma parte de un trío de variantes (report, library y distill) que comparten receta y difieren solo en la fuente de los 200 ejemplos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, fine-tuning del Qwen3.8-27B base; LoRA rango 8 sobre todas las capas lineales, fusionado en bf16 |
| Parámetros totales | 27.356.728.560 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo con vLLM usa `--max-model-len 32768` y el corte de entrenamiento fue de 8.192 tokens |
| Tipos de cuantización | No disponible en la model card (pesos publicados en safetensors, presumiblemente bf16); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | Chino (zh); prompts, razonamiento y respuestas en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería: transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y aplica un ajuste supervisado (SFT) con LlamaFactory: LoRA de rango 8 en todas las capas lineales, posteriormente fusionado en los pesos base en precisión bf16. Hiperparámetros: longitud de corte de 8.192 tokens, tamaño de batch 1 con 4 pasos de acumulación de gradiente, lr 1e-4 con scheduler coseno y 10% de warmup, 3 épocas. Antes del ajuste, el checkpoint base reescribió las respuestas de entrenamiento para acercarlas a su propio estilo de salida. No se usó ninguna etapa de refuerzo (ni RLHF ni DPO).

Los datos de entrenamiento son 200 ejemplos seleccionados aleatoriamente entre propuestas de modelos fuertes que fueron parseadas, computadas y aceptadas solo tras pasar un filtro de backtest; cada ejemplo empareja una consulta de minería de factores con su expresión aceptada y el razonamiento asociado. Los ítems del benchmark quedan excluidos del conjunto de entrenamiento y los datos de entrenamiento no se han publicado. El modelo conserva la plantilla de chat de Qwen3.8 y el modo de razonamiento (etiquetas think). Los parámetros de muestreo recomendados son temperature 1.0, top_p 0.95, top_k 20 y hasta 16.384 tokens nuevos.

## Capacidades

- Generación de texto especializada en dominios financieros y de finanzas cuantitativas.
- Minería de factores cuantitativos: convertir una idea de investigación en una expresión de factor ejecutable y explicar su construcción.
- Generación de expresiones compatibles con Qlib.
- Razonamiento con modo "thinking" heredado del modelo base (etiquetas think).
- Razonamiento explicativo: el modelo produce la justificación de la construcción del factor, evaluado en la dimensión de "explainability".
- Soporte de plantilla de chat conversacional multi-turno de Qwen3.8.
- Capacidad multilingüe limitada: el modelo está entrenado y espera prompts, razonamiento y respuestas en chino.
- Integración con despliegue estándar de transformers y vLLM (con `--reasoning-parser qwen3`).
- El pipeline declarado en los metadatos del Hub es `text-generation`; la etiqueta `image-text-to-text` aparece en los tags del repositorio, pero la model card no documenta capacidades de visión.

## Casos de uso

- Generación de expresiones de factor para Qlib: el modelo recibe una idea de investigación del analista (por ejemplo, un factor de momentum ponderado por volumen) y devuelve una expresión sintácticamente válida y ejecutable en Qlib junto con el razonamiento del diseño.
- Automatización del pipeline de investigación cuantitativa: el modelo puede generar candidatos de factor a gran escala para que un backtester los filtre; el modelo está entrenado específicamente sobre ejemplos que pasaron un filtro de backtest, lo que sesga sus salidas hacia expresiones computables.
- Integración en un flujo LightGBM + Alpha158: los factores generados se añaden uno a uno a la biblioteca base y se verifica su impacto incremental en Rank IC/ARR; el modelo reporta una mejora del 71% en Rank IC y 50% en ARR en ese protocolo de evaluación.
- Documentación y justificación de factores: la evaluación de "explainability" (68,6 sobre 100) indica que el modelo puede servir para redactar la explicación de por qué funciona un factor, útil en informes de research y revisión interna.
- Exploración de ideas en investigación fundamentalista o de mercado: el modelo actúa como asistente de copiloto para traducir intuiciones de inversión a formulaciones cuantitativas que un investigador refina antes de backtest.
- Servidor de chat interno con vLLM: despliegue como endpoint compatible con OpenAI (`--reasoning-parser qwen3`, ventana de 32.768 tokens) para consultas del equipo de quant research.
- Evaluación de prompts de minería de factores: servir como modelo de referencia en FactorLLM-Benchmark para comparar modelos propietarios frente a open-weight en tareas de minería de factores.

## Benchmarks y rendimiento

FactorLLM-Benchmark: 100 preguntas Easy y 100 Medium de fórmulas (precisión, %), 50 preguntas Hard abiertas de minería de factores juzgadas por DeepSeek-v4-pro en completitud y explicabilidad (0–100), y backtests de los factores extraídos sobre CSI300 con datos Qlib, un modelo LightGBM entrenado en 2016–2020 y el motor Alpha-Kernel.

| Modelo | Easy | Medium | Completeness | Explainability | Factores válidos | Full IC | Full Rank IC | ARR (%) | IR | MDD (%) | Rank IC medio por factor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 46 | 87 | 97,5 | 71,8 | 47/50 | 0,0158 | 0,0438 | 4,77 | 0,66 | 14,4 | 0,0186 |
| **Distill (este modelo)** | 45 | 88 | 97,8 | 68,6 | 48/50 | 0,0148 | 0,0401 | 5,28 | 0,74 | 12,4 | 0,0171 |

Adición de un factor a la vez a Alpha158, relativo a una línea base de Alpha158 con 10 semillas (Rank IC 0,0310, ARR 2,09%):

| Modelo | ΔRank IC | Mejora Rank IC | ΔARR (% ± SE) | Mejora ARR |
|---|---|---|---|---|
| Qwen3.8-27B (base) | +0,0005 | 66% | +0,06 ± 0,13 | 43% |
| **Distill (este modelo)** | +0,0006 | 71% | +0,14 ± 0,13 | 50% |

Cada cifra procede de una única ejecución; las diferencias de full-library ARR de uno o dos puntos y todas las diferencias incrementales de ARR quedan dentro del ruido de semilla de LightGBM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 27,36 mil millones de parámetros en bf16, la inferencia completa requiere presumiblemente del orden de 54,7 GB de pesos (coincide con el tamaño del repo), por lo que hay que considerarlo si no hay cuantización publicada.
- GPU recomendadas: no disponibles en la model card. Por tamaño (27B en bf16), un despliegue completo necesitaría H100 80 GB, A100 80 GB o similar; no hay datos oficiales de consumo de VRAM en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible en la model card. No se han publicado cuantizaciones GGUF ni AWQ de este modelo; el repositorio de 54,7 GB no cabe en GPUs de consumo de 24 GB.
- Opciones de despliegue: vLLM está documentado explícitamente en la model card con `--max-model-len 32768 --reasoning-parser qwen3`. También se muestra un ejemplo con transformers (`AutoModelForCausalLM` con `torch_dtype="auto"` y `device_map="auto"`). Para llama.cpp, Ollama o TGI no hay instrucciones en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FactorLLM 1.0 Qwen3.8-27B Distill | 27,36 B | 32.768 (ejemplo vLLM); corte de entrenamiento 8.192 | Minería de factores cuantitativos | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27B (no disponible el número exacto en la información) | No disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| FactorLLM 1.0 Qwen3.8-27B Report | No disponible | No disponible | Variante con ejemplos de entrenamiento de "report" | Apache-2.0 | Hugging Face |
| FactorLLM 1.0 Qwen3.8-27B Library | No disponible | No disponible | Variante con ejemplos de entrenamiento de "library" | Apache-2.0 | Hugging Face |

Dentro de la comparativa del propio benchmark, este modelo obtiene la mayor precisión en Medium, completitud, cobertura de factores válidos, ARR e IR de biblioteca completa entre el base y las tres variantes. Frente al base, sin embargo, es ligeramente inferior en Easy (45 vs 46), explainability (68,6 vs 71,8), Full IC (0,0148 vs 0,0158), Full Rank IC (0,0401 vs 0,0438) y Rank IC medio por factor (0,0171 vs 0,0186).

## Limitaciones y advertencias

- Entrenado sobre solo 200 ejemplos; las ganancias sobre el modelo base son desiguales entre métricas y ninguna variante gana en todas.
- Los backtests usan un único mercado (CSI300), un único periodo y un único protocolo de cartera; no demuestran que los factores generados sean rentables en trading real. No es asesoramiento financiero.
- Las puntuaciones de Hard proceden de un único juez LLM que también es un modelo evaluado; no hay estudio de acuerdo humano.
- Algunas respuestas pueden truncarse en el límite de salida o no contener ningún factor extraíble.
- Sesgos conocidos: no documentados en la model card, además de los inherentes al corpus financiero chino sobre el que se entrenó.
- Riesgo de alucinación: no documentado explícitamente; el modelo puede producir expresiones de factor sintácticamente plausibles pero inválidas, de ahí el paso de parseo y backtest en la receta de selección de datos.
- Limitaciones de idioma: prompts, razonamiento y respuestas son en chino; el multilingüismo no está garantizado ni evaluado.
- Restricción de licencia: Apache-2.0, heredada del base Qwen3.8-27B; el uso comercial está permitido siempre que se cumplan las condiciones de la licencia.
- Caveats de producción: los datos de entrenamiento no se publican; las diferencias de ARR de uno o dos puntos y todas las diferencias incrementales de ARR están dentro del ruido de semilla de LightGBM; cada cifra procede de una única ejecución; no hay cuantizaciones publicadas que faciliten el despliegue en hardware modesto.
- La etiqueta `image-text-to-text` aparece en el Hub pero la model card no describe capacidades de visión; conviene no asumirlas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-distill
- Informe técnico (arXiv:2612.41077): https://arxiv.org/abs/2612.41077
- Código de benchmark y evaluación: https://github.com/alphaend-labs/factorllm-benchmark
- Motor Alpha-Kernel: https://github.com/alphaend-labs/alpha-kernel
- Variante Report: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-report
- Variante Library: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-library
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B (referenciado como base_model en los metadatos del Hub)
- Archivos dependientes del repositorio (LICENSE y NOTICE) no enlazados de forma directa en la información disponible.
