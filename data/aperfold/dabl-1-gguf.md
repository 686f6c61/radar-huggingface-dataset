# Aperfold/Dabl-1-GGUF

## Resumen

Dabl 1 es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por Aperfold, derivado del modelo base Qwen/Qwen4-35B-A3B y distribuido en formato GGUF cuantizado en IQ4_XS. Cuenta con 56,38 mil millones de parametros totales, de los cuales aproximadamente 3.000 millones estan activos por token, y ofrece una ventana de contexto nativa de 1.048.576 tokens (1M). Su publicacion se orienta a la inferencia local en hardware de consumo, con un archivo de 31,95 GB y un promedio de 4,53 bits por peso, sin tensores de 1-2 bits.

El modelo esta disenado para razonamiento arquitectonico profundo, depuracion de codigo y auditorias de repositorios largos. Incluye una alineacion de seguridad bilingue (ingles y ruso) aplicada a nivel de pesos mediante una LoRA DPO+NLL con r=32 y alpha=64, integrada en las 190 matrices compartidas de atencion, SSM y expertos compartidos. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinacion de contexto nativo de 1M tokens, cuantizacion de 4 bits sin degradacion a 1-2 bits y un diseno que permite ejecutar el modelo con tan solo 7 GB de VRAM mediante la opcion `--cpu-moe` de llama.cpp, lo que lo hace accesible en GPUs de consumo como la RTX 3070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion, SSM y expertos compartidos; derivado de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,38B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) nativo |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados), IQ4_NL (tabla PLE), F16 (190 tensores compartidos), Q6_K (salida); 0% tensores de 1-2 bits |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

Dabl 1 emplea una arquitectura MoE derivada de Qwen/Qwen4-35B-A3B, con 56,38B de parametros totales y aproximadamente 3B activos por token. La distribucion de tensores incluye 17,58 GB de expertos enrutados en IQ4_XS, 11,52 GB de tabla PLE (Per-Layer Embeddings) en IQ4_NL, 1,30 GB de 190 tensores de atencion, SSM y expertos compartidos en F16, y la capa de salida en Q6_K. El modelo declara 0% de tensores cuantizados a 1-2 bits, lo que preserva la precision en las capas criticas.

El entrenamiento y ajuste incluyen una LoRA de seguridad bilingue (EN/RU) con rango 32 y alpha 64, aplicada mediante DPO+NLL sobre las 190 matrices compartidas, manteniendo los expertos enrutados y la tabla PLE bit a bit identicos. El modelo base es Qwen/Qwen4-35B-A3B y la cuantizacion se realizo con imatrix. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF adicionales mas alla de la DPO mencionada.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Razonamiento en ingenieria y sistemas, con un resultado declarado de 95,8% Pass@1 en el Aperfold 48Q Engineering Suite.
- Programacion y depuracion de codigo (etiqueta `coding`).
- Soporte de contexto ultra-largo de 1M tokens nativo, adecuado para auditorias de repositorios y recuperacion de informacion en documentos extensos.
- Capacidad multilingue limitada a ingles y ruso.
- Compatibilidad con tool calling y function calling a traves de los formatos de llama.cpp y Ollama (etiqueta `endpoints_compatible`).
- Modo de razonamiento con etiquetas think, con variantes "Checked" y "Fast 0-think" segun la telemetria publicada.
- Despliegue local via llama.cpp y Ollama.

## Casos de uso

- Auditoria de repositorios de codigo extensos: con 1M tokens de contexto nativo, el modelo puede ingerir repositorios completos o multiples archivos de gran tamano para identificar problemas de arquitectura, dependencias y patrones de diseno, sin necesidad de truncar el codigo.
- Depuracion de sistemas en produccion: la combinacion de razonamiento de multiples pasos y contexto largo permite analizar trazas de error, logs extensos y fragmentos de codigo relacionados en una sola pasada, facilitando la identificacion de causas raiz.
- Asistente de ingenieria local en equipos de desarrollo: al ejecutarse en una RTX 3070 Ti de 8 GB mediante `--cpu-moe`, los desarrolladores pueden mantener un asistente de codigo y razonamiento tecnico sin depender de APIs en la nube, con velocidades de 14,5-20 tokens por segundo.
- Generacion de codigo en pipelines de integracion continua: el modelo puede integrarse en flujos de revision automatica de codigo, generacion de pruebas o analisis estatico asistido, aprovechando su soporte de tool calling y su licencia Apache 2.0 para uso comercial.
- Analisis de documentacion tecnica y normativa en ingles y ruso: la ventana de 1M tokens permite procesar manuales extensos, especificaciones o contratos completos para extraer requisitos, resumir secciones o responder preguntas concretas con contexto completo.
- Razonamiento sobre sistemas y arquitectura de software: con un 95,8% Pass@1 en el Aperfold 48Q Engineering Suite, el modelo es adecuado para tareas de diseno de sistemas, evaluacion de trade-offs arquitectonicos y revision de decisiones tecnicas.
- Atencion al cliente tecnica bilingue (EN/RU): la alineacion de seguridad integrada en los pesos y el soporte de conversaciones multi-turno con contexto largo permiten gestionar sesiones de soporte tecnico con historial extenso en ambos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Tarea | Metrica | Valor |
|---|---|---|---|
| Aperfold 48Q Engineering Suite | Engineering & Systems Reasoning | Pass@1 (%) | 95,8 |
| Aperfold 48Q Engineering Suite (detalle) | 48 preguntas | Checked / Fast 0-think | 23/24 / 18/24 |

