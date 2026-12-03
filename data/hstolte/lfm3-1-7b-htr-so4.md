# hstolte/LFM3-1.7B-HTR-SO4

## Resumen

LFM3-1.7B-HTR-SO4 es un checkpoint cuantizado del modelo LiquidAI/LFM3-1.7B, publicado por el usuario hstolte. Se trata de una derivacion orientada a inferencia sin GPU sobre las NPU AMD XDNA2 presentes en los procesadores Strix Halo. La cuantizacion emplea el formato propietario HTR-XDNA-SO4 con 3.000 bits por peso (BPW), lo que reduce el checkpoint completo a 1,13 GB.

El modelo base LFM3-1.7B pertenece a la familia Liquid Foundation Models de Liquid AI, disenada para generacion de texto conversacional y razonamiento. Esta version mantiene las capacidades del original (tool calling nativo, modo de razonamiento con etiquetas think, soporte multilingue en doce idiomas) pero reempaqueta los pesos para que puedan ejecutarse en hardware de bajo consumo sin tarjeta grafica dedicada.

Su relevancia actual radica en que demuestra un flujo de despliegue completo sobre NPU integrada: incluye un servidor compatible con la API de OpenAI, cache KV en INT8, prefix caching radix y batching continuo. Es un artefacto de nicho, pensado para desarrolladores que quieran servir un modelo de 1,7B en equipos con AMD Strix Halo sin depender de una GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, modelo base LiquidAI/LFM3-1.7B); pesos reempaquetados en formato HTR-XDNA-SO4 |
| Parametros totales | 1,7 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | HTR-XDNA-SO4 a 3.000 BPW (L=11, LUT vldb.4x32 de 16 KiB); embeddings en bf16 |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | binario propietario (weights_so4.bin + embed_tokens.bf16.bin); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1,7 mil millones de parametros de la familia LFM3 de Liquid AI. Esta version no reentrena el modelo: aplica una receta de cuantizacion post-entrenamiento denominada HTR v0.3.0, que combina GPTAQ con beta=0.5, rotacion RHT-128 bilateral, Block-LDLQ de 16 columnas, CurveTQ y un cierre QTIP tail-biting. El resultado es un checkpoint de 3.000 BPW con un slab unificado de decodificacion y prefill.

El empaquetado esta especificamente disenado para la NPU XDNA2 de AMD Strix Halo, con una tabla de busqueda (LUT) de 16 KiB y una organizacion interna (L=11) que encaja con el motor de inferencia del servidor htr-xdna-server. Los embeddings se mantienen en bf16 (500 MB) mientras que el resto de pesos ocupa 618 MB. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento en streaming (etiquetas think).
- Tool calling nativo de LFM3, integrable en flujos de function calling.
- Soporte multilingue en doce idiomas: ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita y tailandes.
- Cache KV paginada en INT8 y prefix caching radix de 16 tokens.
- Batching continuo con tamanos de lote de 1 a 8.
- Decodificacion especulativa sin perdida (lossless) con M=8.
- Servidor compatible con la API de OpenAI mediante htr-xdna-server.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el modelo se sirve a traves de la API de OpenAI en el puerto 8098, permitiendo integrar un chatbot sin GPU dedicada y con un consumo de memoria de aproximadamente 1,13 GB.
- Automatizacion de agentes con tool calling: el soporte nativo de function calling de LFM3 permite construir agentes que consulten APIs externas o ejecuten acciones estructuradas en un portatil o mini-PC con NPU XDNA2.
- Procesamiento por lotes de texto en entornos con restricciones energeticas: el batching continuo (B=1..8) y el prefill a 7.175 tok/s permiten clasificar o resumir volumenes moderados de documentos sin infraestructura de GPU.
- Razonamiento en streaming para interfaces interactivas: el modo de pensamiento con etiquetas think y la decodificacion a 67-73 tok/s hacen viable mostrar el razonamiento paso a paso en tiempo real.
- Despliegue multilingue en atencion al cliente: los doce idiomas soportados permiten atender consultas en espanol, ingles, aleman, frances y otros sin cambiar de modelo.
- Prototipado e investigacion sobre cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de 3.000 BPW en perplejidad (WikiText-2 PPL de 10,9968) y en la calidad de generacion.
- Inferencia en el borde (edge computing): al no requerir GPU, encaja en dispositivos embebidos o estaciones de trabajo compactas con NPU AMD.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones de rendimiento y fidelidad sobre AMD Strix Halo con modo de energia por defecto y sin GPU:

