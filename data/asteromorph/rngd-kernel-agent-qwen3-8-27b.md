# Asteromorph/rngd-kernel-agent-qwen3.8-27b

## Resumen

`Asteromorph/rngd-kernel-agent-qwen3.8-27b` es un modelo de codigo agentico especializado en escribir, verificar y optimizar kernels para RNGD, la NPU de inferencia de FuriosaAI basada en la arquitectura Tensor Contraction Processor (TCP). Lo desarrolla Asteromorph Inc. con soporte de FuriosaAI, y parte de un ajuste fino (SFT + RL) sobre `Qwen/Qwen3.8-27B`, con recompensas basadas en correccion y en ciclos medidos sobre hardware RNGD real.

El modelo resuelve un cuello de botella muy concreto: la sintonizacion manual de kernels en Rust con `furiosa-opt`, la libreria estandar y compilador de FuriosaAI. Al ejecutarse en una sola GPU, permite a desarrolladores individuales mantener bucles largos de optimizacion sin depender de modelos comerciales en cada iteracion. Su uso previsto es como subagente MCP de un agente de codigo comercial: el agente principal planifica y este modelo implementa, depura y optimiza.

Con 27,8 mil millones de parametros, ventana de contexto de 131.072 tokens, pesos en safetensors y licencia Apache 2.0, es relevante ahora porque demuestra que un modelo abierto de tamano medio puede igualar en tareas de optimizacion de kernels a modelos frontera propietarios, y generalizar a arquitecturas no vistas durante el entrenamiento (porto MiniCPM-V 4.7 y Gemma 4 a RNGD de extremo a extremo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B); tipo `qwen3_5` en transformers |
| Parametros totales | 27.781.427.952 (~27,8 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (configuracion recomendada con `--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 (variante publicada `rngd-kernel-agent-qwen3.8-27b-FP8`); pesos base en safetensors |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |
| Pipeline | image-text-to-text (multimodal entrada imagen + texto) |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas / likes | 86 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-14 / 2026-12-15 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~27,8 B de parametros obtenido por ajuste fino de `Qwen/Qwen3.8-27B`. El entrenamiento combina SFT y aprendizaje por refuerzo (RL) sobre las versiones `furiosa-opt` 0.8.1 y 0.9.0, con funciones de recompensa que premian la correccion funcional del kernel y el numero de ciclos medidos en hardware RNGD real. Para la version 0.10.0 de `furiosa-opt`, el autor recomienda incluir ejemplos resueltos en el prompt, lo que sugiere que el modelo depende del contexto few-shot para APIs mas recientes.

La innovacion tecnica principal no esta en la arquitectura sino en el dominio de entrenamiento: el modelo aprende a manejar tensores, gestionar la memoria del chip y programar la planificacion de ejecucion en `furiosa-opt`, un lenguaje de bajo nivel en Rust. El pipeline declarado es `image-text-to-text`, por lo que admite entradas multimodales, aunque la model card no detalla el modulo de vision ni los datos de preentrenamiento del modelo base (numero de tokens, composicion del dataset o uso de RLHF/DPO no estan disponibles).

## Capacidades

- Generacion de codigo en Rust especifico para `furiosa-opt`, incluyendo gestion manual de memoria y scheduling de la NPU RNGD.
- Escritura, compilacion, depuracion y verificacion de kernels contra un harness de evaluacion.
- Optimizacion iterativa de kernels existentes para reducir ciclos de ejecucion.
- Razonamiento multi-paso y comportamiento agentico: puede operar como subagente MCP de un agente de codigo comercial (se cita Claude Sonnet 5.5 como agente principal).
- Soporte de trazas de razonamiento con etiquetas think, que el autor recomienda mantener en el contexto.
- Entrada multimodal imagen + texto segun el pipeline declarado (`image-text-to-text`).
- Capacidades multilingues limitadas a ingles y coreano.
- Generalizacion a modelos y operaciones no vistas durante el entrenamiento (portado de MiniCPM-V 4.7 y Gemma 4 a RNGD).

## Casos de uso

- Portado de modelos a RNGD: el modelo escribe los kernels `furiosa-opt` necesarios para ejecutar de extremo a extremo una arquitectura nueva en la NPU, como demuestra con MiniCPM-V 4.7 (1B) y Gemma 4 (12B), con salidas equivalentes a las originales.
- Subagente MCP en un pipeline de agentes: se expone como herramienta a un agente comercial que planifica; el modelo se encarga de implementar, depurar y optimizar, reduciendo el gasto en tokens del agente principal (se reporta un 41% menos de tokens de salida en 3 tareas de optimizacion).
- Optimizacion de rendimiento de kernels existentes: dado un kernel que ya funciona, el modelo propone y valida versiones mas rapidas midiendo ciclos en hardware RNGD real, con mejoras reportadas de 1,47x a 10,61x en el conjunto de tareas de optimizacion.
- Generacion de bibliotecas de operadores para NPU: el autor cita `furiosa-opt-projects` (busqueda vectorial y Boltz-2 para RNGD) como ejemplo de librerias desarrolladas con este modelo.
- Automatizacion de tareas de KernelBench: con ejemplos resueltos de `furiosa-opt` 0.10.0 en el prompt, resuelve 27 de 40 intentos en tareas dificiles de KernelBench (frente a 4 sin ejemplos), usando un 40% menos de tokens.
- Investigacion en compiladores y DSL de hardware: sirve como banco de pruebas para estudiar como un modelo de 27B aprende un lenguaje de bajo nivel con recompensas medidas en silicio, sin coste de API por iteracion.
- Entorno de desarrollo local para ingenieros de rendimiento: al caber en una GPU de 80 GB, un desarrollador individual puede ejecutar bucles largos de optimizacion en su propia maquina, algo inviable con modelos frontera por coste.

## Benchmarks y rendimiento

Evaluacion sobre 44 tareas en el mismo harness de agente, con cada kernel compilado y puntuado en RNGD. Las tareas se dividen en implementacion (22), dificiles con operaciones grandes de KernelBench (10) y optimizacion (12). La puntuacion refleja correccion y speedup sobre una linea base.

| Modelo | Overall ↑ | Implementation ↑ | Optimization ↑ | Coste API ↓ |
| :--- | ---: | ---: | ---: | ---: |
| Gemini 4 Neon | 1.878 | 1.978 | 2.593 | $42,89 |
| GPT-6.2 Sol | 1.808 | 1.849 | 2.406 | $10,69 |
| Kimi K3.1 Pro | 1.498 | 1.777 | 1.901 | $25,24 |
| Gemini 4 Hydrogen | 1.474 | 1.689 | 2.057 | $20,98 |
| GPT-6.1 Terra | 1.444 | 1.563 | 1.844 | $4,76 |
| **Este modelo (27B)** | **1.147** | **1.452** | **1.396** | self-hosted |
| Claude Sonnet 5.5 | 1.132 | 1.619 | 0.766 | $12,79 |
| Claude Haiku 5.5 | 0.957 | 1.538 | 0.687 | $2,41 |
| GPT-6 Luna | 0.845 | 1.316 | 0.686 | $1,25 |
| Qwen3.8-27B (base) | 0.832 | 1.227 | 0.801 | self-hosted |

Conclusiones declaradas por el autor: iguala a Claude Sonnet 5.5 en la puntuacion global, supera a Claude Sonnet 5.5, Claude Haiku 5.5 y GPT-6 Luna en tareas de optimizacion, y mejora claramente a su modelo base (1,147 frente a 0,832). En el portado de MiniCPM-V 4.7 a RNGD redujo el tiempo por token de salida un 6,8%.

## Requisitos de hardware

- VRAM estimada: ~55,6 GB en pesos safetensors sin cuantizar; con FP8 (variante publicada) el requisito baja aproximadamente a la mitad, aunque el autor no publica la cifra exacta.
- GPU recomendada: una GPU de 80 GB o mas (A100 80GB, H100 80GB, H200) para la version base, segun la instruccion explicita de la model card (`vllm serve ... --max-model-len 131072` en una sola GPU de 80 GB+).
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en precision completa; la variante FP8 podria requerir aun ~28 GB, por lo que no se garantiza su ejecucion en consumer.
- NPU: la variante FP8 se ejecuta en dos tarjetas FuriosaAI RNGD con Furiosa-LLM 2026.5.0b5, reutilizando el FXB publicado de `furiosa-ai/Qwen3.6-27B-FP8`.
- Opciones de despliegue: vLLM y SGLang con servidor compatible OpenAI; Furiosa-LLM para RNGD. No se mencionan llama.cpp, Ollama ni TGI.
- Compilacion y puntuacion de kernels: requiere una tarjeta RNGD con `furiosa-opt` instalado; sin ella el modelo puede generar codigo pero no verificarlo.
- Latencia y throughput: no disponibles. El primer arranque en Furiosa-LLM ejecuta un paso de profiling de ejecucion; los arranques posteriores tardan menos de un minuto.
- Parametros de muestreo recomendados: `temperature=1.0` y `top_p=1.0`, manteniendo las trazas think en contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall (harness RNGD) | Licencia | Disponibilidad |
| :--- | ---: | ---: | ---: | :--- | :--- |
| Este modelo | ~27,8 B | 131.072 | 1,147 | Apache 2.0 | Pesos abiertos en HF; FP8 para RNGD |
| Qwen3.8-27B (base) | ~27 B (no disponible exacto) | no disponible | 0,832 | no disponible en la informacion | Pesos abiertos en HF |
| Claude Sonnet 5.5 | no disponible | no disponible | 1,132 | Propietaria | API comercial |
| GPT-6 Luna | no disponible | no disponible | 0,845 | Propietaria | API comercial |
| Kimi K3.1 Pro | no disponible | no disponible | 1,498 | Propietaria | API comercial |

Frente a su modelo base, la mejora es de +0,315 puntos globales y de +0,595 en optimizacion. Frente a los modelos propietarios, la comparativa solo es valida dentro de este harness especifico de kernels RNGD; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Limitaciones y advertencias

- Sigue por detras de los modelos comerciales mas fuertes en operaciones grandes y dificiles (tareas "hard" de KernelBench) y en algunas tareas de optimizacion.
- Esta ajustado para trabajo de kernels, no para seguimiento general de instrucciones ni para explicaciones; su uso fuera de ese dominio degrada la calidad.
- Cargas de trabajo complejas (tensores grandes, convoluciones, GEMM con precision FP32) requieren ejemplos resueltos de `furiosa-opt` en el prompt; sin ellos el rendimiento cae drasticamente (4 frente a 27 intentos resueltos en KernelBench hard).
- Para `furiosa-opt` 0.10.0 es necesario incluir ejemplos resueltos en el prompt; el modelo fue entrenado con 0.8.1 y 0.9.0.
- Idiomas limitados a ingles y coreano; no se declara soporte de castellano.
- La compilacion y puntuacion de kernels exige hardware RNGD real con `furiosa-opt`; sin esa NPU no se puede cerrar el bucle de verificacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; al ser un modelo de codigo con verificacion por compilacion, los errores tienden a ser detectables, pero no hay datos publicados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B.
- La model card aparece truncada al final ("This is not an o..."), por lo que podria faltar informacion adicional.
- El pipeline declarado es `image-text-to-text`, pero no se documentan detalles del modulo de vision ni de su entrenamiento multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asteromorph/rngd-kernel-agent-qwen3.8-27b
- Variante FP8: https://huggingface.co/Asteromorph/rngd-kernel-agent-qwen3.8-27b-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- FXB de referencia: https://huggingface.co/furiosa-ai/Qwen3.6-27B-FP8
- `furiosa-opt`: https://github.com/furiosa-ai/furiosa-opt
- Proyectos desarrollados con el modelo: https://github.com/Asteromorph-Corp/furiosa-opt-projects
- Documentacion para desarrolladores de FuriosaAI: https://developer.furiosa.ai
- RNGD: https://furiosa.ai/rngd
- KernelBench: https://github.com/ScalingIntelligence/KernelBench
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
