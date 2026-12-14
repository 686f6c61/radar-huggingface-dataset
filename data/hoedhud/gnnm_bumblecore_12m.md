# Hoedhud/GNNM_bumblecore_12m

## Resumen

GNNM-BumbleCore-12M es un modelo de lenguaje de tipo decoder-only desarrollado por Hoedhud dentro del ecosistema GajahMada AI. Se trata de un checkpoint experimental de muy pequeño tamano (11,24 millones de parametros) entrenado desde cero con una arquitectura transformer personalizada implementada en PyTorch, que combina Pre-Norm RMSNorm, RoPE, atencion multi-cabeza causal y SwiGLU. El modelo es bilingue indonesio-ingles y esta disenado para generacion de texto sobre conocimiento general.

El modelo no pretende ser un oraculo factual autonomo: segun su propia model card, en produccion se despliega detras del motor de arbitraje de respuestas (U-UAAE) y de un sistema de RAG hibrido con inteligencia web automatica de GajahMada AI. Su relevancia radica en ser un ejemplo de entrenamiento desde cero de un transformer muy compacto con tokenizador BPE a nivel de byte propio, util para experimentacion, investigacion de arquitecturas y despliegue en entornos con recursos extremadamente limitados.

El checkpoint activo (BumbleCore-12M-GK-v1.1) acumula 10.000 pasos de entrenamiento (4.000 de preentrenamiento continuado y 6.000 de ajuste supervisado) sobre 4.793.037 tokens, con una ventana de contexto de solo 512 tokens y pesos en FP32 de aproximadamente 45 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only personalizado (`GNNMTransformer`: Pre-Norm RMSNorm, RoPE, MHA causal, SwiGLU, embeddings atados) |
| Parametros totales | 11.243.520 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (`max_seq_len`) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, FP32, ~45 MB); no compatible con `AutoModelForCausalLM` |

Otros datos tecnicos: `d_model` = 384, 6 capas, 6 cabezas de atencion (6 cabezas KV, `head_dim` = 64), `d_ff` = 1.024, tokenizador BPE a nivel de byte nativo (`GNNMBPETokenizer`, vocabulario de 1.619 tokens). SHA-256 del modelo: `624934579943aba1b366789f784542cb712594419218571d1509e1fb3e6ba939`.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only implementado en PyTorch con nombres de tensor propios, lo que obliga a cargarlo mediante el runtime `BumbleCoreInferenceRuntime` del paquete `gajahmada-ai` y no a traves de las clases estandar de Hugging Face. Incorpora Pre-Norm con RMSNorm, embeddings rotatorios (RoPE) para la codificacion posicional, atencion multi-cabeza causal con 6 cabezas y 6 cabezas KV, capa feed-forward SwiGLU con dimension intermedia de 1.024 y embeddings atados entre entrada y salida.

El entrenamiento se realizo en dos fases sobre el corpus Shared Knowledge Corpus v1.1, compuesto por 25.294 registros validados en 12 dominios de conocimiento general, con un 70,3% en indonesio y un 29,7% en ingles. Las fuentes son `wikimedia/wikipedia` (25.000 registros, CC-BY-SA-4.0) y un conjunto curado propio (294 registros, Apache-2.0). La fase 1 de preentrenamiento continuado duro 4.000 pasos (lr 5e-4, batch 2, acumulacion de gradiente 4, seq_len 256) y la fase 2 de ajuste supervisado 6.000 pasos (lr 2e-4), alcanzando una perdida de validacion de 3,78485 y una perplejidad de validacion de 44,029. Existe ademas una ejecucion anterior en una Tesla T4 con 19.362.806 tokens procesados y una perplejidad de validacion de 7,733. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva bilingue (indonesio e ingles) sobre conocimiento general.
- Respuesta a preguntas factuales simples dentro de 12 dominios de conocimiento general.
- Cierta capacidad de resistencia a la alucinacion en el conjunto de evaluacion (20,0% en la suite especifica).
- Capacidad de abstenerse teoricamente ante preguntas sin respuesta (aunque la precision medida es del 0,0%).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- No se documenta capacidad de generacion de codigo ni de matematicas.

## Casos de uso

