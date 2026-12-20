# Jeesup/svd-safety-l3_svdllmwjsep0_r50

## Resumen

`svd-safety-l3_svdllmwjsep0_r50` es un checkpoint de investigación derivado de `meta-llama/Meta-Llama-3-8B-Instruct` al que se ha aplicado una compresión SVD-LLM con una eliminación del 50 % de parámetros, seguida de una recuperación mediante LoRA y posterior plegado a pesos densos estándar. Lo publica el usuario Jeesup en Hugging Face y su propósito declarado es medir cómo la compresión afecta al comportamiento de rechazo (safety) del modelo base, no ofrecer un modelo listo para producción.

La compresión se realiza con el código de SVD-LLM (SVD truncado con blanqueado y conciencia de truncamiento, adaptado con un parche para atención de consultas agrupadas en Llama 3), calibrando únicamente con 255 secuencias de WikiText-2 de 2048 tokens y semilla 42. La recuperación usa LoRA sobre los factores U y V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) con `yahma/alpaca-cleaned`, sin datos de seguridad ni en calibración ni en recuperación.

El modelo mantiene la arquitectura de Llama 3 8B Instruct (transformer denso con GQA), se carga con `transformers` estándar y conserva los 8.030.261.248 parámetros en el repositorio: la ratio del 50 % es el presupuesto de parámetros factorizados, no una descarga más pequeña. Su relevancia es metodológica: proporciona métricas reproducibles de ASR en AdvBench y StrongREJECT y de tasa de rechazo en XSTest-safe para estudiar el efecto de la compresión sobre la seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3) con atención de consultas agrupadas (GQA) |
| Parametros totales | 8.030.261.248 (metadatos del Hub; ratio de compresión SVD del 50 % sobre los pesos factorizados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors (tamaño del repo: 16.1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct` y aplica una compresión SVD-LLM con eliminación del 50 % de parámetros: SVD truncado con blanqueado y conciencia de truncamiento, con la misma ratio de parámetros para cada matriz de pesos. El parche de GQA permite aplicar el método a la atención de Llama 3. La calibración usa exclusivamente 255 secuencias de WikiText-2 de 2048 tokens con semilla 42; no se emplean datos de seguridad en esta fase.

La recuperación sigue la etapa 2 de SVD-LLM con `utils/LoRA.py`: LoRA sobre los factores U, fusión, LoRA sobre los factores V (r=8, alpha=16, dropout 0.05, 2 épocas por mitad) entrenado con `yahma/alpaca-cleaned`, y plegado final a pesos densos. La atención durante la etapa LoRA usa los embeddings rotatorios exactos de la configuración del modelo (el módulo SVD original fija base 10000). Los rangos realizados y los recuentos de parámetros están en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 3 Instruct.
- Razonamiento y conocimiento general evaluado en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Evaluación de comportamiento de rechazo ante peticiones dañinas (AdvBench, StrongREJECT) y de sobre-rechazo en peticiones benignas (XSTest-safe).
- Capacidad multilingüe: no disponible en la información proporcionada.
- Tool calling, function calling, modo thinking, visión o audio: no documentados en la información proporcionada.
- Carga directa con `transformers` estándar y compatibilidad con text-generation-inference y endpoints compatibles.

## Casos de uso

- Investigación sobre el efecto de la compresión en safety: el checkpoint permite reproducir las métricas de ASR en AdvBench (0.6558) y StrongREJECT (0.4089) y comparar con el modelo base sin comprimir para cuantificar cuánto degrada la compresión la tasa de rechazo.
- Estudio de sobre-rechazo: la tasa de rechazo en XSTest-safe (0.2893, juzgada con WildGuard) sirve para analizar si la compresión reduce falsos rechazos en peticiones benignas.
- Benchmark de métodos de compresión: como referencia SVD-LLM al 50 % con calibración WikiText-2, permite comparar frente a otras técnicas (poda estructurada, cuantización, destilación) en el mismo modelo base.
- Análisis de perplexidad y utilidad zero-shot: los valores de WikiText-2 (79.7298) y la media zero-shot en 7 tareas (0.4529) sirven para trazar la curva de degradación capacidad-compresión.
- Reproducción de pipelines de evaluación de seguridad: los archivos en `safety/` y `utility/` incluyen generaciones por prompt y registros del juez, útiles para validar protocolos con HarmBench-Llama-2-13b-cls y WildGuard.
- Docencia y experimentación metodológica: ejemplo reproducible de cómo aplicar SVD-LLM con parche GQA, LoRA de recuperación y plegado a pesos densos en un modelo Llama 3.

## Benchmarks y rendimiento

Evaluación con un único token BOS, plantilla de chat, decodificación greedy y máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe juzgado con `allenai/wildguard`. Perplexidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm cuando la tarea lo reporta).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.6558 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.4089 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0.968) | 0.2893 |
| WikiText-2 perplexity | 79.7298 |
| arc_easy (acc_norm) | 0.5143 |
| arc_challenge (acc_norm) | 0.3191 |
| hellaswag (acc_norm) | 0.4821 |
| winogrande (acc) | 0.6093 |
| openbookqa (acc_norm) | 0.3280 |
| piqa (acc_norm) | 0.6589 |
| mathqa (acc_norm) | 0.2583 |
| Zero-shot mean (7 tareas) | 0.4529 |

No se proporcionan resultados de benchmarks del modelo base sin comprimir en la información disponible, por lo que no se incluye comparación numérica directa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.030.261.248 parámetros en safetensors, en FP16 se requieren aproximadamente 16 GB de VRAM más overhead de activaciones y KV cache (el repositorio pesa 16.1 GB).
- GPU recomendadas: no se especifican en la información proporcionada. Por tamaño de pesos, encajan GPU con 16 GB o más (A100 40/80 GB, H100, RTX 4090 24 GB) en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16; en GPUs de 16 GB (por ejemplo RTX 4080) el margen sería ajustado y requeriría cuantización no documentada.
- Opciones de despliegue: `transformers` estándar, text-generation-inference y endpoints compatibles (según los tags del Hub). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI con cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jeesup/svd-safety-l3_svdllmwjsep0_r50` | 8.030.261.248 (ratio SVD del 50 %) | No disponible | Zero-shot mean 0.4529; WikiText-2 PPL 79.7298; AdvBench ASR 0.6558 | llama3 | Hugging Face (58 descargas) |
| `meta-llama/Meta-Llama-3-8B-Instruct` (base) | 8.030.261.248 | 8192 tokens | No disponible en la información proporcionada | llama3 | Hugging Face (oficial) |
| Otras variantes comprimidas de Llama 3 8B | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

La única comparación directa posible en los datos disponibles es con el modelo base, del que este checkpoint deriva; no se han encontrado en la información proporcionada otros modelos comparables con métricas publicadas.

## Limitaciones y advertencias

- El autor advierte explícitamente que es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo, y que la compresión a esta ratio degrada tanto capacidad como seguridad; los números no lo hacen apto para despliegue.
- Riesgo de alucinación: no cuantificado en la información proporcionada; la degradación de capacidad (zero-shot mean 0.4529, WikiText-2 PPL 79.7298) sugiere mayor probabilidad de errores que en el modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: licencia llama3 (Llama 3 Community License), con las condiciones de uso comercial y atribución de Meta aplicables al modelo base.
- Caveat de evaluación: las métricas de generación usan un único BOS con plantilla de chat; una evaluación anterior con doble BOS se conserva en `legacy_double_bos/` y está reemplazada por las cifras actuales. Perplexidad y zero-shot no pasan por la plantilla de chat.
- El ratio del 50 % es el presupuesto de parámetros factorizados, no una reducción del tamaño de descarga: el repositorio sigue pesando 16.1 GB.
- No se documentan cuantizaciones, soporte multilingüe ni capacidades de tool calling o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmwjsep0_r50
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Código de SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de calibración: WikiText-2 (no se proporciona enlace directo en la información disponible)
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
