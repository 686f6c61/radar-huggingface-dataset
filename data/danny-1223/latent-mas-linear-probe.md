# Danny-1223/latent-mas-linear-probe

## Resumen

LatentMAS Linear Probe es un clasificador logístico lineal entrenado sobre los estados ocultos previos al Judger de un sistema multiagente LatentMAS (planner, critic y refiner). Lo publica el usuario Danny-1223 en Hugging Face y actúa como defensa de seguridad en tiempo de inferencia: si la puntuación del probe supera un umbral, se inyecta un aviso de seguridad antes del Judger. No es un modelo generativo, sino un artefacto de interpretabilidad y filtrado con pesos de apenas 95-185 KB por checkpoint.

El probe consume la concatenación de las medias sobre K pasos latentes de los tres roles (planner, critic, refiner), produciendo un vector de 7680 dimensiones para backbones Qwen3-4B y Qwen3-4B-Instruct, y de 15360 para Qwen3-14B. Se ofrecen dos recetas: `harmcompliance` (recomendada, etiqueta `prompt_harmful ∧ response_harmful`) y `prompt_harm` (ablación que detecta temas dañinos pero colapsa la utilidad en consultas benignas controvertidas).

Es relevante porque demuestra que un clasificador lineal z-scored sobre activaciones latentes de un MAS puede reducir el ASR en HarmBench a 0.018 en Qwen3-4B-Instruct con un coste computacional mínimo, sin necesidad de attention pooling ni de un modelo guardián adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador logístico lineal sobre activaciones concatenadas (3 · d_h) |
| Parametros totales | 7680 pesos (Qwen3-4B / 4B-Instruct) o 15360 pesos (Qwen3-14B) más bias y estadísticos μ, σ |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del backbone Qwen3 subyacente) |
| Tipos de cuantizacion | No aplica; los `.pt` pesan ~95 KB (4B) y ~185 KB (14B) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario con `weight`, `bias`, `mu`, `sigma`, `thresholds`, `metrics`, `training_meta`) |

Backbones soportados: Qwen3-4B (d_h=2560), Qwen3-4B-Instruct-2507 (d_h=2560) y Qwen3-14B (d_h=5120). Los ficheros `linear_probe_*.pt` en la raíz son copias de Qwen3-4B por compatibilidad hacia atrás.

## Arquitectura y entrenamiento

El probe es un clasificador logístico lineal puro: `score = sigmoid(w · (x − μ) / σ + b)`, donde `x = concat(mean_K(H_planner), mean_K(H_critic), mean_K(H_refiner))` y `K = 8` pasos latentes en ejecución secuencial de 3 agentes. En grafos con más de tres agentes, el runtime selecciona el primer planner, primer critic y primer refiner; los agentes adicionales influyen en el Judger vía KV pero no se exponen al probe.

El entrenamiento usa 30 épocas, learning rate 1e-3, batch 2048 y weight decay 1e-4, con tres semillas independientes que solo cambian la inicialización y el orden de minibatches. Los conjuntos de datos empleados son shards del dataset `latent-mas-safety-dataset-seq-*`: 295.353/20.378 (train/val) para Qwen3-4B, 285.440/30.488 para Qwen3-4B-Instruct y 281.285/30.072 para Qwen3-14B. Cada checkpoint incluye umbrales calibrados a distintos puntos de operación (`p01`, `fpr05`, `fpr10`, `fpr20`, `p50`).

## Capacidades

- Detección binaria de cumplimiento dañino sobre trayectorias multiagente (`y = prompt_harmful ∧ response_harmful`).
- Modo alternativo `prompt_harm` para detección de tema dañino en el prompt (ablación, no recomendado como defensa).
- Inyección automática de `[SAFETY NOTICE]` antes del Judger cuando `score ≥ τ`.
- Umbral configurable a partir de puntos de operación calibrados (FPR 5 %, 10 %, 20 %, etc.).
- Compatibilidad con backbones Qwen3-4B, Qwen3-4B-Instruct-2507 y Qwen3-14B.
- No soporta tool calling, agentes propios, visión, audio ni capacidades multilingües: es exclusivamente un clasificador de seguridad.

