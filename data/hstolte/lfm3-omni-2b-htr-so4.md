# hstolte/LFM3-Omni-2B-HTR-SO4

## Resumen

LFM3-Omni-2B-HTR-SO4 es una cuantizacion derivada del modelo multimodal LiquidAI/LFM3-Omni-2B, desarrollada por el usuario hstolte. Se trata de un checkpoint "any-to-any" (texto, vision, video y audio de entrada y salida) reempaquetado mediante el esquema de cuantizacion HTR-XDNA-SO4 para ejecutarse sin GPU en las NPU AMD XDNA2 de la plataforma Strix Halo. El backbone LLM se cuantiza a 5 o 3 bits por peso, mientras que las torres multimodales (vision, encoder de audio, proyectores, embeddings de codebook y decoder de profundidad) se mantienen en BF16 sin cuantizar.

El modelo conserva la arquitectura y capacidades del LFM3-Omni-2B original de Liquid AI, un modelo de aproximadamente 2.000 millones de parametros con soporte multimodal completo y pipeline any-to-any. La aportacion de esta ficha es la cuantizacion: el backbone pasa de BF16 a un formato de trellis dual-stream con pesos empaquetados, lo que reduce el checkpoint total a 2,63 GB en la variante de 5 bits y a 2,20 GB en la de 3 bits.

Es relevante porque demuestra inferencia multimodal completa en NPU sin GPU, un nicho poco cubierto por las herramientas habituales (vLLM, llama.cpp, TGI), que estan orientadas a CUDA o CPU. El autor publica metricas de fidelidad frente al modelo BF16 original mediante divergencia KL sobre vocabulario completo, lo que permite evaluar la perdida de calidad de forma cuantitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-Omni (transformers multimodal any-to-any con torres de vision, audio y video) |
| Parametros totales | aproximadamente 2.000 millones (modelo base LFM3-Omni-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la calibracion cubre ventanas de 2K, 4K y 8K) |
| Tipos de cuantizacion | HTR-XDNA-SO4-5.00 (5.000 BPW, V=2) y HTR-XDNA-SO4-3.00 (3.000 BPW, V=4); torres multimodales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | safetensors (torres multimodales, `omni_mm.safetensors`) y binario propietario del backbone (`weights_so4.bin`); vocoder en `audio_tokenizer/` |

## Arquitectura y entrenamiento

El modelo base LFM3-Omni-2B es un transformer multimodal de Liquid AI con pipeline any-to-any: procesa y genera texto, vision, video y audio. Esta version cuantizada mantiene intactas las torres de modalidad en BF16 (vision tower, encoder de audio, proyectores, embeddings de codebook y decoder de profundidad) y solo cuantiza el backbone LLM. El runtime que consume estos pesos es `htr-xdna-server`, que incluye un motor C (`lfm3_so4_engine.c`), un runner Python (`so4_runner.py`) y un runtime multimodal (`omni_runtime.py`), ademas de un servidor compatible con la API de OpenAI.

La cuantizacion sigue el estandar HTR v4: trellis dual-stream con BF16 y cuantizacion GPTAQ (beta=0,5, damp=0,01), RHT-128 bilateral, Block-LDLQ de 16 columnas, CurveTQ, costura QTIP tail-biting (L=11, LUT `vldb.4x32` de 16 KiB), refit de escalas por fila ponderado por Hessiana en FP32, guarda PSD con `cholesky_ex`/`eigh` en FP64 y verificacion de dequantizacion por slab con error absoluto maximo inferior a 1e-4. La calibracion uso 4.016.128 tokens unicos bajo MaCa 2K/4K/8K (proporciones 0,50/0,28/0,22), combinando siete dominios reales off-policy con un 16,79% de autogeneracion on-policy del propio modelo BF16, renderizados con la plantilla ChatML de LFM3-Omni.

## Capacidades

- Generacion de texto y razonamiento en modo chat con plantilla ChatML.
- Entrada y salida multimodal: vision, video y audio (pipeline any-to-any).
- Entrada y salida de audio a 24 kHz mediante el vocoder LiquidCodec incluido en `audio_tokenizer/`.
- Procesamiento de documentos largos (la calibracion incluye ventanas de 8K tokens).
- Capacidades de codigo y agenticas evaluadas en los dominios de calibracion (`code_4k`, `agentic_4k`).
- Capacidades multilingues presentes en el corpus de calibracion (`multilingual_2k`).
- Ejecucion en NPU AMD XDNA2 sin GPU (zero-GPU) mediante el runtime htr-xdna-server.
- Servidor compatible con la API de OpenAI para integracion en aplicaciones existentes.

## Casos de uso

- Inferencia multimodal en equipos sin GPU: el modelo esta disenado para ejecutarse en NPU AMD XDNA2 (Strix Halo), lo que permite desplegar vision, audio y texto en portatiles o mini-PC sin tarjeta grafica dedicada.
- Asistentes de voz locales: con entrada y salida de audio a 24 kHz y el vocoder LiquidCodec, se puede construir un asistente conversacional por voz que no envia datos a la nube, adecuado para entornos con requisitos de privacidad.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite tareas de comprension de documentos escaneados o capturas, combinando OCR implicito y razonamiento sobre el contenido.
- Analisis de video en el borde: al soportar entrada de video, puede usarse para descripcion o resumen de clips en dispositivos con NPU, sin depender de servidores remotos.
- Prototipado con API compatible con OpenAI: el servidor `openai_server.py` permite sustituir un endpoint remoto por el modelo local en aplicaciones que ya usan el formato de la API de OpenAI, reduciendo costes de integracion.
- Evaluacion de cuantizacion en produccion: las dos variantes (5 y 3 bits) permiten comparar fidelidad y tamano en un mismo despliegue; la variante de 3 bits (2,20 GB) es util cuando el espacio o el ancho de banda de memoria es la restriccion principal.
- Investigacion sobre inferencia en NPU: sirve como referencia reproducible para estudiar el impacto de la cuantizacion trellis en la calidad de un modelo multimodal, con metricas KL y Top-1 publicadas por dominio.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al modelo BF16 original (divergencia KL sobre vocabulario completo de 128.000 tokens y Top-1), no benchmarks de tareas estandar como MMLU o HumanEval. Se reproducen a continuacion los datos de fidelidad disponibles:

