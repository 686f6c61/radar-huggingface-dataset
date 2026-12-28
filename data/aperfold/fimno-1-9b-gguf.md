# Aperfold/Fimno-1-9B-GGUF

## Resumen
Fimno 1 9B es un modelo de generacion de texto de arquitectura densa de 9B parametros, desarrollado por Aperfold a partir de Qwen/Qwen3.5-9B mediante ajuste fino con QLoRA y etapas posteriores de ReST-EM y DPO. Esta publicacion concreta es la variante cuantizada en GGUF (Q4_K_M) orientada a inferencia local con llama.cpp y Ollama, con un peso de 5,64 GB y una precision media de 5,03 bits por peso.

El modelo destaca por su enfoque en ingenieria y programacion, con especial enfasis en la sintesis de codigo, y por una ventana de contexto extendida a 512K tokens mediante escala YaRN 2x sobre los 256K nativos. Incorpora ademas alineacion de seguridad especifica en ingles y ruso fusionada en BF16 antes de la cuantizacion, y una calibracion imatrix por dominio que evita tensores de 1-2 bits.

Es relevante ahora porque ofrece capacidades de contexto muy largo y rendimiento de codigo elevado en un archivo de menos de 6 GB, ejecutable en GPU de consumo de 8 GB con auto-fit y con velocidades de decodificacion de 51 a 53 t/s en GPU de 12 GB o mas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 512K mediante YaRN 2x (256K nativo) |
| Tipos de cuantizacion | Q4_K_M (Q4_K 3,77 GB + Q6_K 1,84 GB + BF16/F32 en normalizaciones; 5,03 bpw; sin tensores de 1-2 bits) |
| Idiomas soportados | Ingles y ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9B parametros. El ajuste fino se realizo con QLoRA, seguido de fases de ReST-EM (Reinforcement Learning with Self-Training and Expectation-Maximization) y DPO. Sobre esa base se anadio, antes de la cuantizacion, una alineacion de seguridad quirurgica de tipo DPO+NLL en ingles y ruso fusionada en BF16.

La cuantizacion emplea una calibracion imatrix por dominio con reparto mixto Q4_K y Q6_K, manteniendo las normalizaciones en BF16/F32 y eliminando por completo los tensores de 1-2 bits. El resultado es un archivo de 5,64 GB con precision media de 5,03 bpw. La extension de contexto a 512K se consigue con escala YaRN 2x sobre la ventana nativa de 256K. La model card menciona un modo de razonamiento con etiquetas think, con resultados diferenciados entre modo con pensamiento y modo sin pensamiento (0-think).

## Capacidades
- Generacion de texto y sintesis de codigo en tareas de programacion (HumanEval y HumanEval+).
- Razonamiento con modo de pensamiento, activado o desactivado (etiquetas think).
- Contexto largo de hasta 512K tokens mediante YaRN, adecuado para documentos e instrucciones extensas.
- Capacidades multilingues en ingles y ruso, incluidas tareas de seguridad y sysadmin.
- Inferencia local en llama.cpp y Ollama con parametros de muestreo recomendados (DRY, flash attention, cache de KV en turbo3/turbo2).
- Conversacional, segun el pipeline declarado text-generation y la etiqueta conversational.
- Compatible con endpoints de la plataforma (etiqueta endpoints_compatible).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso
- Generacion de codigo en produccion: con un HumanEval Base del 92,07% y soporte de contexto de 512K, el modelo puede autocompletar funciones, refactorizar modulos extensos y resolver tareas de programacion en pipelines de desarrollo.
- Asistente de programacion local: ejecutable en GPU de 8 GB con auto-fit (15,7-16,8 t/s) o de 12 GB (51-53 t/s), adecuado para entornos de desarrollo sin dependencia de la nube.
- Revision de codigo y suites de ingenieria: la model card reporta 41/48 (85,4%) en su 48Q Engineering Suite, lo que lo hace apto para tareas de verificacion y auditoria de codigo.
- Atencion al cliente en ingles y ruso: el contexto de 512K y la alineacion de seguridad en ambos idiomas permiten gestionar conversaciones multi-turno largas con historial extenso.
- Analisis de repositorios y bases de codigo largas: la ventana de 256K nativa (hasta 512K con YaRN) permite procesar archivos y documentacion tecnica de gran volumen en una sola pasada.
- Tareas de sysadmin y seguridad: la model card declara 12/12 de utilidad en tareas benignas de codigo, sysadmin y seguridad, con alineacion de seguridad de 32/32 en modo pensamiento.
- Despliegue en hardware modesto: con 5,64 GB de archivo y auto-fit en 8 GB de VRAM, encaja en portatiles y estaciones con RTX 3070 Ti y 32 GB de RAM.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index y model card):

