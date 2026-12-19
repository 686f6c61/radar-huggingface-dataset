# bmswheart/SleepyCoconut-Qwen3-4B-adapter

## Resumen

SleepyCoconut-Qwen3-4B-adapter es un adaptador LoRA publicado por Brian Wasielewski y Jeff Bander que se aplica sobre el modelo base Qwen/Qwen3-4B de Alibaba Cloud. Su proposito es habilitar razonamiento en espacio latente continuo ("Coconut", Continuous Latent Thought) mediante pasos de pensamiento latente que se activan solo cuando el parametro de pasos latentes C es mayor que cero, permaneciendo completamente desactivado durante la decodificacion normal de tokens. El adaptador pesa 127,39 MiB (66,76 millones de parametros, un 1,66 % del modelo base) y se distribuye en formato safetensors en FP16.

El adaptador incorpora tres innovaciones tecnicas: LoRA solo-Coconut (r=32, alpha=64) sobre 36 capas y 7 proyecciones, un modulo CoconutThoughtBridge en la capa 0 inspirado en el MessageGate de Thinking Machines Lab, y decodificacion LoopCD (Loop-wise Contrastive Decoding). Funciona de forma autonoma sobre Qwen3-4B o apilado ortogonalmente sobre el adaptador SleepyInkling-Qwen3-4B sin solapamiento de claves. Su relevancia actual radica en que demuestra que es posible anadir razonamiento latente a un modelo de 4B parametros con un coste de almacenamiento minimo y sin degradar el comportamiento original cuando el modo latente esta desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3-4B + CoconutThoughtBridge en capa 0 |
| Parametros totales | 66.759.168 (1,66 % del modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en FP16; cuantizacion del base segun MLX/CUDA) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (coconut_adapter.safetensors, 509 tensores FP16) |

## Arquitectura y entrenamiento

El adaptador se compone de 504 tensores LoRA solo-Coconut (r=32, alpha=64, 66.060.288 parametros distribuidos en 36 capas y 7 proyecciones) y 5 tensores del CoconutThoughtBridge en la capa 0 (anchor, step_embed, down, forget y gain, con 698.880 parametros). El bridge adapta el mecanismo de compuerta de mensajes tanh de rango 64 de Inkling-2-Mini para gestionar la recurrencia de pensamiento latente. La clave del diseno es que la LoRA se activa exclusivamente durante los pasos de pensamiento latente continuo (C > 0) y se desactiva durante la decodificacion de tokens, garantizando que con C = 0 el modelo base ejecute bit a bit sin modificaciones (max_abs_diff = 0.00000000).

El entrenamiento sigue un curriculum Coconut de tres etapas (C en {2, 4, 6}) hasta el paso 180, combinado con auto-destilacion Wake-KL de CoT completo (lambda_KL = 0,40) sobre 3.338 ejemplos multidominio no contaminados: ProsQA (900), GSM8K (700), HotpotQA-train (500), ARC-Challenge (538), Tool Calling (350) y Code Tracing (350). El checkpoint congelado tiene SHA-256 3052c8dd846520d372f8659fdbb07edab4abff2a3b976ddb267578456dd99680 y fue auditado con 0/N contaminacion train/eval en todos los benchmarks. Ademas del Coconut, incorpora decodificacion LoopCD (Loop-wise Contrastive Decoding) para mejorar la generacion de transformers con bucles.

## Capacidades

- Razonamiento en espacio latente continuo mediante pasos de pensamiento Coconut (C = 2, 4, 6).
- Razonamiento multi-paso con CoT clasico cuando C = 0 (comportamiento identico al base Qwen3-4B).
- Soporte de tool calling y function calling (incluido en el dataset de entrenamiento con 350 ejemplos).
- Capacidad de agentes y razonamiento multi-paso.
- Razonamiento matematico (GSM8K) y de sentido comun (ARC-Challenge).
- Razonamiento multi-hop sobre grafos y documentos (ProsQA, HotpotQA, 2WikiMultiHopQA, MuSiQue).
- Trazado de codigo (Code Tracing).
- Capacidades multilingues heredadas de Qwen3-4B (no detalladas en la informacion disponible).
- Modo de pensamiento latente activable/desactivable por parametro C, con garantia de deriva cero cuando esta desactivado.
- Integracion con el adaptador SleepyInkling-Qwen3-4B para refinamiento KV wake-sleep (N = 2).

## Casos de uso

- Razonamiento multi-hop sobre documentacion tecnica: el adaptador mejora el rendimiento en tareas de preguntas multi-salto (2WikiMultiHopQA, MuSiQue, HotpotQA) gracias a los pasos de pensamiento latente, adecuado para sistemas de recuperacion aumentada que requieren encadenar evidencias de varias fuentes.
- Generacion de codigo con trazado de ejecucion: el modelo incorpora entrenamiento especifico en Code Tracing (350 ejemplos) y mejora un 8,3 pp con un 42 % menos de tokens al apilarse sobre SleepyInkling, util para asistentes de depuracion que necesitan seguir el flujo de variables.
- Agentes con tool calling: el dataset incluye 350 ejemplos de llamada a herramientas, por lo que el adaptador es adecuado para pipelines de agentes que alternan razonamiento y ejecucion de funciones.
- Razonamiento matematico en produccion: con el adaptador SleepyInkling alcanza un 87,0 % en GSM8K con C = 0, y la version v3 reportada en la model card recupera hasta un 85 % en GSM8K (frente al 34 % de v2), adecuado para tutoria matematica o resolucion de problemas aritmeticos.
- Evaluacion de razonamiento latente en investigacion: el adaptador es un banco de pruebas reproducible (SHA-256 fijado, 0/N contaminacion) para estudiar Coconut, LoopCD y refinamiento wake-sleep sobre un modelo de 4B.
- Despliegue en Apple Silicon: el repositorio incluye runners MLX y un servidor HTTP compatible con OpenAI, adecuado para prototipado local en Mac con chip M-series sin GPU dedicada.
- Clasificacion y respuesta a preguntas cientificas: el entrenamiento incluye ARC-Challenge (538 ejemplos), util para asistentes educativos de ciencias.