- Experimentacion academica con arquitecturas transformer minimas: el modelo sirve como banco de pruebas para estudiar el efecto de RMSNorm, RoPE y SwiGLU en modelos de menos de 12 millones de parametros, con un coste computacional minimo.
- Prototipado rapido de pipelines de generacion de texto en indonesio: permite validar flujos de inferencia y tokenizacion BPE a nivel de byte antes de escalar a modelos mayores.
- Despliegue en entornos con recursos extremadamente limitados: con ~45 MB en FP32 y 512 tokens de contexto, cabe en CPU y en GPUs de gama muy baja, lo que facilita pruebas en dispositivos embebidos o contenedores sin GPU.
- Componente de un sistema RAG hibrido: tal como indica su model card, esta pensado para operar detras del motor U-UAAE con recuperacion web automatica, donde el modelo genera respuestas a partir de contexto recuperado y no de memoria parametrica.
- Generacion de texto de relleno o sintetico para tareas de aumento de datos en indonesio e ingles dentro de dominios acotados.
- Evaluacion comparativa de tecnicas de ajuste supervisado: su historial de perdidas y perplejidades entre checkpoints permite reproducir curvas de entrenamiento en dos fases (CPT + SFT) con hardware de consumo.
- Docencia y demostraciones de entrenamiento desde cero: el repositorio fuente y el runtime nativo permiten ilustrar el ciclo completo de tokenizacion, preentrenamiento y ajuste en un modelo pequeno.

## Benchmarks y rendimiento

Resultados sobre el conjunto independiente GNNM GK Benchmark v1.1 (1.000 preguntas, 7 suites, sin solapamiento con entrenamiento):

| Metrica | Baseline (`gnnm-01-12m`) | BumbleCore-12M-GK-v1.1 | Delta |
|---|---|---|---|
| Perdida de validacion / perplejidad | 7,52295 / 1850,0 | 2,04544 / 7,733 | -5,478 |
| Perdida CE en benchmark (1.000 preguntas) | 7,49138 | 3,35551 | -4,136 |
| Perplejidad en benchmark | 1792,524 | 28,66 | 62,5x mejor |
| Precision de generacion real (105 preguntas) | 0,00% | 4,76% (estatico 13,33%, resistencia a alucinacion 20,0%) | +4,76 pp |
| Tasa de alucinacion | 100,0% | 95,24% | -4,76 pp |
| Precision de abstencion | 0,00% | 0,00% | 0,00 pp |

No se han publicado resultados en benchmarks estandar de la industria (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (~45 MB de pesos mas activaciones y buffers para 512 tokens de contexto).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento de referencia se realizo en una NVIDIA Tesla T4 de 14,56 GB en Google Colab.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3050 y superiores, asi como en CPU.
- Opciones de despliegue: runtime nativo `gajahmada_ai.gnnm.inference.BumbleCoreInferenceRuntime` (instalable con `pip install torch git+https://github.com/hoed/gajahmada-ai.git`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la ejecucion de referencia en Tesla T4 se alcanzaron 21.769,5 tokens/segundo durante el entrenamiento; no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar que permitan una comparacion rigurosa con alternativas. A modo orientativo por tamano y categoria:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GNNM-BumbleCore-12M | 11,24 M | 512 | Apache 2.0 | Hugging Face, runtime propio |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Hugging Face, transformers |
| GPT-2 small | 124 M | 1.024 | MIT | Hugging Face, transformers |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Hugging Face, transformers |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo describe como checkpoint experimental y no como un oraculo factual autonomo; su uso en produccion requiere sistemas externos de arbitraje y RAG.
- Tasa de alucinacion del 95,24% en el benchmark propio, lo que desaconseja su uso para respuestas factuales sin verificacion externa.
- Precision de generacion real del 4,76% y precision de abstencion del 0,0%: el modelo practicamente nunca se abstiene correctamente.
- Ventana de contexto muy limitada (512 tokens), insuficiente para conversaciones multi-turno largas o documentos extensos.
- Solo soporta indonesio e ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Requiere un runtime propietario (`gajahmada-ai`) y no es compatible con las clases estandar de Hugging Face, lo que limita la portabilidad del despliegue.
- No se documentan variantes cuantizadas, lo que dificulta su integracion en stacks de inferencia habituales.
- El corpus de entrenamiento incluye material de Wikipedia bajo CC-BY-SA-4.0; aunque los pesos se distribuyen con Apache 2.0, conviene revisar las obligaciones de atribucion derivadas de la fuente.
- Riesgo de sesgos heredados de Wikipedia en indonesio e ingles, sin documentacion de mitigacion.
- La fecha de creacion del repositorio (diciembre de 2026) es posterior a la fecha actual, lo que sugiere metadatos inconsistentes en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hoedhud/GNNM_bumblecore_12m
- Repositorio fuente: https://github.com/hoed/gajahmada-ai
- Dataset de referencia: https://huggingface.co/datasets/wikimedia/wikipedia
