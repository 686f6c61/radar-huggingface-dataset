# Honkware/Qwen4-35B-A3B-exl3-HQ-3.20bpw

## Resumen

Qwen4-35B-A3B-exl3-HQ-3.20bpw es una cuantización de 3,20 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B, publicada por Honkware mediante su método HonkQuant y en formato EXL3 para ExLlamaV3. El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, capaz de procesar texto e imágenes (pipeline image-text-to-text) en inglés y chino.

El interés de esta variante radica en que reduce el requisito de VRAM a 14,6 GiB frente a los 64,7 GiB del BF16 o los 37,0 GiB de la versión FP8 oficial, manteniendo una perplejidad de 7,61 en WikiText-2 (solo un 0,30 % por encima del BF16 de referencia). Esto permite ejecutar un modelo MoE multimodal de 35B en GPUs de consumo de gama alta, algo imposible con los pesos originales.

La cuantización emplea un esquema mixto: las capas críticas (atención completa, atención lineal GDN, expertos compartidos, lm_head y visión) se mantienen a 6,00 bpw, mientras que los 30.720 tensores de expertos enrutados se comprimen a 3,06 bpw de media (rango 2,5-4,0). El modelo conserva además decodificación especulativa MTP-1 y embeddings en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención completa + atención lineal GDN), con MTP-1 |
| Parametros totales | 35B (según nomenclatura del modelo base; no verificado en el repo) |
| Parametros activos | A3B, aproximadamente 3B activos por token (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 3,20 bpw promedio (expertos enrutados 2,5-4,0 bpw; resto a 6,00 bpw; embeddings BF16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B; la cuantización no añade restricciones) |
| Formato de pesos | Safetensors en formato EXL3 (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con dos tipos de atención: atención completa y atención lineal GDN (probablemente Gated DeltaNet), según los grupos de módulos listados en la receta de cuantización. Incluye expertos compartidos y expertos enrutados, además de un cabezal de predicción multi-token (MTP-1) que permite decodificación especulativa con un factor de aceptación medido de 1,94x. También soporta entrada de imágenes (pipeline image-text-to-text), con los pesos de visión cuantizados a 6,0 bpw.

La cuantización HonkQuant v1 aplica un esquema de calibración basado en Hessians de afinidad Empirical-Bayes para MoE y un reajuste de escalas con dos Hessians en FP32. La evaluación de fidelidad se realizó con el script oficial `exllamav3/eval/qbench.py` sobre WikiText-2 (32 secuencias de 2.048 tokens, con un suelo de ruido BF16 de 0,0149) y con `eval2k` (98.256 tokens). No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (image-text-to-text): descripción de imágenes, VQA y tareas que combinen entrada visual y textual.
- Decodificación especulativa MTP-1 nativa, con aceptación de 1,94x en tareas de código.
- Compatible con servidores OpenAI-compatible (TabbyAPI) y con la API Python de ExLlamaV3.
- Capacidades de código y matemáticas heredadas del modelo base (no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling y agentes: no disponible en la documentación proporcionada.

## Casos de uso

- Asistente multimodal local en GPU de consumo: con 14,6 GiB de VRAM, el modelo cabe en una RTX 4090 de 24 GB y permite desplegar un asistente que responde a consultas sobre imágenes sin depender de APIs externas.
- Atención al cliente bilingüe (inglés/chino): el modelo puede gestionar conversaciones multi-turno en ambos idiomas, aprovechando la ventana de contexto del modelo base (longitud no disponible en la ficha).
- Generación de código asistida con decodificación especulativa: gracias a MTP-1 (1,94x de aceptación), es adecuado para autocompletado y generación de código en entornos locales con baja latencia.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o formularios combinando entrada visual y textual en un único modelo.
- Prototipado de agentes multimodales: la integración con TabbyAPI (servidor OpenAI-compatible) facilita conectar el modelo a frameworks de agentes que esperan una API estándar.
- Investigación en cuantización: el repo incluye métricas de fidelidad (KLD, PPL, Top-1, KV cache) que lo convierten en un caso de estudio reproducible para evaluar el impacto de EXL3 a 3,20 bpw en modelos MoE multimodales.
- Despliegue en estaciones de trabajo con una sola GPU: sustituye a configuraciones multi-GPU necesarias para el BF16 (64,7 GiB) o el FP8 (37,0 GiB), reduciendo coste de infraestructura.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente al BF16 y al FP8 oficial (WikiText-2, qbench):

| Variante | VRAM | Mean KLD ↓ | Med KLD ↓ | p99 KLD ↓ | PPL (Δ) ↓ |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 64,7 GiB | - | - | - | 7,58 |
| FP8 oficial | 37,0 GiB | 0,0241 | 0,0079 | 0,2664 | 7,59 (+0,01 %) |
| HonkQuant 5,00 bpw | 20,4 GiB | 0,0294 | 0,0095 | 0,3315 | 7,58 (+0,01 %) |
| HonkQuant 3,20 bpw (este repo) | 14,6 GiB | 0,0881 | 0,0276 | 1,0914 | 7,61 (+0,30 %) |

KV cache y Top-1 a 2K:

| Variante | 2K Top-1 ↑ | KV Q6_6 KL ↓ | KV Q4_4 KL ↓ |
|---|---:|---:|---:|
| BF16 (referencia) | 100,0 % | - | - |
| FP8 oficial | 97,9 % | 0,0059 | 0,0080 |
| HonkQuant 5,00 bpw | 97,8 % | 0,0067 | 0,0084 |
| HonkQuant 3,20 bpw (este repo) | 96,3 % | 0,0162 | 0,0175 |

Evaluaciones adicionales:

| Variante | qbench p90 KLD ↓ | eval2k Mean KL ↓ | MTP-1 Coding (acc/4) ↑ |
|---|---:|---:|---:|
| FP8 oficial | 0,0531 | 0,0072 | - |
| HonkQuant 5,00 bpw | 0,0655 | 0,0082 | 2,71 (1,94x) |
| HonkQuant 3,20 bpw (este repo) | 0,1865 | 0,0256 | 2,86 (1,94x) |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,6 GiB según el autor (pesos cuantizados; hay que añadir el espacio para el KV cache y buffers de activación).
- GPU recomendadas: RTX 4090 (24 GB) o superior para ejecución en una sola GPU de consumo; A100/H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16 GB de VRAM efectiva (por ejemplo RTX 4080/4090 o equivalentes), dejando margen para el KV cache.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.0) como librería Python, TabbyAPI como servidor HTTP OpenAI-compatible con decodificación especulativa MTP-1 nativa, y text-generation-webui con el loader ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM (el formato EXL3 es específico de ExLlamaV3).
- Latencia y throughput: no disponibles de forma directa; el factor de aceptación MTP-1 de 1,94x en tareas de código sugiere una mejora sustancial en throughput respecto a decodificación sin especulación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM (cuantizado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 35B (3B activos) | No disponible | 64,7 GiB | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B FP8 oficial | 35B (3B activos) | No disponible | 37,0 GiB | Apache-2.0 | Hugging Face (Qwen) |
| HonkQuant 5,00 bpw | 35B (3B activos) | No disponible | 20,4 GiB | Apache-2.0 | Hugging Face (Honkware) |
| Este repo (3,20 bpw) | 35B (3B activos) | No disponible | 14,6 GiB | Apache-2.0 | Hugging Face (Honkware) |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,20 bpw introduce degradación medible: Mean KLD de 0,0881 frente a 0,0241 del FP8 oficial, y p99 KLD de 1,0914 (más de 4x el del FP8), lo que indica colas de error más pronunciadas en algunos tokens.
- La perplejidad aumenta un 0,30 % respecto al BF16; el Top-1 a 2K cae al 96,3 % (frente al 97,9 % del FP8).
- Solo soporta inglés y chino según los metadatos; no hay información sobre otros idiomas.
- La longitud de contexto no está documentada en la ficha; debe consultarse la model card del modelo base Qwen/Qwen4-35B-A3B.
- El formato EXL3 requiere ExLlamaV3 >= 1.7.0 y no es portable a otros motores de inferencia (llama.cpp, vLLM, TGI, Ollama).
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada.
- Uso comercial permitido bajo Apache-2.0, heredada del modelo base; la cuantización no añade restricciones.
- El recuento de parámetros del repo no está verificado; las cifras de VRAM y tamaño deben tomarse de la documentación del autor, no inferirse del tamaño del repo (38,1 GB, que incluye múltiples ficheros y metadatos).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-3.20bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante HonkQuant 5,00 bpw: https://huggingface.co/Honkware/Qwen4-35B-A3B-exl3-HQ-5.00bpw
- Colección HonkQuant: https://huggingface.co/collections/Honkware/honkquant-6b27a76180608db659ac8d97
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- HonkQuant: https://github.com/Honkware/honkquant
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
