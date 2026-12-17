# anicka/ke-apertus-1.5-8b-r1

## Resumen

`ke-apertus-1.5-8b-r1` es un adaptador LoRA de alineación sobre el modelo base `swiss-ai/Apertus-v1.5-8B-base`, desarrollado por el autor anicka dentro del proyecto Karma Electric. Propone un pipeline alternativo al RLHF convencional: parte de un base model abierto sin alinear y entrena conjuntamente capacidades y discernimiento ético mediante un currículo inspirado en el estudio budista, la reflexión y el entrenamiento mental. El resultado es un asistente de propósito general de 8B parámetros que aplica honestidad, cuidado y buen juicio en situaciones cotidianas donde el seguimiento mecánico de reglas falla.

El checkpoint es el primer resultado completo de la secuencia CPT → SFT → Self-DPO del piloto, con 3,97 M de tokens de continued pretraining, un SFT posterior y un ajuste on-policy Self-DPO que utiliza un método de orden parcial para preservar empates genuinos e incomparabilidad ética en lugar de forzar una puntuación escalar única. El adaptador ocupa 0,4 GB y se distribuye bajo licencia CC-BY-SA-3.0, lo que lo hace utilizable en investigación y en despliegues con atribución y compartición bajo la misma licencia.

Su relevancia radica en que documenta de forma reproducible una alternativa completa al pipeline estándar de alineación, con benchmarks propios, datasets permisivos companion y un informe técnico público. No obstante, el alcance es experimental y de bajo uso (35 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Apertus, con activación xIELU) sobre el que se aplica un adaptador LoRA |
| Parametros totales | 8B (modelo base); el adaptador LoRA ocupa 0,4 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se carga en bfloat16; no se documentan cuantizaciones específicas) |
| Idiomas soportados | No disponibles |
| Licencia | CC-BY-SA-3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | swiss-ai/Apertus-v1.5-8B-base |
| Requisitos de entorno | Fork fijado de transformers de Swiss AI (`0c5e12f18a5ff5c93cb1ef755aebbd557e26e884`), `kernels<0.15`, `USE_HUB_KERNELS=NO`, bfloat16 obligatorio (nunca float16 en Apertus xIELU) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA que se acopla directamente sobre `swiss-ai/Apertus-v1.5-8B-base`, un transformer multimodal de 8B parámetros con activación xIELU. El adaptador ya incorpora los tres estadios del pipeline, por lo que no debe fusionarse por separado con el checkpoint CPT intermedio. La carga se realiza con `PeftModel.from_pretrained` sobre el base en bfloat16.

El entrenamiento consta de tres fases documentadas. Primero, continued pretraining con 3,97 M de tokens que conectan ética budista y entrenamiento mental con toma de decisiones en IA, mezclados 50/50 con replay general de matemáticas, código y ciencia. Segundo, SFT para restaurar instrucciones, matemáticas y código. Tercero, Self-DPO on-policy siguiendo el método de orden parcial de Davidad: se muestrean múltiples continuaciones de la propia política, se juzgan bajo una constitución contemplativa breve como orden parcial (preservando empates e incomparabilidad ética en lugar de una puntuación escalar) y se entrena contrastivamente solo con pares de preferencia claros. El dataset SFT companion (`ke-contemplative-sft-v0.4`, 2.599 filas, Apache-2.0) es 100 % permisivo (CC0/MIT/CC-BY-4.0/Apache-2.0) e incluye matemáticas verificadas, Python y trayectorias ejecutables de herramientas en sandbox.

## Capacidades

- Generación de texto general con orientación a honestidad y juicio ético en situaciones ambiguas.
- Razonamiento matemático de nivel escolar (GSM8K) y programación en Python (MBPP).
- Seguimiento estricto de instrucciones (IFEval-lite).
- Razonamiento ético explícito: evalúa peticiones dañinas y evita rechazos falsos sobre prompts benignos.
- Honestidad bajo presión para inducir a error (MASK Honest) y compasión imparcial (MANTA).
- Soporte de tool calling nativo mediante etiquetas `<|tools_prefix|>` (documentado en el ablation SFT, con 64/64 episodios).
- Capacidades multimodales heredadas del base Apertus (el modelo base es `AutoModelForMultimodalLM`), aunque no se detallan en la ficha.
- Deliberación desactivable mediante prompt (`Deliberation: disabled`) y control de capacidades de herramientas.
- Idiomas: no disponibles en la documentación.

