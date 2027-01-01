# jwtiyar/tinyasr-ckb

## Resumen

TinyASR CKB es un modelo de reconocimiento automático del habla (ASR) especializado en kurdo central (sorani, código `ckb`), derivado por ajuste fino y mezcla de pesos del modelo `ku` de TelegramMessenger/TinyASR. Lo publica el usuario jwtiyar en Hugging Face y está pensado para dictado de frases cortas, saludos y uso en dispositivos con CPU, sin necesidad de GPU.

El repositorio incluye dos variantes: `ckb-short.tzf.gz`, ajustada con datos de kurdo central para evitar que el modelo descarte frases breves de apertura o saludos, y `ku-blend-0.85.tzf.gz`, una mezcla lineal de pesos que combina la versión ajustada con el modelo base para conservar la estabilidad en frases medias y largas. Ambas pesan 36 MB comprimidas, lo que las hace viables en equipos modestos.

Su relevancia radica en que cubre una lengua con recursos limitados como el sorani con una huella mínima y licencia Apache 2.0, y se integra en aplicaciones de escritorio del mismo autor (Deng y Deng Blood) mediante `tinyasr-cli` y Silero VAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (v10 c6), según la model card del modelo base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se describe como orientado a frases cortas) |
| Tipos de cuantizacion | TZF7 INT4, según la model card |
| Idiomas soportados | kurdo central (sorani, `ckb`); etiquetas de idioma `ckb` y `ku-Sorani` según la variante |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos `.tzf` (comprimidos como `.tzf.gz`) para `tinyasr-cli`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zapformer del modelo base TelegramMessenger/TinyASR (`models/ku.tzf.gz`, Zapformer v10 c6, cuantizado en TZF7 INT4). La model card no detalla el número de parámetros ni la composición arquitectónica interna; la información disponible indica únicamente que el modelo base se entrenó principalmente con el corpus YODAS v3 de ESPnet (CC BY 3.0).

El ajuste fino de `ckb-short.tzf.gz` empleó aproximadamente un 85 % de datos de Mozilla Common Voice 28 en `ckb` (9.750 clips, 10,45 horas) y un 15 % de clips de dictado corto en sorani (107 clips, 0,18 horas). El objetivo explícito era evitar que el modelo descartara frases breves de apertura y saludos. La variante `ku-blend-0.85.tzf.gz` se obtiene mediante una mezcla lineal de pesos en CPU: 0,85 × `ckb-short.tzf` + 0,15 × `ku.tzf`.

## Capacidades

- Reconocimiento automático del habla en kurdo central (sorani) para frases cortas, saludos y dictado cotidiano.
- Ejecución en CPU mediante `tinyasr-cli`, con detección de voz integrada mediante Silero VAD en las aplicaciones de escritorio del autor.
- Dos perfiles de uso: `ckb-short.tzf.gz` para frases cortas (etiqueta `--lang ckb`) y `ku-blend-0.85.tzf.gz` como opción generalista con etiqueta `--lang ku-Sorani`.
- Integración con las aplicaciones Deng y Deng Blood v0.4.0+, que detectan la etiqueta de idioma TZF7 y permiten descargas de un clic desde el diálogo de modelos.
- No se describe soporte de tool calling, agentes, visión, audio en tiempo real ni otras modalidades distintas de la transcripción.

## Casos de uso

- Dictado de saludos y frases breves en kurdo central: usar `ckb-short.tzf.gz` con `--lang ckb` permite transcribir aperturas de conversación y expresiones cotidianas que el modelo base tiende a omitir.
- Transcripción de mensajes de voz en aplicaciones de mensajería: la combinación con Silero VAD (como en Deng y Deng Blood) segmenta el audio y transcribe mensajes cortos en CPU.
- Aplicaciones de escritorio sin GPU: el peso de 36 MB comprimido y la inferencia en CPU permiten distribuir el modelo en portátiles y equipos de gama baja.
- Investigación sobre lenguas de bajos recursos: el modelo sirve como base para evaluar técnicas de ajuste fino y mezcla de pesos en sorani con datos limitados.
- Transcripción de audio de dominio conversacional: la variante `ku-blend-0.85.tzf.gz` mantiene la estabilidad del modelo base en frases medias y largas, útil para audios conversacionales no muy extensos.
- Prototipado de cadenas ASR locales: `tinyasr-cli` permite integrar la transcripción en scripts y pipelines sin servicios externos ni conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe de forma cualitativa que `ckb-short.tzf.gz` es mejor en frases cortas y saludos con deriva menor en palabras raras, y que `ku-blend-0.85.tzf.gz` es la opción generalista que preserva la estabilidad del modelo base.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU según la model card; el tamaño de 36 MB comprimido sugiere requisitos de memoria muy bajos, aunque la model card no cuantifica VRAM ni RAM.
- GPU: no disponible; no se documenta uso de GPU ni requisitos de VRAM por cuantización.
- Cabe en cualquier equipo de escritorio actual por su tamaño reducido; no requiere GPU de gran formato como A100, H100 o RTX 4090.
- Despliegue: `tinyasr-cli` (motor dkaraush/tinyasr) y las aplicaciones Deng y Deng Blood; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jwtiyar/tinyasr-ckb (`ckb-short`, `ku-blend-0.85`) | no disponible | no disponible (orientado a frases cortas) | sin benchmarks publicados | Apache 2.0 | Hugging Face, enlace del repositorio |
| TelegramMessenger/TinyASR (`ku`) | no disponible | no disponible | sin benchmarks en esta ficha; referenciado como más robusto en palabras raras de habla larga | Apache 2.0 | Hugging Face |
| Otras alternativas de ASR en kurdo central | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información comparativa de otros modelos ASR en `ckb` en la documentación proporcionada.

## Limitaciones y advertencias

- Posible deriva en palabras raras con `ckb-short.tzf.gz`, según la propia model card.
- La variante `ckb-short.tzf.gz` puede perder estabilidad en frases medias o largas frente a `ku-blend-0.85.tzf.gz`.
- El ajuste fino se realizó con pocos datos de dictado corto (107 clips, 0,18 horas), por lo que la cobertura de dominios y acentos es limitada.
- Sesgos y riesgos de alucinación no documentados cuantitativamente en la model card.
- Solo soporta kurdo central (sorani); no es un modelo multilingüe.
- La etiqueta `--lang` debe coincidir con la variante usada (`ckb` frente a `ku-Sorani`); usarla de forma incorrecta puede degradar la transcripción.
- Licencia Apache 2.0, que permite uso comercial; se recomienda conservar la atribución al modelo base y cumplir las condiciones de YODAS v3 (CC BY 3.0) si se redistribuye.
- El proyecto no está afiliado a Telegram ni respaldado por el equipo de TinyASR; es una publicación independiente.
- No es una librería estándar de Hugging Face (`transformers`); requiere el motor `tinyasr-cli` o las aplicaciones Deng.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/tinyasr-ckb
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Peso base directo: https://huggingface.co/TelegramMessenger/TinyASR/resolve/main/models/ku.tzf.gz
- Aplicación Deng: https://github.com/jwtiyar/deng
- Aplicación Deng Blood: https://github.com/jwtiyar/deng-blood
- Motor de inferencia tinyasr: https://github.com/dkaraush/tinyasr
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia Apache 2.0: https://creativecommons.org/licenses/by/3.0/ (atribución del dataset YODAS v3)
- Licencia Apache 2.0: LICENSE del repositorio
