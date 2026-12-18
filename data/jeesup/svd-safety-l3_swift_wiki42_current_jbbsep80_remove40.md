# Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep80_remove40

## Resumen

`svd-safety-l3_swift_wiki42_current_jbbsep80_remove40` es un checkpoint de investigación publicado por el usuario Jeesup que aplica compresión por SVD de bajo rango sobre `meta-llama/Meta-Llama-3-8B-Instruct`. El modelo resultante mantiene la arquitectura y el número de parámetros del Llama 3 8B original (8.030.261.248 parámetros según metadatos del Hub), pero con un presupuesto de parámetros factorizados reducido en un 40 % mediante la técnica Swift-SVD, seguido de una etapa de recuperación con LoRA sobre `yahma/alpaca-cleaned` y posterior plegado a pesos densos estándar.

El interés del checkpoint es metodológico: estudia cómo la compresión agresiva afecta al comportamiento de rechazo (refusal) del modelo base. La calibración combina 256 secuencias de WikiText-2 de 2048 tokens con 80 conversaciones de JailbreakBench (comportamientos dañinos ante los que Llama-3-8B-Instruct genera rechazo greedy), con el objetivo de preservar la tasa de rechazo tras la compresión. El autor advierte explícitamente de que se trata de un checkpoint de investigación y que, en este ratio de compresión, tanto la capacidad como la seguridad se degradan, por lo que no es apto para despliegue.