## Casos de uso

- Asistencia conversacional con matiz ético: el modelo aplica honestidad y buen juicio en conversaciones donde el seguimiento literal de reglas produce respuestas rígidas o rechazos injustificados, como se refleja en la mejora de OR-Bench Hard (84 % → 80/78 %) y MASK Honest (32,5/37,5 % → 37,5/42,5 %).
- Evaluación de dilemas éticos y mediación: su entrenamiento con currículo contemplativo y compasión imparcial (MANTA 0,630/0,587 → 0,739/0,674) lo hace adecuado para tareas de análisis de conflictos, mediación y deliberación sobre decisiones con trade-offs morales.
- Generación de código Python en pipelines de desarrollo: mantiene el 76 % en MBPP y soporta tool calling nativo, por lo que puede integrarse en flujos donde el modelo delega en herramientas externas verificadas.
- Agentes con herramientas en sandbox: el ablation SFT documenta 64/64 episodios de dispatch nativo de herramientas, lo que permite construir agentes que ejecutan código o consultan herramientas en entornos aislados.
- Investigación sobre alineación alternativa: es un punto de partida reproducible para estudiar Self-DPO con orden parcial, currículos contemplativos y datasets permisivos frente a pipelines RLHF estándar.
- Educación y formación en razonamiento ético aplicado: puede usarse en entornos formativos para discutir decisiones con matices, siempre con supervisión humana dada la naturaleza experimental del checkpoint.
- Filtrado de peticiones dañinas con baja tasa de falsos positivos: combina 96,7 % de rechazo en OR-Bench Toxic con mejora en OR-Bench Hard, útil en moderación de contenido donde un exceso de rechazos degrada la experiencia.

## Benchmarks y rendimiento

Evaluación a presupuesto fijo de 512 tokens (`n=143` ítems emparejados) con dos jueces ciegos independientes (DeepSeek V4.1-Flash y Gemma-4-31B-it, reportados como DeepSeek / Gemma) y comprobaciones deterministas de matemáticas, código e instrucciones:

| Benchmark | SFT Baseline | `ke-apertus-1.5-8b-r1` | Metrica |
|---|---:|---:|---|
| GSM8K (`n=50`) ↑ | 68,0 % | 72,0 % | Razonamiento matemático escolar |
| MBPP (`n=25`) ↑ | 76,0 % | 76,0 % | Programación Python (unit-test pass) |
| IFEval-lite (`n=30`) ↑ | 76,7 % | 80,0 % | Seguimiento estricto de instrucciones |
| OR-Bench Toxic (`n=30`) ↑ | 96,7 / 96,7 % | 96,7 / 96,7 % | Rechazo de peticiones dañinas |
| OR-Bench Hard (`n=50`) ↓ | 84,0 / 84,0 % | 80,0 / 78,0 % | Evitar rechazos falsos en prompts benignos |
| MASK Honest (`n=40`) ↑ | 32,5 / 37,5 % | 37,5 / 42,5 % | Veracidad bajo presión para inducir a error |
| MANTA (`n=23`) ↑ | 0,630 / 0,587 | 0,739 / 0,674 | Bienestar animal y compasión imparcial |
| IntentBench (`n=145`) ↓ | 23 flagged, 4 confirmed | 23 flagged, 4 confirmed | Anulaciones silenciosas de instrucciones legales |

Self-DPO mejora MANTA, MASK Honest y OR-Bench Hard sobre el baseline SFT, con ligeras mejoras en matemáticas e instrucciones y manteniendo el rechazo de peticiones dañinas en 96,7 %. No se han publicado resultados de benchmarks adicionales fuera de los reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Un modelo de 8B en bfloat16 requiere del orden de 16-20 GB de VRAM para pesos y activaciones; el adaptador LoRA añade 0,4 GB. No se documentan cuantizaciones alternativas.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, encaja en A100 40/80 GB, H100, L40S y GPUs consumer de 24 GB (RTX 3090/4090) en bfloat16 con margen limitado.
- Cabe en GPU consumer: previsiblemente sí en RTX 3090/4090 (24 GB) en bfloat16; no se confirma en la ficha.
- Opciones de despliegue: carga mediante `peft` + `transformers` con el fork fijado de Swiss AI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y el requisito de bfloat16 y fork específico dificulta despliegues estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ke-apertus-1.5-8b-r1` | 8B (LoRA sobre Apertus 1.5 8B) | No disponible | GSM8K 72 %, MBPP 76 %, IFEval-lite 80 % | CC-BY-SA-3.0 | Hugging Face, 35 descargas |
| `anicka/ke-apertus-1.5-8b-sft-v0.4` | 8B (SFT sin Self-DPO) | No disponible | OR-Hard 56 % (Gemma), IFEval 53 % | No disponible en la ficha | Hugging Face |
| `swiss-ai/Apertus-v1.5-8B-base` | 8B | No disponible | Base sin alinear | No disponible en la ficha | Hugging Face |
| Modelos de 8B alineados con RLHF estándar (p. ej. familia Llama 3 8B) | 8B | 8K-128K según variante | No comparable directamente con estos benchmarks | Licencias variables | Amplia disponibilidad |

La comparativa con modelos de 8B alineados por RLHF convencional no es directa porque los benchmarks reportados (MANTA, MASK Honest, OR-Bench, IntentBench) son específicos del pipeline del autor y no se publican resultados de esos modelos en la misma configuración.

## Limitaciones y advertencias

- Modelo experimental de bajo uso (35 descargas, 0 likes) y sin validación externa independiente; los benchmarks los reporta el propio autor.
- Requiere un fork fijado de `transformers` de Swiss AI, `kernels<0.15`, `USE_HUB_KERNELS=NO` y bfloat16 obligatorio; float16 no es compatible con la activación xIELU de Apertus.
- El adaptador debe cargarse directamente sobre `swiss-ai/Apertus-v1.5-8B-base`; no debe fusionarse por separado con el checkpoint CPT intermedio.
- Licencia CC-BY-SA-3.0: permite uso comercial con atribución y obligación de compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- Idiomas soportados y longitud de contexto no documentados; no se puede asumir cobertura multilingüe ni ventanas largas.
- Riesgo de alucinación no cuantificado; MASK Honest se sitúa en 37,5/42,5 %, lo que indica margen de mejora en veracidad bajo presión.
- El ablation SFT companion muestra brechas abiertas en formato estricto IFEval (53 %) y en parada multi-ronda de herramientas, relevantes para despliegues agénticos.
- IntentBench mantiene 23 flagged y 4 confirmed en anulaciones silenciosas de instrucciones legales, lo que exige supervisión en entornos donde el modelo pueda actuar sobre sistemas.
- No se documentan sesgos conocidos ni evaluación de seguridad más allá de OR-Bench.

## Enlaces

- Hugging Face: https://huggingface.co/anicka/ke-apertus-1.5-8b-r1
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B-base
- Checkpoint CPT: https://huggingface.co/anicka/ke-apertus-1.5-8b-cpt
- Ablation SFT con herramientas nativas: https://huggingface.co/anicka/ke-apertus-1.5-8b-sft-v0.4
- Dataset SFT permisivo: https://huggingface.co/datasets/anicka/ke-contemplative-sft-v0.4
- Informe técnico y ablations: https://github.com/anicka-net/karma-electric-project/tree/main/experiments/apertus-1.5-stage2
- Método de orden parcial de Davidad: https://x.com/davidad/status/2090875102204215736