Telemetria local publicada (RTX 3070 Ti 8 GB + 32 GB RAM):

| Metrica | Resultado medido |
|---|---|
| Tamano de archivo / precision media | 31,95 GB (4,53 bpw) |
| Contexto nativo | 1.048.576 tokens (7.004 MiB VRAM, 890 MiB libres via `--cpu-moe`) |
| Velocidad de decodificacion | 14,5-20 t/s (15-16 t/s con 32 GB RAM; hasta 20 t/s con 48-64+ GB RAM) |
| Aperfold 48Q Engineering Suite | 46/48 (95,8%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB con `--cpu-moe` (descarga de expertos a CPU/RAM) para el contexto nativo; el archivo completo ocupa 31,95 GB.
- GPU recomendadas: RTX 3070 Ti 8 GB verificada con `--cpu-moe` y 32 GB de RAM; para rendimiento optimo se recomiendan 48-64+ GB de RAM. No se dispone de datos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en RTX 3070 Ti 8 GB con `--cpu-moe` y al menos 32 GB de RAM del sistema.
- Opciones de despliegue: Ollama (`ollama run hf.co/Aperfold/Dabl-1-GGUF:IQ4_XS`) y llama.cpp (`llama-server` con `--cpu-moe`, `--load-mode mmap`, `-fa on`, `-ctk q4_0`, `-ctv q4_0`). No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: 14,5-20 tokens por segundo en decodificacion segun la telemetria publicada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano de archivo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dabl 1 (este modelo) | 35B-A3B MoE, IQ4_XS | 31,95 GB | 1M | Apache 2.0 | GGUF en Hugging Face |
| Thread 1 (Aperfold) | 73B MoA, 384 expertos por bloque | 24,31 GB | 1M | no disponible | GGUF en Hugging Face |
| Fimno 1 (Aperfold) | 9B dense, Q4_K_M | 5,64 GB | 512K con YaRN | no disponible | GGUF en Hugging Face |
| Qwen4-35B-A3B (modelo base) | MoE | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas soportados limitados a ingles y ruso; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El resultado de benchmark (95,8% Pass@1) esta declarado por el autor y marcado como no verificado; debe interpretarse con cautela.
- La recuperacion de agujas en contexto ultra-largo (512K-1M) requiere benchmarks dedicados de recall que el autor no ha publicado; la telemetria solo confirma asignacion de KV cache y generacion sin OOM.
- La alineacion de seguridad se aplica a los pesos compartidos (atencion, SSM, expertos compartidos) pero no a los expertos enrutados ni a la tabla PLE, que permanecen bit a bit identicos al modelo base; esto puede implicar que el comportamiento de seguridad no cubra todas las rutas de generacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- El modelo base es Qwen/Qwen4-35B-A3B; las limitaciones y sesgos del modelo base pueden heredarse.
- El uso comercial esta permitido por la licencia Apache 2.0, pero deben respetarse las obligaciones de atribucion y el archivo NOTICE.md del repositorio.
- La cuantizacion IQ4_XS introduce perdida de precision respecto al modelo en precision completa; aunque el autor declara 0% de tensores de 1-2 bits, no se han publicado evaluaciones de degradacion frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Aperfold/Dabl-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ecosistema Tavi Desktop y Tavi Code: https://aperfold.vercel.app/#ecosystem
- Guia de hardware: https://aperfold.vercel.app/#hardware
- Thread 1 Arena (demo): https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Dataset de benchmark: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Thread 1 (modelo hermano): https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Fimno 1 (modelo hermano): https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
