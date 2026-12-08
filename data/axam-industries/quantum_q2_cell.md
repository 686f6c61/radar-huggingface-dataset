# Axam-industries/Quantum_Q2_Cell

## Resumen

Quantum_Q2_Cell es un modelo de lenguaje de texto de 752,39 millones de parámetros desarrollado por Axam-industries, distribuido exclusivamente en formato GGUF (cuantizaciones Q4_K_M y Q8_0) y pensado para inferencia en CPU en equipos de 2 a 4 GB de RAM sin GPU. Es un ajuste fino completo (full fine-tuning en bf16) sobre el modelo base Qwen/Qwen3.5-0.8B de Alibaba Cloud, especializado en operación de terminal Linux, generación de estructuras JSON/TOML y automatización de tareas acotadas.

El modelo se posiciona dentro de la familia "Quantum 1" como la variante de ultra-bajo consumo y alta velocidad, con un pico de RAM de 398,8 MiB en Q4_K_M sobre 4 vCPU y 56,34 tok/s de generación. Frente a su hermano mayor Quantum1-2B, sacrifica conocimiento general y razonamiento STEM a cambio de un consumo energético 2,2 veces menor y una huella de memoria muy reducida.

Su relevancia actual reside en la combinación de licencia Apache-2.0, compatibilidad con llama.cpp y endpoints OpenAI, y una ventana de contexto nativa declarada de 262.144 tokens (aunque el autor recomienda operar entre 4.096 y 32.768 en despliegue local). Es un modelo de nicho para entornos edge y CI/CD, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 752.393.024 (752,39 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; recomendado 4.096–32.768 en local |
| Tipos de cuantizacion | Q4_K_M (499,5 MiB) y Q8_0 (763,8 MiB) |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); no se publican safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 752,39 M de parámetros obtenido mediante full fine-tuning en bf16 con el optimizador adamw_torch_fused sobre el modelo base Qwen/Qwen3.5-0.8B. El conjunto de entrenamiento consta de 44.384 ejemplos y 905 de evaluación, curados específicamente para operación de terminal Linux, automatización estructurada (JSON/TOML) y tareas acotadas de bajo consumo. No se documenta en la información disponible si hubo fases de RLHF, DPO o preferencias, ni la composición exacta del dataset más allá de su orientación funcional.

