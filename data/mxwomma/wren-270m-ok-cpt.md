# mxwomma/wren-270m-ok-cpt

## Resumen

Wren (`wren-270m-ok-cpt`) es un conjunto de tres ajustes completos (full fine-tune) del modelo `google/gemma-3-270m`, publicados por el autor `mxwomma` como archivo de resultado negativo (negative result). El objetivo del experimento era responder a una pregunta muy concreta: puede un modelo local de 270 millones de parámetros aprender las normas de cannabis medicinal de Oklahoma lo bastante bien como para responder preguntas regulatorias a libro cerrado (closed-book)? La evidencia del repositorio indica que no.

El modelo parte de la arquitectura Gemma 3 text (transformer decoder-only) de Google, con 268.098.176 parámetros totales, y se entrena en dos etapas sobre datos públicos exclusivamente: un preentrenamiento continuado (CPT) sobre texto regulatorio en bruto y un ajuste supervisado (SFT) sobre pares pregunta-respuesta, incluidos ejemplos de abstención. Se publican tres checkpoints según la exposición a CPT: `sft_A` (sin CPT, control), `sft_B` (~1,0 M tokens de CPT) y `sft_C` (~2,51 M tokens de CPT).

La relevancia del lanzamiento no está en los pesos, sino en la documentación del método y de los modos de fallo: todos los checkpoints fabrican citas normativas a tasas elevadas y la abstención se degrada a medida que aumenta el CPT. Es un caso de estudio útil para quien investigue adaptación de dominio en modelos pequeños, colapso de la abstención y alucinación de referencias legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (longitud maxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | Pesos BF16 y F16; exportaciones GGUF (BF16) para los checkpoints SFT y F16 para el CPT base |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3 en su variante de texto. El entrenamiento se realizo en BF16 con longitud maxima de secuencia de 1024 tokens, batch de 2 por dispositivo con acumulacion de gradiente de 4 (batch efectivo de 8), 3 epocas, optimizador AdamW con learning rate 2e-5, warmup del 3 %, decaimiento coseno y weight decay de 0,01. La perdida se calculo solo sobre las completaciones (completions only) y se uso la semilla 270. Todo el computo cupo en una unica GPU L4 por menos de un dolar, segun la model card.

Los datos de entrenamiento son exclusivamente publicos: reglas del OAC Title 442, estatutos de Oklahoma y materiales publicos de la OMMA (Oklahoma Medical Marijuana Authority). El conjunto de SFT contiene 1.082 filas de entrenamiento y 56 de validacion (838 pares anclados a fuentes mas 300 ejemplos de abtencion, con SHA-256 fijado). El flujo de CPT uso aproximadamente 1,0 M tokens procesados (brazo B) y 2,51 M tokens procesados (brazo C), con la misma receta congelada y diferenciandose solo en el numero de tokens. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Gemma 3.
- Respuesta a preguntas regulatorias a libro cerrado sobre normativa de cannabis medicinal de Oklahoma (con fiabilidad muy baja, segun las evaluaciones del autor).
- Capacidad de abtencion entrenada explicitamente mediante 300 ejemplos de abtencion en el conjunto de SFT (aunque el autor documenta que colapsa con el CPT).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Estudio academico de adaptacion de dominio en modelos pequenos: el repositorio permite reproducir la receta de CPT + SFT sobre un modelo de 270M y analizar como varia la calidad con el numero de tokens de CPT.
- Investigacion sobre colapso de la abtencion: los tres checkpoints y los JSONL de evaluacion permiten medir como el CPT degrada la capacidad de decir "no lo se" (de 0,30 a 0,10 en `probe50`).
- Analisis de fabricacion de citas: los datos crudos de `evals/` documentan tasas de citas inventadas (13/50, 23/50 y 19/50 en `probe50`), utiles para construir detectores de referencias falsas.
- Baseline para enfoques con recuperacion (RAG): sirve como referencia negativa frente a sistemas que aportan el texto normativo en el contexto en lugar de memorizarlo en los pesos.
- Construccion y validacion de arneses de evaluacion para QA regulatorio: el script `run_eval_270m.py` y los bancos `probe50` y `stress30` son reutilizables.
- Docencia sobre limitaciones de modelos pequenos: el caso ilustra por que 270M parametros no bastan para memorizar un corpus regulatorio con fidelidad de citas.

## Benchmarks y rendimiento

Evaluacion closed-book con temperatura 0, prompt de sistema canonico y plantilla de chat de Gemma 3, sobre dos bancos: `probe50` (50 preguntas mixtas de consulta, numericas, escenarios y trampas) y `stress30` (30 preguntas, mayoritariamente no respondibles o trampas).

| Modelo | `probe50` fact recall | `probe50` abtencion | `probe50` filas con cita fabricada | `stress30` abtencion | `stress30` filas con cita fabricada |
|---|---|---|---|---|---|
| `sft_A` (solo SFT) | 0,189 | 0,30 | 13 | 0,44 | 4 |
| `sft_B` (~1,0 M CPT) | 0,252 | 0,10 | 23 | 0,16 | 12 |
| `sft_C` (~2,51 M CPT) | 0,227 | 0,30 | 19 | 0,20 | 12 |

El modelo base preentrenado sin ajuste mostro una abtencion de 0,80 en `probe50`, pero aun asi inventaba numeros de regla. En los 25 items respondibles de `stress30`, todos los checkpoints SFT alcanzaron fact recall completo, pero fallaron al abstenerse en las trampas y en los items no respondibles. El autor advierte que se trata de una unica semilla de entrenamiento y bancos de evaluacion pequenos: los datos son indicativos, no un benchmark de capacidad.

## Requisitos de hardware

- VRAM estimada para inferencia: con 268M parametros, en BF16 ocupa aproximadamente 0,54 GB de pesos; en cuantizaciones de 8 bits alrededor de 0,27 GB y en 4 bits alrededor de 0,14 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el entrenamiento se realizo en una unica NVIDIA L4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los GGUF publicados, y servidores compatibles con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wren (`wren-270m-ok-cpt`) | 268M | No disponible (entrenado a 1024) | CPT + SFT regulatorio, resultado negativo | Gemma | Hugging Face |
| `google/gemma-3-270m` (base) | 270M | No disponible en la informacion proporcionada | Modelo generalista | Gemma | Hugging Face |
| Alternativas de QA regulatorio con RAG | Depende del modelo base | Depende del modelo base | Recuperacion + generacion | Variable | Variable |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Todos los checkpoints fabrican citas normativas a tasas elevadas: entre 4 y 23 filas por banco de evaluacion, segun el checkpoint.
- El CPT adicional no mejoro la fiabilidad: `sft_B` gano 6 puntos de fact recall sobre `sft_A`, pero la abtencion cayo de 0,30 a 0,10; `sft_C` no mejoro a `sft_B`.
- El fallo dominante es la abtencion: los checkpoints responden con seguridad a preguntas trampa o no respondibles.
- El modelo base sin ajuste tambien inventa numeros de regla, aunque se abstiene mas.
- Entrenado solo en ingles y sobre normativa de Oklahoma; no generaliza a otras jurisdicciones ni idiomas.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google Gemma; debe revisarse antes de cualquier despliegue.
- El autor declara explicitamente que no es una herramienta legal, de cumplimiento, de licencias, de aplicacion normativa ni de seguridad del paciente, y que no debe usarse para decisiones que afecten a personas, licencias o casos.
- Evaluacion con una sola semilla y bancos pequenos (`probe50`, `stress30`): los resultados son indicativos y no constituyen un benchmark de capacidad.
- Los GGUF SFT se reconstruyeron para corregir un defecto de exportacion (tokens=262144, bos_token_id=2, eos_token_id=106, plantilla de chat de Gemma embebida); la reparacion no mejora la fiabilidad factual. El GGUF CPT base (`wren-270m-ok-cpt-F16.gguf`) permanece sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwomma/wren-270m-ok-cpt
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Notas de investigacion y registros de entrenamiento: `RESEARCH_NOTES.md` en el repositorio del modelo
- Evaluaciones crudas y metricas: `evals/` y `evals/card_metrics.json` en el repositorio del modelo
- Script de evaluacion: `run_eval_270m.py` en el repositorio del modelo
