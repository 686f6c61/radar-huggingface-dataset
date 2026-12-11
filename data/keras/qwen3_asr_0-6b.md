# keras/qwen3_asr_0.6b

## Resumen

Qwen3-ASR 0.6B es un modelo causal denso de audio-lenguaje desarrollado por el equipo Qwen de Alibaba Cloud, empaquetado y distribuido por el equipo de Keras en formato KerasHub. Su funcion principal es el reconocimiento automatico del habla (ASR) y la identificacion del idioma hablado: convierte audio en transcripciones limpias y puntuadas, y puede detectar automaticamente el idioma o seguir un prompt con el idioma objetivo. Esta construido sobre Qwen3-Omni, combinando un codificador de audio con un decodificador de texto Qwen3 denso.

El preset `qwen3_asr_0.6b` corresponde al checkpoint Qwen3-ASR-0.6B, con 782,43 millones de parametros, y esta optimizado para transcripcion rapida y de alto rendimiento (throughput). Existe un preset hermano, `qwen3_asr_1.7b`, con 2,04 mil millones de parametros, orientado a maxima precision con pesos abiertos. La relevancia actual del modelo radica en que ofrece ASR multilingue con pesos abiertos y licencia Apache 2.0, integrado en el ecosistema KerasHub para inferencia en una sola llamada (`generate()`) y ajuste fino con LoRA (`fit()`).

El modelo se publica bajo la libreria `keras-hub` y el pipeline `text-generation`, con un tamano de repositorio de 1,6 GB. La ficha original de Hugging Face no declara licencia ni idiomas en los metadatos, aunque la model card referencia la licencia Apache 2.0 para los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador causal denso audio-lenguaje (codificador de audio + decodificador de texto Qwen3), basado en Qwen3-Omni |
| Parametros totales | 782,43 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (idiomas concretos no disponibles); identificacion automatica de idioma hablado |
| Licencia | Apache 2.0 (pesos); codigo Keras Apache 2.0 |
| Formato de pesos | KerasHub (preset `keras-hub`); formato de fichero no especificado |

## Arquitectura y entrenamiento

Qwen3-ASR es una familia de modelos decodificadores causales densos de audio-lenguaje. Cada modelo empareja un codificador de audio con un decodificador de texto Qwen3 denso. El flujo de inferencia convierte la forma de onda mono a 16 kHz en caracteristicas mel-espectrograma mediante `Qwen3ASRAudioConverter`, y el decodificador genera la transcripcion. Por defecto, el modelo identifica primero el idioma hablado y despues escribe la transcripcion puntuada; con `strip_prompt=True` se devuelve solo la respuesta generada.