La innovación principal no es arquitectónica sino de despliegue: el modelo se distribuye únicamente en GGUF y está optimizado para llama.cpp en CPU, con soporte de plantilla Jinja (--jinja) y servidor compatible con la API de OpenAI. El autor reporta cifras de llama-bench en perfiles de hardware simulados mediante cgroups v2, lo que permite reproducir el rendimiento en entornos de recursos restringidos. No se documentan técnicas como decodificación especulativa, atención lineal o arquitecturas híbridas SSM.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Generación de comandos de terminal Linux y pipelines bash (find, sed, tar, encadenamiento de comandos).
- Automatización estructurada: salida en JSON y TOML con esquemas estrictos, útil para cron jobs y flujos de configuración.
- Razonamiento acotado de múltiples pasos en tareas de tipo agente (resultados parciales en Agents' Last Exam y HLE-Diamond).
- Integración con llama-server y endpoints compatibles con /v1/chat/completions.
- Soporte de plantilla Jinja para formateo de chat.
- Sin capacidades de visión (no incluye proyector mmproj).
- Sin capacidades de audio.
- No se documenta soporte nativo de tool calling o function calling más allá de la compatibilidad de API.

## Casos de uso

- Automatización de tareas de terminal en servidores modestos: el modelo genera comandos de Linux (find, sed, tar, pipelines) para ejecutarse en máquinas de 2–4 GB de RAM sin GPU, con una tasa reportada de 56,34 tok/s en 4 vCPU.
- Generación de ficheros de configuración estructurados: produce JSON y TOML con esquemas estrictos, adecuado para generar configuraciones de servicios, cron jobs o manifiestos en pipelines de despliegue.
- Asistente de CLI embebido en herramientas de desarrollo: al caber en menos de 400 MiB de RAM en Q4_K_M, puede integrarse como autocompletado o generador de comandos dentro de un editor o shell sin dependencia de red.
- Procesamiento por lotes en entornos CI/CD con recursos limitados: la licencia Apache-2.0 y el formato GGUF permiten incluirlo en contenedores ligeros para tareas de normalización de texto o generación de estructuras.
- Filtrado y transformación de logs en edge: con contexto configurable de hasta 32.768 tokens en local, puede resumir o reestructurar bloques de logs en formato JSON en dispositivos con poca memoria.
- Prototipado rápido de agentes de bajo coste: su velocidad en GPU (313,7 tok/s con 146,4 W) y su bajo consumo energético (0,130 Wh por 1k tokens) lo hacen adecuado para experimentación con agentes sencillos donde el coste energético importa.
- Sustituto ligero en entornos air-gapped: al ser un GGUF de menos de 800 MiB y con licencia permisiva, puede desplegarse en sistemas aislados sin conexión para tareas de generación de comandos y estructuras.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (llama-server, benchmarks locales estrictos):

| Benchmark | Q4_K_M | Q8_0 |
|---|---|---|
| Terminal-Bench 4.1 (CLI local) | 75,0% | 50,0% |
| AutomationBench-AA (JSON/TOML/Cron) | 75,0% | 50,0% |
| Agents' Last Exam v1.1 | 25,0% | 50,0% |
| HLE-Diamond | 25,0% | 50,0% |
| Terminal-Bench-Science 0.1 | 25,0% | 25,0% |
| SWE-sweep (Python local) | 0,0% | 0,0% |
| Vending-Bench 2 (simulación) | 1.362,50 USD | 1.362,50 USD |
| Velocidad GPU | 313,7 tok/s · 146,4 W · 0,130 Wh/1k | 245,6 tok/s · 155,4 W · 0,176 Wh/1k |

Rendimiento en CPU (llama-bench, perfiles simulados con cgroups v2):

| Perfil de hardware | Variante | pp128 | tg64 | Pico de RAM |
|---|---|---|---|---|
| 4 vCPU · 3,6 GiB RAM (Celeron N4120) | Q4_K_M | 301,25 t/s | 56,34 t/s | 398,8 MiB |
| 2 vCPU · 1,8 GiB RAM | Q4_K_M | 164,17 t/s | 43,04 t/s | 328,0 MiB |
| 4 vCPU · 3,6 GiB RAM | Q8_0 | 245,32 t/s | 41,54 t/s | 130,7 MiB (mmap) |
| 2 vCPU · 1,8 GiB RAM | Q8_0 | 133,39 t/s | 32,42 t/s | 130,9 MiB (mmap) |

No se han publicado resultados de benchmarks estándar de la industria (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (CPU-only); en GPU, el modelo Q4_K_M ocupa 499,5 MiB y el Q8_0 763,8 MiB, por lo que cabe en cualquier GPU consumer con al menos 1 GB de VRAM libre.
- GPU recomendadas: cualquier GPU con soporte CUDA o ROCm y al menos 1 GB de VRAM; el autor reporta 313,7 tok/s en GPU con 146,4 W, sin especificar el modelo exacto.
- Cabe en GPU consumer: sí, en cualquier RTX, GTX o iGPU con 1 GB o más de memoria asignada.
- CPU-only: diseñado para 2–4 GB de RAM; pico de 398,8 MiB en Q4_K_M y 328,0 MiB en el perfil de 2 vCPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), endpoints compatibles con OpenAI (/v1/chat/completions), plantilla Jinja con --jinja. No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: 56,34 tok/s en 4 vCPU/3,6 GiB RAM (Q4_K_M) y 43,04 tok/s en 2 vCPU/1,8 GiB RAM; 313,7 tok/s en GPU con Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Quantum_Q2_Cell | 752,39 M | 262.144 tokens nativos | Apache-2.0 | GGUF (Q4_K_M, Q8_0) | Especializado en CLI y JSON/TOML; 75% en Terminal-Bench 4.1 (Q4_K_M) |
| Quantum1-2B | no disponible | no disponible | no disponible | no disponible | Mismo autor; 25% en AutomationBench-AA y 75% en Agents' Last Exam; mayor consumo energético (2,2×) |
| Qwen3.5-0.8B (base) | ~800 M | no disponible | Apache-2.0 | safetensors / GGUF | Modelo base del que deriva; no se publican comparativas directas en la información disponible |

No se dispone de datos de benchmarks comparables de terceros (Llama 3.2 1B, Gemma 3 1B, Qwen2.5 0.5B) en la información proporcionada; por tanto, la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Código Python complejo y generación web one-shot: 0,0% en SWE-sweep y el autor reconoce que no genera landing pages complejas con animaciones JS/GSAP en una sola pasada.
- Sin visión: no incluye proyector mmproj; solo texto.
- Conocimiento general y STEM limitados: el autor recomienda Quantum1-2B para esas tareas (75% en Agents' Last Exam frente al 25–50% de este modelo).
- Riesgo de alucinación: al ser un modelo de 752 M parámetros, la fiabilidad fuera de sus dominios de entrenamiento (CLI, JSON/TOML) es baja; no se documentan evaluaciones de factualidad.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Idiomas: solo español e inglés declarados; el rendimiento en otros idiomas no está evaluado.
- Contexto: aunque declara 262.144 tokens nativos, el autor recomienda operar entre 4.096 y 32.768 en local; el rendimiento más allá de ese rango no está validado.
- Licencia: Apache-2.0 permite uso comercial, pero al ser un derivado de Qwen/Qwen3.5-0.8B debe mantenerse la atribución a Alibaba Cloud / Qwen Team según los términos de la licencia.
- Benchmarks: los resultados proceden de benchmarks locales propios del autor (Terminal-Bench 4.1, AutomationBench-AA, HLE-Diamond, Vending-Bench 2), no de evaluaciones independientes; deben interpretarse con cautela.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Axam-industries/Quantum_Q2_Cell
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- llama.cpp (repositorio de referencia para el despliegue): https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
