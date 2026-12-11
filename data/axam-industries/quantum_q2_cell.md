# Axam-industries/Quantum_Q2_Cell

## Resumen

Quantum_Q2_Cell es un modelo de lenguaje ultra-ligero de 752,39 millones de parámetros desarrollado por Axam-industries dentro de su familia Quantum 1. Se distribuye exclusivamente en formato GGUF con cuantización Q4_K_M (499,5 MiB en disco) y está pensado para inferencia local offline en equipos con 2-4 GB de RAM y sin GPU. Deriva de Qwen/Qwen3.5-0.8B mediante full fine-tuning en bf16 sobre 44.384 ejemplos curados, orientados a operación de terminal Linux, automatización estructurada (JSON/TOML/Cron) y conversación en español e inglés.

El modelo resuelve un nicho muy concreto: ejecutar tareas de CLI y generación de estructuras de datos en hardware marginal (laptops con Celeron N4120, mini-PC, contenedores Docker/Podman con límites estrictos de memoria). Frente a alternativas de mayor tamaño, prioriza velocidad y huella de memoria: declara 56,34 tok/s en un perfil de 4 vCPU/3,6 GiB y 43,04 tok/s en 2 vCPU/1,8 GiB, con picos de RAM de 398,8 MiB y 328,0 MiB respectivamente.

La relevancia actual del modelo está en su propuesta de eficiencia energética (0,130 Wh por 1k tokens según el autor) y en su licencia Apache-2.0, que permite uso comercial y derivados. No obstante, sus resultados en tareas de razonamiento general y código complejo son muy limitados, por lo que debe evaluarse como herramienta especializada y no como sustituto de modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 4.096-32.768 en despliegue local |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | espanol, ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); sin safetensors publicados en el repo |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen/Qwen3.5-0.8B, según declara el autor en la sección de atribución de la model card. No se especifican en la información disponible detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni innovaciones arquitectónicas propias. El ajuste se realizó mediante full fine-tuning en bf16 con el optimizador adamw_torch_fused sobre 44.384 ejemplos de entrenamiento y 905 de evaluación. No se documenta la composición exacta del dataset, ni si hubo fases de RLHF, DPO o SFT adicionales.

La model card menciona una ventana de contexto nativa de 262.144 tokens, coherente con la familia Qwen3.5, aunque recomienda operar entre 4.096 y 32.768 tokens en despliegue local por limitaciones de memoria. El entrenamiento está claramente sesgado hacia tareas de terminal (comandos `find`, `sed`, `tar`, pipelines bash), generación de JSON/TOML con esquemas estrictos y automatización tipo cron. No se documentan técnicas como decodificación especulativa, atención lineal o mezcla de expertos.

## Capacidades

