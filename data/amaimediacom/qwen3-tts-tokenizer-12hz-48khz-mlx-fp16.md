# AMAImediacom/Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16

## Resumen

NOESIS-Qwen3-TTS-1.7B es una variante derivada de Qwen/Qwen3-TTS-1.7B, publicada por AMAImediacom dentro de su plataforma de doblaje multilingue NOESIS. El paquete combina tres modelos fuente mediante un promedio ponderado de pesos (Qwen3-TTS-12Hz-1.7B-Base, Qwen3-TTS-12Hz-1.7B-CustomVoice y Darwin-Qwen3-TTS-1.7B-Cross) y sustituye el codificador de voz original por un tokenizer de 48 kHz que genera audio a esa frecuencia de muestreo de forma nativa, sin re-muestreo posterior.

La arquitectura es la de Qwen3-TTS (`Qwen3TTSForConditionalGeneration`): un backbone tipo talker de 28 capas con hidden de 2048, GQA de 16/8 cabezas y MRoPE que opera a 12 Hz de tokenizacion temporal, mas un code predictor de 5 capas y 16 grupos de codigos. El paquete cuantiza el modelo principal a NF4 (bitsandbytes, doble cuantizacion) y mantiene el tokenizer de voz en BF16.

Es relevante porque reduce el peso en disco de 4,44 GB (BF16) a unos 2,16 GB y la VRAM de carga de aproximadamente 3,8 GB a unos 1,8 GB, manteniendo, segun el autor, en torno al 99,5 % de la calidad. El repositorio declara licencia Apache 2.0 y un total de 170.631.841 parametros en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3TTSForConditionalGeneration` (qwen3_tts), backbone talker de 28 capas con hidden 2048, GQA 16/8 y MRoPE a 12 Hz |
| Parametros totales | 170.631.841 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes, doble cuantizacion) para el modelo principal; tokenizer de voz en BF16 |
| Idiomas soportados | Multilingue (10 idiomas con codec IDs explicitos, segun el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal de 1,58 GB en NF4 + speech tokenizer de 578 MB en BF16; total ~2,16 GB) |
| Frecuencia de salida | 48 kHz nativa |
| Vocabulario de texto / codec | 151.936 (compatible con Qwen3) / 3.072 |
| Modelo base | Qwen/Qwen3-TTS-1.7B |
| Tamano del repositorio | 0,4 GB (segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-TTS, un sistema de sintesis de voz condicionado por texto con backbone de tipo talker. El talker tiene 28 capas, dimension oculta de 2048, atencion con 16 cabezas de consulta y 8 de clave/valor (GQA) y MRoPE, y opera a una tasa de 12 Hz. El code predictor consta de 5 capas con dimension oculta de 1024 y 16 grupos de codigos, y el speaker encoder tiene una dimension de 2048 con entrada a 24 kHz. El tokenizer de voz (`Qwen3TTSTokenizerV2Model`) incluye un decodificador de 48 kHz con cadena de sobremuestreo [8,5,4,3,2], que anade una etapa respecto al esquema estandar de 24 kHz [8,5,4,3]; asi se obtiene audio a 48 kHz sin paso posterior de resampling con SoX o librosa.

El modelo publicado no se entrena directamente: es un merge por promedio ponderado de tres modelos fuente. Qwen3-TTS-12Hz-1.7B-Base aporta el 0,35 (calidad base de TTS), Qwen3-TTS-12Hz-1.7B-CustomVoice el 0,45 (especializacion en clonacion de voz) y Darwin-Qwen3-TTS-1.7B-Cross el 0,20 (variante cross-trained de NOESIS); el tokenizer de 48 kHz se integra directamente en el paquete. Sobre esa combinacion se aplica cuantizacion NF4 con doble cuantizacion, manteniendo el tokenizer de voz en BF16 sin cambios. No se han publicado en la informacion disponible detalles sobre volumen de tokens, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Sintesis de texto a voz (text-to-speech) con salida nativa a 48 kHz.
- Clonacion de voz zero-shot a partir de un audio de referencia y de su transcripcion.
- Soporte multilingue con 10 idiomas mediante codec IDs explicitos, segun el autor.
- Control de estilo de voz mediante el componente CustomVoice integrado en el merge.
- Generacion condicionada por texto con vocabulario de texto compatible con Qwen3 (151.936 entradas) y codec de 3.072 entradas.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto a la referencia de clonacion ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Doblaje automatizado multilingue: al integrar el tokenizer de 48 kHz, el modelo genera pistas de voz a frecuencia de estudio sin re-muestreo posterior, lo que evita una etapa de procesado en cadenas de doblaje como la plataforma NOESIS en la que se enmarca.
- Clonacion de voz para audiolibros y narracion: con la especializacion CustomVoice (peso 0,45 en el merge), permite generar horas de voz consistente a partir de una muestra de referencia y su transcripcion.
- Prototipado local en equipos con VRAM limitada: con unos 1,8 GB de VRAM para el modelo principal en NF4, se puede ejecutar en GPU con 6 GB o menos, como la RTX 3060 Laptop de 6 GB que cita el autor, y generar a 48 kHz.
- Generacion de voces para videojuegos y prototipos de interfaz de voz: la salida a 48 kHz coincide con las frecuencias habituales de pipelines de audio de juego, reduciendo pasos de conversion.
- Personalizacion de asistentes de voz: la combinacion de Base y CustomVoice permite ajustar timbre y estilo en funcion del personaje o marca a partir de referencias de audio.
- Investigacion sobre cuantizacion de modelos de audio: disponer del mismo modelo en BF16 y NF4 con el tokenizer sin cambios facilita comparar degradacion de calidad y ahorro de memoria en condiciones controladas.
- Integracion en pipelines de produccion con recursos acotados: el ahorro de unos 2 GB de VRAM respecto a BF16 deja margen para cache KV y activaciones durante la inferencia, segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica comparacion cuantitativa aportada por el autor es entre las versiones BF16 y NF4:

| Metrica | BF16 | NF4 |
|---|---|---|
| Modelo principal | 3,86 GB | 1,58 GB |
| Speech tokenizer | 578 MB | 578 MB (sin cambios) |
| Total en disco | 4,44 GB | 2,16 GB |
| VRAM de carga | ~3,8 GB | ~1,8 GB |
| Calidad declarada | 100 % | ~99,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB para el modelo principal en NF4, mas la cache KV y las activaciones; el tokenizer de voz ocupa 578 MB en BF16 y se suma a la huella.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM util; el autor la ha probado en una RTX 3060 Laptop de 6 GB GDDR6.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas de consumo modestas gracias a la cuantizacion NF4 y al tokenizer de 578 MB. No se especifican requisitos de banda de memoria ni latencias.
- Opciones de despliegue: la model card muestra el uso mediante la libreria `qwen_tts` (`Qwen3TTSModel.from_pretrained`) con `device_map={"": 0}`, requisito explicito para NF4 en bitsandbytes. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Frecuencia de salida |
|---|---|---|---|---|---|
| NOESIS-Qwen3-TTS-1.7B (esta ficha) | 170,6 M (metadatos del Hub) | No disponible | NF4, 2,16 GB totales | Apache 2.0 | 48 kHz nativa |
| Qwen3-TTS-1.7B-Base | 1,7 B en la denominacion del modelo | No disponible | BF16 | Apache 2.0 | 24 kHz en el esquema estandar |
| Qwen3-TTS-1.7B-CustomVoice | 1,7 B en la denominacion del modelo | No disponible | No disponible | Apache 2.0 | No disponible |
| Darwin-Qwen3-TTS-1.7B-Cross | No disponible | No disponible | No disponible | No disponible | No disponible |

Los tres modelos fuente son variantes de Qwen3-TTS de Alibaba Cloud; esta version combina sus pesos y anade un tokenizer de 48 kHz. Otros modelos comparables de la misma categoria no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion y artefactos de voz: no se han publicado evaluaciones objetivas de inteligibilidad, prosodia ni MOS en la informacion disponible; la cifra de ~99,5 % de calidad frente a BF16 es una estimacion del autor sin metodologia documentada.
- La cuantizacion NF4 con doble cuantizacion es una modificacion no oficial del modelo base; el comportamiento puede diferir del modelo original y la degradacion dependera del idioma y del tipo de voz clonada.
- La lista exacta de los 10 idiomas con codec IDs explicitos no se detalla en la model card; el rendimiento por idioma es desconocido.
- La clonacion de voz plantea riesgos de suplantacion; la licencia Apache 2.0 permite uso comercial, pero no exime de las obligaciones legales sobre consentimiento y derechos de imagen o voz de las personas clonadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- Se detecta una discrepancia de fechas en la model card: la fecha de publicacion indicada es 2026-04 y la fecha de creacion del repositorio en el Hub es 2026-12-29.
- El nombre del repositorio incluye "MLX-fp16" en el identificador de Hugging Face, pero la model card describe una cuantizacion NF4 con bitsandbytes; el repositorio no corresponde a un formato MLX. Ademas, el uso de NF4 requiere `device_map={"": 0}` y no `"auto"`.
- El modelo base se denomina "1.7B" mientras que los parametros de los pesos del Hub son 170,6 M; conviene verificar el contenido real de los ficheros antes de desplegar en produccion.
- La carpeta `speech_tokenizer/` se distribuye en BF16 y suma 578 MB, por lo que el ahorro de memoria respecto al BF16 completo es menor que el del modelo principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImediacom/Qwen3-TTS-Tokenizer-12Hz-48kHz-MLX-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-1.7B
- Organizacion AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del autor: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram del autor: https://t.me/AMAImediacom
- Plataformas de donacion citadas en la model card: https://boosty.to/amaimediacom, https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6, https://www.donationalerts.com/r/djbionicl
