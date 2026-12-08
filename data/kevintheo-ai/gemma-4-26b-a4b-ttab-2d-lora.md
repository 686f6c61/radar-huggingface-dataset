# kevintheo-ai/gemma-4-26b-a4b-ttab-2d-lora

## Resumen

El modelo `kevintheo-ai/gemma-4-26b-a4b-ttab-2d-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo Mixture of Experts con aproximadamente 26 mil millones de parámetros totales y unos 4 mil millones activos por token. Lo desarrolla el usuario kevintheo-ai y su propósito es muy específico: predecir si existe probabilidad de confusión entre dos marcas comerciales según la Sección 2(d) de la Lanham Act, tal y como la evalúa la Trademark Trial and Appeal Board (TTAB) de Estados Unidos. La salida es binaria (`YES` o `NO`) a partir del tipo de procedimiento y de las dos marcas con sus productos o servicios.

El adaptador se entrena mediante Halo SMPO, un método de optimización por preferencias por pares sin modelo de referencia, con rango LoRA 32 y alpha 64 aplicado tanto a las proyecciones de atención como a los bloques MLP densos de cada capa, manteniendo congelados los 128 expertos enrutados y el router. El conjunto de datos procede de decisiones públicas de la USPTO (6.042 elementos de entrenamiento hasta diciembre de 2023) convertidas en 14.858 pares de preferencia, sin texto, etiquetas ni recompensas generadas por LLM.

Su relevancia radica en que demuestra que un ajuste fino ligero y muy dirigido sobre un modelo grande puede mejorar de forma medible una tarea jurídica especializada sin degradar capacidades generales: la precisión balanceada en 281 decisiones posteriores al corte de conocimiento del modelo base sube de 0,5226 a 0,6849, y el AUROC de 0,6073 a 0,7507, manteniendo MMLU y GSM8K prácticamente intactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | No disponible para el adaptador; el modelo base es de ~26B |
| Parametros activos | ~4B en el modelo base (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo Mixture of Experts con unos 26B de parámetros totales y ~4B activos, con la torre de visión excluida automáticamente del ajuste. El LoRA usa rango 32, alpha 64 y dropout 0,0, y se inyecta en las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de la atención, así como en los tres bloques MLP densos por capa (`mlp.gate_proj`, `mlp.up_proj`, `mlp.down_proj`); los 128 expertos enrutados y el router permanecen congelados. El entrenamiento emplea Halo SMPO con `beta=9.0`, `target_margin=0.0`, `loss_type=sigmoid`, `chosen_sft_ratio=1.0` y `min_log_prob=-4.0`, sin programación de margen.

Los datos proceden del conjunto público `kevintheo-ai/ttab-2d-confusion`: 6.042 elementos de entrenamiento hasta el 21 de diciembre de 2023, transformados en 14.858 pares de preferencia que combinan veredictos directos de la Sección 2(d) con veredictos extraídos por reglas sobre el Factor 1 (similitud de marcas) y el Factor 2 (relación de productos) del test DuPont, además de cadenas de tres turnos Factor 1 → Factor 2 → Veredicto. No se usó texto, etiqueta ni recompensa generada por LLM. El entrenamiento se ejecutó durante 455 pasos (840 segundos, unos 14 minutos) en una sola GPU H200, con LR coseno de 7,0e-5, 20 pasos de calentamiento, weight decay 0,01, batch efectivo 32 (8 × 4) y semilla 42. La evaluación es completamente determinista: sin generación ni muestreo, combina en log-odds la probabilidad directa de la Sección 2(d) con una marginalización exacta de 4 caminos sobre los Factores 1 y 2 (ley de probabilidad total).

## Capacidades

- Clasificación binaria de probabilidad de confusión marcaria (`YES`/`NO`) según la Sección 2(d) de la Lanham Act.
- Razonamiento jurídico estructurado sobre los factores DuPont 1 y 2 mediante cadenas de evaluación.
- Puntuación determinista por log-odds de tokens `YES`/`NO` con el modo thinking desactivado.
- Evaluación por tipo de procedimiento (`EXA`, `OPP`, `CAN`).
- Conserva las capacidades generales del modelo base: MMLU 0,8500 y GSM8K 0,9500 tras el ajuste.
- No soporta tool calling ni agentes de forma específica en este adaptador.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking activo en la evaluación (se desactiva explícitamente).

## Casos de uso

- **Preselección de riesgos marcarios en despachos**: el adaptador permite puntuar pares de marcas y obtener una probabilidad calibrada de confusión antes de presentar una oposición, reduciendo el coste de revisión manual preliminar.
- **Automatización de triaje en plataformas de registro**: integrado en un pipeline que recibe tipo de procedimiento y descripciones de marcas, clasifica casos con posible conflicto para revisión humana prioritaria.
- **Análisis de carteras de propiedad industrial**: evaluar de forma masiva pares de marcas de un portfolio frente a solicitudes entrantes y priorizar las que superan el umbral de 0,5 de probabilidad.
- **Investigación académica en NLP jurídico**: servir como referencia reproducible para estudiar ajuste fino por preferencias en dominios legales altamente especializados y con pocos datos.
- **Generación de informes de viabilidad**: usar las probabilidades directa y por cadena DuPont como señales explicativas en un informe que documente el razonamiento sobre similitud de marcas y relación de productos.
- **Evaluación comparativa de modelos jurídicos**: emplear el comando de evaluación determinista para comparar el adaptador con el modelo base o con líneas base de similitud ortográfica en nuevos conjuntos de decisiones.

## Benchmarks y rendimiento

Resultados sobre 281 decisiones TTAB posteriores al corte de conocimiento del modelo base (2025-02-04 a 2026-11-10):

| Metrica | Modelo base | Adaptador | Delta |
|---|---:|---:|---:|
| Balanced accuracy | 0,5226 | 0,6849 | +0,1623 (p = 0,0000) |
| AUROC | 0,6073 | 0,7507 | +0,1434 (p = 0,0000) |
| MCC | 0,0533 | 0,2673 | +0,2140 |

Comparación con línea base de similitud ortográfica: +0,0617 de balanced accuracy y +0,0989 de AUROC (p = 0,0465).

Benchmarks generales:

| Benchmark | Modelo base | Adaptador |
|---|---:|---:|
| MMLU | 0,8567 | 0,8500 |
| GSM8K | 0,9500 | 0,9500 |

Selección de receta sobre `tune_valid` (1.227 elementos, 146 negativos): el ganador bloqueado (`v5-smpo-r07`) alcanzó BA 0,6495 y AUROC 0,6964 con semilla 42, y BA 0,6223 y AUROC 0,6775 con semilla 43.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, pero requiere cargar el modelo base completo (~26B parámetros) para inferencia.
- VRAM estimada: no disponible de forma explícita; el entrenamiento se ejecutó en una H200, lo que sugiere requisitos de GPU de centro de datos para el modelo base en precisión completa o media.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación); previsiblemente A100 80GB o H100 para el modelo base sin cuantizar.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; dependería de cuantización del modelo base, no documentada.
- Opciones de despliegue: PEFT con el comando `ttab/run_eval.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~80 segundos por semilla para 281 elementos en una H200 (~4 minutos para 3 semillas); los resultados son idénticos entre semillas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-26b-a4b-ttab-2d-lora | ~26B (base) | No disponible | LoRA especializado en TTAB 2(d) | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | ~26B (base) | No disponible | Modelo generalista | No disponible | Hugging Face |
| Linea base de similitud ortográfica | No aplica | No aplica | Heuristica de similitud de cadenas | No aplica | No disponible |

No se dispone de datos de otros adaptadores comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente en inglés y sobre decisiones de la TTAB estadounidense; no es trasladable sin validación a otras jurisdicciones.
- La salida es binaria y depende de un umbral fijo de 0,5; no calibra incertidumbre más allá de la probabilidad reportada.
- Riesgo de alucinación inherente al modelo base, aunque la evaluación es determinista y no generativa.
- Sesgos potenciales derivados de la distribución histórica de decisiones de la USPTO hasta diciembre de 2023.
- El rendimiento en decisiones muy posteriores al corte de conocimiento mejora pero sigue lejos de la perfección (BA 0,6849; MCC 0,2673).
- Licencia Apache 2.0 para el adaptador, pero el uso comercial debe verificar también las condiciones del modelo base `google/gemma-4-26B-A4B-it`.
- No se documentan requisitos de cuantización ni despliegue en entornos de producción más allá del script de evaluación.
- La información de benchmarks proviene de la model card del autor y no ha sido replicada de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/kevintheo-ai/gemma-4-26b-a4b-ttab-2d-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/kevintheo-ai/ttab-2d-confusion
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
