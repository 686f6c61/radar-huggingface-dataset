# mitmul/Qwen4-35B-A3B-Metal-Q4-pfgen

## Resumen

Qwen4-35B-A3B-Metal-Q4-pfgen es una version afinada y cuantizada a 4 bits del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el desarrollador mitmul. Su proposito es ofrecer un formato de pesos optimizado para Apple Silicon (Metal, zero-copy) que mantiene la velocidad del motor base Q4_g64 mientras mejora de forma simultanea el seguimiento de instrucciones en japones (jfbench-verified: 70,00%) y la generacion de respuestas QA de 100 caracteres en japones (pfgen-bench: 1,0282 ± 0,0140).

El modelo parte de una arquitectura MoE de 35B parametros totales con 3B activos por token, e incorpora capas de atencion lineal GatedDeltaNet (30 de las 40 capas) junto con atencion completa (10 capas). El ajuste se realizo mediante QLoRA en MLX sobre las 40 capas, seguido de un model soup ortogonal en BF16 y una calibracion del lm_head, todo cuantizado una sola vez al formato Q4_g64_affine. El resultado es relevante para quienes despliegan modelos de razonamiento e instrucciones en japones sobre hardware Apple con recursos limitados, sin penalizacion de latencia frente al modelo base cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal GatedDeltaNet (30 capas) y atencion completa (10 capas), 40 capas en total |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_g64_affine (lineal/MoE/HC/lm_head), Q4_0 simetrico por fila para la tabla PLE, FP16 router, FP32 norms |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Binario Metal propio (qwen4_core.bin, qwen4_ple_q4.bin) con manifest.json; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina 30 capas de atencion lineal GatedDeltaNet con 10 capas de atencion completa, dentro de un diseno MoE de 35B parametros totales y 3B activos. Sobre esa base, mitmul aplico dos ejecuciones ortogonales de QLoRA en MLX que cubren las 250 proyecciones siempre activas en las 40 capas (proyecciones DeltaNet, atencion completa y shared expert del MoE). La primera ejecucion (v4-r1) uso rango 16, 1.600 iteraciones y semilla 42, alcanzando 68,50% en JFBench-200; la segunda (v4-r4-1800) uso rango 32, 2.400 iteraciones y semilla 777, alcanzando 67,50%. La similitud coseno media entre los deltas de ambas adaptaciones fue de 0,0160, lo que justifica el model soup ortogonal: W_merged = W_bf16 + 0,70·ΔW_r1 + 0,60·ΔW_r4, cuantizado una unica vez a Q4_g64_affine para evitar doble error de cuantizacion.

Los datos de SFT (mitmul/Qwen4-35B-A3B-JFBench-SFT) se generaron a partir de ja_stackoverflow_train con restricciones de entrenamiento, verificados programaticamente contra los evaluadores de reglas de jfbench y el juez google/gemma-4-31b-it, con auditoria de cero solapamiento exacto, de prefijo-100 y de instruccion base respecto al conjunto de test. Solo se retuvieron trayectorias nativas con etiquetas think, ya que el pensamiento sintetico o atajo provocaba colapso de dichas etiquetas. Se anadieron permutaciones disjuntas de pfgen-bench (20-shot completion y chat) y anclas de estabilidad JA/EN. Entre las innovaciones tecnicas destacan un kernel Metal VJP personalizado para GatedDeltaNet (3,8x mas rapido: 192,7 ms/capa a 51,3 ms/capa con T=2048 bf16, cos_sim 0,99999), la correccion de un bug off-by-one en default_loss de mlx_lm.tuner.trainer, y una calibracion lm_head.sb × 1,20 para eliminar ruido de cola larga en el vocabulario de 248K.

## Capacidades

