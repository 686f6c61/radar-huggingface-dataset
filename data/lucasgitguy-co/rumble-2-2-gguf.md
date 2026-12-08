# Lucasgitguy-co/Rumble-2.2-GGUF

## Resumen

Rumble-2.2-GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Rumble-2.2, publicado por Lucasgitguy-co y derivado del modelo base Reson8/Rumble-2-Flash. Su proposito es permitir la inferencia de un sistema ASR multimodal (encoder de audio mas decodificador de texto) directamente en llama.cpp, sin necesidad de un stack de Transformers ni de GPUs de gran capacidad. El repositorio empaqueta el decodificador de texto en varias cuantizaciones y el encoder de audio en un fichero `mmproj` separado, ambos necesarios para transcribir audio.

Tecnicamente se trata de un modelo de aproximadamente 322 millones de parametros totales, con un encoder de audio basado en la arquitectura Qwen3-ASR y un decodificador de texto de tipo transformer. La model card indica que la evaluacion de calidad ("Gate") ha fallado: Rumble-2.2 solo resulta la mejor opcion medida para gales y para suajili en Common Voice, mientras que en el resto de idiomas el modelo original Rumble-2-Flash es igual o mejor. Esto lo convierte en una variante de nicho mas que en una sustitucion general.

La relevancia practica del repositorio esta en su ligereza: el par recomendado (Q8_0 de 330 MB mas mmproj F16 de 361 MB) ocupa menos de 700 MB y puede ejecutarse en CPU o en GPUs de consumo, lo que facilita desplegar transcripcion multilingue en entornos con recursos limitados, siempre asumiendo sus limitaciones de precision en idiomas distintos del gales y el suajili.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: encoder de audio Qwen3-ASR + decodificador de texto |
| Parametros totales | 322.255.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de `llama-server`) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M (texto); F16 y Q8_0 (encoder de audio, mmproj) |
| Idiomas soportados | no disponible como lista cerrada; evaluado en gales, suajili, neerlandes, aleman, japones e ingles; deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder para ASR: un encoder de audio (etiquetado como Qwen3-ASR en la model card) procesa la senal de audio y un decodificador de texto genera la transcripcion. En el repositorio GGUF ambos componentes se distribuyen por separado: el decodificador de texto en ficheros `.gguf` cuantizados y el encoder de audio en el fichero `mmproj`, que debe cargarse junto al anterior mediante la opcion `--mmproj` de `llama-server`.

La conversion desde los safetensors BF16 fusionados se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit 1579b0254) y requirio tres parches recogidos en `gguf_convert.py`: reutilizar el pre-tokenizador de Qwen2 (misma expresion regular), remapear los nombres de tensores de Transformers 5 (`model.audio_tower.*` y `multi_modal_projector.linear_1/2`) a los esperados por llama.cpp, y escribir las secciones M-RoPE (24, 20, 20). La cuantizacion se hizo con `llama-quantize` de la misma build. No se detallan en la informacion disponible el volumen de datos de entrenamiento, su composicion ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto (ASR) en formato WAV a 16 kHz, enviado como `input_audio`.
- Deteccion automatica de idioma: si no se especifica `language`, la respuesta comienza con `language X<asr_text>`.
- Seleccion explicita de idioma mediante `chat_template_kwargs` (por ejemplo, `{"language": "Welsh"}`).
- Opciones de formato de salida controladas por kwargs: `verbatim`, `digits` y `filler`.
- API compatible con el endpoint `/v1/chat/completions` de llama.cpp (`endpoints_compatible`).
- Plantilla de chat propia de Rumble embebida en el GGUF.
- No se documentan capacidades de vision, tool calling, agentes ni generacion de texto general; el modelo esta especializado en ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en gales: es el idioma donde Rumble-2.2 obtiene su mejor resultado medido frente a las alternativas, con una tasa de error del 37,90 % en Transformers y 39,11 % con Q8_0 en llama.cpp sobre las muestras de FLEURS.
- Subtitulado de contenido en suajili para Common Voice: la model card lo situa como la mejor opcion medida para suajili en Common Voice, aunque para FLEURS recomienda Rumble-2.1.
- Despliegue en dispositivos con recursos limitados: el par Q8_0 (330 MB) mas mmproj F16 (361 MB) permite ejecutar ASR en CPU o en GPUs de consumo, util para prototipos, demos o entornos sin acelerador dedicado.
- Preprocesado de audio en pipelines de datos: al integrarse en llama.cpp mediante una API compatible con OpenAI, puede encadenarse en flujos de ingestion que necesiten transcribir lotes de audio antes de un procesamiento posterior.
- Transcripcion multilingue con deteccion automatica de idioma: util para aplicaciones que reciben audio de origen desconocido y necesitan identificar el idioma antes de enrutar el contenido.
- Investigacion y evaluacion de ASR ligero: el repositorio incluye una tabla comparativa de tasas de error por cuantizacion y runtime, lo que facilita reproducir experimentos sobre el compromiso entre tamano y precision.
- Integracion en asistentes conversacionales de voz: el endpoint de chat y la plantilla propia permiten conectar el modelo a un frontend conversacional que reciba audio y devuelva texto.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre 20 clips de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma indicado. La propia model card advierte que 20 clips es una muestra pequena y que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y ficheros | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| GGUF BF16 + mmproj F16 (llama.cpp) | 39,52 | 31,41 | 4,83 | 3,89 | 6,45 | 3,34 |
| GGUF Q8_0 + mmproj F16 (llama.cpp) | 39,11 | 31,41 | 4,43 | 4,30 | 6,12 | 3,34 |
| GGUF Q5_K_M + mmproj F16 (llama.cpp) | 38,71 | 29,98 | 5,63 | 3,69 | 6,90 | 4,80 |
| GGUF Q4_K_M + mmproj F16 (llama.cpp) | 46,17 | 39,09 | 7,04 | 5,74 | 7,23 | 4,38 |
| GGUF Q4_K_M + mmproj Q8_0 (llama.cpp) | 45,77 | 38,61 | 7,04 | 5,74 | 7,34 | 4,18 |