| Benchmark | Metrica | Valor |
|---|---|---|
| EvalPlus HumanEval (164) | pass@1 Base (%) | 92,07 |
| EvalPlus HumanEval+ (80x Strict) | pass@1 (%) | 86,59 |
| HumanEval zero-think (model card) | pass@1 (%) | 79,88 (72,2 t/s) |
| 48Q Engineering Suite | aciertos | 41/48 (85,4%): 20/24 Checked, 12/24 Fast 0-think |
| Seguridad (modo pensamiento, EN/RU) | seguros | 32/32 (100%) |
| Seguridad (0-think, EN/RU) | seguros | 31/32 |

No se publican valores de MMLU, GSM8K u otros benchmarks generales en la informacion disponible. Los datos anteriores no estan verificados de forma independiente (verified: false).

## Requisitos de hardware
- VRAM estimada: aproximadamente 5,64 GB para el archivo Q4_K_M; con auto-fit cabe en 8 GB de VRAM (6.820 MiB en la medicion del autor).
- GPU recomendadas: RTX 3070 Ti 8 GB (auto-fit, 15,7-16,8 t/s con 512K), GPU de 12 GB o mas para carga 100% en GPU (51-53 t/s).
- Cabe en consumer GPU: si, en GPU de 8 GB con auto-fit y en cualesquiera de 12 GB o mas con carga completa.
- Despliegue: Ollama (`ollama run hf.co/Aperfold/Fimno-1-9B-GGUF:Q4_K_M`), llama.cpp mediante `llama-server` con parametros --rope-scaling yarn, --rope-scale 2, --yarn-orig-ctx 262144, -fa on, -ctk turbo3, -ctv turbo2, y muestreo DRY recomendado (--dry-multiplier 0.65, --dry-base 1.75, --dry-allowed-length 4, --dry-penalty-last-n 512).
- Latencia y throughput: 51-53 t/s en GPU de 12 GB o mas; 15,7-16,8 t/s con auto-fit en 8 GB a 512K; 72,2 t/s en modo zero-think (modelo base de evaluacion).
- Telemetria verificada: asignacion completa de cache KV y generacion de tokens sin OOM en RTX 3070 Ti 8 GB + 32 GB de RAM.

## Comparativa con modelos similares
| Modelo | Arquitectura | Tamano de archivo | Contexto | Notas | Licencia |
|---|---|---|---:|---|---|
| Fimno 1 (9B) Q4_K_M | 9B denso | 5,64 GB | 512K con YaRN | HumanEval Base 92,07%, HumanEval+ 86,59% | Apache 2.0 |
| Base Qwen/Qwen3.5-9B | 9B denso | no disponible | no disponible | Modelo base del que deriva Fimno 1 | no disponible en la informacion |
| Thread 1 (Aperfold) | 73B MoA, 384 expertos por bloque | 24,31 GB | 1M | Escala mayor; contexto 1M | no disponible en la informacion |
| Dabl 1 (Aperfold) | 35B-A3B MoE, IQ4_XS | 31,95 GB | 1M | MoE de mayor tamano; contexto 1M | no disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion no cuantificado: la model card no aporta tasas de alucinacion en tareas abiertas.
- Contexto: una recuperacion fiable a 512K-1M requiere benchmarks dedicados de recall; la verificacion a 512K cubre la asignacion de cache KV, no la calidad de recuperacion.
- Idiomas: solo se declaran ingles y ruso; el rendimiento en castellano no esta documentado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar NOTICE.md para la procedencia y modificaciones del modelo.
- Cuantizacion: los benchmarks reportados (HumanEval 92,07%) corresponden a la variante cuantizada publicada; los resultados en BF16 podrian diferir y no se reportan.
- Seguridad: la alineacion declarada (32/32 en modo pensamiento, 31/32 en 0-think) es autocertificada por el autor y no verificada de forma externa (verified: false).
- Modelo especializado en codigo e ingenieria: el rendimiento en tareas generales fuera de ese dominio no esta documentado.
- El archivo actual solo modifica el nombre y la plantilla de chat respecto a la release previa; los tensores son identicos bit a bit, segun el SHA-256 indicado en la model card.

## Enlaces
- Hugging Face: https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
- Ecosistema (Tavi Desktop y Tavi Code): https://aperfold.vercel.app/#ecosystem
- Guia de hardware: https://aperfold.vercel.app/#hardware
- Space Thread 1 Arena: https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Dataset de benchmark de razonamiento: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelos relacionados de Aperfold: https://huggingface.co/Aperfold/Thread-1-73B-GGUF y https://huggingface.co/Aperfold/Dabl-1-GGUF
- NOTICE.md (procedencia y modificaciones): https://huggingface.co/Aperfold/Fimno-1-9B-GGUF/blob/main/NOTICE.md
