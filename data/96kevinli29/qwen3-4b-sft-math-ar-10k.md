# 96kevinli29/Qwen3-4B-SFT-Math-ar-10k

## Resumen

Qwen3-4B-SFT-Math-ar-10k es un ajuste fino supervisado (SFT) de Qwen3-4B, el modelo denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba. Lo desarrolla un equipo academico encabezado por Hongyang Li (Universidad de Luxemburgo, segun la afiliacion del paper asociado) y se publica como checkpoint de control dentro del estudio "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104, aceptado en AAAI 2027). El modelo parte de Qwen3-4B y se entrena con 9.347 soluciones matematicas de cadena de pensamiento larga escritas en arabe, traducidas automaticamente desde las trazas en ingles del dataset OpenR1-Math.

El objetivo no es producir un modelo de proposito general, sino aislar el efecto del idioma en el post-entrenamiento: comparar un modelo entrenado solo en arabe con otro entrenado simultaneamente en seis idiomas sobre los mismos problemas. La relevancia es metodologica: permite medir si el entrenamiento multilingue conjunto degrada el rendimiento por idioma frente al entrenamiento monolingue.

Arquitectura transformer densa de 4.411.424.256 parametros, licencia Apache 2.0, ventana de contexto nativa de Qwen3-4B (32.768 tokens, ampliable) y entrenamiento con presupuesto de 24.576 tokens por traza. El checkpoint liberado corresponde a la epoca 1 de las 2 configuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (Qwen3), decodificador autoregresivo |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 24.576 tokens de entrenamiento; contexto nativo de Qwen3-4B (32.768 tokens, ampliable por YaRN) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizaciones estandar de transformers (bf16, fp16, int8, int4 via bitsandbytes) al ser pesos safetensors |
| Idiomas soportados | Arabe (entrenamiento y evaluacion); evaluado tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers 4.x y 5.x) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: transformer denso con atención por grupos (GQA), RoPE y plantilla de chat con modo de razonamiento. El ajuste fino es de parametros completos (full-parameter), no LoRA, sobre las 36 capas del modelo base. El objetivo es entropia cruzada a nivel de token sobre la respuesta completa, incluyendo las trazas de razonamiento, de modo que el modelo aprende a producir cadenas de pensamiento largas en arabe y no solo la respuesta final.

Los datos son 9.347 trazas de OpenR1-Math-220k traducidas al arabe mediante traduccion automatica. El entrenamiento usa el trainer SFT de verl con FSDP, AdamW con lr 2e-5 y decaimiento coseno hasta 0,1x, warmup del 1%, weight decay 0,1, batch de 4 trazas de hasta 24.576 tokens, precision bfloat16 y clipping de gradiente 1,0, sobre 4 GPU A100-40GB en un nodo de MeluXina (LuxProvide). Se configuraron 2 epocas y se libera la epoca 1. No hay RLHF ni DPO: es SFT puro sobre trazas de razonamiento.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, AMC) con cadenas de pensamiento largas.
- Razonamiento en arabe como idioma principal de la traza visible, con capacidad de responder tambien en ingles.
- Modo de razonamiento activado por defecto mediante la plantilla de chat de Qwen3 (etiquetas think).
- Generacion con muestreo (temperatura 0,7 recomendada) y presupuesto de hasta 24.576 tokens nuevos.
- Conversacion multi-turno mediante la plantilla de chat estandar de Qwen3.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni audio en la model card; estas capacidades dependerian del modelo base y no han sido verificadas tras el ajuste.

## Casos de uso

