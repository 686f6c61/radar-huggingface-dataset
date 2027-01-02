# LhajTechno/fihrIA-ASR-0.6B-GGUF

## Resumen

fihrIA-ASR-0.6B-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) de 0,6B parametros desarrollado por fihriaLab, especializado en darija (arabe marroqui). Esta pensado para transcripcion robusta de audio real, con manejo nativo de code-switching (mezcla de darija con frances e ingles), salida en escritura arabe y despliegue ligero en CPU.

El modelo se basa en Qwen3-ASR y se distribuye empaquetado para el stack multimodal `mtmd` de llama.cpp, con dos componentes obligatorios: el modelo de lenguaje y un proyector de audio (`mmproj`). La version Q4_K_M ocupa 342 MB (mas 379 MB del mmproj) y permite velocidad 5,98x tiempo real en CPU de portatil, o 255x tiempo real en GPU, segun las cifras del autor.

Con 531.603.456 parametros reales y licencia Apache-2.0, la relevancia actual reside en dos puntos: es una de las pocas familias abiertas dedicadas especificamente a darija con evaluacion publicada, y su variante de 0,6B abre la transcripcion a entornos sin GPU. El autor reporta 7,1% SER en su evaluacion, por delante de Voxtral Mini 4B (8,4%) y MoulSot 1.7B (11,2%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-ASR (multimodal audio-texto), empaquetada para `mtmd` de llama.cpp |
| Parametros totales | 531.603.456 (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor publica cifras con `-c 8192` como referencia de memoria) |
| Tipos de cuantizacion | Q4_K_M y BF16 (mmproj siempre en BF16) |
| Idiomas soportados | `ar` (arabe) y `ary` (darija marroqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp `mtmd`), con safetensors BF16 disponible en el repo base |

## Arquitectura y entrenamiento

El modelo es un sistema ASR multimodal: combina un modelo de lenguaje (derivado de Qwen3-ASR) con un proyector/encoder de audio (`mmproj`) que transforma las caracteristicas acusticas en tokens consumibles por el LM. El autor indica que se entreno usando un tokenizer compartido de darija de 89.000 tokens y se evaluo bajo un protocolo unificado junto con la variante de 1,7B.

La model card no detalla el numero de horas de audio, la composicion del dataset, ni si se aplico RLHF, DPO o ajuste supervisado. Si se explicita que la familia se construyo especificamente para darija y que maneja code-switching de forma nativa (darija con palabras francesas e inglesas embebidas), con salida directa en escritura arabe.

## Capacidades

- Reconocimiento automatico del habla en darija marroqui y arabe estandar.
- Manejo robusto de code-switching: frases mixtas con darija, frances e ingles.
- Salida directa en escritura arabe, sin transliteracion intermedia.
- Procesamiento de audio mediante `mmproj` integrado en llama.cpp (`mtmd`).
- Ejecucion en CPU, orientada a tiempo real en portatiles y dispositivos edge.
- Uso de GPU mediante las versiones safetensors BF16 con `qwen-asr`/transformers o vLLM (con batching).
- Cliente de referencia `transcribe.py` (solo biblioteca estandar) contra `llama-server`.
- Tool calling, agentes y razonamiento multi-paso: no disponibles (el modelo es ASR, no un asistente general).

## Casos de uso

- Transcripcion de grabaciones en el aglomerado urbano marroqui: llamadas telefonicas, notas de voz de WhatsApp o entrevistas donde la darija se mezcla con frances. El modelo esta entrenado para ese registro y no requiere segmentar los cambios de idioma.
- Subtitulado y transcripcion de contenido audiovisual marroqui (Youtube, podcasts, series) para indexacion y busqueda, con la ventaja de salida en escritura arabe directamente.
- Despliegue en portatiles y dispositivos sin GPU: con Q4_K_M (342 MB + 379 MB de mmproj) y ~1,6 GB de RAM a `-c 8192`, el supervisor de un call center puede procesar audio en tiempo real (5,98x tiempo real en CPU) sin infraestructura cloud.
- Atencion al cliente en voz para pymes marroquies: transcripcion de llamadas para analisis de calidad y generacion de resumenes downstream, con un footprint compatible con un servidor de gama baja.
- Pipelines de datos para entrenamiento de modelos en darija: transcripcion masiva de audio para construir corpus con etiquetas de dialecto y code-switching.
- Investigacion en lingüistica computacional: analisis de mezcla de codigos y del arqueo lexical frances/ingles en el habla diaria, gracias a la transcripcion conjunta de los tres idiomas.
- Prototipado edge en centros de salud o administracion publica donde el audio no puede salir de la LAN: ejecucion local con llama.cpp y politicas de privacidad estrictas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (builds Q4_K_M; menor es mejor en SER y CER, mayor en throughput):

| Metrica | fihrIA-ASR 0.6B | fihrIA-ASR 1.7B | Voxtral Mini 4B | MoulSot 1.7B |
|---|---|---|---|---|
| Held-out mean SER | 7,1% | 6,1% | 8,4% | 11,2% |
| DarijaCS CER (Prism / Probe, Q4) | 7,98 / 9,84% | 6,54 / 9,23% | 6,68 / 9,69% | 10,27 / 14,93% |
| Throughput en GPU (tiempo real) | 255x | 243x | 34x | 147x |
| CPU de portatil, Q4 | 5,98x | — | — | 3,06x |
| Footprint BF16 / Q4 | 1.447 / 721 MB | 3.830 / 1.642 MB | — | — |

Notas del autor: los numeros held-out son la media de cuatro jueces LLM independientes sobre 508 clips; las cifras de Voxtral en DarijaCS son las publicadas por Mistral; el resto son repeticiones del propio fihriaLab sobre los mismos clips. Las versiones safetensors BF16 reportan CER de 7,98 / 9,80% (0.6B) y 6,24 / 8,71% (1.7B). No hay MMLU, HumanEval ni GSM8K porque el modelo es ASR y no un LM de proposito general.

## Requisitos de hardware

- VRAM/RAM estimada: Q4_K_M ~1,6 GB de RAM a `-c 8192` en CPU (incluye ~900 MB de KV cache); BF16 GGUF ~2,4 GB bajo la misma configuracion. Reducir `-c` baja el consumo.
- GPU recomendadas: cualquier NVIDIA con la variante safetensors BF16 via `qwen-asr`/transformers o vLLM; con Q4_K_M via llama.cpp funciona en GPUs de gama media y alta. Para throughput alto, el autor recomienda vLLM con batching.
- GPU de consumo: cabe sobradamente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares incluso en BF16. En integradas y en CPU de portatil, Q4_K_M es la ruta recomendada.
- Despliegue: llama.cpp build 9199 (`39cf5d619`) o posterior (builds antiguos cargan sin error pero producen palabras silenciosamente incorrectas); `llama-server` y `llama-mtmd-cli`. Para GPU, transformers con `qwen-asr` o vLLM.
- Latencia/throughput: 5,98x tiempo real en CPU de portatil (Q4_K_M) y 255x tiempo real en GPU, segun el autor.
- Nota de despliegue: siempre emparejar el modelo con **su** `mmproj` (el de 0.6B no es intercambiable con el de 1.7B) y mantener el `mmproj` en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SER (held-out) | Throughput GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fihrIA-ASR 0.6B (este) | 531 M | no disponible | 7,1% | 255x | Apache-2.0 | GGUF + safetensors |
| fihrIA-ASR 1.7B | no disponible | no disponible | 6,1% | 243x | Apache-2.0 | GGUF + safetensors |
| Mistral Voxtral Mini 4B | 4B | no disponible | 8,4% | 34x | no disponible | API/pesos Mistral |
| MoulSot 1.7B | 1,7B | no disponible | 11,2% | 147x | no disponible | no disponible |

La principal diferencia practica es el tamano: el 0.6B compite con modelos de 4B en calidad de transcripcion de darija manteniendo un footprint de 721 MB en Q4, lo que lo hace desplegable en CPU de portatil sin GPU. Frente a la variante de 1.7B, el 0.6B pierde ~1 punto porcentual de SER a cambio de multiplicar por ~4 el ahorro de memoria.

## Limitaciones y advertencias

- Alcance limitado: es un modelo ASR entrenado para darija y arabe. Fuera de ese dominio linguistico su rendimiento cae y no esta cuantificado.
- Riesgo de alucinacion: como todo ASR autoregresivo, puede inventar palabras en audio ruidoso o con acentos poco representados; no esta documentada la tasa especifica.
- Build de llama.cpp: obligatorio build 9199 (`39cf5d619`, 2026-05-17) o posterior. Versiones anteriores cargan el modelo pero generan transcripciones con palabras silenciosamente incorrectas, lo que lo hace especialmente peligroso en produccion.
- `mmproj` no cuantizable en la practica: el audio encoder cuantizado no ha sido validado y ahorra poca memoria. Mantenerlo en BF16 y sin mezclar tamaños (0.6B vs 1.7B).
- Contexto y KV cache: a `-c 8192` el KV cache consume ~900 MB; reducir la ventana afecta la precision segun el autor.
- Licencia Apache-2.0: permite uso comercial, pero conviene heredar las atribuciones del repo base (`fihriaLab/fihrIA-ASR-0.6B`) y revisar que la base Qwen3-ASR tenga terminos compatibles.
- Evaluacion: los numeros held-out son autoinformados por el autor, con 508 clips y juicio mediante cuatro LLM. No hay evaluacion independiente publicada.
- Sin datos publicados sobre sesgos demograficos, dialecto urbano vs rural, ni robustez frente a audio telefónico de baja calidad.
- El repo GGUF figura en la cuenta de un tercero (`LhajTechno`), no en la cuenta oficial `fihriaLab`; los builds oficiales publicados por el autor estan en `fihriaLab/fihrIA-ASR-0.6B-GGUF`. Verificar la procedencia antes de usar en produccion.

## Enlaces

- Repo HF (esta ficha): https://huggingface.co/LhajTechno/fihrIA-ASR-0.6B-GGUF
- Repo base safetensors (0.6B): https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Repo safetensors (1.7B): https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- GGUF oficial 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B-GGUF
- GGUF oficial 1.7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