## Benchmarks y rendimiento

Los datos de benchmarks de la model card estan parcialmente disponibles; se muestran los valores reportados para el checkpoint v2 y comparaciones con el adaptador SleepyInkling apilado:

| Benchmark | v2 standalone / apilado | Notas |
|---|---|---|
| GSM8K | 87,0 % (apilado con SleepyInkling, C = 0) | v2 standalone reporta regresiones; v3 recupera a 85 % |
| RULER | 21K (apilado con SleepyInkling, C = 0) | — |
| ProsQA | +3–4 pp (apilado vs base) | Mejora relativa |
| Code Tracing | +8,3 pp y -42 % tokens (apilado) | Mejora relativa |
| MMLU | +1,8 pp (apilado) | Mejora relativa |
| 2WikiMultiHopQA QF | 28 % (v2) → 55 % (v3) | Datos de v3 mencionados en la model card |
| MuSiQue QF | 61 % (35B-A3B v3) | Solo para la variante 35B-A3B |
| ProsQA (35B-A3B) | 84 % | Solo para la variante 35B-A3B |

Los resultados completos de la tabla audited no estan disponibles en la informacion proporcionada; los valores anteriores son los explicitamente citados en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 127,39 MiB en FP16 y se suma al modelo base Qwen3-4B (aproximadamente 8 GB en BF16, 4 GB en cuantizacion de 8 bits, 2,5 GB en 4 bits, estimaciones orientativas no confirmadas en la informacion).
- GPU recomendadas: no especificadas; la model card menciona evaluacion en M3 Ultra (MLX BF16) y GB10 (CUDA BF16).
- Compatibilidad con GPU de consumo: el modelo base Qwen3-4B cabe en GPUs de consumo con 8-16 GB de VRAM; el adaptador anade solo 127 MiB.
- Opciones de despliegue: MLX (Apple Silicon, libreria principal del repo), CUDA BF16, runners HTTP compatibles con OpenAI incluidos en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card menciona una mejora de 1,79x en velocidad para la variante 35B-A3B, no para este adaptador de 4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SleepyCoconut-Qwen3-4B-adapter (este) | 66,76M (adaptador) sobre 4B base | No disponible | GSM8K 87 % apilado; mejoras de +1,8 a +8,3 pp | Apache-2.0 | Hugging Face, MLX |
| SleepyInkling-Qwen3-4B-adapter | 163,46 MiB (adaptador) sobre 4B base | No disponible | Base para el apilado; mejora con SleepyCoconut | Apache-2.0 | Hugging Face |
| SleepyCoconut-Qwen3-4B-v3-adapter | Adaptador sobre 4B base | No disponible | GSM8K 85 %, 2Wiki QF 55 % | Apache-2.0 | Hugging Face |
| SleepyCoconut-Qwen3.6-35B-A3B-adapter | Adaptador sobre MoE 35B-A3B | No disponible | GSM8K 95 %, ProsQA 84 %, MuSiQue 61 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | No disponible | Referencia base | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El adaptador v2 presenta regresiones reportadas en GSM8K y en distribucion fuera de dominio (OOD); la model card recomienda usar v3 para produccion.
- El repositorio v2 es inmutable (SHA-256 fijado) para reproducibilidad, por lo que no recibira mejoras.
- El adaptador esta disenado para MLX en Apple Silicon; el soporte CUDA se limita a evaluacion BF16 y no se documentan optimizaciones de produccion.
- Los datos de benchmarks completos no estan disponibles en la informacion proporcionada; solo se citan valores parciales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que deben respetarse.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma especificas en la informacion disponible.
- El comportamiento con C > 0 puede diferir del base; la garantia de deriva cero solo aplica con C = 0.
- El adaptador depende de la arquitectura exacta de Qwen3-4B y no es portable a otros modelos base sin reentrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-adapter
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador SleepyInkling-Qwen3-4B: https://huggingface.co/bmswheart/SleepyInkling-Qwen3-4B
- Adaptador v3 4B: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3-4B-v3-adapter
- Adaptador 35B-A3B: https://huggingface.co/bmswheart/SleepyCoconut-Qwen3.6-35B-A3B-adapter
- Paper Coconut (arXiv:2412.06769): https://arxiv.org/abs/2412.06769
- Paper Wake-Sleep KV Refinement (arXiv:2611.32802): https://arxiv.org/abs/2611.32802
- Paper LoopCD (arXiv:2610.02185): https://arxiv.org/abs/2610.02185
- Paper Qwen3 (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Inkling-2-Mini (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GitHub Brian Wasielewski: https://github.com/brianmswheart
- GitHub Jeff Bander: https://github.com/jeffbander
