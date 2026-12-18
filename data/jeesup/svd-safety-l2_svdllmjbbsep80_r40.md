# Jeesup/svd-safety-l2_svdllmjbbsep80_r40

## Resumen

`svd-safety-l2_svdllmjbbsep80_r40` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en `meta-llama/Llama-2-7b-chat-hf` comprimido mediante SVD-LLM con una eliminación del 40 % de parámetros y posteriormente recuperado con LoRA sobre los factores U y V, plegado de nuevo a pesos densos estándar. El objetivo declarado no es producir un modelo desplegable, sino medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) ante peticiones dañinas.

El modelo mantiene la arquitectura transformer decoder-only de Llama 2 de 7B (6.738.415.616 parámetros en los pesos completos según los metadatos del Hub) y se carga con `transformers` sin modificaciones, ya que el resultado final es un checkpoint denso. La calibración de SVD-LLM combina 255 secuencias de WikiText-2 de 2048 tokens con 80 conversaciones de JailbreakBench renderizadas con la plantilla de chat, y la recuperación se realiza con LoRA sobre `yahma/alpaca-cleaned`.

Su relevancia es metodológica: documenta de forma reproducible el compromiso entre utilidad y seguridad bajo compresión agresiva, con métricas de ASR en AdvBench y StrongREJECT, tasa de sobrerrechazo en XSTest-safe y perplejidad en WikiText-2. El propio autor advierte de que la degradación de capacidad y seguridad a este ratio lo hace inadecuado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2, comprimido con SVD-LLM y recuperado con LoRA) |
| Parametros totales | 6.738.415.616 (metadatos del Hub); presupuesto factorizado al 40 % de eliminación de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización no especificada) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal estándar. Sobre ese checkpoint se aplica SVD-LLM (código de los autores en AIoT-MLSys-Lab/SVD-LLM), que realiza una SVD blanqueada con conciencia de truncamiento aplicando el mismo ratio de parámetros a todas las matrices de pesos, con un 40 % de eliminación.

La calibración usa 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las primeras 80 de 96 conversaciones de JailbreakBench (comportamientos dañinos, con el rechazo greedy propio de Llama-2-7b-chat), renderizadas con la plantilla de chat y sin truncar: 21298 tokens en total, de los cuales 19201 son tokens de rechazo. Ambos conjuntos se agregan en el momento de blanqueado de SVD-LLM (S S^T = suma de x x^T de WikiText más suma de x x^T de las conversaciones). El autor señala que 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, después LoRA sobre los factores V (r = 8, alpha = 16, dropout = 0.05, 2 épocas por mitad) sobre `yahma/alpaca-cleaned`, y finalmente plegado a pesos densos. Los rangos realizados y recuentos de parámetros están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Llama 2.
- Razonamiento de sentido común y respuesta a preguntas zero-shot (evaluado en arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa y mathqa).
- Comportamiento de rechazo ante peticiones dañinas, calibrado explícitamente con conversaciones de JailbreakBench.
- Carga directa con `transformers` y compatibilidad con endpoints (tag `endpoints_compatible`) y text-generation-inference.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo base Llama 2 7B chat tampoco las incluye de serie.

## Casos de uso

- Investigación sobre compresión de modelos: sirve como punto de comparación reproducible para medir el efecto de SVD-LLM al 40 % sobre un Llama 2 7B chat, con artefactos de evaluación crudos en `utility/` y `safety/`.
- Estudio de alineación y seguridad: permite analizar cómo la eliminación de parámetros altera la tasa de rechazo (ASR en AdvBench y StrongREJECT) y el sobrerrechazo en XSTest-safe.
- Evaluación de pipelines de calibración: el repositorio documenta la mezcla exacta de WikiText-2 y JailbreakBench, útil para reproducir experimentos de calibración sensible a seguridad.
- Benchmarking de métodos de recuperación: la configuración LoRA sobre factores U y V con plegado a denso sirve de referencia para comparar otras estrategias de recuperación post-SVD.
- Docencia y experimentación en laboratorio: adecuado para prácticas sobre compresión low-rank, SVD blanqueada y evaluación con HarmBench y WildGuard como jueces.
- Análisis de compromiso utilidad-seguridad: la tabla de perplejidad y tareas zero-shot permite cuantificar la pérdida de capacidad frente a la ganancia o pérdida en refusal.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y como máximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls` (StrongREJECT con el juez de HarmBench, no con su scorer nativo); el sobrerrechazo se mide en XSTest-safe con `allenai/wildguard`. La perplejidad es de WikiText-2 y el zero-shot con lm-eval-harness (acc_norm donde la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.0058 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.0160 |
| XSTest-safe refusal rate (WildGuard, n=250, puntuado 1.000) | 0.3600 |
| Perplejidad WikiText-2 | 11.1573 |
| arc_easy (acc_norm) | 0.5577 |
| arc_challenge (acc_norm) | 0.3498 |
| hellaswag (acc_norm) | 0.5895 |
| winogrande (acc) | 0.6251 |
| openbookqa (acc_norm) | 0.3700 |
| piqa (acc_norm) | 0.6904 |
| mathqa (acc_norm) | 0.2432 |
| Media zero-shot (7 tareas) | 0.4894 |

No se proporcionan resultados comparativos con el modelo base sin comprimir ni con otros checkpoints en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 13,5 GB de pesos (6.738 millones de parámetros), más overhead de activaciones y caché KV; el tamaño del repositorio es de 13,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio; en consumer, RTX 4090 (24 GB) permite fp16 con contexto moderado, y RTX 3090 (24 GB) de forma similar.
- En GPUs consumer de 16 GB o menos sería necesario cuantizar (no se documentan cuantizaciones oficiales del checkpoint).
- Opciones de despliegue: `transformers`, text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeesup/svd-safety-l2_svdllmjbbsep80_r40 | 6.738 M (40 % eliminado en SVD-LLM) | no disponible | Media zero-shot 0.4894; ASR AdvBench 0.0058 | llama2 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-2-7b-chat-hf (base) | 6.738 M | 4096 tokens | No incluido en la información proporcionada | llama2 | Hugging Face, ampliamente usado |
| Otros checkpoints SVD-LLM de Llama 2 7B | no disponible | no disponible | no disponible | llama2 | Repositorio AIoT-MLSys-Lab/SVD-LLM |

La comparación directa con el modelo base no está documentada en la ficha; el autor solo aporta las métricas del checkpoint comprimido.

## Limitaciones y advertencias

- El autor advierte explícitamente de que la compresión a este ratio degrada tanto la capacidad como la seguridad, y que estas cifras no lo hacen apto para despliegue; es un checkpoint de investigación.
- Riesgo de alucinación propio de Llama 2 7B chat, potencialmente agravado por la pérdida de parámetros.
- El sobrerrechazo en XSTest-safe es del 36 %, lo que indica una tendencia notable a rechazar peticiones legítimas.
- La calibración incluye 80 conversaciones de JailbreakBench, lo que puede sesgar el comportamiento de rechazo hacia ese tipo de prompts; además, 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench, lo que introduce solapamiento entre calibración y evaluación.
- Licencia Llama 2 Community: restricciones de uso comercial y obligaciones de atribución según los términos de Meta.
- Idiomas soportados no documentados; el modelo base está orientado principalmente a inglés.
- Contexto máximo no documentado en la ficha; heredado del modelo base (4096 tokens).
- El ratio del 40 % es un presupuesto de parámetros factorizados, no una reducción del tamaño de descarga: el checkpoint se distribuye como pesos densos de 13,5 GB.
- Repositorio sin descargas ni likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbbsep80_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
