# BuboAI/whisper-large-v3-turbo-czsk-v1-coreml

## Resumen

Whisper Large v3 Turbo CZ/SK v1 CoreML es un paquete precompilado para el Apple Neural Engine (ANE) derivado del modelo `BuboAI/whisper-large-v3-turbo-czsk-v1`, que a su vez es un ajuste fino completo de `openai/whisper-large-v3-turbo`. Lo desarrolla BuboAI y esta orientado al reconocimiento automatico del habla (ASR) multilingue en eslovaco, checo e ingles, con especial enfasis en comandos de voz y en la calibracion anti-alucinacion mediante el token de no-habla.

El modelo resuelve el problema de desplegar un ASR grande en dispositivos Apple sin estado persistente: el bundle es 100% stateless (cero operaciones `MLState`), lo que simplifica la gestion de memoria y permite reutilizar los grafos compilados en el ANE. Incluye un encoder dividido en cuatro trozos con cuantizacion INT6, un decoder compacto de cuatro capas con atencion Delta-KV y una cabeza LM en FP16, todo empaquetado en unos 770 MB.

Su relevancia actual radica en que combina un ajuste fino especifico para checo y eslovaco (idiomas poco representados en los modelos ASR generalistas) con una conversion optimizada para hardware consumer de Apple, manteniendo una precision cercana a FP16 en ventanas de 12 segundos. La licencia MIT facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a CoreML para Apple Neural Engine |
| Parametros totales | no disponible (derivado de whisper-large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 12 s y 30 s (buckets activos `[12, 30]`; 600 y 1.500 frames respectivamente) |
| Tipos de cuantizacion | INT6 (encoder, `fast_kmeans` en trozos 0-2 y `kmeans` exacto en trozo 3), INT6 en decoder, INT8 en embeddings de tokens, FP16 en LM head y embeddings posicionales |
| Idiomas soportados | eslovaco (sk), checo (cs), ingles (en) |
| Licencia | MIT |
| Formato de pesos | CoreML (`.mlmodelc`), binarios `.bin` para embeddings y filtros mel, tokenizer compatible con `swift-transformers` |
| Tamano del bundle | ~770 MB (repo de 0.8 GB) |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de Whisper con 32 capas de encoder y un decoder reducido a 4 capas (la variante "turbo" de OpenAI). Sobre esa base, BuboAI realizo un ajuste fino completo con datos de habla en eslovaco, checo e ingles, incluyendo comandos de voz propios y calibracion con el token de no-habla para reducir alucinaciones. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La conversion a CoreML introduce varias innovaciones tecnicas: atencion Delta-KV con E/S explicitas y sin estado (`0 MLState ops` verificadas en todos los grafos), cross-attention KV precalculada y fusionada en el ultimo trozo del encoder, encoder dividido en cuatro chunks multifuncion y decoder tambien multifuncion. Los embeddings de tokens se almacenan como INT8 con mmap de RAM cero y el filtro mel es un Slaney exacto de 128x201 en FP32. Se excluyo el bucket de 6 segundos porque provocaba bucles de repeticion de fin de turno en este checkpoint ajustado a 30 s.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en eslovaco, checo e ingles.
- Deteccion y rechazo de no-habla mediante el token de no-habla, con calibracion especifica anti-alucinacion.
- Procesamiento de comandos de voz cortos (ventana de 12 s) y de audio mas largo (ventana de 30 s).
- Ejecucion 100% stateless en el Apple Neural Engine, sin necesidad de gestionar estado entre invocaciones.
- Tokenizer y preprocesador compatibles con `swift-transformers` para integracion en iOS y macOS.
- No se documentan capacidades de traduccion, diarizacion, marcas de tiempo por palabra ni tool calling en la informacion disponible.

## Casos de uso

- Dictado por voz en aplicaciones iOS y macOS: el bundle stateless permite transcribir en el ANE con ventanas de 12 s, reduciendo el consumo energetico y evitando enviar audio a servidores.
- Comandos de voz en asistentes locales: el ajuste fino incluye comandos de voz de Bubo y calibracion de no-habla, lo que lo hace adecuado para activar acciones en apps sin falsos positivos ante ruido.
- Transcripcion de reuniones y notas de voz en checo y eslovaco: el modelo mejora el WER de FLEURS respecto al base FP16 (10,03% a 7,90% en SK y 11,38% a 9,31% en CS), lo que lo hace util para actas y subtitulado offline.
- Subtitulado de contenido audiovisual en dispositivos Apple: con ventanas de 30 s puede procesar fragmentos mas largos y generar subtitulos sin conexion.
- Procesamiento de audio en entornos con ruido controlado: el rechazo de no-habla (0 de 6 alucinaciones en ruido blanco, zumbido de 50 Hz y clics de microfono) lo hace apto para grabadoras de campo o entornos industriales.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de voz a texto en el dispositivo para personas con dificultades auditivas, aprovechando la latencia de codificacion de unos 171 ms en ANE de Mac.
- Preprocesado de audio para pipelines de datos: transcripcion por lotes de corpus en checo y eslovaco en equipos Apple antes de enviar el texto a modelos de lenguaje.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de comandos de voz Bubo (`BuboAI/bubo-whisper-commands-v2`, 68 clips):

| Split | Base FP16 Raw / Norm WER | Fine-tuned FP16 Raw / Norm WER | CoreML INT6 ANE (12 s) Raw / Norm WER |
|---|---|---|---|
| SK (n=28) | 7,35% / 4,29% | 7,84% / 7,14% | 9,31% / 9,05% |
| CS (n=28) | 11,27% / 9,22% | 8,33% / 7,28% | 7,84% / 7,77% |
| EN (n=12) | 7,32% / 3,66% | 0,00% / 0,00% | 0,00% / 0,00% |
| ALL (n=68) | 8,98% / 6,22% | 6,73% / 6,02% | 7,14% / 7,03% |

Resultados en FLEURS (FP16 antes y despues del ajuste fino):

| Idioma | Norm WER antes | Norm WER despues |
|---|---|---|
| SK | 10,03% | 7,90% |
| CS | 11,38% | 9,31% |
| EN | 5,10% | 4,65% |

Rechazo de no-habla en ANE (12 s): 0 de 6 alucinaciones en ruido blanco SK/CS, zumbido de 50 Hz y clics de microfono, con `p_no_speech` entre 0,87 y 0,90. Latencia de codificacion reportada: aproximadamente 171 ms en ANE de Mac con ventana de 12 s.

## Requisitos de hardware

- Hardware objetivo: Apple Neural Engine (ANE), es decir, chips Apple Silicon (series M1, M2, M3, M4 y posteriores) en Mac, y chips A-series recientes en iPhone e iPad.
- VRAM/RAM estimada: no disponible de forma explicita; el bundle ocupa ~770 MB y los embeddings INT8 usan mmap de RAM cero.
- GPU dedicadas (NVIDIA, AMD): no soportadas por este formato; el modelo esta compilado exclusivamente para CoreML/ANE.
- Cabe en hardware consumer de Apple: si, siempre que el dispositivo disponga de ANE compatible y suficiente memoria unificada para el bundle.
- Opciones de despliegue: CoreML en iOS/macOS, con tokenizer y preprocesador compatibles con `swift-transformers`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~171 ms de codificacion en ANE de Mac para ventana de 12 s; no se publican cifras de throughput para 30 s ni para dispositivos moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuboAI/whisper-large-v3-turbo-czsk-v1-coreml | no disponible (turbo) | 12 s y 30 s | sk, cs, en | MIT | CoreML (ANE) |
| openai/whisper-large-v3-turbo | no disponible (turbo) | 30 s | multilingue (~99 idiomas) | MIT | safetensors, GGUF, etc. |
| BuboAI/whisper-large-v3-turbo-czsk-v1 | no disponible (turbo) | 30 s | sk, cs, en | MIT | safetensors (formato original) |
| Whisper large-v3 | 1.550 M | 30 s | multilingue (~99 idiomas) | MIT | safetensors, GGUF, etc. |

Frente a `whisper-large-v3-turbo` original, este bundle ofrece mejor WER en checo y eslovaco (FLEURS: 9,31% frente a 11,38% en CS; 7,90% frente a 10,03% en SK) y despliegue nativo en ANE, a costa de perder cobertura de idiomas y de limitarse al ecosistema Apple. Frente a Whisper large-v3, el turbo tiene menos capas de decoder y menor coste de inferencia, aunque no se dispone de comparativa directa de WER en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre eslovaco, checo e ingles; no es un modelo ASR generalista multilingue.
- El WER en eslovaco empeora ligeramente con la cuantizacion INT6 en ANE (9,31% frente a 7,84% en FP16 en el conjunto de comandos), aunque en checo mejora.
- El bucket de 6 segundos se excluyo por bucles de repeticion de fin de turno; audios muy cortos deben forzarse a la ventana de 12 s.
- Dependencia total del ecosistema Apple: no se puede ejecutar en GPU NVIDIA, AMD ni en servidores Linux convencionales.
- Riesgo de alucinacion residual: aunque se reportan 0 de 6 casos en ruido controlado, no hay garantia en dominios acusticos no evaluados.
- No se documentan sesgos demograficos, acentos regionales ni rendimiento en audio telefónico o con solapamiento de hablantes.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base de OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.
- No se publican datos sobre cuantizacion alternativa ni sobre versiones para otros formatos de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/whisper-large-v3-turbo-czsk-v1-coreml
- Modelo base del ajuste fino: https://huggingface.co/BuboAI/whisper-large-v3-turbo-czsk-v1
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Conjunto de evaluacion de comandos: https://huggingface.co/datasets/BuboAI/bubo-whisper-commands-v2
