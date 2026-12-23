# Lucasgitguy-co/Rumble-2.3-GGUF

## Resumen

Rumble-2.3-GGUF es la version cuantizada en formato GGUF de Rumble-2.3, un modelo de reconocimiento automatico del habla (ASR) desarrollado por Lucasgitguy-co y derivado del modelo base Reson8/Rumble-2-Flash. Resuelve la transcripcion de audio a texto en un runtime de llama.cpp, lo que permite ejecutar ASR localmente sin depender de APIs en la nube. La arquitectura combina un codificador de audio (empaquetado como archivo `mmproj`) y un decodificador de texto de 322 millones de parametros, con soporte de M-RoPE y plantilla de chat propia.

El modelo es relevante porque esta optimizado para dos idiomas de bajos recursos: gales (cy) y suajili (sw), entrenados con datos de google/fleurs y fixie-ai/common_voice_17_0. La model card advierte explicitamente de que el "gate" de calidad ha fallado: Rumble-2.3 es la mejor opcion medida para gales, pero para suajili conviene usar Rumble-2.1 (habla leida) o Rumble-2.2 (Common Voice), y para el resto de idiomas el modelo original Rumble-2-Flash es igual o ligeramente mejor.

La distribucion se hace en dos piezas: un decodificador de texto (BF16, Q8_0 o Q5_K_M) y un codificador de audio (F16 o Q8_0). El par recomendado es Q8_0 con mmproj F16, con un total de unos 535 MB en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio (audio tower, tipo Qwen3-ASR) + decodificador de texto transformer con M-RoPE; inferencia via llama.cpp |
| Parametros totales | 322.255.360 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor `-c 4096` usado en el ejemplo de ejecucion) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (decodificador); F16 y Q8_0 (mmproj). No hay Q4_K_M |
| Idiomas soportados | Gales (cy) y suajili (sw) como idiomas objetivo; deteccion automatica de idioma disponible, con evaluacion adicional en neerlandes, aleman, japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Rumble-2.3 es un modelo multimodal de audio a texto con dos componentes: un codificador de audio (`model.audio_tower.*`) y un proyector multimodal (`multi_modal_projector.linear_1/2`) que alimenta a un decodificador de texto transformer. El decodificador usa M-RoPE con secciones (24, 20, 20) y un tokenizador compatible con el pre-tokenizador de Qwen2 (misma expresion regular). La inferencia se realiza con llama.cpp, que carga el decodificador como modelo principal y el codificador de audio mediante el flag `--mmproj`.

Los datos de entrenamiento provienen de google/fleurs y fixie-ai/common_voice_17_0, segun los tags y la model card. No se especifica el numero de tokens ni la composicion exacta del dataset, ni si hubo RLHF o DPO. La conversion a GGUF se hizo desde los safetensors BF16 fusionados con `convert_hf_to_gguf.py` de llama.cpp (commit 1579b0254), aplicando tres parches documentados en `code/gguf_convert.py`: mapeo del pre-tokenizador Qwen2, renombrado de los tensores de audio tower y proyector, y escritura de las secciones M-RoPE. La cuantizacion se realizo con `llama-quantize` de Homebrew.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de transcripcion de texto.
- Deteccion automatica de idioma cuando no se especifica `language`; en ese caso la respuesta empieza con `language X<asr_text>`.
- Seleccion explicita de idioma mediante `chat_template_kwargs` (por ejemplo, `{"language": "Welsh"}`).
- Opciones de formato de transcripcion: `verbatim`, `digits` y `filler` como kwargs opcionales de la plantilla de chat.
- Entrada de audio en WAV a 16 kHz, enviada como `input_audio` en la API compatible con OpenAI de `llama-server`.
- Modo conversacional mediante la plantilla de chat embebida (tag `conversational`).
- No se documentan capacidades de generacion de texto general, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Transcripcion de audio en gales para archivos y medios regionales: es el caso de uso principal, ya que Rumble-2.3 es la mejor opcion medida para gales en FLEURS y Common Voice, con un WER de 36,69 % en Q8_0 sobre las 20 muestras evaluadas.
- Subtitulado local de grabaciones en suajili: el modelo admite suajili con deteccion automatica de idioma, aunque la model card recomienda Rumble-2.1 o Rumble-2.2 para este idioma segun el tipo de habla.
- Procesamiento por lotes en servidor sin GPU dedicada: el par Q8_0 + mmproj F16 ocupa unos 535 MB, por lo que cabe en CPU y en GPUs de gama baja mediante `llama-server`.
- Integracion en pipelines de transcripcion con API compatible con OpenAI: el endpoint `/v1/chat/completions` acepta audio en base64 como `input_audio`, lo que facilita sustituir servicios en la nube por inferencia local.
- Prototipado de ASR multilingue en investigacion: la deteccion automatica de idioma y los kwargs `verbatim`, `digits` y `filler` permiten experimentar con normalizacion de transcripciones sin reentrenar.
- Evaluacion comparativa de cuantizaciones: el repo incluye BF16, Q8_0 y Q5_K_M con resultados de WER por idioma, util para medir el impacto de la cuantizacion en un caso concreto antes de desplegar.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre las mismas 20 muestras de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma indicado. La model card advierte de que 20 muestras es una muestra pequena y que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y archivos | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| GGUF BF16 + mmproj F16 (llama.cpp) | 35,89 | 34,77 | 4,63 | 3,48 | 6,90 | 3,34 |
| GGUF Q8_0 + mmproj F16 (llama.cpp) | 36,69 | 35,25 | 4,83 | 3,48 | 6,90 | 3,55 |
| GGUF Q5_K_M + mmproj F16 (llama.cpp) | 41,33 | 34,53 | 5,03 | 3,28 | 7,01 | 3,55 |