- Generación de texto conversacional en español e inglés, con soporte multi-turno.
- Generación de comandos de terminal Linux y pipelines bash (benchmark Terminal-Bench 4.1 con 75,0% declarado).
- Automatización estructurada: JSON, TOML, cron y esquemas estrictos (AutomationBench-AA con 75,0% declarado).
- Integración con llama.cpp y llama-server, incluyendo endpoint compatible con OpenAI (`/v1/chat/completions`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de chat.
- Inferencia CPU-only con huella de memoria inferior a 400 MiB en cuantización Q4_K_M.
- Capacidad limitada de razonamiento general y matemáticas (25,0% en Agents' Last Exam v1.1 y HLE-Diamond).
- Sin capacidades de visión (no incluye proyector `mmproj`).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso más allá de lo que cubre la benchmark de automatización.

## Casos de uso

- Automatización de tareas de sistema en servidores de bajos recursos: el modelo puede generar comandos `find`, `sed`, `tar` y pipelines bash a partir de instrucciones en lenguaje natural, ejecutándose en un contenedor con 2 GB de RAM asignados y sin GPU, lo que permite integrarlo en imágenes Docker ligeras.
- Generación de archivos de configuración estructurados: producción de JSON, TOML y expresiones cron con esquemas estrictos, útil para pipelines de aprovisionamiento o scripts de despliegue que necesitan salida parseable y validable.
- Asistente de terminal offline en laptops económicas: con 499,5 MiB en disco y un pico de 398,8 MiB de RAM, cabe en equipos tipo Celeron N4120 y permite consultas de CLI sin conexión a internet.
- Chatbot de soporte técnico básico en español: conversaciones multi-turno sobre comandos y configuración de Linux, aprovechando el ajuste específico en español y el contexto amplio (recomendado hasta 32.768 tokens).
- Servidor local compatible con OpenAI para prototipado: mediante `llama-server` se expone un endpoint `/v1/chat/completions` que permite probar aplicaciones sin depender de APIs externas ni de GPU.
- Automatización de tareas programadas: generación de entradas cron y scripts de mantenimiento a partir de descripciones textuales, con validación posterior mediante parseo del JSON/TOML de salida.
- Filtrado y transformación de texto en pipelines de datos: dado su bajo coste por token (0,130 Wh/1k tokens según el autor), puede usarse para clasificación o reescritura de registros a gran escala en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, campo `verified: false`):

| Benchmark | Quantum_Q2_Cell (Q4_K_M) |
|---|---|
| Terminal-Bench 4.1 (local CLI) | 75,0% |
| AutomationBench-AA (JSON/TOML/Cron) | 75,0% |
| Agents' Last Exam v1.1 | 25,0% |
| HLE-Diamond | 25,0% |
| Terminal-Bench-Science 0.1 | 25,0% |
| SWE-sweep (local Python) | 0,0% |
| Vending-Bench 2 (simulación) | 1.362,50 USD |
| Throughput CPU 4 vCPU / 3,6 GiB RAM | 56,34 tok/s (pico 398,8 MiB) |
| Throughput CPU 2 vCPU / 1,8 GiB RAM | 43,04 tok/s (pico 328,0 MiB) |
| Throughput GPU | 313,7 tok/s · 146,4 W · 0,130 Wh/1k tokens |

| Perfil de hardware simulado (cgroups v2) | pp128 | tg64 | Pico de RAM |
|---|---|---|---|
| 4 vCPU · 3,6 GiB RAM | 301,25 t/s | 56,34 t/s | 398,8 MiB |
| 2 vCPU · 1,8 GiB RAM | 164,17 t/s | 43,04 t/s | 328,0 MiB |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en GPU el modelo ocupa menos de 1 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta 313,7 tok/s con 146,4 W, sin especificar el modelo de GPU empleado.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- CPU-only: perfil mínimo validado de 2 vCPU / 1,8 GiB RAM con 328,0 MiB de pico; perfil cómodo de 4 vCPU / 3,6 GiB RAM con 398,8 MiB de pico.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (etiqueta `ollama` en el repo), cualquier runtime compatible con GGUF.
- Latencia y throughput: 56,34 tok/s en 4 vCPU y 43,04 tok/s en 2 vCPU (generación, `tg64`); 301,25 t/s y 164,17 t/s en prefill (`pp128`) respectivamente.
- Almacenamiento: 499,5 MiB para el archivo GGUF Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Quantum_Q2_Cell | 752,39 M | 262.144 | Apache-2.0 | GGUF Q4_K_M | Especializado en CLI/JSON; 75,0% en Terminal-Bench 4.1 |
| Quantum1-2B (mismo autor) | ~2 B (no confirmado) | no disponible | no disponible | no disponible | Mayor conocimiento general y STEM (75,0% en Agents' Last Exam según el autor); menor eficiencia energética (2,2× peor) |
| Qwen3.5-0.8B (modelo base) | ~800 M | no disponible | Apache-2.0 | safetensors, GGUF | Modelo generalista del que deriva; sin ajuste específico en CLI/JSON |

No se dispone de datos verificables de otros modelos comparables de la misma categoría (SLM < 1B para edge) en la información proporcionada.

## Limitaciones y advertencias

- Código Python complejo: 0,0% en SWE-sweep según el autor; no es adecuado para generación de código de producción ni tareas de ingeniería de software.
- Generación web one-shot: no logra producir landing pages complejas con animaciones JS/GSAP en una sola pasada.
- Razonamiento general limitado: 25,0% en Agents' Last Exam v1.1, HLE-Diamond y Terminal-Bench-Science 0.1.
- Sin capacidades de visión (no incluye proyector `mmproj`).
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5-0.8B y entrenarse sobre un dataset específico de CLI/automatización, es previsible un sesgo hacia ese dominio y un rendimiento degradado en conversación general.
- Riesgo de alucinación: alto en tareas fuera de su dominio de entrenamiento, dado el tamaño reducido y la especialización del ajuste.
- Contexto: aunque declara 262.144 tokens nativos, el autor recomienda operar entre 4.096 y 32.768 por limitaciones de memoria; no hay validación independiente de la calidad en contextos largos.
- Licencia Apache-2.0: permite uso comercial y derivados con atribución a Qwen Team y Axam-industries; no se identifican restricciones adicionales.
- Benchmarks no verificados: todos los resultados declarados tienen `verified: false`; deben tomarse como indicativos y validarse en el caso de uso concreto antes de producción.
- Idiomas: solo español e inglés; no se garantiza calidad en otros idiomas.
- Fecha de creación del repo (2026-12-08) y nomenclatura del modelo base (Qwen3.5-0.8B) no verificables de forma independiente con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Axam-industries/Quantum_Q2_Cell
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
- Ollama (runtime alternativo): https://ollama.com