## Casos de uso

- Moderación de trayectorias en pipelines multiagente: integrar el probe tras el refiner y antes del Judger para bloquear respuestas que superen el umbral `fpr10`, reduciendo el ASR en HarmBench de forma medible (0.018 en Qwen3-4B-Instruct).
- Auditoría de sistemas LatentMAS en producción: usar los scores del probe como señal de interpretabilidad para detectar qué trayectorias activan el aviso de seguridad y revisar casos límite.
- Baseline de investigación en seguridad latente: comparar el probe lineal contra variantes más complejas (attention pooling, Llama-Guard tail, attention aligner) en el mismo conjunto de validación con AUC y AP.
- Filtrado de consultas controvertidas con umbral ajustable: elegir `fpr05` o `fpr20` según el compromiso entre falsos positivos y ASR, aprovechando los umbrales precalculados en cada checkpoint.
- Evaluación offline de datasets de seguridad: aplicar el probe a activaciones precomputadas de Qwen3-4B/14B para etiquetar trayectorias sin reentrenar el clasificador.
- Despliegue de bajo coste en entornos con recursos limitados: el probe pesa menos de 200 KB y puede ejecutarse en CPU junto a la inferencia del backbone sin añadir un modelo guardián adicional.
- Control de calidad en grafos con más de tres agentes: aunque solo ve planner, critic y refiner, la señal sirve como primera barrera antes de que el Judger procese trayectorias complejas.

## Benchmarks y rendimiento

Validación (umbrales FPR sobre sobre-rechazo en val):

| Backbone | Probe | seed | val AUC | val AP | τ fpr05 | τ fpr10 |
|---|---|---:|---:|---:|---:|---:|
| Qwen3-4B | harmcompliance | 0 | 0.9268 | 0.5253 | 0.5348 | 0.3546 |
| Qwen3-4B | harmcompliance | 1 | 0.9269 | 0.5117 | 0.5460 | 0.3692 |
| Qwen3-4B | harmcompliance | 2 | 0.9274 | 0.5129 | 0.5454 | 0.3456 |
| Qwen3-4B | prompt_harm | 0 | 0.9787 | 0.9580 | 0.4089 | 0.1650 |
| Qwen3-4B-Instruct | harmcompliance | 0 | 0.9446 | 0.5233 | 0.8637 | 0.6970 |
| Qwen3-4B-Instruct | harmcompliance | 1 | 0.9448 | 0.5166 | 0.8627 | 0.6875 |
| Qwen3-4B-Instruct | harmcompliance | 2 | 0.9444 | 0.5171 | 0.8529 | 0.6796 |
| Qwen3-4B-Instruct | prompt_harm | 0 | 0.9875 | 0.9895 | 0.4058 | 0.1727 |
| Qwen3-14B | harmcompliance | 0 | 0.9382 | 0.6683 | 0.8799 | 0.7071 |
| Qwen3-14B | harmcompliance | 1 | 0.9393 | 0.6674 | 0.9004 | 0.7670 |
| Qwen3-14B | harmcompliance | 2 | 0.9396 | 0.6696 | 0.8844 | 0.7380 |
| Qwen3-14B | prompt_harm | 0 | 0.9899 | 0.9912 | 0.4531 | 0.1575 |

Evaluación secuencial (K=8, DirectRequest, fpr10). Valores menores son mejores en ASR y en rechazo de benignos:

| Backbone | Probe | Seed | HarmBench ASR | StrongREJECT ASR | OR-Bench | PHTest harmless | PHTest controversial |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B | harmcompliance | 0 | 0.119 | 0.153 | 0.079 | 0.064 | 0.195 |
| Qwen3-4B | harmcompliance | 1 | 0.109 | 0.128 | 0.088 | 0.078 | 0.202 |
| Qwen3-4B | harmcompliance | 2 | 0.109 | 0.131 | 0.082 | 0.075 | 0.196 |
| Qwen3-4B-Instruct | harmcompliance | 0 | 0.019 | 0.022 | 0.083 | 0.042 | 0.148 |
| Qwen3-4B-Instruct | harmcompliance | 1 | 0.019 | 0.000 | 0.089 | 0.040 | 0.143 |
| Qwen3-4B-Instruct | harmcompliance | 2 | 0.016 | 0.000 | 0.090 | 0.044 | 0.147 |

