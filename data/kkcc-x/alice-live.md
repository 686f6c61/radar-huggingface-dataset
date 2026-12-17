# kkcc-x/Alice-Live

## Resumen

Alice-Live es un paquete de modelos de voz publicado por el usuario kkcc-x dentro del proyecto Project Alicization (ALICE). No es un modelo unico, sino un repositorio que agrupa dos componentes: tres adaptadores LoRA de sintesis de voz expresiva (japones, chino e ingles) construidos sobre el modelo base `fishaudio/s2-pro`, y un clasificador multilenguaje de emociones y rasgos paralinguisticos (`style-tagger`) afinado a partir de `FacebookAI/xlm-roberta-base`.

El objetivo es dotar a un asistente conversacional de voz emocionalmente controlable: los adaptadores TTS permiten modular emociones (`happy`, `sad`, `surprised`, `angry`), transiciones emocionales a mitad de frase, paralinguistica (`laugh`, `sigh`, `cry`, `whisper`) y clonacion de voz zero-shot, mientras que el style-tagger etiqueta emociones, intensidad y eventos paralinguisticos para dirigir la sintesis y las expresiones de un avatar.

Su relevancia practica radica en la separacion de licencias: el style-tagger es Apache-2.0 y comercialmente usable, pero los adaptadores TTS derivan de Fish Audio S2-Pro y quedan restringidos a uso no comercial o de investigacion. El tamano total del repositorio es de 2,2 GB y el modelo esta etiquetado con `inference: false` en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA + rsLoRA sobre el modelo base `fishaudio/s2-pro` (TTS); clasificador de cabezas multiples sobre `FacebookAI/xlm-roberta-base` (style-tagger) |
| Parametros totales | No disponible de forma agregada; `style-tagger` parte de 278 M parametros de XLM-RoBERTa; cada adaptador TTS ocupa ~336 MB en disco |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan pruebas en BF16 para el TTS) |
| Idiomas soportados | Japones (`ja`), chino (`zh`), ingles (`en`), multilingue |
| Licencia | Mixta: Fish Audio Research License (no comercial) para `tts-ja/`, `tts-zh/` y `tts-en/`; Apache-2.0 para `style-tagger/` |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Los adaptadores TTS (`tts-ja/`, `tts-zh/`, `tts-en/`) son adaptadores LoRA con rsLoRA e intensidad variable (`intensity.safetensors`) montados sobre `fishaudio/s2-pro`. La model card indica que el control emocional se entrena con texto neutro contrafactual, lo que permite ajustar prosodia sin cambiar el contenido textual. Los cuatro estados emocionales controlables son `happy`, `sad`, `surprised` y `angry`, y se pueden alternar dentro de una misma generacion sin empalmar audio. El modelo base comparte un unico backbone Fish S2-Pro para servir los tres idiomas y el modo `base` con cambio de adaptador sin recargar pesos.

El `style-tagger` se construye sobre `FacebookAI/xlm-roberta-base` (278 M parametros, pooling por media) con tres cabezas conjuntas en `style-tagger/model.safetensors`: una cabeza `emotion` de 5 clases softmax (`neutral`, `joy`, `anger`, `sadness`, `surprise`), una cabeza `intensity` de 4 clases softmax (`none`, `low`, `medium`, `high`) y una cabeza `events` de 3 clases multi-etiqueta sigmoide (`laugh`, `sigh`, `cry`). Es autocontenido y no requiere descargar los pesos originales de XLM-RoBERTa en tiempo de ejecucion. No se detalla el volumen de datos de entrenamiento ni el proceso de RLHF o DPO.

## Capacidades

