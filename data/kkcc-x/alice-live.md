# kkcc-x/Alice-Live

## Resumen

Alice-Live es un paquete de modelos de voz publicado por el desarrollador independiente kkcc-x dentro del proyecto Alicization (ALICE), un sistema de humano digital con avatar en tiempo real. El repositorio agrupa dos componentes diferenciados: por un lado, tres adaptadores de síntesis de voz expresiva (japonés, chino e inglés) construidos sobre el modelo base `fishaudio/s2-pro` mediante LoRA y rsLoRA; por otro, un clasificador multilingüe de emoción y estilo paralingüístico afinado a partir de `FacebookAI/xlm-roberta-base`. El conjunto está pensado para alimentar una tubería de TTS con clonación de voz zero-shot, control de emociones y transiciones de estado de ánimo dentro de una misma frase.

La relevancia del bundle radica en su enfoque de despliegue unificado: los tres adaptadores de idioma comparten una única instancia del modelo base Fish S2-Pro, de modo que el sistema puede alternar entre japonés, chino, inglés y el modo base sin recargar pesos. El componente de etiquetado de estilo se ejecuta en CPU (17-29 ms por cláusula) y actúa como controlador tanto de las emociones del TTS como de las expresiones del avatar.

El repositorio ocupa 2,2 GB y se distribuye con una licencia mixta: los adaptadores TTS quedan bajo la Fish Audio Research License (solo investigación y uso no comercial), mientras que el style-tagger se libera bajo Apache-2.0. La model card marca `inference: false`, por lo que no hay endpoint de inferencia alojado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en fishaudio/s2-pro con adaptadores LoRA + rsLoRA; clasificador XLM-RoBERTa (transformer encoder) con tres cabezas conjuntas |
| Parametros totales | No disponible para los adaptadores TTS (LoRA sobre s2-pro); style-tagger: 278 M (xlm-roberta-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 para las pruebas de streaming citadas; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Japones (ja), chino (zh), ingles (en), multilingue |
| Licencia | Mixta: Fish Audio Research License (tts-ja, tts-zh, tts-en; solo no comercial/investigacion) y Apache-2.0 (style-tagger) |
| Formato de pesos | safetensors (model.safetensors en style-tagger; adaptadores en safetensors, incluido intensity.safetensors) |

## Arquitectura y entrenamiento

Los adaptadores TTS son ajustes finos de tipo LoRA y rsLoRA sobre `fishaudio/s2-pro`, un modelo de síntesis de voz de Fish Audio. Cada adaptador (aproximadamente 336 MB) incorpora un mecanismo de "intensity steering" mediante el fichero `intensity.safetensors`, que permite control continuo de la intensidad emocional. Según la model card, las emociones se entrenaron con texto neutro contrafactual, lo que permite separar la prosodia emocional del contenido léxico y cambiar de emoción a mitad de frase sin empalmes de audio. El sistema genera audio a 44,1 kHz con streaming y clonación de voz zero-shot a partir de un par `ref.wav` + `ref.txt`.

El style-tagger parte de `FacebookAI/xlm-roberta-base` (278 M parámetros, pooling de media) y añade tres cabezas entrenadas conjuntamente: emoción (5 clases con softmax: neutral, joy, anger, sadness, surprise), intensidad (4 clases: none, low, medium, high) y eventos paralingüísticos (3 clases con sigmoid multilabel: laugh, sigh, cry). El paquete es autocontenido: incluye `model.safetensors`, `encoder_config.json`, `tagger_config.json`, `tokenizer.json` y `tokenizer_config.json`, sin necesidad de descargar los pesos originales de XLM-RoBERTa en tiempo de ejecución. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz expresiva en japonés, chino e inglés con cuatro emociones controlables: happy, angry, sad y surprised.
- Transiciones de emoción dentro de una misma generación, sin necesidad de cortar y empalmar audio.
- Paralingüística: risa, suspiro, llanto y susurro (este último con CFG 1.5), además de control continuo de intensidad.
- Clonación de voz zero-shot a partir de una referencia corta de audio y su transcripción.
- Streaming de audio a 44,1 kHz; el primer fragmento se emite en 84 ms con referencia caliente (RTF 0.28) en pruebas BF16 monolingües.
- Servicio multilingüe unificado: cambio entre ja, zh, en y base sobre una sola instancia del modelo base, sin recarga de pesos.
- Clasificación de emoción, intensidad y eventos paralingüísticos por cláusula, ejecutable en CPU.
- Integración con Project Alicization para controlar expresiones de avatar en tiempo real.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Humano digital interactivo: el bundle alimenta un avatar conversacional que alterna idiomas y emociones en tiempo real; el style-tagger en CPU decide la emoción de cada cláusula y el TTS la reproduce con la prosodia adecuada.
- Doblaje expresivo multilingüe: un mismo guion se sintetiza en japonés, chino e inglés compartiendo el modelo base, lo que reduce el coste de servir tres idiomas en una sola GPU.
- Clonación de voz para prototipos de investigación: con un par `ref.wav`/`ref.txt` consentido se obtiene una voz consistente para pruebas de UX de asistentes, siempre en ámbito no comercial por la licencia Fish Audio.
- Audiolibros y contenido narrado con emoción: el control de intensidad y las transiciones de estado de ánimo permiten narrar diálogos con cambios de tono sin edición manual de audio.
- Etiquetado automático de corpus emocionales: el style-tagger clasifica emoción, intensidad y eventos paralingüísticos por cláusula en textos ja/zh/en, útil para anotar datasets o enrutar respuestas en un chatbot.
- Accesibilidad y avatares con expresividad: la latencia de 84 ms al primer chunk y el RTF 0.28 permiten conversación fluida en aplicaciones de asistencia por voz.
- Investigación en paralingüística computacional: la combinación de TTS controlable y clasificador permite experimentos de ida y vuelta (generar emoción y volver a etiquetarla) para evaluar consistencia prosódica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas operativas: primer chunk de audio en 84 ms y RTF 0.28 en pruebas BF16 monolingües con referencia caliente, y 17-29 ms por cláusula del style-tagger en CPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base Fish S2-Pro se sirve en BF16 y los adaptadores suman unos 336 MB cada uno (1 GB en total para los tres idiomas).
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo base, se requiere una GPU con suficiente VRAM para servirlo en BF16 (no confirmado).
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Despliegue: worker propio de Project Alicization (`python -m alicization.tts.alicization_worker`) con opciones `--unified`, `--fast-ar`, `--codec-stream` y `--compile`; el style-tagger se ejecuta en CPU con `StyleTagger(device="cpu", threads=4)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer chunk a 84 ms y RTF 0.28 en las condiciones citadas; style-tagger a 17-29 ms por cláusula en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Uso comercial |
|---|---|---|---|---|---|
| Alice-Live (tts-*) | Adaptadores LoRA sobre Fish S2-Pro | No disponible (adaptadores ~336 MB) | ja, zh, en | Fish Audio Research License | No |
| Alice-Live (style-tagger) | XLM-RoBERTa con 3 cabezas | 278 M | Multilingue | Apache-2.0 | Si |
| fishaudio/s2-pro (base) | TTS | No disponible | Multilingue | Fish Audio (segun modelo base) | Sujeta a licencia de Fish Audio |
| FacebookAI/xlm-roberta-base (base) | Encoder | 278 M | Multilingue | MIT | Si |

No se dispone en la información proporcionada de datos de rendimiento comparativo con otras alternativas de TTS expresivo, por lo que la comparación se limita a parámetros, idiomas y licencia.

## Limitaciones y advertencias

- Los adaptadores TTS son obras derivadas de Fish Audio S2-Pro y quedan estrictamente limitados a investigación personal y uso no comercial; el uso comercial exige sustituir el backend TTS u obtener una licencia comercial de Fish Audio.
- La clonación de voz solo debe realizarse con audio de referencia para el que se tenga consentimiento explícito; la model card lo exige de forma expresa.
- La model card marca `inference: false`: no hay endpoint alojado, el despliegue corre por cuenta del usuario.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones de contexto; al ser un modelo de voz, el riesgo principal es la generación de prosodia o contenido no deseado y el uso indebido de voces clonadas.
- La cobertura lingüística se limita a ja, zh, en y modo multilingüe; no se garantiza calidad en otros idiomas.
- El style-tagger es un clasificador de 5 emociones y 3 eventos, con granularidad limitada; puede no capturar emociones mixtas o matices finos.
- La licencia del bundle es mixta y conviene revisar `LICENSE.md` y `NOTICE` antes de redistribuir cualquier subcarpeta.

## Enlaces

- Hugging Face: https://huggingface.co/kkcc-x/Alice-Live
- Repositorio GitHub del proyecto: https://github.com/kkcc-1/Alicization
- Modelo base TTS: https://huggingface.co/fishaudio/s2-pro
- Modelo base del tagger: https://huggingface.co/FacebookAI/xlm-roberta-base
- Fish Audio (licencias comerciales): https://fish.audio
- Contacto comercial Fish Audio: business@fish.audio
