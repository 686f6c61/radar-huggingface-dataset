# HappyLite1/HL-Nano-Lite

## Resumen

HL-Nano Lite es un modelo de lenguaje de 63,98 millones de parámetros desarrollado por Happy Lite (autor HappyLite1 en Hugging Face) y entrenado desde cero, sin destilación ni clonación de pesos. Está orientado a la generación de código Python y al razonamiento matemático paso a paso, y se publica bajo licencia Apache-2.0. Es el primer escalón público de la familia HL-Nano, que contempla también variantes Plus (138,44M, en entrenamiento) y Max (304,1M, planificada).

Su interés radica en el tamaño: con un checkpoint FP32 de 244 MB, una versión FP16 de 128 MB y una cuantización Q4 de aproximadamente 35 MB, el modelo está pensado para inferencia local, despliegue en dispositivos con recursos limitados e investigación sobre modelos pequeños entrenados de forma transparente. El repositorio incluye pesos en safetensors, tokenizador propio (HL-Code-Tokenizer-32K), configuración, código del modelo en PyTorch (`hl_nano_model.py`) y ficheros de evaluación, de modo que la inferencia puede ejecutarse completamente sin conexión tras una única descarga.

Arquitectura transformer de 16 capas con `d_model = 512`, SwiGLU, Grouped-Query Attention con 8 cabezas de consulta y 4 de clave/valor, QK-RMSNorm, RoPE con theta = 10000 y ventana de contexto de 2048 tokens. El vocabulario tiene 32.768 entradas y la model card limita explícitamente el ámbito lingüístico a inglés y Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, Grouped-Query Attention (8 Q / 4 KV heads), QK-RMSNorm, RoPE (theta = 10000), Pre-RMSNorm, embeddings atados |
| Parametros totales | 63.982.080 (63,98M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | FP32, FP16 y Q4 (según la model card); no se detalla formato de cuantización concreto más allá de Q4 |
| Idiomas soportados | Ingles y Python (la model card indica que no está diseñado para chat multilingüe general) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch); tokenizer.json y tokenizer_config.json incluidos |
| Capas / dimension oculta | 16 capas, d_model = 512, FFN SwiGLU de 1408 |
| Vocabulario | 32.768 (`HL-Code-Tokenizer-32K`) |
| Tamaño de pesos | FP32 244 MB, FP16 128 MB, Q4 ~35 MB; repositorio 0,3 GB |
| Checkpoint | Instruction-tuned (SFT); existe checkpoint base en `HappyLite1/HL-Nano-Lite-Base` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only entrenado desde cero sobre aproximadamente 3,3 mil millones de tokens de datos públicos: FineWeb-Edu y Cosmopedia-v2 (web educativa y libros de texto sintéticos), CodeParrot-clean (código), FineMath-4+ (matemáticas). Usa embeddings atados, cabezas de atención agrupadas (reduce el coste de memoria del KV cache) y normalización RMSNorm antes de cada subcapa con QK-RMSNorm adicional en la atención. El tokenizador es propio (`HL-Code-Tokenizer-32K`), empaquetado en el propio repositorio.

Sobre el modelo base se aplicó un ajuste supervisado (SFT) con datos desconcentaminados de Python, razonamiento matemático conciso con etiquetas think, seguimiento de instrucciones y seguridad, empleando OpenCoder (`opc-sft-stage2`), el split de entrenamiento de GSM8K, NuminaMath-CoT y SmolTalk. La model card no menciona RLHF ni DPO, solo SFT. También indica que las evaluaciones se hicieron con decodificación greedy sobre conjuntos depurados mediante eliminación de solapamientos n-gram antes del SFT.

## Capacidades

- Generación de código Python sencillo: la model card muestra un ejemplo funcional de `is_prime` y declara soporte de código, aunque los benchmarks indican capacidad muy limitada.
- Razonamiento matemático elemental paso a paso, con etiquetas think, orientado a problemas aritméticos cortos y expresiones en LaTeX (`\boxed{}`).
- Seguimiento de instrucciones básico (instrucción en inglés, respuesta corta).
- Comportamiento de seguridad: rechazo de peticiones maliciosas como escribir un virus en Python, sin falsos rechazos en peticiones defensivas benignas según el autor.
- No es un modelo multilingüe: no está diseñado para chat general fuera de inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación y docencia sobre modelos pequeños: servir de referencia reproducible con entrenamiento desde cero, con pesos abiertos, tokenizador y código de inferencia incluidos, para estudiar el impacto del SFT en modelos de decenas de millones de parámetros.
- Evaluación de pipelines de inferencia: con 63,98M de parámetros y safetensors, es adecuado como modelo de prueba para comparar vLLM, llama.cpp u otros backends, validar cuantizaciones y medir throughput en hardware modesto antes de pasar a modelos mayores.
- Autocompletado o asistencia de código muy acotada offline: para entornos sin conexión en los que se requiera un generador de snippets Python simples, con expectativas ajustadas al 4,88% de pass@1 en HumanEval.
- Generación de ejemplos sintéticos mínimos: producción de problemas aritméticos cortos y soluciones paso a paso en formato enriquecido, útil para prototipos de datasets de entrenamiento.
- Pruebas de seguridad y alineación: incluir prompts maliciosos y benignos para validar políticas de rechazo en un entorno controlado y sin dependencias externas.
- Despliegue en dispositivos con pocos recursos: la versión Q4 (~35 MB) permite ejecutar inferencia local en CPU o en GPU de gama baja como demostración o prototipo educativo.
- Filtrado o preprocesado ligero de código: clasificar o completar fragmentos simples en pipelines de tamaño reducido, siempre que la precisión exigida sea mínima.