- Investigacion sobre post-entrenamiento multilingue: sirve como condicion de control para medir el coste de entrenar en seis idiomas frente a uno solo, comparando J@1 y J@16 sobre el mismo conjunto de problemas.
- Evaluacion de razonamiento matematico en arabe: banco de pruebas para medir si un modelo de 4B puede resolver problemas de competicion con trazas en arabe, con la metrica de "respuesta entregada" (correcta, en idioma y terminada).
- Generacion de soluciones paso a paso en arabe para plataformas educativas: el modelo produce cadenas de pensamiento largas y explicitas que pueden revisarse manualmente antes de publicarse.
- Estudio de degradacion por traduccion automatica: al entrenar sobre datos traducidos, permite analizar como afecta la calidad de la traduccion al rendimiento final en matematicas.
- Analisis de bucles de repeticion: con una tasa de "no termina" del 34,2% en arabe, es util para estudiar fallos de terminacion en modelos de razonamiento largo y disenar mitigaciones (limites de tokens, penalizaciones, decodificacion especulativa).
- Baseline para comparativas de ajuste fino: punto de referencia reproducible (hardware, hiperparametros y dataset documentados) para experimentos de SFT en modelos de 4B.
- Prototipado de tutoria matematica en arabe: con cuantizacion en una sola GPU consumer, permite validar flujos de razonamiento antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) del dataset Multilingual-Math-Reasoning-Eval, 16 muestras por problema a temperatura 0,7 y presupuesto de 24.576 tokens. J = correcto y en idioma y terminado, puntuado por respuesta.

| Idioma | Correcto | En idioma | No termina | J@1 | J@16 | J@1 Qwen3-4B original | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 69,5% | 100,0% | 9,1% | 69,3% | 90,0% | 80,4% | 71,7% |
| Arabe | 53,2% | 99,8% | 34,2% | 51,0% | 82,9% | 0,0% | 53,6% |

El modelo fue evaluado solo en arabe e ingles. El dato de J@1 = 0,0% del Qwen3-4B original en arabe refleja que el modelo base no entrega la respuesta en el idioma solicitado, no que no sepa resolver el problema.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 8,8 GB de pesos mas cache KV; con 24.576 tokens de contexto la cache KV puede anadir varios GB, por lo que se recomienda 24 GB o mas para contexto completo.
- VRAM en cuantizacion int8: aproximadamente 4,5-5 GB de pesos; en int4 (NF4/GPTQ): aproximadamente 2,5-3 GB.
- GPU recomendadas: A100-40GB o H100 para evaluacion a contexto completo con 16 muestras; RTX 4090 (24 GB) para inferencia en bf16 con contexto reducido; RTX 3090/4080 (16-24 GB) en cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 en bf16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion int4.
- Despliegue: transformers (4.x y 5.x), text-generation-inference (etiqueta endpoints_compatible), vLLM para serving con throughput alto; llama.cpp/Ollama requeririan conversion a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada. El presupuesto de 24.576 tokens por respuesta implica generaciones largas; el 34,2% de respuestas no terminadas en arabe sugiere fijar un limite de tokens en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | J@1 arabe | J@1 ingles | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Math-ar-10k (este) | 4,41B | 24.576 (entrenamiento) | 51,0% | 69,3% | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,41B (base) | 24.576 (entrenamiento) | 53,6% | 71,7% | Apache 2.0 |
| Qwen3-4B original | 4,41B | 32.768 | 0,0% | 80,4% | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k | 4,41B (base) | 24.576 (entrenamiento) | no disponible | no disponible | Apache 2.0 |

La comparativa se limita a los controles del mismo estudio porque la model card no incluye referencias a modelos externos. El modelo multilingue supera ligeramente al monolingue en arabe (53,6% frente a 51,0%) y en ingles (71,7% frente a 69,3%), lo que es el hallazgo central del paper.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, un solo idioma y solo matematicas; no esta pensado como modelo de proposito general.
- Los datos de entrenamiento son traducciones automaticas del ingles, con posibles artefactos de traduccion que afectan al razonamiento en arabe.
- Tasa alta de respuestas no terminadas en arabe (34,2%): tendencia a bucles de repeticion en problemas largos, documentada por el autor.
- El modelo base Qwen3-4B original obtiene 0,0% en J@1 en arabe porque no respeta el idioma de la traza, no por incapacidad matematica; conviene no malinterpretar la comparativa.
- Evaluado solo en arabe e ingles; no hay datos de otros idiomas ni de tareas fuera de matematicas de competicion.
- No se documentan sesgos especificos ni evaluaciones de seguridad; hereda los sesgos del modelo base y del corpus OpenR1-Math.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para produccion; el autor recomienda usar el modelo multilingue si se busca una base sobre la que construir.
- No hay pesos GGUF publicados; el despliegue en llama.cpp u Ollama requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-SFT-Math-ar-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento: https://github.com/volcengine/verl