Segun la model card, Q8_0 o Q5_K_M con mmproj F16 es el par recomendado; Q4_K_M pierde unos 8 puntos en gales y 12 en suajili. Incluso en BF16, llama.cpp queda unos 4,5 puntos por detras de Transformers en suajili para estas muestras.

## Requisitos de hardware

- VRAM estimada: el par recomendado (Q8_0 de 330 MB mas mmproj F16 de 361 MB) ronda los 0,7 GB de pesos; con overhead de contexto de 4096 tokens cabe comodamente en 2-4 GB de memoria.
- GPU recomendadas: al ser un modelo de 322 millones de parametros, funciona en CPU y en practicamente cualquier GPU; no requiere A100 ni H100. GPUs de consumo como RTX 3060, RTX 4060 o superiores son mas que suficientes.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2-4 GB de VRAM libre; tambien en Apple Silicon via llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), con la build 12977 (commit 1579b0254) o posterior, ya que builds antiguas pueden no cargar el encoder de audio Qwen3-ASR. El modelo base puede ejecutarse con Transformers sobre safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo reporta tasas de error, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas evaluados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.2 (este) | 322 M | 4096 | gales, suajili, neerlandes, aleman, japones, ingles | Apache 2.0 | GGUF en HF |
| Rumble-2.1 | no disponible | no disponible | no disponible (mejor en suajili FLEURS) | no disponible | HF |
| Rumble-2-Flash (base) | no disponible | no disponible | igual o mejor en idiomas distintos de gales y suajili | Apache 2.0 | HF |

La model card indica que Rumble-2-Flash es igual o mejor que Rumble-2.2 en todos los idiomas salvo gales y suajili en Common Voice, por lo que la eleccion entre ambos depende del idioma objetivo. No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de calidad ("Gate") ha fallado: Rumble-2.2 solo es la mejor opcion medida para gales y para suajili en Common Voice; en el resto de idiomas el modelo original Rumble-2-Flash es igual o mejor.
- Las tasas de error son altas en gales (en torno al 38-46 % segun cuantizacion) y en suajili (27-39 %), lo que limita su uso en produccion para esos idiomas sin revision humana.
- La muestra de evaluacion es de solo 20 clips por idioma, por lo que las diferencias de uno o dos puntos entre configuraciones son ruido y no deben tomarse como conclusiones firmes.
- Q4_K_M degrada notablemente la precision (unos 8 puntos en gales y 12 en suajili); no se recomienda para uso real.
- Requiere una build reciente de llama.cpp (12977 o posterior); builds antiguas pueden no cargar el encoder de audio.
- Necesita dos ficheros (decodificador y `mmproj`); cargar solo uno impide la transcripcion.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni lista cerrada de idiomas soportados; estos datos figuran como no disponibles.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Reson8/Rumble-2-Flash antes de desplegar.
- El repositorio no registra descargas ni likes y fue creado y actualizado el mismo dia (8 de diciembre de 2026), lo que sugiere poca validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-GGUF
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Modelo original Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Script de conversion: https://huggingface.co/Lucasgitguy-co/Rumble-2.2/blob/main/code/gguf_convert.py
- llama.cpp (build 12977, commit 1579b0254): no disponible como enlace directo en la informacion proporcionada