Observaciones de la model card: Q5_K_M pierde unos 5 puntos en gales; incluso en BF16, llama.cpp queda unos 3,5 puntos por detras de Transformers en suajili; el mmproj Q8_0 no se evaluo en esta release; no existe Q4_K_M porque en Rumble-2.2 perdia 8 puntos en gales y 12 en suajili.

## Requisitos de hardware

- VRAM estimada: unos 535 MB para el par recomendado Q8_0 (330 MB) + mmproj F16 (361 MB en disco, con overhead de runtime); unos 1 GB para BF16 + mmproj F16 (619 MB + 361 MB). El repo completo ocupa 1,8 GB.
- GPU recomendadas: cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. La evaluacion de referencia se hizo en MPS fp16 (Apple Silicon) con Transformers y en llama.cpp.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), compilacion 12977 o commit 1579b0254 (builds anteriores pueden no cargar el codificador de audio Qwen3-ASR). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion de referencia usa `--temp 0` y `-c 4096`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-GGUF | 322 M | 4096 tokens | WER gales 36,69 %, suajili 35,25 %, ingles 3,55 % (Q8_0) | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| Rumble-2.1 | no disponible | no disponible | Mejor que 2.3 en suajili para habla leida (segun model card) | Apache 2.0 (heredada del base) | Hugging Face |
| Rumble-2.2 | no disponible | no disponible | Mejor que 2.3 en suajili sobre Common Voice (segun model card) | Apache 2.0 (heredada del base) | Hugging Face |
| Rumble-2-Flash (Reson8) | no disponible | no disponible | Igual o ligeramente mejor que 2.3 en idiomas distintos de gales (segun model card) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de modelos ASR externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card declara explicitamente "Gate: FAILED": el modelo no supera el criterio de calidad global y solo es la mejor opcion medida para gales.
- Para suajili conviene usar Rumble-2.1 (habla leida) o Rumble-2.2 (Common Voice); para otros idiomas, Rumble-2-Flash es igual o ligeramente mejor.
- El WER en gales es alto (36,69 % en Q8_0) y en suajili ronda el 35 %, lo que limita su uso en produccion sin revision humana.
- La evaluacion se basa en 20 muestras por idioma; las diferencias de uno o dos puntos son ruido.
- Q5_K_M pierde unos 5 puntos en gales; no existe Q4_K_M por perdidas severas en releases anteriores.
- El mmproj Q8_0 no fue evaluado; el par recomendado es Q8_0 + mmproj F16.
- Requiere llama.cpp build 12977 o commit 1579b0254; builds anteriores pueden no cargar el codificador de audio Qwen3-ASR.
- En suajili, llama.cpp queda unos 3,5 puntos por detras de Transformers incluso en BF16.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto mas alla de los 4096 tokens.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.
- No se documentan capacidades de generacion de texto general, tool calling ni agentes; el uso esta acotado a ASR.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/Lucasgitguy-co/Rumble-2.3-GGUF
- Modelo base Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Modelo base original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Script de conversion GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.3/blob/main/code/gguf_convert.py
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble
