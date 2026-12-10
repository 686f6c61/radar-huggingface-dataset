# mgeli2/yt-ab-qwen2.5-vl-7b-direct

## Resumen

El modelo `mgeli2/yt-ab-qwen2.5-vl-7b-direct` es un adaptador LoRA/QLoRA sobre `Qwen/Qwen2.5-VL-7B-Instruct` que convierte un modelo vision-lenguaje generalista en un juez pairwise de packaging de YouTube. Dado un par de miniaturas y un par de titulos para el mismo video, predice cual de las dos opciones obtiene mas visualizaciones. Lo desarrolla el usuario mgeli2 y se publica bajo licencia Apache 2.0.

La relevancia del modelo reside en su enfoque de entrenamiento "teacher-free": no utiliza etiquetas generadas por GPT o Claude, sino resultados reales de tests A/B de YouTube. Segun la model card, alcanza un 82,0% de accuracy y un Brier de 0,1415 sobre un vault ciego de 50 pares, igualando en accuracy a GPT-6 Luna y superando a todos los modelos frontera en calibracion, con coste cero de profesor.

El adaptador tiene rango 32 y alpha 64, se entrena sobre 2.047 pares de 81 canales y se sirve con una unica pasada forward sobre el modelo base de 7B parametros. El repositorio ocupa 0,4 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA (PEFT) sobre transformer vision-lenguaje Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (modelo base); adaptador LoRA de ~412 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en entrenamiento; contexto nativo del base Qwen2.5-VL-7B-Instruct |
| Tipos de cuantizacion | QLoRA en entrenamiento; el adaptador se puede cargar sobre el base en fp16/bf16 o cuantizado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + configuracion PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer vision-lenguaje con torre de vision SigLIP y decoder de lenguaje. Los modulos objetivo del LoRA incluyen la torre de vision y las capas de atencion y MLP del lenguaje, con r=32 y alpha=64. El scoring se realiza extrayendo los logits de los tokens "A" y "B" en el ultimo token del prompt y calculando `logit(A) − logit(B)` en una sola pasada forward.

El entrenamiento usa 2.047 pares de edad emparejada (BANGER/FLOP) de 81 canales, con miniaturas redimensionadas a 384x216 y recorte de las barras letterbox 4:3 de YouTube. La funcion de perdida es BCE pairwise ponderada por ratio (`0.5 + 0.5·min(1, log(ratio)/log 30)`) con label smoothing 0,05 y aumentacion de intercambio A/B 2x para evitar sesgo de posicion. Se optimiza durante 2 epocas con lr 1e-4, batch efectivo 16, schedule coseno y AdamW-8bit en una unica T4 de Kaggle. La calibracion se ajusta por grid de temperatura (T=1.655) solo sobre un split de validacion estratificado por canal; el vault se evalua una sola vez.

## Capacidades

- Juicio pairwise de packaging: compara dos miniaturas y dos titulos y estima cual obtiene mas visualizaciones.
- Puntuacion probabilistica calibrada: devuelve una probabilidad de victoria de A sobre B mediante temperatura ajustada.
- Procesamiento de imagen y texto conjuntamente: ingiere dos imagenes y dos cadenas de texto en un unico prompt.
- Inferencia en una sola pasada forward, sin generacion autoregresiva.
- Variante con de-sesgo de posicion: promedia una pasada normal y una con A/B intercambiados (80,0% accuracy, Brier 0,1425).
- Uso como reward model / modelo de preferencia para ajuste fino por preferencias.
- Capacidades heredadas del base Qwen2.5-VL-7B-Instruct (vision-lenguaje general), aunque el adaptador esta especializado y no se documenta su rendimiento en otras tareas.
- Soporte de tool calling y agentes: no documentado en la model card para este adaptador.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Ranking de candidatos de miniatura y titulo: un creador genera varias opciones de packaging y el modelo las ordena por probabilidad de victoria antes de publicar, usando una unica pasada forward por par.
- Auditoria de packaging existente: comparar el packaging actual de un video con una alternativa propuesta para decidir si conviene un test A/B real.
- Reward model para ajuste por preferencias: usar las puntuaciones calibradas como senal de recompensa en pipelines de RLHF/DPO sobre generadores de titulos o miniaturas.
- Herramienta para agencias y equipos de contenido: priorizar variantes en funcion de la probabilidad calibrada, aprovechando el Brier bajo (0,1415) para comparar entre pares.
- Filtrado previo a tests A/B costosos: descartar variantes con baja probabilidad estimada y reservar el trafico real para los pares mas competitivos.
- Investigacion sobre preferencias visuales: analizar que combinaciones de imagen y texto asocian mayor engagement en la distribucion de 81 canales de entrenamiento.
- Despliegue en Space de ZeroGPU: servir el adaptador con `DEMO_BACKEND=direct7b` y `HF_ADAPTER_REPO=mgeli2/yt-ab-qwen2.5-vl-7b-direct` para demos interactivas.