| Metrica | Valor |
|---|---|
| Formato | HTR-XDNA-SO4-3.00 (L=11, LUT 16 KiB, 3.000 BPW) |
| Tamano total del checkpoint | 1,13 GB (618 MB pesos + 500 MB embeddings) |
| Prefill (M=1024) | 7.175 tok/s |
| Decodificacion (M=1) | 67,0 tok/s |
| Decodificacion especulativa (M=8) | 73,0 tok/s |
| Perplejidad WikiText-2 (post-1K) | 10,9968 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta disenado para ejecutarse en NPU AMD XDNA2 (Strix Halo), no en GPU.
- GPU recomendadas: no aplica para este checkpoint; el runtime htr-xdna-server esta orientado a la NPU XDNA2.
- Cabe en consumer GPU: no es el objetivo; el formato binario propietario no es compatible con llama.cpp, vLLM ni Ollama.
- Opciones de despliegue: htr-xdna-server (servidor compatible con OpenAI), previa compilacion de libxdna_hal.so.
- Latencia y throughput: 67,0 tok/s en decodificacion y 7.175 tok/s en prefill con M=1024 en Strix Halo con modo de energia por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LFM3-1.7B-HTR-SO4 | 1,7B | no disponible | HTR-XDNA-SO4 (3.000 BPW) | LFM Open License v1.0 | NPU AMD XDNA2 |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | safetensors (bf16) | LFM Open License v1.0 | GPU/CPU |
| hstolte/LFM3-Omni-2B-HTR-SO4 | 2B (Omni) | no disponible | HTR-XDNA-SO4 | LFM Open License v1.0 | NPU AMD XDNA2 |
| hstolte/d1-Omni-2B-HTR-SO4 | 2B (Omni) | no disponible | HTR-XDNA-SO4 | LFM Open License v1.0 | NPU AMD XDNA2 |

## Limitaciones y advertencias

- El formato de pesos es propietario (HTR-XDNA-SO4) y solo funciona con el runtime htr-xdna-server sobre NPU AMD XDNA2; no es portable a GPU, CPU convencional ni a otros motores de inferencia.
- La cuantizacion a 3.000 BPW puede degradar la calidad frente al modelo base en tareas sensibles; la unica metrica de fidelidad publicada es la perplejidad en WikiText-2.
- No se han publicado evaluaciones de sesgo, alucinacion ni calidad multilingue para este checkpoint.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo hereda las limitaciones del LFM3-1.7B base, incluido el riesgo de alucinacion propio de modelos de este tamano.
- El repositorio tiene muy pocas descargas y likes, y el autor no es la organizacion oficial de Liquid AI; conviene validar la reproducibilidad del proceso de cuantizacion.
- No hay informacion sobre la longitud de contexto efectiva soportada por el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hstolte/LFM3-1.7B-HTR-SO4
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Runtime y servidor OpenAI: https://github.com/HawgAuto/htr-xdna-server
- Cuantizador y especificacion del codec: https://github.com/HawgAuto/HTR
- Documentacion del formato XDNA-SO4: https://github.com/HawgAuto/HTR/blob/main/docs/XDNA_SO4.md
- Checkpoint hermano LFM3-Omni-2B: https://huggingface.co/hstolte/LFM3-Omni-2B-HTR-SO4
- Checkpoint hermano d1-Omni-2B: https://huggingface.co/hstolte/d1-Omni-2B-HTR-SO4
