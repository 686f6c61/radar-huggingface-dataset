# Aperfold/Thread-1-73B-GGUF

## Resumen
Thread 1 (73B) es un modelo de lenguaje de tipo Mixture of Architectures (MoA) desarrollado por Aperfold y publicado en Hugging Face en formato GGUF para su uso con llama.cpp. Cuenta con 72.896.219.008 parámetros totales distribuidos en 41 bloques, con 384 expertos MoE enrutados por bloque y un bloque adicional de Multi-Token Prediction nativo (blk.40). Su propuesta principal es ofrecer un contexto nativo de 1.048.576 tokens (1M) ejecutable en GPU de consumo, algo poco habitual en modelos de su escala.

El modelo está orientado a programación de sistemas (Rust, Go, Python, C/C++, TypeScript), auditoría de ciberseguridad defensiva (OWASP WSTG, MITRE ATT&CK, CWE/CVE) y tareas de razonamiento de largo alcance. Soporta ocho idiomas (inglés, ruso, alemán, español, francés, chino, japonés y coreano) y se distribuye bajo licencia Apache 2.0, lo que facilita su integración comercial.

Su relevancia actual radica en la combinación de una ventana de contexto de 1M tokens con una huella de memoria reducida mediante cuantización Q4_0 de la caché KV y offload selectivo de expertos a CPU, permitiendo inferencia local con decodificación especulativa MTP en equipos con 8 GB de VRAM y 32 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Architectures (MoA): Transformer con MoE de 384 expertos enrutados por bloque, 41 bloques (incluye bloque MTP nativo blk.40) y componentes DeltaNet |
| Parametros totales | 72.896.219.008 (≈72,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | GGUF con caché KV q4_0 (ctk q4_0, ctv q4_0); otras cuantizaciones no disponibles |
| Idiomas soportados | en, ru, de, es, fr, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
Thread 1 emplea una arquitectura Mixture of Architectures que combina capas de atención con mecanismos MoE: cada uno de los 41 bloques enruta entre 384 expertos, y el bloque 40 incorpora Multi-Token Prediction nativo, usado para decodificación especulativa mediante `--spec-type draft-mtp`. La model card menciona componentes DeltaNet asociados al recuerdo de contexto largo y hace referencia a "siete componentes" del MoA, aunque el detalle de esos siete componentes no se incluye en la información disponible.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo se evalúa sobre el dataset propio Aperfold/MoA-Reasoning-Bench (benchmark adversarial de siete ejes) y sobre EvalPlus HumanEval. Tampoco se detalla el proceso de cuantización más allá del uso de imatrix (etiqueta presente en el repositorio) y la caché KV en q4_0.

## Capacidades
- Generación de texto conversacional en ocho idiomas.
- Síntesis de código en Rust, Go, Python, C/C++ y TypeScript, con resultados declarados de 98,17% en HumanEval Base y 92,68% en HumanEval+ 80x Strict.
- Razonamiento de largo alcance con contexto nativo de 1M tokens y recuperación de aguja declarada del 100% en el benchmark DeltaNet Long-Context Recall.
- Auditoría de ciberseguridad defensiva orientada a OWASP WSTG, MITRE ATT&CK y CWE/CVE.
- Decodificación especulativa con Multi-Token Prediction (draft-mtp) para acelerar la generación.
- Formato de razonamiento compatible con `--reasoning-format deepseek` en llama-server (etiquetas think).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistente de programación de sistemas en local: el modelo puede generar y revisar código Rust, Go, Python, C/C++ y TypeScript con 98,17% en HumanEval Base, integrándose en editores o terminales (Tavi Code) sin depender de la nube.
- Análisis de repositorios completos: gracias a los 1M tokens de contexto nativo, es posible cargar un codebase extenso y hacer preguntas sobre dependencias, flujos de datos o vulnerabilidades en una sola pasada.
- Auditoría de seguridad defensiva: el modelo puede revisar configuraciones y código frente a OWASP WSTG, MITRE ATTCK y CWE/CVE, generando informes de hallazgos en entornos aislados.
- Revisión de logs y trazas de incidentes: con contexto de 1M tokens, se pueden analizar volcados largos de registros para correlacionar eventos y detectar patrones anómalos.
- Atención al cliente multilingüe: el soporte de en, ru, de, es, fr, zh, ja y ko permite gestionar conversaciones multi-turno en distintos idiomas con un único despliegue.
- Despliegue en estaciones de trabajo con GPU de consumo: la combinación de cuantización GGUF, caché KV q4_0 y offload de expertos a CPU permite servir el modelo en portátiles con 8 GB de VRAM y 32 GB de RAM.
- Generación asistida en pipelines de CI: el modelo puede ejecutarse vía llama-server en un contenedor para tareas de generación de tests o resúmenes de cambios, siempre que se valide el output antes de aplicarlo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parametros | HumanEval Base | HumanEval+ 80x Strict | Ejecuta 1M en GPU de 8 GB |
|---|---|---|---|---|
| Thread 1 (73B) (Aperfold) | 72,9B MoA | 98,17% (161/164) | 92,68% (152/164) | Sí (75,5 tok/s, 7,58 GiB VRAM) |
| DeepSeek-R1-0528 | 671B MoE | 97,60% | 90,90% | No (cluster en la nube) |
| Claude Sonnet 4.5 | Propietario | 95,70% | 89,60% | No (API en la nube) |
| Fimno 1 (9B) (Aperfold) | 9,0B Dense | 92,07% | 86,59% | 512K YaRN (51-53 tok/s) |
| GPT-4o (2024-11) | Propietario | 90,20% | 87,20% | No (API en la nube) |

| Benchmark | Metrica | Valor |
|---|---|---|
| EvalPlus HumanEval (164/164) | pass@1 Base | 98,17% |
| EvalPlus HumanEval+ (80x Strict) | pass@1 Plus | 92,68% |
| Aperfold MoA 7-Axis Adversarial Benchmark (DeltaNet Long-Context Recall) | accuracy | 100% |

Rendimiento declarado: 75,49 tok/s a contexto completo de 1.048.576 tokens (69,40 tok/s con los 40 capas a stride=0) en un portátil con RTX 3070 Ti Laptop (8 GB VRAM) y 32 GB de DDR5, sin swap.

## Requisitos de hardware
- VRAM estimada: la model card reporta 7,58 GiB de VRAM en el ejemplo de 8 GB con `-ngl 99`, `-ctk q4_0`, `-ctv q4_0`, `--moe-cache-mib 4096`, `--moe-cache-cpu-share 0.00` y offload de los tensores de expertos FFN de los bloques 00 a 39 a CPU.
- RAM del sistema: el ejemplo de la model card usa 32 GB de DDR5 con la mayor parte de los pesos MoE en CPU, dado que el repo GGUF ocupa 73,8 GB.
- GPU recomendadas: RTX 3070 Ti Laptop (8 GB) como configuración mínima documentada; GPUs de mayor VRAM (RTX 4090, A100, H100) permiten cargar más expertos en GPU y reducir la latencia, aunque no se publican cifras para esas configuraciones.
- Cabe en GPU de consumo: sí, según el ejemplo documentado con 8 GB de VRAM y 32 GB de RAM.
- Opciones de despliegue: llama.cpp / llama-server (build propio incluido en el repositorio), Tavi Desktop y Tavi Code (clientes del autor), y un runtime portable Linux x86_64 con CUDA 12 (`tavi-engine-linux-x64-cuda12.tar.gz`). vLLM, Ollama y TGI no están documentados en la información disponible.
- Latencia y throughput: 75,49 tok/s a 1M de contexto y 69,40 tok/s con stride=0 en la configuración de referencia; el resto de combinaciones no está documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thread 1 (73B) | 72,9B MoA | 1M nativo | 98,17% (autor) | Apache 2.0 | Pesos GGUF en HF |
| DeepSeek-R1-0528 | 671B MoE | no disponible | 97,60% (autor) | no disponible en la info | Pesos públicos (según autor) |
| Claude Sonnet 4.5 | Propietario | no disponible | 95,70% (autor) | Propietaria | Solo API |
| Fimno 1 (9B) | 9,0B Dense | 512K YaRN | 92,07% (autor) | Apache 2.0 | Pesos GGUF en HF |
| GPT-4o (2024-11) | Propietario | no disponible | 90,20% (autor) | Propietaria | Solo API |

La comparativa procede íntegramente de la tabla publicada por el autor del modelo; los resultados del resto de modelos no han sido verificados de forma independiente en esta ficha.

## Limitaciones y advertencias
- Los benchmarks publicados (HumanEval Base 98,17%, HumanEval+ 92,68%, recall 100% a 1M) están declarados por el autor con `verified: false`; no hay evaluación independiente.
- La referencia a "claude-sonnet-4.5", "gpt-4o" y "deepseek-r1" en la tabla comparativa proviene de la model card y no se acompaña de versiones concretas ni metodología replicable.
- La model card indica que la actualización del archivo solo modifica el nombre y la plantilla de chat incrustados; los tensores son idénticos al release anterior. No hay detalle sobre el dataset de entrenamiento ni sobre posibles sesgos.
- Riesgo de alucinación en tareas de seguridad y código: no se documentan tasas de falsos positivos en auditoría (OWASP, MITRE) ni en informes de vulnerabilidades.
- El contexto de 1M depende de la cuantización de caché KV (q4_0) y del offload selectivo de expertos a CPU; configuraciones distintas pueden degradar calidad o precisión de recuperación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta términos adicionales para el uso de los builds propios (llama-server, Tavi Desktop, Tavi Code) ni para la redistribución del runtime portable.
- El rendimiento casero (75 tok/s) se ha medido con un servidor específico del autor y parámetros concretos (`-ot`, `--moe-cache-mib 4096`, `--dry-*`, `--spec-type draft-mtp`); no es extrapolable sin esas banderas.
- Soporte de tool calling, function calling y agentes multi-paso: no documentado.
- Residencia del modelo en GPU: el modelo completo ocupa 73,8 GB en GGUF; sin offload a CPU no entra en GPUs de consumo.
- El repositorio tiene 537 descargas y 1 like en el momento de redactar la ficha; comunidad reducida y madurez del ecosistema por confirmar.

## Enlaces
- Hugging Face: https://huggingface.co/Aperfold/Thread-1-73B-GGUF
- Dataset de benchmark: https://huggingface.co/datasets/Aperfold/MoA-Reasoning-Bench
- Space (Arena): https://huggingface.co/spaces/Aperfold/Thread-1-Arena
- Documentación del ecosistema (Tavi Desktop y Tavi Code): https://aperfold.vercel.app/#ecosystem
- Guía de hardware: https://aperfold.vercel.app/#hardware
- Script de lanzamiento: https://aperfold.vercel.app/downloads/run-thread.sh
- Runtime portable Linux x64 CUDA 12: https://huggingface.co/Aperfold/Thread-1-73B-GGUF/resolve/main/tavi-engine-linux-x64-cuda12.tar.gz
- Modelo hermano Fimno 1 (9B): https://huggingface.co/Aperfold/Fimno-1-9B-GGUF
