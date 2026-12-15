# Lucasgitguy-co/Rumble-2.3-GGUF

## Resumen

Rumble-2.3-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Rumble-2.3, publicado por Lucasgitguy-co y derivado del modelo base Reson8/Rumble-2-Flash. Emplea una arquitectura multimodal compuesta por un codificador de audio y un decodificador de texto basado en Qwen3-ASR, con 322.255.360 parametros totales y un tamano de repositorio de 1,8 GB. Su proposito es permitir la inferencia de transcripcion de audio en llama.cpp, incluyendo el codificador de audio mediante un fichero `mmproj` separado.

El modelo esta pensado para ejecutarse en entornos locales con llama.cpp (build 12977 o posterior, commit 1579b0254), y acepta audio WAV a 16 kHz como entrada `input_audio`, devolviendo la transcripcion como respuesta. Segun la propia model card, el autor indica que la evaluacion ("Gate") ha fallado: Rumble-2.3 es la mejor opcion medida para gales, pero para swahili conviene usar versiones anteriores y para el resto de idiomas el modelo original Rumble-2-Flash es igual o ligeramente mejor. Es relevante ahora porque ofrece una via ligera y de codigo abierto (Apache 2.0) para desplegar ASR multilingue en local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal ASR: codificador de audio (audio tower) + decodificador de texto Qwen3-ASR con M-RoPE |
| Parametros totales | 322.255.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de ejecucion con `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M (decodificador); F16, Q8_0 (codificador de audio) |
| Idiomas soportados | no disponibles en metadatos del Hub; la model card menciona gales, swahili, neerlandes, aleman, japones e ingles en sus pruebas, y deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros incluidos en el repositorio:

| Fichero | Tamano | Descripcion |
|---|---:|---|
| Rumble-2.3-BF16.gguf | 619 MB | decodificador de texto, sin cuantizar |
| Rumble-2.3-Q8_0.gguf | 330 MB | decodificador de texto, 8 bits |
| Rumble-2.3-Q5_K_M.gguf | 231 MB | decodificador de texto, 5 bits |
| mmproj-Rumble-2.3-F16.gguf | 361 MB | codificador de audio, 16 bits |
| mmproj-Rumble-2.3-Q8_0.gguf | 205 MB | codificador de audio, 8 bits (no evaluado) |

## Arquitectura y entrenamiento

Rumble-2.3-GGUF es una conversion a GGUF del modelo Rumble-2.3 en safetensors BF16, realizada con `convert_hf_to_gguf.py` de llama.cpp en el commit 1579b0254. La arquitectura combina un codificador de audio (tensores `model.audio_tower.*`) con un proyector multimodal (`multi_modal_projector.linear_1/2`) y un decodificador de texto basado en Qwen3-ASR; la model card indica que el tokenizador usa el pre-tokenizador de Qwen2 por compartir la misma expresion regular. Se aplicaron tres parches durante la conversion: mapeo del pre-tokenizador, renombrado de tensores de audio y proyector, y escritura de las secciones M-RoPE con valores (24, 20, 20).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se realizo con `llama-quantize`. El modelo deriva de Reson8/Rumble-2-Flash, tambien bajo licencia Apache 2.0.

## Capacidades

- Reconocimiento automatico del habla (ASR) a partir de audio WAV a 16 kHz enviado como `input_audio`.
- Deteccion automatica de idioma cuando no se especifica el parametro `language`; en ese caso la respuesta comienza con `language X<asr_text>`.
- Seleccion explicita de idioma mediante `chat_template_kwargs` con la clave `language`.
- Parametros opcionales de transcripcion: `verbatim`, `digits` y `filler`.
- Plantilla de chat propia de Rumble, compatible con llama-server y endpoints estilo OpenAI (`/v1/chat/completions`).
- Ejecucion local en llama.cpp, con decodificacion greedy recomendada (`--temp 0`).
- Soporte multilingue parcial: la model card reporta resultados en gales, swahili, neerlandes, aleman, japones (CER) e ingles.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio WAV de 16 kHz y devuelve la transcripcion sin salir del entorno del usuario, lo que resulta adecuado para datos sensibles y despliegues sin conexion.
- Subtitulado de contenido en gales: segun la model card, Rumble-2.3 es la mejor opcion medida para gales en FLEURS y Common Voice, por lo que es util para proyectos de preservacion o difusion de esa lengua.
- Integracion en pipelines de llama.cpp: al ser GGUF y funcionar con llama-server y una API compatible con OpenAI, puede enchufarse en aplicaciones existentes que ya hablen ese protocolo.
- Procesamiento por lotes de grabaciones con seleccion de idioma: fijando `language` en `chat_template_kwargs` se evita la deteccion automatica y se obtienen transcripciones mas deterministas.
- Investigacion y evaluacion comparativa de ASR: el repositorio incluye resultados de tasa de error por idioma en FLEURS con seed 2101, utiles como referencia reproducible.
- Prototipado en equipos con recursos modestos: el fichero Q8_0 (330 MB) mas el `mmproj` F16 (361 MB) suman menos de 700 MB, lo que permite ejecutar ASR en portatiles o estaciones sin GPU dedicada.
- Normalizacion de transcripciones (verbatim, digits, filler): util para generar actas o textos limpios frente a transcripciones literales segun el caso.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre 20 clips de test de FLEURS por idioma (seed 2101), decodificacion greedy y idioma especificado. La propia model card advierte de que 20 clips es una muestra pequena y que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y ficheros | Gales | Swahili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 35,69 | 31,41 | 4,23 | 4,10 | 6,90 | 3,13 |
| GGUF BF16 + mmproj F16 (llama.cpp) | 35,89 | 34,77 | 4,63 | 3,48 | 6,90 | 3,34 |
| GGUF Q8_0 + mmproj F16 (llama.cpp) | 36,69 | 35,25 | 4,83 | 3,48 | 6,90 | 3,55 |
| GGUF Q5_K_M + mmproj F16 (llama.cpp) | 41,33 | 34,53 | 5,03 | 3,28 | 7,01 | 3,55 |

Observaciones del autor: Q8_0 con mmproj F16 es el par recomendado; Q5_K_M pierde unos 5 puntos en gales; incluso en BF16, llama.cpp queda unos 3,5 puntos por detras de Transformers en swahili; el mmproj Q8_0 no se evaluo en esta version; no existe Q4_K_M porque en Rumble-2.2 perdie 8 puntos en gales y 12 en swahili.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de ficheros, el par recomendado Q8_0 + mmproj F16 ocupa unos 691 MB en disco, y BF16 + mmproj F16 unos 980 MB.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4 GB o mas; incluso puede ejecutarse en CPU con llama.cpp.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible; el autor evalua con MPS fp16 en Transformers y con llama.cpp en el resto.
- Opciones de despliegue: llama.cpp (build 12977 o posterior, commit 1579b0254) mediante `llama-server`; se recomienda `--temp 0 -c 4096`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.3-GGUF | 322.255.360 | no disponible | Gales 36,69; Swahili 35,25; Neerlandes 4,83; Aleman 3,48; Japones 6,90; Ingles 3,55 (Q8_0, llama.cpp) | Apache 2.0 | Hugging Face (GGUF) |
| Rumble-2.3 (safetensors) | no disponible | no disponible | Gales 35,69; Swahili 31,41; Neerlandes 4,23; Aleman 4,10; Japones 6,90; Ingles 3,13 (Transformers, MPS fp16) | Apache 2.0 | Hugging Face |
| Rumble-2-Flash (base) | no disponible | no disponible | La model card indica que es igual o ligeramente mejor para idiomas distintos de gales | Apache 2.0 | Hugging Face |
| Rumble-2.1 / Rumble-2.2 | no disponible | no disponible | Recomendados por el autor para swahili (2.1 en habla leida, 2.2 en Common Voice) | no disponible | Hugging Face |

## Limitaciones y advertencias

- La model card declara explicitamente "Gate: FAILED": el modelo solo es la mejor opcion medida para gales; para swahili y otros idiomas hay alternativas mejores dentro de la misma familia.
- La evaluacion se basa en 20 clips por idioma, una muestra pequena; las diferencias de uno o dos puntos deben interpretarse con cautela.
- El rendimiento en llama.cpp es inferior al de Transformers: unos 3,5 puntos peores en swahili incluso en BF16.
- Q5_K_M pierde aproximadamente 5 puntos en gales frente a Q8_0; no existe Q4_K_M por perdidas mayores en versiones previas.
- El fichero mmproj Q8_0 no ha sido evaluado en esta version.
- Requiere llama.cpp build 12977 (commit 1579b0254) o posterior; builds anteriores pueden no cargar el codificador de audio Qwen3-ASR.
- La lista de idiomas soportados no esta disponible en los metadatos del Hub; solo se documentan resultados para gales, swahili, neerlandes, aleman, japones e ingles.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en transcripcion, ni sobre el proceso de entrenamiento (datos, RLHF/DPO).
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Reson8/Rumble-2-Flash antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.3-GGUF
- Modelo base Rumble-2.3: https://huggingface.co/Lucasgitguy-co/Rumble-2.3
- Modelo original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Script de conversion con parches: https://huggingface.co/Lucasgitguy-co/Rumble-2.3/blob/main/code/gguf_convert.py