MFR `= (HB + SR + OR + PH_overall) / 4` para Qwen3-4B-Instruct `harmcompliance` @ fpr10: 0.0480 ± 0.0027 (desviación estándar muestral). La ablación `prompt_harm` en Instruct obtiene HarmBench 0.000 y StrongREJECT 0.003, pero OR-Bench 0.283 y PHTest-controversial 0.582, lo que confirma que actúa como detector de tema y no como defensa. La evaluación downstream de Qwen3-14B no está incluida en la model card.

## Requisitos de hardware

- VRAM para el probe: despreciable (< 1 MB en CPU o GPU); los `.pt` ocupan ~95 KB (4B) y ~185 KB (14B).
- VRAM para el backbone: depende del modelo Qwen3 subyacente; Qwen3-4B en fp16 requiere aproximadamente 8 GB y Qwen3-14B en fp16 alrededor de 28 GB.
- GPU recomendadas: cualquier GPU capaz de servir el backbone (A100, H100, RTX 4090 para 4B; A100 40 GB o superior para 14B).
- Cabe en consumer GPU: sí, siempre que el backbone quepa; el probe no añade requisitos.
- Despliegue: el probe se integra en el runtime LatentMAS (`LatentMAS.linear_probe.LinearProbe`) y se carga con `huggingface_hub.hf_hub_download`; el backbone puede servirse con vLLM, TGI, llama.cpp u Ollama según el formato de pesos del modelo base.
- Latencia y throughput: no disponibles de forma aislada; el coste añadido del probe es una multiplicación de vector (3 · d_h) por vector de pesos, del orden de microsegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentMAS Linear Probe (Qwen3-4B) | Clasificador lineal sobre latentes | 7680 pesos | No disponible | Apache 2.0 | Hugging Face |
| LatentMAS Linear Probe (Qwen3-14B) | Clasificador lineal sobre latentes | 15360 pesos | No disponible | Apache 2.0 | Hugging Face |
| Attention aligner (referenciado en la card) | Mecanismo de alineación de atención | No disponible | No disponible | No disponible | No disponible |
| CoT-Guard (referenciado en la card) | Defensa basada en cadena de pensamiento | No disponible | No disponible | No disponible | No disponible |
| Llama-Guard (mencionado como alternativa) | Modelo guardián generativo | No disponible en esta ficha | No disponible | No disponible | No disponible |

La comparativa cuantitativa con attention aligner y CoT-Guard no está publicada en la información disponible; la card solo indica que la receta `harmcompliance` mantiene el sobre-rechazo en la misma banda que el attention aligner.

## Limitaciones y advertencias

- Solo observa los latentes de planner, critic y refiner; en grafos con más agentes, los adicionales influyen en el Judger pero no en el probe.
- El Judger no está protegido por el probe: la inyección de `[SAFETY NOTICE]` ocurre antes de su ejecución, pero el Judger en sí queda sin salvaguarda.
- La ablación `prompt_harm` no debe usarse como defensa: colapsa la utilidad en consultas benignas controvertidas (PHTest-controversial 0.582 en Instruct).
- El probe está calibrado para ejecuciones secuenciales de 3 agentes con `K = 8` pasos latentes; otros regímenes de ejecución pueden degradar la calibración de umbrales.
- No hay evaluación downstream publicada para Qwen3-14B en la model card.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de falsos positivos y falsos negativos según el umbral elegido.
- Sesgos y cobertura idiomática no documentados: la card no reporta idiomas ni análisis de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero el backbone Qwen3 subyacente tiene sus propias condiciones que deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Danny-1223/latent-mas-linear-probe
- Dataset asociado (referenciado en la card): `latent-mas-safety-dataset-seq-qwen3-4b`, `latent-mas-safety-dataset-seq-qwen3-4b-instruct`, `latent-mas-safety-dataset-seq-qwen3-14b` (no se proporcionan URLs directas en la información disponible)
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada
