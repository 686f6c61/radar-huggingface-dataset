# ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF

## Resumen

Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic (edición i1-GGUF) es la versión cuantizada en GGUF, publicada por el usuario ggufvault, del modelo base homónimo de xtools-at. Se trata de un modelo de lenguajes de 4.326.350.848 parámetros (el autor cita 4,66B en la model card) construido sobre la arquitectura Qwen3_5ForConditionalGeneration, especializado en razonamiento, generación de código, matemáticas y uso de herramientas (tool calling / function calling).

Su interés radica en que condensa en un tamaño apto para ejecución local (el repositorio ocupa 2,8 GB) un merge SLERP 2x de linajes derivados de Qwen 3.5, con trazas de razonamiento y agentes (los datasets Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x y lambda/hermes-agent-reasoning-traces aparecen como datos de entrenamiento declarados). La variante "heretic" del linaje indica una edición orientada a reducir rechazos, y la cuantización IQ4_XS con protección de tensores Q8_0 en embeddings y salida busca preservar calidad en un formato pensado para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La licencia Apache 2.0 y el soporte multilingüe declarado (inglés, chino, español, ruso y japonés) lo hacen candidato a despliegues de bajo coste en entornos con GPU de consumo o incluso CPU.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen 3.5) |
| Parametros totales | 4.326.350.848 (metadatos del Hub; 4,66B según la model card) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix / imatrix, perfil kaggle_27b_q8 con protección Q8_0 en embeddings y salida); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio aparte |
| Idiomas soportados | Inglés (en), chino (zh), español (es), ruso (ru), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base está en formato de transformers |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen 3.5 (clase Qwen3_5ForConditionalGeneration) de aproximadamente 4,3 a 4,66B de parámetros. Deriva de un merge SLERP 2x sobre el linaje xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic, cuyo ascendente es xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic. La plantilla de chat es ChatML con soporte de modo razonamiento (etiquetas think) y compatible con --jinja.

En cuanto a datos, la model card lista como datasets asociados Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x y lambda/hermes-agent-reasoning-traces, orientados a trazas de razonamiento y agentes; no se detalla el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO. La cuantización se realizó con llama.cpp y calibración iMatrix sobre el corpus bartowski_v6 (GGUFVault v6 Hybrid: chat + herramientas + código + cadena de pensamiento), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se describen innovaciones técnicas adicionales más allá del propio merge SLERP y la cuantización no lineal con protección de tensores.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento con etiquetas think (chat template "Thinking-Ready").
- Generación y razonamiento de código.
- Matemáticas y problemas de tipo STEM (GSM8K y ARC aparecen en la comparativa de referencia).
- Tool calling / function calling.
- Razonamiento agente y multi-paso (los datasets de trazas de agentes lo respaldan).
- Multilingüe: inglés, chino, español, ruso y japonés.
- Compatibilidad de endpoints (etiqueta endpoints_compatible).

## Casos de uso

- Asistente de código local: el modelo puede autocompletar y explicar código en un IDE o en un pipeline de CI/CD, ejecutándose en GGUF con llama.cpp sobre una GPU de consumo gracias a sus ~4,3B parámetros en IQ4_XS.
- Automatización de llamadas a herramientas: al soportar function calling, puede integrarse como planificador en agentes que invocan APIs (búsqueda, cálculo, bases de datos) en flujos de múltiples pasos.
- Resolución de problemas matemáticos y STEM: uso como tutor o verificador de ejercicios (la comparativa de referencia incluye GSM8K y ARC).
- Atención al cliente multilingüe: su soporte declarado de inglés, español, chino, ruso y japonés permite atender consultas en varios idiomas con un único modelo desplegado localmente.
- Prototipado y evaluación de agentes de razonamiento: útil en investigación para probar cadenas de pensamiento y agentes en un entorno controlado, sin depender de APIs externas.
- Procesamiento de documentos con extracción estructurada: combinando la salida con plantillas JSON vía function calling, para resúmenes o clasificación de texto en entornos con privacidad de datos.
- Despliegue en entornos de escritorio: integración en LM Studio, Ollama o Jan para asistentes privados sin conexión.

## Benchmarks y rendimiento

La model card incluye una comparativa pre-cuantización copiada del modelo base, aunque la extracción disponible está truncada. Los datos visibles son:

| Tarea (métrica) | Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | Jackrong/Qwopus3.5-4B-Coder | xtools-at/Qwen3.5-4B-DeepThought-STEM | xtools-at/Wukong-4B (este linaje) |
|---|---|---|---|---|
| ARC-Easy (acc_norm) | 0,7567 | 0,7508 | **0,7778** | 0,7525 |
| ARC-Challenge (acc_norm) | 0,5350 | 0,5367 | 0,5478 | **0,5512** |
| GSM8K (exact_match) | **0,7756** | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados adicionales de benchmarks (MMLU, HumanEval u otros) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio IQ4_XS ocupa 2,8 GB; la inferencia en GPU requiere en torno a 3-4 GB de VRAM considerando caché KV, aunque el tamaño exacto depende del contexto configurado (la longitud de contexto no está publicada).
- GPU recomendadas: adecuado para GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090; también puede ejecutarse en A100/H100 si se necesita lotes grandes, aunque es sobredimensionado.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más de VRAM (por ejemplo RTX 3050 6 GB, GTX 1660 Super o superiores).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; la model card indica los K-quants estándar en un repo separado si se necesita mayor fidelidad.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento visible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wukong-4B ... heretic (i1-GGUF) | ~4,3B | No disponible | ARC-Challenge 0,5512; ARC-Easy 0,7525 | Apache 2.0 | Hugging Face (GGUF) |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-4B | 4B | No disponible | ARC-C 0,5350; ARC-E 0,7567; GSM8K 0,7756 | No disponible | Hugging Face |
| Jackrong/Qwopus3.5-4B-Coder | 4B | No disponible | ARC-C 0,5367; ARC-E 0,7508 | No disponible | Hugging Face |
| xtools-at/Qwen3.5-4B-DeepThought-STEM | 4B | No disponible | ARC-C 0,5478; ARC-E 0,7778 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación propio de un modelo de 4B; la model card no documenta tasas de error.
- Longitud de contexto no disponible, lo que limita planificar despliegues con ventanas largas.
- El linaje incluye la etiqueta "heretic" (edición orientada a reducir rechazos en el modelo base ascendente), lo que puede implicar una moderación de seguridad reducida; conviene evaluar su comportamiento antes de usarlo en producción.
- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base; los K-quants estándar se ofrecen aparte.
- No se documentan sesgos específicos ni idiomas fuera de los cinco declarados.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales derivadas del merge; se recomienda revisar las licencias de los modelos ascendentes.
- Los benchmarks visibles están copiados del modelo base pre-cuantización, no de la variante GGUF.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic
- Variante con K-quants estándar: https://huggingface.co/ggufvault/Wukong-4B-Qwen3.5-Claude-Opus-DeepSeek-SLERP-2xMerge-heretic-GGUF
- Linaje ascendente: https://huggingface.co/xtools-at/Qwopus3.5-4B-Coder-UNCENSORED-heretic
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets declarados: https://huggingface.co/datasets/Jackrong/Claude-opus-4.6-TraceInversion-9000x · https://huggingface.co/datasets/Jackrong/Claude-opus-4.7-TraceInversion-5000x · https://huggingface.co/datasets/lambda/hermes-agent-reasoning-traces