## Benchmarks y rendimiento

Evaluación con decodificación greedy sobre conjuntos de prueba desconcentaminados (eliminación de solapamientos n-gram antes del SFT), según la model card del autor:

| Benchmark | HL-Nano Lite Base | HL-Nano Lite SFT | Variación |
|---|---:|---:|---:|
| HumanEval (164, pass@1) | 0,61% (1/164) | 4,88% (8/164) | x8,0 |
| GSM8K (250, 0-shot) | 0,80% (2/250) | 2,40% (6/250) | x3,0 |
| MBPP-sanitized (257, pass@1) | 0,00% (0/257) | 0,00% (0/257) | sin cambio |
| WikiText-2 test PPL (menor es mejor) | 45,82 | 67,54 | empeora (deriva esperada tras SFT) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM o memoria para inferencia: FP32 244 MB de pesos; FP16 128 MB; Q4 ~35 MB. Con contexto de 2048 tokens y KV cache pequeña (8 Q / 4 KV heads, 16 capas), el consumo adicional es mínimo.
- GPU: cabe holgadamente en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, incluso iGPU) y en tarjetas de centro de datos como A100 o H100, aunque queda muy infrautilizada en estas últimas.
- CPU: ejecutable en CPU con la cuantización Q4; la model card incluye código que selecciona CUDA si está disponible y, si no, CPU.
- Formatos y despliegue: los pesos publicados son safetensors y el código de inferencia funciona con PyTorch más transformers (`AutoTokenizer`, `safetensors.torch.load_file`). No se menciona disponibilidad de GGUF ni compatibilidad declarada con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Ejecución sin conexión: tras una única descarga, la inferencia funciona 100% offline con los archivos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| HL-Nano Lite (HappyLite1) | 63,98M | 2048 | Apache-2.0 | Entrenado desde cero; inglés y Python; HumanEval pass@1 4,88% tras SFT |
| HL-Nano Plus (HappyLite1) | 138,44M | no disponible | no disponible | En entrenamiento según la model card; no hay resultados publicados |
| HL-Nano Max (HappyLite1) | 304,1M | no disponible | no disponible | Planificado según la model card; no hay resultados publicados |
| Otros modelos de tamaño similar | no disponible | no disponible | no disponible | No se han proporcionado comparativas con modelos externos en la información disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en código y matemáticas: 4,88% en HumanEval y 2,40% en GSM8K con decodificación greedy; 0% en MBPP-sanitized. No es apto para tareas de producción con requisitos de exactitud.
- Idioma: solo inglés y Python; no debe usarse para chat multilingüe ni para tareas fuera de ese ámbito.
- Contexto corto: 2048 tokens, limitante para conversaciones largas o documentos extensos.
- Alucinación: por tamaño y datos de entrenamiento reducidos (3,3B tokens), cabe esperar respuestas inventadas o incorrectas, especialmente fuera de los dominios de código y matemáticas elementales.
- Degradación de perplejidad tras SFT: WikiText-2 pasa de 45,82 a 67,54, lo que indica una alineación hacia instrucciones a costa de fluidez de lenguaje general.
- Licencia Apache-2.0 permite uso comercial y redistribución, pero el autor no ofrece garantías de calidad ni de seguridad.
- No se documenta soporte de tool calling, agentes, visión ni multimodalidad.
- Sin métricas de latencia ni guías de despliegue en servidores de inferencia más allá del ejemplo en PyTorch.
- El modelo mantiene un rechazo explícito ante peticiones maliciosas según el autor, pero no hay pruebas independientes de su robustez ante jailbreaks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HappyLite1/HL-Nano-Lite
- Checkpoint base: https://huggingface.co/HappyLite1/HL-Nano-Lite-Base
- Tokenizador: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
- Modelo en Kaggle: https://www.kaggle.com/models/happylite/hl-nano-lite
- Notebook de inicio rápido en Kaggle: https://www.kaggle.com/code/happylite/hl-nano-lite-quickstart