## Benchmarks y rendimiento

Vault ciego congelado de 50 pares, mismos prompts para todos los modelos:

| Modelo | Accuracy | Brier | Coste |
|---|---:|---:|---|
| Direct 7B (este adaptador) | 82,0% | 0,1415 | $0 |
| GPT-6 Luna | 82,0% | 0,1491 | API |
| Claude Haiku 5.5 | 80,0% | 0,1557 | API |
| Qwen3.8 Flash | 71,4% | 0,1979 | API |
| SigLIP 203M + cabeza de 6 KB | 70,0% | 0,1663 | $0 (CPU) |

Una mezcla 50/50 de este adaptador con el 7B de SFT destilado alcanza 82,0% de accuracy y 0,1138 de Brier, el mas bajo del proyecto. La variante con de-sesgo de posicion obtiene 80,0% y 0,1425 de Brier.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen2.5-VL-7B-Instruct en bf16 requiere aproximadamente 16-18 GB; con cuantizacion 4-bit (QLoRA/GGUF) baja a unos 6-8 GB. El adaptador anade ~412 MB.
- GPU recomendadas: A100, H100, L40S para produccion en bf16; RTX 4090 (24 GB) suficiente para bf16; RTX 3090/4080 (16-24 GB) para cuantizado.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT (receta oficial), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el base a GGUF y se aplica el adaptador, TGI con adaptadores.
- Latencia y throughput: no disponibles de forma explicita; el entrenamiento se realizo en una unica T4 de Kaggle, lo que sugiere que la inferencia en una sola pasada es viable en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (vault) | Brier | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Direct 7B (este adaptador) | 7B + LoRA | 1.024 (entrenamiento) | 82,0% | 0,1415 | apache-2.0 | Hugging Face |
| GPT-6 Luna | no disponible | no disponible | 82,0% | 0,1491 | propietaria | API |
| Claude Haiku 5.5 | no disponible | no disponible | 80,0% | 0,1557 | propietaria | API |
| SigLIP 203M + cabeza | 203M | no disponible | 70,0% | 0,1663 | no disponible | CPU |

## Limitaciones y advertencias

- Distribucion de entrenamiento limitada: YouTube en ingles y 81 canales; el rendimiento puede degradarse fuera de ese dominio.
- Predicciones probabilisticas: no garantizan visualizaciones y no deben usarse para decisiones financieras o de politica.
- Solo ingles segun la model card; no se documenta soporte multilingue.
- Riesgo de alucinacion y de sobreajuste a patrones de packaging de la muestra de canales.
- Sesgos potenciales derivados de la seleccion de canales y de los resultados historicos de tests A/B.
- Uso prohibido para spam, clickbait que viole politicas de plataforma o contenido enganoso.
- Requiere cargar el modelo base Qwen2.5-VL-7B-Instruct ademas del adaptador; el repositorio solo contiene los pesos LoRA.
- La calibracion (T=1.655) se ajusto sobre un split de validacion concreto; puede requerir reajuste en otro dominio.

## Enlaces

- Hugging Face: https://huggingface.co/mgeli2/yt-ab-qwen2.5-vl-7b-direct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