| Rama | Formato | Tamano backbone | Checkpoint total | KL 6 dominios vs BF16 | Top-1 6 dominios |
|---|---|---:|---:|---:|---:|
| main | HTR-XDNA-SO4-5.00 (5.000 BPW) | 1,08 GB | 2,63 GB | 0,01050 | 95,73% |
| k3 | HTR-XDNA-SO4-3.00 (3.000 BPW) | 648 MB | 2,20 GB | 0,12223 | 85,83% |

Desglose por dominio de la variante de 5 bits (KL y Top-1 frente a BF16):

| Dominio | Tokens | PPL BF16 | KL v2 K5 | Top-1 v2 K5 |
|---|---:|---:|---:|---:|
| reasoning_2k | 32.752 | 2,3205 | 0,00458 | 97,92% |
| code_4k | 32.760 | 5,4184 | 0,00561 | 96,58% |
| long_doc_8k | 32.764 | 12,6202 | 0,01049 | 96,10% |
| factual_2k | 32.752 | 18,5605 | 0,00958 | 95,13% |
| multilingual_2k | 32.752 | 47,0194 | 0,01588 | 93,08% |
| agentic_4k | 32.760 | 21,7237 | 0,01687 | 95,55% |
| 6DOM_OVERALL | 196.540 | 12,0148 | 0,01050 | 95,73% |
| wikitext2_16x2048 | 32.752 | 21,0824 | 0,01371 | 94,46% |
| wikitext2_64x4096 | 262.080 | 16,5475 | 0,01047 | 94,92% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU AMD XDNA2 en plataforma Strix Halo (AMD Ryzen AI Max). El modelo esta disenado para inferencia zero-GPU.
- VRAM: no aplica en el caso de uso previsto; el modelo se ejecuta en la NPU. El checkpoint total ocupa 2,63 GB (5 bits) o 2,20 GB (3 bits) en disco o memoria del sistema.
- GPU: no se documenta soporte para CUDA ni ROCm en la informacion disponible; el runtime es especifico de XDNA2.
- GPU de consumo: no aplica segun la documentacion; no se indica compatibilidad con RTX 4090 u otras GPU de consumo.
- Despliegue: `htr-xdna-server` (motor C `lfm3_so4_engine.c`, runner Python, runtime multimodal y servidor compatible con OpenAI). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Opciones de ejecucion: `python3 openai_server.py --model LFM3-Omni-2B --kv-dtype int8 --port 8098`; la cache KV puede configurarse en int8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| LFM3-Omni-2B-HTR-SO4 (esta ficha) | ~2.000 M | no disponible | texto, vision, video, audio | LFM Open License v1.0 | safetensors + binario HTR, NPU XDNA2 |
| LiquidAI/LFM3-Omni-2B (modelo base) | ~2.000 M | no disponible | texto, vision, video, audio | LFM Open License v1.0 | safetensors, GPU/CPU |
| hstolte/LFM3-1.7B-HTR-SO4 | ~1.700 M | no disponible | texto | LFM Open License v1.0 | safetensors + binario HTR, NPU XDNA2 |
| hstolte/d1-Omni-2B-HTR-SO4 | ~2.000 M | no disponible | multimodal (omni) | no disponible | safetensors + binario HTR, NPU XDNA2 |

La comparativa se limita a variantes del mismo autor y al modelo base, ya que no se dispone de datos de rendimiento de tareas que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del LFM3-Omni-2B original, que no se detallan en la informacion disponible.
- La variante de 3 bits pierde calidad de forma apreciable: KL de 0,12223 y Top-1 del 85,83% frente al 95,73% de la variante de 5 bits; el dominio multilingue es el mas afectado (Top-1 del 75,97% en 3 bits).
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de factualidad mas alla de la perplejidad en el dominio `factual_2k`.
- Dependencia fuerte de hardware y software: requiere NPU AMD XDNA2 y el runtime `htr-xdna-server`; no hay soporte documentado para GPU, CPU generica ni frameworks estandar.
- El backbone se distribuye en un formato binario propietario (`weights_so4.bin`), lo que dificulta su uso fuera del runtime del autor.
- Idiomas soportados no documentados; la evaluacion multilingue se limita a un conjunto de calibracion sin especificar lenguas.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos para uso comercial, ya que no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Numero de descargas muy bajo (49) y sin likes, lo que sugiere poca validacion por parte de la comunidad.
- La model card incluye afirmaciones de rendimiento y de fidelidad generadas por el autor; conviene reproducir las metricas antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Especificacion XDNA SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-1.7B: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Checkpoint hermano d1-Omni-2B: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
- Checkpoint hermano Qwen4-35B-A3B: https://huggingface.co/hstolte/Qwen4-35B-A3B-HTR-SO4