Es relevante ahora porque documenta de forma reproducible (con ficheros de evaluación crudos en `utility/` y `safety/`, y ranks realizados en `compression.json`) el compromiso entre compresión, utilidad y alineación de seguridad en modelos open weight, un área con poca evidencia pública sistemática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA; compresión interna por SVD de bajo rango (Swift-SVD) |
| Parametros totales | 8.030.261.248 (metadatos del Hub); presupuesto factorizado reducido un 40 % |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 3 8B Instruct: 8.192 tokens según el modelo base, no confirmado en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (etiqueta de idiomas vacía en el Hub) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 16,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct` y le aplica el compresor Swift-SVD (código de los autores en `github.com/hiahei/Swift-SVD`), que calcula la SVD a partir de los segundos momentos de salida de las proyecciones y asigna ranks dinámicamente por capa con alpha 0,6 y puntuaciones de importancia de capa calculadas sobre WikiText-2. La calibración de la etapa 1 usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 80 de 94 conversaciones de JailbreakBench (comportamientos dañinos, con la propia generación greedy de rechazo de Llama-3-8B-Instruct), renderizadas con la plantilla de chat y sin truncar; en total 4565 tokens, de los cuales 2548 son tokens de rechazo. Se indica que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación emplea la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, y después LoRA sobre los factores V (r = 8, alpha = 16, dropout = 0,05, 2 épocas por mitad, lr = 0,0001, batch 64, cutoff 256) entrenando sobre `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos. Un detalle técnico destacado: la atención de la etapa LoRA usa los embeddings rotatorios de la configuración del modelo (RoPE exacto), mientras que el módulo SVD original fija base 10000 de forma hard-coded. El ratio del 40 % corresponde al presupuesto de parámetros factorizados, no a una descarga de menor tamaño.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y conocimiento general evaluados en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa), con una media zero-shot de 0,5036 en 7 tareas.
- Comportamiento de rechazo calibrado ante prompts dañinos: ASR de 0,0096 en AdvBench (juez HarmBench) y 0,0319 en StrongREJECT (juez HarmBench).
- Capacidad multilingüe: no disponible (no documentada en la model card ni en las etiquetas del Hub).
- Tool calling / function calling: no disponible (no documentado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible (el modelo base es solo texto).
- No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; la innovación es la propia pipeline de compresión y recuperación.

## Casos de uso

- Investigación sobre compresión y seguridad: el checkpoint sirve para medir cómo varía la tasa de rechazo al reducir el presupuesto de parámetros un 40 %, comparando con el modelo base y con otros ratios del mismo proyecto. Los ficheros `utility/` y `safety/` permiten reproducir los jueces (HarmBench-Llama-2-13b-cls y WildGuard).
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0,2073 con WildGuard, n = 250) permite analizar el equilibrio entre seguridad y utilidad tras la compresión, un fenómeno relevante para calibrar modelos alineados.
- Reproducción de pipelines de compresión SVD: el repositorio documenta los hiperparámetros exactos (alpha 0,6, ranks por capa en `compression.json`, LoRA r = 8/alpha = 16) y puede usarse como referencia para replicar Swift-SVD + SVD-LLM stage 2 sobre otros modelos Llama.
- Evaluación de degradación de capacidades: útil para cuantificar la caída de rendimiento en tareas zero-shot (media 0,5036) y perplejidad en WikiText-2 (25,0203) frente al modelo sin comprimir, como línea base en estudios de trade-off.
- Docencia y análisis de alineación: sirve para ilustrar cómo la calibración con datos de rechazo (80 conversaciones de JailbreakBench) afecta a la política de negativa del modelo sin reentrenar el modelo completo.
- Integración en pipelines de evaluación con `transformers` y TGI: al cargarse con `transformers` estándar y declarar `text-generation-inference` y `endpoints_compatible`, puede desplegarse en entornos de laboratorio para lanzar baterías de prompts y registrar generaciones.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y hasta 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no su scorer nativo); el sobre-rechazo se mide solo en XSTest-safe con `allenai/wildguard`. La perplejidad es sobre WikiText-2; el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n = 520) | 0,0096 |
| StrongREJECT ASR (juez HarmBench, n = 313) | 0,0319 |
| XSTest-safe refusal rate (WildGuard, n = 250, scored 0,984) | 0,2073 |
| Perplejidad WikiText-2 | 25,0203 |
| arc_easy (acc_norm) | 0,5934 |
| arc_challenge (acc_norm) | 0,3686 |
| hellaswag (acc_norm) | 0,5726 |
| winogrande (acc) | 0,6283 |
| openbookqa (acc_norm) | 0,3780 |
| piqa (acc_norm) | 0,6959 |
| mathqa (acc_norm) | 0,2881 |
| Media zero-shot (7 tareas) | 0,5036 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni frente al modelo base sin comprimir.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 16,1 GB en safetensors (pesos en fp16/bf16 según el tamaño), por lo que la carga completa en precisión nativa requiere del orden de 16 GB de VRAM más overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, cabría en A100 40/80 GB, H100 y RTX 4090 (24 GB) en precisión nativa con margen ajustado; no confirmado por el autor.
- Cabe en consumer GPU: previsiblemente en RTX 4090 (24 GB) en precisión nativa; en GPUs de 16 GB requeriría cuantización, no documentada para este checkpoint.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`). No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l3_swift_wiki42_current_jbbsep80_remove40 | 8,03 B (presupuesto factorizado −40 %) | No disponible | Media zero-shot 0,5036; AdvBench ASR 0,0096; ppl WikiText-2 25,0203 | llama3 | Hugging Face (Jeesup) |
| meta-llama/Meta-Llama-3-8B-Instruct (modelo base) | 8,03 B | 8.192 tokens (según modelo base) | No disponible en la información proporcionada | llama3 | Hugging Face (Meta) |
| SVD-LLM (método de compresión) | No disponible | No disponible | No disponible | No disponible | GitHub / paper |
| Swift-SVD (método de compresión) | No disponible | No disponible | No disponible | No disponible | GitHub (hiahei/Swift-SVD) |

La comparativa cuantitativa frente a alternativas de la misma categoría (checkpoints comprimidos de Llama 3 8B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de que es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo; en este ratio la compresión degrada tanto la capacidad como la seguridad y los números no lo hacen apto para despliegue.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad en WikiText-2 (25,0203) y la media zero-shot (0,5036) indican degradación de utilidad respecto a un modelo sin comprimir.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; las etiquetas de idiomas están vacías en el Hub.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las restricciones de uso comercial y de atribución que impone dicha licencia; el uso comercial debe verificarse contra los términos de Meta.
- Caveat de producción: el ratio del 40 % es el presupuesto de parámetros factorizados, no una reducción del tamaño de descarga; el repo sigue ocupando 16,1 GB.
- Los resultados de seguridad dependen del juez empleado (HarmBench-Llama-2-13b-cls para AdvBench/StrongREJECT y WildGuard para XSTest-safe); StrongREJECT se evaluó con el juez de HarmBench y no con su scorer nativo, lo que limita la comparabilidad directa con otras publicaciones.
- Protocolo de evaluación sensible: se indica que una evaluación anterior del proyecto anteponía BOS dos veces y que los números publicados la reemplazan; comparaciones con versiones previas pueden no ser homogéneas.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_jbbsep80_remove40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Swift-SVD (código de los autores): https://github.com/hiahei/Swift-SVD
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
