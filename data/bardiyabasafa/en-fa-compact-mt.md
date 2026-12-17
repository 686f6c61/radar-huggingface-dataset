# BardiyaBasafa/en-fa-compact-mt

## Resumen

`en-fa-compact-mt` es un modelo de traduccion automatica bidireccional ingles-persa (en-fa y fa-en) desarrollado por BardiyaBasafa. Se trata de un Transformer encoder-decoder entrenado desde cero en PyTorch sobre el corpus OPUS-100 (en-fa), con 52 millones de parametros y disenado especificamente para ejecutarse de forma offline en la CPU de un portatil. La direccion de traduccion se selecciona mediante una etiqueta de idioma destino (`<2fa>` o `<2en>`) al inicio de la frase fuente.

El modelo emplea un vocabulario conjunto SentencePiece BPE de 16000 piezas y se distribuye en dos formatos de pesos: float32 (`model.pt`) e INT8 con cuantizacion dinamica para CPU (`model_int8.pt`). Su relevancia radica en ofrecer una alternativa ligera y ejecutable en hardware modesto frente a los modelos OPUS-MT de Helsinki-NLP (76,5M de parametros), con mejoras sustanciales de calidad y velocidad segun los datos publicados por el autor.

No utiliza clases de `transformers`; requiere codigo propio del repositorio del proyecto para su carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parametros totales | 52M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 y INT8 dinamica (CPU) |
| Idiomas soportados | ingles (en) y persa (fa) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, `model_int8.pt`) |

## Arquitectura y entrenamiento

El modelo es un Transformer encoder-decoder clasico entrenado desde cero en PyTorch puro sobre el dataset OPUS-100 para el par en-fa, compuesto por aproximadamente un millon de pares de frases dominados por subtitulos de peliculas. El vocabulario es un SentencePiece BPE conjunto de 16000 piezas compartido entre ambos idiomas. La direccion de traduccion se controla con una etiqueta de idioma destino (`<2fa>` o `<2en>`) antepuesta a la secuencia fuente, lo que permite un unico modelo bidireccional.

Incluye cache KV en el decodificador, con aceleraciones de entre 1,28x y 3,78x segun direccion y estrategia de decodificacion, manteniendo salidas identicas en 100 de 100 frases evaluadas. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica bidireccional ingles-persa (en-fa y fa-en) mediante etiqueta de idioma destino.
- Decodificacion greedy y beam search (beam 4 evaluado).
- Inferencia offline en CPU con pesos float32 o INT8 cuantizado dinamicamente.
- Cache KV en el decodificador para acelerar la generacion.
- Procesamiento por lotes de frases (la API `translate` acepta listas).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion offline en portatiles sin GPU: el modelo cabe en 0,3 GB de repositorio y ejecuta inferencia INT8 en CPU, adecuado para entornos sin conectividad o con requisitos de privacidad.
- Traduccion de subtitulos y dialogo conversacional: al estar entrenado sobre OPUS-100 dominado por subtitulos, rinde mejor en frases cortas coloquiales, ideal para localizacion de contenido audiovisual.
- Preprocesamiento multilingue en pipelines de datos: traduccion de corpus en-fa para alimentar sistemas de recuperacion, clasificacion o analisis de sentimiento en persa.
- Prototipado rapido de aplicaciones de traduccion: la API simple (`Translator.from_hub` con cuantizacion INT8) permite integrar traduccion en scripts Python sin infraestructura GPU.
- Traduccion en el borde (edge computing): su tamano de 52M parametros y su formato INT8 lo hacen viable en dispositivos con recursos limitados.
- Evaluacion comparativa de sistemas MT: util como linea base ligera frente a modelos OPUS-MT en experimentos academicos con sacreBLEU y chrF.

## Benchmarks y rendimiento

Resultados publicados por el autor (sacreBLEU 2.6.0 con `nrefs:1|case:mixed|eff:no|tok:13a|smooth:exp`; chrF 2.6.0 con `nrefs:1|case:mixed|eff:yes|nc:6|nw:0|space:no`):

| Direccion | Decodificacion | BLEU | chrF | frases/s | tokens/s |
|---|---|---|---|---|---|
| en-fa | greedy | 11,16 | 35,61 | 228,28 | 2633,8 |
| en-fa | beam 4 | 11,99 | 35,94 | 149,92 | 1699,5 |
| fa-en | greedy | 21,03 | 41,36 | 196,6 | 2539,5 |
| fa-en | beam 4 | 21,51 | 41,94 | 126,3 | 1615,5 |

Comparativa con la linea base publica de Helsinki-NLP (beam 4):

| Sistema | Parametros (M) | Direccion | BLEU | chrF | frases/s |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-en-iir | 76,5 | en-fa | 2,08 | 19,29 | 22,63 |
| Helsinki-NLP/opus-mt-iir-en | 76,5 | fa-en | 4,34 | 21,94 | 20,52 |

Aceleracion por cache KV del decodificador (100 frases):

| Direccion | Decodificacion | Con cache (s) | Sin cache (s) | Speedup | Salidas identicas |
|---|---|---|---|---|---|
| en-fa | greedy | 1,03 | 1,64 | 1,58x | 100/100 |
| en-fa | beam 4 | 1,16 | 4,38 | 3,78x | 100/100 |
| fa-en | greedy | 0,90 | 1,16 | 1,28x | 100/100 |
| fa-en | beam 4 | 1,73 | 5,26 | 3,04x | 100/100 |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; disenado para CPU. En float32 ocupa aproximadamente 208 MB de pesos (52M x 4 bytes); en INT8 aproximadamente 52 MB.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU. Puede ejecutarse en cualquier GPU si se adapta el codigo, pero no es el caso de uso previsto.
- Cabe en cualquier portatil consumer: el repositorio completo ocupa 0,3 GB.
- Opciones de despliegue: codigo PyTorch propio del repositorio del proyecto (`src.translator.Translator`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 126-228 frases/s y 1615-2633 tokens/s en CPU segun direccion y decodificacion (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | BLEU (beam 4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| en-fa-compact-mt (este) | 52M | en-fa / fa-en | 11,99 / 21,51 | Apache 2.0 | Hugging Face, PyTorch propio |
| Helsinki-NLP/opus-mt-en-iir | 76,5M | en-fa | 2,08 | no disponible en la informacion | Hugging Face, transformers |
| Helsinki-NLP/opus-mt-iir-en | 76,5M | fa-en | 4,34 | no disponible en la informacion | Hugging Face, transformers |

El modelo supera a las lineas base OPUS-MT en BLEU y chrF en ambas direcciones segun los datos del autor, con menor numero de parametros y mayor throughput en CPU.

## Limitaciones y advertencias

- Entrenado sobre aproximadamente un millon de pares dominados por subtitulos de peliculas: rinde mejor en frases cortas y conversacionales, y es debil en texto largo, formal o tecnico.
- Puede omitir o inventar contenido, y mistraducir nombres propios y numeros.
- No debe usarse para comunicacion medica, legal o critica para la seguridad.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos correspondientes.
- Requiere codigo propio del repositorio; no es compatible con la API estandar de `transformers`.
- La longitud de contexto no esta documentada; no se garantiza el comportamiento en frases muy largas.
- Solo soporta ingles y persa; no hay capacidades multilingues adicionales.
- El modelo tiene 40 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/BardiyaBasafa/en-fa-compact-mt
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Linea base Helsinki-NLP/opus-mt-en-iir: https://huggingface.co/Helsinki-NLP/opus-mt-en-iir
- Linea base Helsinki-NLP/opus-mt-iir-en: https://huggingface.co/Helsinki-NLP/opus-mt-iir-en
