# Beling86/Ornith-3.63BPW

## Resumen

Ornith-3.63BPW es una cuantización mixta de precisión del modelo Ornith-1.5-122B (un fine-tune de Qwen3.5-122B-A10B), publicada por el usuario Beling86 en Hugging Face. La cuantización se ha realizado con AutoRound 0.16.1 (algoritmo SignRound) y está orientada a su despliegue en vLLM, con un checkpoint de 51,7 GiB y una media de 3,63 bits por peso considerando pesos empaquetados, escalas, puntos cero y las partes en BF16.

El modelo es de tipo MoE (Mixture of Experts) y es solo texto: se han eliminado la torre de visión y la capa MTP del modelo base. Su relevancia radica en que comprime un modelo de 122B parámetros totales hasta un tamaño manejable para servidores con GPU de alta capacidad, manteniendo una fidelidad razonable frente al BF16 original (KL medio de 0,168 y 89,1 % de acuerdo top-1 en el conjunto de evaluación). La cuantización emplea una distribución de precisión por capas: expertos enrutados en W4A16 y W3A16 según la capa, proyecciones de atención y DeltaNet en W8A16, y routers, expertos compartidos, embeddings, LM head y normas en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3.5 MoE, `qwen3_5_moe_text`), con capas Gated-DeltaNet y atención completa |
| Parametros totales | 122B (modelo base Ornith-1.5-122B); parámetros activos no disponibles |
| Parametros activos | no disponible (el nombre del base sugiere ~10B activos, sin confirmar en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AutoRound mixta: W4A16, W3A16, W8A16 (grupo 128, simétrica) y BF16; 3,63 BPW promedio |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `auto_round:auto_gptq`), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base es Ornith-1.5-122B, un fine-tune de Qwen3.5-122B-A10B, que emplea una arquitectura MoE con capas Gated-DeltaNet (atención lineal/estado-espacio híbrida) combinadas con capas de atención completa. Esta ficha corresponde a una cuantización, no a un entrenamiento nuevo: el proceso de cuantización usó AutoRound 0.16.1 (SignRound) con 96 muestras de calibración de 3072 tokens cada una, cubriendo chat, código, razonamiento y contexto largo, usando la plantilla de chat del propio modelo. El formato de salida es `auto_round:auto_gptq`.

La distribución de precisión es heterogénea: las capas 0, 1, 2, 46 y 47 tienen expertos enrutados en W4A16; las otras 43 capas los tienen en W3A16; las proyecciones de Gated-DeltaNet y atención completa están en W8A16; y routers, expertos compartidos, controles de decaimiento de DeltaNet (`in_proj_a/b`), embeddings, LM head y normas se mantienen en BF16. Los expertos de 2/3 bits se ejecutan con kernels Humming y las capas de 4/8 bits con Marlin en vLLM. La torre de visión y la capa MTP del modelo base se han eliminado, por lo que el modelo es exclusivamente de texto.

## Capacidades

- Generación de texto conversacional y de razonamiento (el modelo base está orientado a chat, código y razonamiento).
- Generación de código, con buen acuerdo top-1 frente a BF16 en el dominio de código (93,8 %).
- Razonamiento matemático (acuerdo top-1 del 89,6 % frente a BF16 en matemáticas).
- Procesamiento de contexto largo (la calibración incluyó muestras de contexto largo, aunque la longitud máxima de contexto no está especificada).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en vLLM.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Tool calling / function calling: no disponible explícitamente en la información.
- Capacidades de visión o audio: no disponibles (la torre de visión fue eliminada).

## Casos de uso

