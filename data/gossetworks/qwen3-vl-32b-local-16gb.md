# GossetWorks/Qwen3-VL-32B-Local-16GB

## Resumen

GossetWorks/Qwen3-VL-32B-Local-16GB es una versión comprimida mediante quantización consciente del entrenamiento (QAT) del modelo Qwen/Qwen3-VL-32B-Instruct, un modelo de visión-lenguaje de 32.000 millones de parámetros orientado a computer use y GUI grounding. El autor, Gosset Works LLC, aplica su esquema propietario de quantización E8 lattice (`gosset_e8_g2_v1`) para reducir los pesos a 12,22 GiB, permitiendo ejecutar un modelo de 32B en una única GPU de consumo de 16 GB (RTX 5080, RTX 4080, RTX 5070 Ti), donde las alternativas en BF16 (~67 GiB) o AWQ 4-bit (~20,5 GiB) agotan la memoria.

La propuesta técnica consiste en mantener el codificador visual en bfloat16 nativo (351 tensores) y empaquetar las 448 capas lineales del modelo de lenguaje (31.210 millones de parámetros) en códigos E8 de 16 bits con 2,26 bits efectivos por peso. El modelo se distribuye con soporte directo en `transformers` mediante `trust_remote_code`, un kernel Triton incluido para decodificación rápida en Linux o WSL2, y un servidor compatible con la API de OpenAI (`serve.py`) para integrarlo en agentes de computer use.

Es relevante ahora porque demuestra que un modelo de 32B con capacidades de grounding visual y control de escritorio puede ejecutarse completamente offline en hardware de consumo, sin depender de vLLM ni de GPUs de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen3-VL) con capas lineales empaquetadas en E8 lattice (`gosset_e8_causal_lm`) |
| Parametros totales | 7.036.821.744 (metadatos del Hub); 31,21B en capas lineales del LM segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT E8-G2 a 2,2594 BPW efectivos (uint16 E8 lattice, `gosset_e8_g2_v1`); codificador visual en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12,22 GiB en disco; repo de 13,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-32B-Instruct, un transformer multimodal de tipo vision-language. Gosset Works aplica quantization-aware training (QAT) con un esquema de lattice E8 propietario denominado `gosset_e8_g2_v1`: las 448 capas lineales del modelo de lenguaje (31,21B parámetros) se empaquetan en códigos uint16 sobre la red E8, logrando 2,2594 bits efectivos por peso sin tablas de búsqueda (zero-LUT). El codificador visual, formado por 351 tensores, se mantiene en bfloat16 nativo para preservar la calidad del grounding.

La inferencia se realiza con un kernel Triton E8 integrado en el código del modelo (`trust_remote_code`), sin necesidad de wheels CUDA propietarias. En Windows nativo sin Triton, el modelo recurre a una ruta de decodificación aritmética en PyTorch puro, funcional pero sensiblemente más lenta. La model card no detalla el dataset de entrenamiento ni si se aplicó RLHF o DPO sobre el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- GUI grounding y computer use: localización de elementos en capturas de pantalla para agentes que operan interfaces gráficas.
- Document question answering: respuesta a preguntas sobre documentos escaneados o capturas (DocVQA).
- Razonamiento matemático de nivel escolar (GSM8K).
- Soporte de conversación multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Integración con clientes compatibles con la API de OpenAI mediante `serve.py` (Agent-S, Open Interpreter, Browser-Use, OpenWebUI, Cline).
- Capacidades de tool calling y agentes multi-paso: no disponibles explícitamente en la información proporcionada, aunque el modelo base Qwen3-VL-Instruct las soporta por diseño.

## Casos de uso

- Agentes de computer use offline: el modelo puede analizar capturas de pantalla y localizar elementos de interfaz (86,16% en ScreenSpot) para automatizar clics y flujos de escritorio sin enviar datos a la nube, ejecutándose en una RTX 5080 con 16 GB.
- Automatización de escritorio en entornos aislados: gracias a su despliegue 100% local y a la licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad estrictos (sanidad, banca, administración pública) donde no se permite tráfico saliente.
- Procesamiento de documentos escaneados: con 92,54 ANLS en DocVQA, puede extraer información de facturas, formularios e informes en pipelines de digitalización documental.
- Asistentes de accesibilidad para usuarios con discapacidad visual: el modelo describe capturas de pantalla y guía la interacción con la interfaz en tiempo real, con decodificación multimodal a ~8,84 tok/s en RTX 5080.
- Prototipado de agentes GUI en estaciones de trabajo de desarrollador: el servidor compatible con OpenAI permite conectar Cline, Open Interpreter o Browser-Use sin infraestructura de centro de datos.
- Evaluación e investigación en quantización extrema: el esquema E8-G2 a 2,26 BPW sirve como referencia reproducible para estudiar el compromiso entre compresión y rendimiento en modelos multimodales de 32B.
- Automatización de pruebas de interfaz (RPA): integrado en pipelines de QA que verifican que los elementos de una aplicación aparecen en las posiciones esperadas de la captura.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub):

| Modelo / perfil | Pesos en disco | Cabe en GPU de 16 GB | ScreenSpot (1.272) | ScreenSpot-Pro 4K (1.581) | DocVQA ANLS / EM (5.349) | GSM8K Flex / Strict | WikiText-2 Word PPL |
|---|---|---|---|---|---|---|---|
| Stock BF16 (Qwen3-VL-32B-Instruct) | ~64 GiB | No (OOM) | 91,98% | 54,27% | 95,12% / 90,15% | 88,93% / 88,86% | 8,4222 |
| AWQ 4-bit oficial | ~20,5 GiB | No (OOM) | 92,22% | 53,00% | 95,21% / 90,11% | 87,79% / 87,04% | 8,5634 |
| Gosset E8-G3 3,25-BPW (tier 24 GB) | 15,85 GiB | No (GPU de 24 GB) | 87,11% | 27,39% | 93,35% / 86,54% | 81,73% / 82,79% | 8,8200 |
| Gosset E8-G2 Grounding | 12,22 GiB | Sí (<15 GiB pico) | 85,77% | 23,53% | 91,18% / 82,41% | 84,23% / 82,49% | 10,6910 |
| Gosset E8-G2 Polished Flagship | 12,22 GiB | Sí (<15 GiB pico) | 86,16% | 30,93% | 92,54% / 84,88% | 84,91% / 83,17% | 10,7523 |

Mediciones del autor en RTX 5080 de 16 GB con el perfil E8-G2: 12,216 GiB de pesos asignados, 12,717 GiB de pico de asignación CUDA, 14.941 / 16.303 MiB totales en `nvidia-smi` incluyendo el escritorio, 11,02 tok/s en decodificación de texto, 8,84 tok/s en decodificación multimodal y 4/4 clics correctos en un escritorio real.

## Requisitos de hardware

- VRAM estimada: 12,22 GiB de pesos; pico de asignación CUDA de 12,72 GiB; ~14,9 GiB totales en `nvidia-smi` con escritorio activo.
- GPU recomendadas: NVIDIA RTX 5080, RTX 4080 o RTX 5070 Ti (16 GB). El autor indica que BF16 (~67 GiB) y AWQ 4-bit (~20,5 GiB) fallan por OOM en estas GPUs.
- Cabe en GPU de consumo: sí, en modelos de 16 GB con Linux o Windows WSL2. En Windows nativo sin Triton funciona pero con decodificación mucho más lenta.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText(..., trust_remote_code=True)` y kernel Triton; servidor OpenAI-compatible incluido (`serve.py`) en `http://127.0.0.1:8000/v1`. vLLM y Ollama están en la hoja de ruta del autor y requieren un PR de formato upstream.
- Rendimiento estimado: 11,02 tok/s en decodificación de texto y 8,84 tok/s en multimodal en RTX 5080 (medido por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GossetWorks/Qwen3-VL-32B-Local-16GB | 32B (empaquetado E8-G2) | No disponible | ScreenSpot 86,16%; DocVQA 92,54 ANLS; GSM8K 84,91% | Apache 2.0 | Hugging Face, `transformers` + `serve.py` |
| Qwen/Qwen3-VL-32B-Instruct (BF16) | 32B | No disponible | ScreenSpot 91,98%; DocVQA 95,12 ANLS; GSM8K 88,93% | Apache 2.0 (según base) | Hugging Face, `transformers` |
| AWQ 4-bit oficial del mismo base | 32B (4-bit) | No disponible | ScreenSpot 92,22%; DocVQA 95,21 ANLS; GSM8K 87,79% | Apache 2.0 (según base) | Hugging Face |
| Gosset E8-G3 3,25-BPW | 32B (3,25 BPW) | No disponible | ScreenSpot 87,11%; DocVQA 93,35 ANLS; GSM8K 81,73% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Pérdida de rendimiento frente al base BF16: ScreenSpot-Pro cae de 54,27% a 30,93% y WikiText-2 PPL empeora de 8,42 a 10,75; la compresión a 2,26 BPW degrada especialmente tareas de grounding fino.
- Benchmarks declarados por el autor y no verificados (`verified: false` en el model-index); deben tratarse como orientativos hasta su reproducción independiente.
- Dependencia de Triton para el rendimiento declarado: en Windows nativo sin Triton la decodificación aritmética en PyTorch puro es mucho más lenta.
- No hay soporte nativo en vLLM ni Ollama; requiere `trust_remote_code` y el servidor `serve.py` incluido.
- El repo tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto muy reciente y sin validación comunitaria amplia.
- No se han publicado datos sobre sesgos, idiomas soportados ni longitud de contexto en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar las condiciones del modelo base Qwen3-VL-32B-Instruct.
- Riesgo de alucinación en tareas de grounding y document QA no cuantificado por el autor; en producción conviene validar las coordenadas de clic antes de ejecutar acciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GossetWorks/Qwen3-VL-32B-Local-16GB
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Dataset ScreenSpot: https://huggingface.co/datasets/rootsautomation/ScreenSpot
- Dataset ScreenSpot-Pro: https://huggingface.co/datasets/likaixin/ScreenSpot-Pro
- Dataset DocVQA: https://huggingface.co/datasets/lmms-lab/DocVQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Contacto del autor: licensing@gossetworks.com