El preset `qwen3_asr_0.6b` tiene 782,43 M de parametros y esta descrito como compacto y optimizado para transcripcion rapida y de alto rendimiento. El preset `qwen3_asr_1.7b` tiene 2,04 B y apunta a la maxima precision. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El soporte de KerasHub incluye `generate()` para transcripcion en una llamada, decodificacion greedy por defecto o muestreo nucleus configurable via `compile(sampler=...)`, y ajuste fino con LoRA sobre el backbone mediante `enable_lora(rank=...)` y `fit()`.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto con puntuacion.
- Identificacion del idioma hablado: deteccion automatica del idioma o seguimiento de un idioma objetivo indicado en el prompt.
- Transcripcion multilingue: cubre idiomas globales, acentos y dialectos (idiomas concretos no disponibles).
- Procesamiento por lotes: `generate()` acepta una lista de formas de onda de distinta duracion en una sola llamada.
- Decodificacion configurable: greedy por defecto, o muestreo nucleus (Top-P) con temperatura.
- Ajuste fino eficiente: LoRA sobre el backbone para adaptar a terminologia, acentos o condiciones acusticas concretas.
- Inspeccion de caracteristicas: acceso directo al conversor de audio (mel-espectrograma) y al tokenizador.
- No se documentan en la informacion disponible capacidades de vision, audio generativo, tool calling ni agentes multi-paso.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte grabaciones mono a 16 kHz en transcripciones puntuadas, y su variante de 0,6 B permite procesar muchas horas con alto throughput en pipelines por lotes.
- Subtitulado y postproduccion de video: integrado en un pipeline que extrae audio y llama a `generate()` por segmento, generando subtitulos con puntuacion; el modo de identificacion automatica de idioma simplifica contenido multilingue.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas para alimentar analisis de sentimiento o busqueda; el ajuste fino con LoRA permite adaptar a jerga del dominio y nombres de producto.
- Dictado y notas de voz en aplicaciones: el tamano compacto (782 M de parametros) y la inferencia en una sola llamada lo hacen adecuado para transcripcion near-real-time en entornos con recursos limitados.
- Investigacion linguistica y corpus: transcripcion masiva de grabaciones en distintos acentos y dialectos, con deteccion de idioma para etiquetar automaticamente los corpus.
- Ajuste fino para dominios especializados: uso de `enable_lora(rank=4)` y `fit()` para adaptar el modelo a terminologia medica, legal o tecnica, o a condiciones acusticas concretas (ruido, microfonos especificos).
- Accesibilidad: generacion de transcripciones para contenido audiovisual y herramientas de apoyo a personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 782,43 M de parametros, en precision completa (fp32) los pesos ocupan aproximadamente 3,1 GB; en fp16/bf16, unos 1,6 GB, a lo que hay que sumar el codificador de audio y las activaciones.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, el modelo es apto para GPU de consumo modernas; se recomienda validar con pruebas propias.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del checkpoint (1,6 GB de repositorio), aunque no se confirma en la model card.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o Torch (segun la guia de instalacion de Keras); `from_preset("qwen3_asr_0.6b")` o `from_preset("hf://keras/qwen3_asr_0.6b")`.
- Latencia y throughput estimados: no disponibles. La model card describe el preset como optimizado para "fast, high-throughput transcription", sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR 0.6B (este) | 782,43 M | no disponible | ASR + identificacion de idioma, alto throughput | Apache 2.0 (pesos) | KerasHub / Hugging Face |
| Qwen3-ASR 1.7B | 2,04 B | no disponible | ASR + identificacion de idioma, maxima precision | Apache 2.0 (pesos) | KerasHub / Hugging Face |
| Whisper (variantes de tamano similar) | no disponible en la informacion | no disponible | ASR multilingue | no disponible en la informacion | no disponible en la informacion |

La informacion proporcionada solo permite comparar con el preset hermano Qwen3-ASR 1.7B. Para el resto de alternativas de la misma categoria no hay datos suficientes en la informacion disponible.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos; al ser un modelo multilingue entrenado con datos no especificados, es probable que herede sesgos acusticos y linguisticos de su corpus, pero no se documentan.
- Riesgo de alucinacion en la transcripcion: como modelo generativo causal, puede producir texto no presente en el audio, especialmente con ruido o audio de baja calidad; no se cuantifica en la informacion disponible.
- Idiomas concretos no disponibles: aunque se describe como multilingue, no se enumeran los idiomas soportados ni su cobertura por acento o dialecto.
- Longitud de contexto no disponible: se desconoce el limite maximo de audio procesable por llamada.
- La licencia no aparece declarada en los metadatos de Hugging Face; la model card indica Apache 2.0 para los pesos y Apache 2.0 para el codigo Keras, por lo que conviene verificar antes de uso comercial.
- El pipeline declarado en los metadatos es `text-generation`, no `automatic-speech-recognition`, lo que puede afectar al descubrimiento y a la integracion con herramientas que dependen de ese campo.
- Preset compacto orientado a velocidad: para maxima precision conviene evaluar el preset `qwen3_asr_1.7b`.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen3_asr_0.6b
- Checkpoint original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Model card Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio Qwen3-ASR en GitHub: https://github.com/QwenLM/Qwen3-ASR
- Licencia de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR/blob/main/LICENSE
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Notebook de inicio rapido Qwen3 ASR: proximamente (segun la model card)
- Documentacion de la API Qwen3 ASR: proximamente (segun la model card)