- Servicio de chat conversacional en producción: el modelo puede atender conversaciones multi-turno con la plantilla de chat del base, desplegado en vLLM con `--dtype bfloat16` y el parche `vllm-patch.py` incluido en el repo.
- Asistencia de código en pipelines de desarrollo: su alta fidelidad en el dominio de código (93,8 % de acuerdo top-1 con BF16) lo hace adecuado para autocompletado y generación de código en herramientas internas, siempre que se valide el comportamiento en producción.
- Razonamiento matemático y resolución de problemas: utilizable en aplicaciones educativas o de análisis que requieran cadenas de razonamiento, con la advertencia de que la fidelidad en matemáticas es del 89,6 % top-1 frente al BF16.
- Procesamiento de documentos largos: la calibración incluyó contexto largo, por lo que es apto para resúmenes y análisis de documentos extensos, aunque la longitud máxima de contexto debe confirmarse en el modelo base.
- Evaluación de técnicas de cuantización: el repo incluye métricas detalladas de KL por dominio (chat, código, matemáticas, prosa), lo que lo convierte en un caso de estudio para investigadores que comparen métodos de cuantización mixta.
- Despliegue en servidores con GPU de gran memoria: al ocupar 51,7 GiB en disco y requerir kernels específicos (Humming/Marlin), es adecuado para clústeres con GPU de 80 GB o superiores donde no cabe la versión BF16 completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al BF16 original (KL de vocabulario completo, teacher-forced, sobre 24 × 1024 tokens):

| Dominio | Posiciones | KL medio | KL mediana | KL P99 | Acuerdo top-1 | PPL bf16 → quant |
|---|---:|---:|---:|---:|---:|---:|
| all | 24552 | 0,168 | 0,0097 | 2,77 | 89,1 % | 3,30 → 3,48 |
| chat | 10230 | 0,081 | 0,0153 | 1,22 | 90,4 % | 4,64 → 4,73 |
| code | 5115 | 0,170 | 0,00018 | 3,92 | 93,8 % | 1,53 → 1,61 |
| math | 5115 | 0,194 | 0,0054 | 3,27 | 89,6 % | 2,53 → 2,63 |
| prose | 4092 | 0,349 | 0,085 | 3,03 | 79,2 % | 5,16 → 6,01 |

Global: KL medio 0,168 (±0,004), mediana 0,0097, acuerdo top-1 del 89,1 %, P99.9 KL 6,96, máximo 13,4. El pipeline de cuantización no validó la carga ni la generación en vLLM para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 51,7 GiB; se necesita al menos esa cantidad más overhead de KV cache y activaciones, por lo que se recomienda una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU.
- GPU recomendadas: A100 80GB, H100 80GB; no cabe en GPU de consumo (RTX 4090 de 24 GB) ni en GPUs de 48 GB sin fragmentar el modelo.
- Opciones de despliegue: vLLM (soporte oficial con `vllm-patch.py`), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los expertos de 2/3 bits usan kernels Humming y las capas de 4/8 bits usan Marlin en vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-3.63BPW | 122B totales (MoE) | no disponible | KL medio 0,168 vs BF16; 89,1 % top-1 | no disponible | Hugging Face (65 descargas) |
| Ornith-1.5-122B (BF16) | 122B totales (MoE) | no disponible | Referencia BF16 | no disponible | Hugging Face (base model) |
| Qwen3.5-122B-A10B | 122B totales, ~10B activos | no disponible | Referencia del linaje | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: en prosa el acuerdo top-1 cae al 79,2 % y la perplejidad sube de 5,16 a 6,01; el peor caso de KL alcanza 13,4.
- El pipeline de cuantización no validó la carga ni la generación en vLLM para esta release; es necesario aplicar `vllm-patch.py` (idempotente, con `--check` y `--revert`) para el parser de INC en capas `RoutedExperts` de ancho de bits mixto.
- El parche específico de arquitectura KDA incluido en el script no aplica a Ornith y reporta "not applicable".
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de producción.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- Al ser un modelo solo texto, no soporta visión ni audio.
- Riesgo de alucinación no cuantificado en la información disponible; la degradación en prosa sugiere mayor riesgo en tareas generativas abiertas.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Ornith-3.63BPW
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
