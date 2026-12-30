# HappyLite1/HL-Nano-Lite

## Resumen

HL-Nano Lite es un modelo de lenguaje compacto de 63,98 millones de parámetros entrenado desde cero (from-scratch) por Happy Lite, publicado bajo licencia Apache-2.0. Está orientado a la generación de código Python y al razonamiento matemático paso a paso, y se distribuye como checkpoint instruido (SFT) junto al tokenizador, configuración y código del modelo para permitir una inferencia completamente offline tras una única descarga.

El modelo se entrenó con aproximadamente 3.300 millones de tokens procedentes de corpus públicos, incluyendo datos educativos, código, matemáticas y datos sintéticos. Con un tamaño de repositorio de 0,3 GB y un peso estimado de unos 35 MB en cuantización de 4 bits, está pensado para inferencia en local, despliegue en el borde (edge) y experimentación docente sobre modelos pequeños.

Con un soporte funcional básico —HumanEval 4,88% pass@1 y GSM8K 2,40%— sus prestaciones en benchmarks de razonamiento y código son muy limitadas en términos absolutos. Su interés reside en ser un modelo pequeño, reproducible y sin destilación, útil como base de investigación sobre dinámicas de entrenamiento y para pruebas de infraestructura ligera.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (código en `hl_nano_model.py`); detalles internos no disponibles |
| Parámetros totales | 63.982.080 (~64M) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (la evaluación usa `max_length=1024`) |
| Tipos de cuantización | FP32 (evaluación); Q4 (~35 MB, según el autor); otros formatos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (PyTorch); pesos originales en PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer implementada en PyTorch con código propio (`hl_nano_model.py`), sin destilación ni clonado de pesos de modelos existentes. No se detallan en la información disponible el número de capas, la dimensión de los embeddings ni la configuración de atención. El checkpoint se distribuye junto con `tokenizer.json`, `tokenizer_config.json` y `config.json`, lo que permite ejecutar inferencia completamente offline.

El preentrenamiento se realizó desde cero sobre aproximadamente 3.300 millones de tokens, empleando corpus públicos y sintéticos: FineWeb-Edu, Cosmopedia-v2 (vía smollm-corpus), CodeParrot-clean, FineMath-4+, NuminaMath-CoT y GSM8K. Posteriormente se aplicó un ajuste fino supervisado (SFT) sobre datos descontaminados que incluyen código Python, razonamiento matemático conciso con «etiquetas think», seguimiento de instrucciones y ejemplos de seguridad, tomados en parte de OPC-SFT-Stage2 y SmolTalk. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación por preferencia.

## Capacidades

- Generación de texto en inglés con estilo de respuesta breve y dirigido.
- Generación de código Python a nivel básico (evaluada en HumanEval y MBPP).
- Razonamiento matemático elemental paso a paso, con salida que emplea «etiquetas think».
- Seguimiento de instrucciones tras el ajuste SFT.
- Funcionamiento 100% offline con los ficheros del repositorio.
- No se documenta soporte de tool calling, function calling ni capacidades de agentes.
- No se documenta visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés según los metadatos.

## Casos de uso

- Educación y experimentación sobre entrenamiento de modelos: permite estudiar dinámicas de preentrenamiento y SFT con un modelo reproducible de 64M parámetros.
- Pruebas de pipelines de cuantización e inferencia: su reducido tamaño (unos 35 MB en Q4) facilita validar herramientas como llama.cpp u Ollama sin recursos de GPU.
- Autocompletado básico de código en entornos locales: puede ofrecer sugerencias para fragmentos muy cortos de Python en herramientas de desarrollo con requisitos de memoria mínimos.
- Generación de texto offline en dispositivos con recursos limitados: adecuado para demostraciones en Raspberry Pi, navegador o dispositivos de borde donde no hay conexión.
- Evaluación comparativa de modelos pequeños: sirve como línea base en estudios sobre escalado con presupuestos de cómputo reducidos.
- Docencia sobre tokenización y evaluación: el repositorio incluye tokenizador propio (HL-Code-Tokenizer-32K) y evaluaciones publicadas con `lm-evaluation-harness`.
- Filtro previo o clasificador ligero: puede emplearse en tareas simples de generación de texto corto, aunque con fiabilidad acotada.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificación greedy y conjuntos de test descontaminados:

| Benchmark | Base (64M) | SFT (64M) |
|---|---|---|
| HumanEval (164, pass@1) | 0,61% (1/164) | 4,88% (8/164) |
| GSM8K (250, 0-shot) | 0,80% (2/250) | 2,40% (6/250) |
| MBPP-sanitized (257, pass@1) | 0,00% | 0,00% |
| WikiText-2 test PPL (↓) | 45,82 | 67,54 |

Evaluación oficial con `lm-evaluation-harness` 0.4.13, 0-shot y FP32:

| Benchmark (0-shot) | HL-Nano Lite Base | HL-Nano Lite SFT | Pythia-70M | SmolLM2-135M |
|---|---|---|---|---|
| LAMBADA (OpenAI) acc | 24,39% | 22,71% | 18,5% | 43,0% |
| HellaSwag acc_norm | 29,70% | 29,55% | 27,3% (10-shot) | 43,1% |
| PIQA acc / acc_norm | 60,66% / 58,71% | 61,15% / 59,74% | 59,5% / 59,1% | — / 68,1% |
| ARC-Easy acc / acc_norm | 49,54% / 43,77% | 45,33% / 41,16% | — / 35,0% | — / 64,2% |
| ARC-Challenge acc_norm | 25,00% | 26,11% | 22,1% | 29,7% |
| WinoGrande acc | 50,20% | 51,22% | — | 52,7% |
| SciQ acc / acc_norm | 73,40% / 65,70% | 72,00% / 64,60% | — | 84,0% / — |
| OpenBookQA acc_norm | 29,00% | 28,80% | — | 33,2% |
| BLiMP (media 67 subtareas) | 73,59% | 71,91% | — | 80,1% |
| Media 9 tareas | 45,31% | 44,80% | — | 55,34% |
| WikiText-2 word PPL / bpb (↓) | 70,14 / 1,147 | 103,28 / 1,251 | — | 23,13 / 0,847 |

El propio autor señala que Pythia-70M se entrenó con 92 veces más tokens y SmolLM2-135M con 610 veces más, lo que matiza la comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (64M de parámetros, unos 256 MB de pesos), alrededor de 150 MB en FP16 y aproximadamente 35 MB en Q4.
- GPU recomendadas: innecesarias; cualquier GPU consumer moderna puede ejecutarlo, y la CPU es suficiente para inferencia.
- Cabe en cualquier GPU consumer (RTX 3060, 4090, iGPU, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo (el repositorio incluye `hl_nano_model.py`); otros motores como llama.cpp, Ollama o vLLM no se citan como soportados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 9 tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HL-Nano Lite SFT | 63,98M | No disponible (eval. a 1024) | 44,80% | Apache-2.0 | Hugging Face, Kaggle |
| HL-Nano Lite Base | 63,98M | No disponible (eval. a 1024) | 45,31% | Apache-2.0 | Hugging Face |
| Pythia-70M | 70M | 1024 (evaluado) | — | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | No disponible (eval. a 1024) | 55,34% | Apache-2.0 | Hugging Face |

HL-Nano Lite compite en la categoría de modelos por debajo de 100M parámetros. Frente a Pythia-70M, muestra resultados comparables o ligeramente superiores en LAMBADA, HellaSwag y PIQA, con un presupuesto de entrenamiento mucho menor (3,3B frente a 300B tokens). Frente a SmolLM2-135M, sus resultados son claramente inferiores en todos los benchmarks, aunque también emplea dos órdenes de magnitud menos de cómputo de entrenamiento.

## Limitaciones y advertencias

- Rendimiento muy bajo en tareas de código y matemáticas: HumanEval 4,88% y GSM8K 2,40%; no es apto para producción en estas tareas.
- Degradación tras el SFT en algunos benchmarks (WikiText-2 PPL pasa de 45,82 a 67,54), lo que indica un desplazamiento de alineación esperado.
- Riesgo elevado de alucinación y generación incoherente por el tamaño reducido y el limitado presupuesto de entrenamiento.
- Cobertura exclusivamente en inglés; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada; las evaluaciones usan `max_length=1024`.
- No se documentan medidas de mitigación de sesgos ni evaluaciones de seguridad más allá del SFT con ejemplos de seguridad.
- La licencia Apache-2.0 permite uso comercial con atribución, pero las prestaciones limitan su uso práctico en producción.
- Algunas afirmaciones del autor (descontaminación, reproducción) no pueden verificarse sin ejecutar las evaluaciones.

## Enlaces

- Hugging Face: https://huggingface.co/HappyLite1/HL-Nano-Lite
- Checkpoint base: https://huggingface.co/HappyLite1/HL-Nano-Lite-Base
- Tokenizador: https://huggingface.co/HappyLite1/HL-Code-Tokenizer-32K
- Kaggle Model: https://www.kaggle.com/models/happylite/hl-nano-lite
- Quickstart Notebook: https://www.kaggle.com/code/happylite/hl-nano-lite-quickstart
- Gráfica de benchmarks: https://huggingface.co/HappyLite1/HL-Nano-Lite/resolve/main/assets/hl_nano_lite_benchmarks.png
- Gráfica de dinámicas de entrenamiento: https://huggingface.co/HappyLite1/HL-Nano-Lite/resolve/main/assets/hl_nano_lite_training.png
- Referencia de scores de Pythia: https://zread.ai/EleutherAI/pythia/19-benchmark-scores-overview