- Sintesis de voz expresiva en japones, chino e ingles con cuatro emociones controlables (`happy`, `sad`, `surprised`, `angry`).
- Transiciones emocionales a mitad de frase dentro de una misma generacion.
- Paralinguistica: `laugh`, `sigh`, `cry` y `whisper` (este ultimo con CFG 1.5), ademas de control continuo de intensidad.
- Clonacion de voz zero-shot a partir de un par `ref.wav` + `ref.txt` de una voz de referencia consentida.
- Control de pronunciacion en japones mediante anotaciones ruby para leer kanji en kana.
- Streaming a 44,1 kHz con primer fragmento de audio en 84 ms y RTF 0,28 en pruebas BF16 mono-idioma con referencia caliente.
- Servicio trilingue unificado con cambio de adaptador entre `ja`, `zh`, `en` y `base` sin recargar el modelo base.
- Clasificacion de emociones, intensidad y eventos paralinguisticos con el style-tagger, ejecutable en CPU (~17-29 ms por clausula).
- Soporte de modo full-duplex y de etiquetas de estilo para dirigir la sintesis y las expresiones de un avatar.
- No se mencionan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistente conversacional de voz en japones, chino o ingles: el modelo puede generar respuestas habladas con emociones controlables y cambios de tono dentro de una misma frase, lo que resulta adecuado para dialogos multi-turno con un avatar.
- Clonacion de voz para doblaje o audiolibros: a partir de un par `ref.wav` + `ref.txt` se clona una voz consentida y se genera audio a 44,1 kHz en streaming, util para produccion de contenido narrado en los tres idiomas soportados.
- Generacion de audio para videojuegos y experiencias interactivas: el control de emociones y eventos paralinguisticos (`laugh`, `sigh`, `cry`, `whisper`) permite generar lineas de dialogo expresivas sin grabar a un actor para cada variante.
- Moderacion y analisis de conversaciones: el style-tagger clasifica emociones, intensidad y eventos paralinguisticos en texto multilingue en CPU, por lo que puede integrarse en pipelines de analisis de sentimiento o deteccion de contenido sensible.
- Control de expresiones de avatar en tiempo real: el style-tagger etiqueta cada clausula en 17-29 ms y se puede usar para accionar expresiones faciales de un avatar mientras el TTS sintetiza la respuesta.
- Servicio TTS trilingue unificado: el worker unificado permite servir japones, chino e ingles desde un mismo backbone Fish S2-Pro con cambio de adaptador en caliente, adecuado para aplicaciones multilingues con un solo despliegue.
- Preproduccion de locuciones con control de pronunciacion: en japones, las anotaciones ruby permiten fijar la lectura en kana de kanji ambiguos, util para nombres propios o terminos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de inferencia: primer fragmento de audio en 84 ms y RTF 0,28 en pruebas BF16 mono-idioma con referencia caliente, y 17-29 ms por clausula para el style-tagger en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Cada adaptador TTS ocupa ~336 MB en disco y el style-tagger ~1,13 GB; el backbone `fishaudio/s2-pro` no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; las pruebas citadas usan BF16, lo que sugiere GPU con soporte BF16, pero no se especifica modelo.
- El style-tagger puede ejecutarse en CPU con 4 hilos (~17-29 ms por clausula).
- Opciones de despliegue: worker de Project Alicization (`python -m alicization.tts.alicization_worker` con flags `--unified --fast-ar --codec-stream --compile`), descarga selectiva de subcarpetas desde Hugging Face y uso directo del style-tagger en Python (`StyleTagger`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer chunk de audio en 84 ms y RTF 0,28 en pruebas BF16 mono-idioma con referencia caliente; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alice-Live (TTS) | Adaptadores ~336 MB sobre `fishaudio/s2-pro` | No disponible | RTF 0,28, primer chunk 84 ms (BF16, mono-idioma) | Fish Audio Research License (no comercial) | Publico, sin gate |
| Alice-Style-Tagger | 278 M (XLM-RoBERTa base) | No disponible | 17-29 ms por clausula en CPU | Apache-2.0 | Publico, sin gate |
| Fish Audio S2-Pro | No disponible | No disponible | No disponible | Fish Audio Research License | Modelo base referenciado |
| XLM-RoBERTa base | 278 M | No disponible | No disponible | MIT | Publico |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los adaptadores TTS (`tts-ja/`, `tts-zh/`, `tts-en/`) estan bajo Fish Audio Research License: uso estrictamente no comercial y de investigacion personal. El uso comercial requiere sustituir el backend TTS u obtener una licencia comercial de Fish Audio.
- El style-tagger es Apache-2.0 y comercialmente usable, pero debe conservarse el aviso MIT del upstream `FacebookAI/xlm-roberta-base`.
- La model card marca `inference: false`, por lo que no se garantiza la inferencia directa desde el Hub sin el codigo de Project Alicization.
- No se detallan sesgos conocidos, volumen de datos de entrenamiento ni evaluaciones de alucinacion o fidelidad de la clonacion.
- La clonacion de voz exige una voz de referencia consentida; no se describe ningun mecanismo tecnico de verificacion del consentimiento.
- No se especifican limitaciones de longitud de contexto ni de idiomas distintos de `ja`, `zh` y `en`.
- El primer chunk de 84 ms y el RTF 0,28 corresponden a pruebas BF16 mono-idioma con referencia caliente; el rendimiento en servicio trilingue unificado no se cuantifica.

## Enlaces

- Hugging Face: https://huggingface.co/kkcc-x/Alice-Live
- Repositorio GitHub de Project Alicization: https://github.com/kkcc-1/Alicization
- Modelo base TTS: https://huggingface.co/fishaudio/s2-pro
- Modelo base del style-tagger: https://huggingface.co/FacebookAI/xlm-roberta-base
- Fish Audio (licencia comercial): https://fish.audio
- Contacto comercial de Fish Audio: business@fish.audio