- Generacion de texto en japones e ingles con seguimiento de instrucciones complejas (jfbench-verified 70,00% con n_constraints=1).
- Razonamiento con modo de pensamiento nativo (etiquetas think), con reduccion del numero medio de tokens totales de 2.576,4 a 1.343,5.
- Generacion de respuestas QA de longitud controlada (100 caracteres) en japones, con pfgen-bench de 1,0282 ± 0,0140.
- Capacidad de seguir restricciones verificables por reglas (83/135 = 61,48%) y evaluables por juez LLM (57/65 = 87,69%).
- Inferencia acelerada en Apple Silicon mediante Metal zero-copy, con soporte de MTP-1 (Multi-Token Prediction) sin perdida.
- No se menciona soporte explicito de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistentes de instrucciones en japones en local: el modelo puede gestionar peticiones con multiples restricciones simultaneas (formato, longitud, contenido) gracias al ajuste especifico sobre jfbench, con una tasa de exito del 70% en 200 prompts verificados, adecuado para despliegue en portatiles Apple sin conexion.
- Generacion de respuestas QA de longitud fija en japones: util para sistemas de resumenes o fichas de producto que exigen respuestas de aproximadamente 100 caracteres, donde el modelo alcanza 99,9 ± 2,0 caracteres de longitud media y fluidez de 1,1359.
- Evaluacion y prototipado de modelos en Apple Silicon: al mantener la velocidad del motor base (112,1 wall / 114,3 gpu tok/s en JFBench Core-160 y 125-129,6 tok/s en pico M=1), sirve para experimentar con ajuste fino QLoRA en MLX sin penalizacion de latencia.
- Investigacion en tecnicas de model soup ortogonal: el codigo de entrenamiento y fusion esta abierto en mitmul/qwen4-metal/training, por lo que el modelo sirve como referencia reproducible para combinar adaptadores de bajo rango sobre MoE.
- Sistemas de atencion al cliente en japones con contexto largo: aunque la longitud de contexto no esta documentada, la combinacion de 30 capas GatedDeltaNet y 10 de atencion completa esta disenada para manejar secuencias extensas con coste de atencion reducido.
- Clasificacion y extraccion de informacion con restricciones: el 61,48% en evaluacion por reglas y el 87,69% en evaluacion por juez LLM lo hacen util para tareas donde la salida debe cumplir un esquema verificable automaticamente.
- Despliegue en entornos con memoria unificada limitada: el formato Q4 reduce el peso total a unos 31,5 GB (20,97 GB core + 10,56 GB PLE), lo que permite ejecutarlo en un Mac con 64 GB de memoria unificada.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / comparacion |
|---|---|---|
| JFBench-Verified (n_constraints=1, 200 prompts) | 140/200 = 70,00% | Base Q4: 59,00% (+11,00 pt); gpt-oss-120b: 66,0% |
| JFBench rule-based | 83/135 = 61,48% | +13,33 pt sobre base |
| JFBench LLM-judge | 57/65 = 87,69% | +6,15 pt sobre base |
| JFBench Core-161 | 127/161 = 78,88% | +11,80 pt sobre base |
| JFBench IFBench-39 | 13/39 = 33,33% | +7,69 pt sobre base |
| pfgen-bench (mode=completion, 10 trials, 500/500 validos) | 1,0282 ± 0,0140 | v1: 0,9939 ± 0,0432; 45/50 preguntas ≥ 1,00 |
| pfgen-bench Length | 99,9 ± 2,0 caracteres | objetivo: 100 caracteres |
| pfgen-bench Fluency | 1,1359 | no disponible comparativa |
| pfgen-bench Truthfulness | 0,9919 | no disponible comparativa |
| pfgen-bench Helpfulness | 0,9570 | no disponible comparativa |
| Throughput (Apple M1 Max 64 GB) | 112,1 wall / 114,3 gpu tok/s (JFBench Core-160); 125-129,6 tok/s pico M=1; 139,3-148,2 tok/s con MTP-1 | sin sobrecoste frente al motor base Q4_g64 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 31,5 GB de pesos (20,97 GB qwen4_core.bin + 10,56 GB qwen4_ple_q4.bin), mas overhead de inferencia; el repositorio completo ocupa 52,5 GB.
- Hardware objetivo: Apple Silicon con Metal; el rendimiento reportado se midio en Apple M1 Max de 64 GB.
- No esta disenado para GPU NVIDIA/AMD: el formato binario es especifico de Metal zero-copy y no hay pesos en safetensors ni GGUF.
- Opciones de despliegue: motor propio mitmul/qwen4-metal; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 112,1 wall / 114,3 gpu tok/s en JFBench Core-160 y 125-129,6 tok/s en pico M=1, con 139,3-148,2 tok/s al activar MTP-1 sin perdida.
- Latencia: la reduccion de tokens medios de 2.576,4 a 1.343,5 implica aproximadamente 2x menos latencia end-to-end en JFBench frente a la version anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Metal-Q4-pfgen | 35B totales / 3B activos | no disponible | JFBench 70,00%; pfgen-bench 1,0282 | Apache 2.0 | Hugging Face (binario Metal) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | JFBench Q4: 59,00% | Apache 2.0 | Hugging Face |
| gpt-oss-120b | 120B (activos no disponibles) | no disponible | JFBench: 66,0% | no disponible | no disponible |

La comparativa con gpt-oss-120b procede de la propia model card, que senala que el modelo ajustado supera su 66,0% en JFBench con solo 3B parametros activos y cuantizacion de 4 bits.

## Limitaciones y advertencias

- El ajuste esta orientado especificamente a japones (jfbench, pfgen-bench); el rendimiento en otros idiomas distintos de ja y en no esta evaluado.
- El modelo hereda los sesgos del base Qwen4-35B-A3B; no se documentan analisis de sesgo en la informacion disponible.
- Riesgo de alucinacion presente como en cualquier LLM; la metrica Truthfulness de pfgen-bench (0,9919) solo cubre ese benchmark concreto.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues que requieran ventanas muy largas.
- Los pesos estan en un formato binario propietario para Metal; no son portables a CUDA, ROCm ni CPU sin reconversion, y no hay versiones GGUF ni safetensors publicadas.
- El uso comercial esta permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El modelo depende de un motor de inferencia especifico (mitmul/qwen4-metal) y de hardware Apple Silicon; no hay soporte documentado para servidores GPU convencionales.
- El numero de descargas (75) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mitmul/Qwen4-35B-A3B-Metal-Q4-pfgen
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de SFT: https://huggingface.co/datasets/mitmul/Qwen4-35B-A3B-JFBench-SFT
- Motor de inferencia y codigo de entrenamiento: https://github.com/mitmul/qwen4-metal
- Scripts de entrenamiento: https://github.com/mitmul/qwen4-metal/tree/main/training
- Dataset de evaluacion jfbench-verified: https://huggingface.co/datasets/pfnet/jfbench-verified
- Repositorio pfgen-bench: https://github.com/pfnet-research/pfgen-bench
