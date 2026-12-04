# ipsilondev/sherpa-onnx-kws-zipformer

## Resumen

sherpa-onnx-kws-zipformer es un espejo (mirror) del modelo de deteccion de palabras clave (keyword spotting, KWS) de k2-fsa, empaquetado para uso en dispositivos moviles dentro de aplicaciones Android que utilizan sherpa-onnx y ONNX Runtime. El modelo original es un transductor Zipformer en streaming de tan solo 3,3 millones de parametros, entrenado con icefall sobre GigaSpeech XL (10.000 horas de audio en ingles) y exportado a ONNX para el motor de inferencia sherpa-onnx. Su funcion es detectar palabras de activacion (wake words) o frases clave definidas por el usuario en un flujo de audio continuo, sin necesidad de transcripcion completa.

La relevancia de este repositorio concreto es practica: el autor (ipsilondev) publica los ficheros int8 sin modificaciones del release upstream `kws-models`, con verificacion SHA-256 del archivo original, y anade un unico fichero derivado (`en/bpe.vocab`) para que las aplicaciones puedan tokenizar frases de forma nativa. Se excluyen las variantes fp32 (unos 14 MB en total) para mantener pequeno el tamano del APK, y se organiza el contenido en carpetas por idioma segun la ruta que esperan las apps (`assets/models/sherpa-onnx-kws-zipformer/<lang>/`).

El modelo es de dominio abierto (Apache 2.0) y esta pensado exclusivamente para ingles. No incluye espanol: el autor indica que para espanol usa Moonshine ES en su lugar, y descarta espejos comunitarios de KWS en espanol y frances por no haber verificado su calidad ni sus datos de entrenamiento. Es, por tanto, una pieza de infraestructura para wake-word on-device, no un modelo de reconocimiento de voz general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer en streaming (encoder, decoder y joiner), exportado a ONNX |
| Parametros totales | 3,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming; chunk 16, left context 64 segun nombres de fichero) |
| Tipos de cuantizacion | int8 (encoder, decoder y joiner); fp32 no incluido en este espejo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), mas ficheros de soporte: `bpe.model`, `bpe.vocab`, `tokens.txt`, `keywords.txt` |
| Entrada de audio | 16 kHz mono, muestras float |
| Unidad de modelado | BPE (SentencePiece, 500 entradas en `bpe.vocab`) |
| Tamano del repo | 0.0 GB (ficheros int8: encoder 4.807.159 B, decoder 277.985 B, joiner 163.380 B) |
| Modelo base | k2-fsa/sherpa-onnx |

## Arquitectura y entrenamiento

El modelo es un transductor Zipformer, una variante de arquitectura conformer con atencion y convolucion dispuestas en bloques de resolucion multiple, adaptada para inferencia en streaming. La decodificacion del reconocedor de voz se modifica y restringe para convertirla en deteccion de palabras clave: en lugar de transcribir todo el audio, el decodificador busca las secuencias de tokens BPE correspondientes a las frases configuradas. Los tres componentes (encoder, decoder y joiner) se exportan por separado a ONNX en precision int8, con nombres que indican la configuracion de streaming: `chunk-16-left-64`, correspondiente a la epoca 12 con media de 2 checkpoints.

El entrenamiento se realizo con icefall sobre GigaSpeech XL, un corpus de 10.000 horas de audio en ingles. La model card upstream indica que se trata de un modelo de reconocimiento de voz muy pequeno cuya decodificacion se ha restringido para KWS, que soporta cualquier numero de palabras clave personalizadas y que los parametros deben ajustarse por palabra clave. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset mas alla de la fuente GigaSpeech. El espejo no reexporta ni convierte nada: conserva los ficheros originales del release y solo anade `en/bpe.vocab`, derivado del `bpe.model` sin modificar mediante `id_to_piece` y `get_score` de SentencePiece.

## Capacidades

- Deteccion de palabras clave de vocabulario abierto (open-vocabulary keyword spotting) en audio en streaming.
- Soporte de multiples palabras de activacion simultaneas, definidas en un fichero de texto con una frase por linea.
- Modificadores por palabra clave: `:boost` para ajustar la sensibilidad, `#threshold` para el umbral de deteccion y `@name` para etiquetar la salida.
- Tokenizacion de frases mediante BPE (SentencePiece) con `bpe.model`; el espejo incluye `bpe.vocab` para tokenizar de forma nativa en la app.
- Inferencia en streaming con chunk 16 y contexto izquierdo 64, adecuada para procesamiento continuo de microfono.
- Ejecucion on-device mediante sherpa-onnx y ONNX Runtime, sin dependencia de servidor.
- No realiza transcripcion completa del audio ni traduccion; su salida es la deteccion de las frases configuradas.
- No soporta tool calling, agentes, vision, audio multiidioma ni modo de razonamiento.

## Casos de uso

- Wake-word en aplicaciones Android: el modelo se integra en `assets/models/sherpa-onnx-kws-zipformer/en/` y detecta la frase de activacion antes de abrir el asistente de voz, con un coste de almacenamiento de unos 5 MB en int8.
- Asistentes de voz con activacion por frase: se configuran varias frases en `keywords.txt` con sufijos `:boost` y `#threshold` para equilibrar falsos positivos y falsos negativos segun el entorno.
- Automatizacion del hogar por voz: deteccion de comandos cortos ("lights on", "stop") en un dispositivo embebido sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad.
- Aplicaciones de accesibilidad: activacion de funciones por voz para usuarios con movilidad reducida, con frases personalizadas y umbrales ajustados a la pronunciacion del usuario.
- Kioscos y terminales interactivos: deteccion de una frase de inicio en un punto de atencion al cliente sin mantener un motor de ASR completo en ejecucion.
- Preprocesado en pipelines de voz: usar el KWS como puerta de entrada que solo activa el reconocedor o el LLM posterior cuando se detecta la palabra clave, ahorrando computo.
- Pruebas de integracion en CI para apps moviles: verificar que la tokenizacion de frases con `bpe.model` y la carga de los tres ONNX int8 funcionan en el emulador antes de publicar el APK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card upstream no incluye metricas de precision, recall ni tasa de falsos positivos para el conjunto de palabras clave, y el espejo no ha reejecutado el test de palabras clave de `test_wavs`; la integridad se verifico unicamente mediante SHA-256 del archivo contra el `checksum.txt` del release.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta pensado para CPU en dispositivos moviles y su tamano int8 es de aproximadamente 5,2 MB en total (encoder 4,8 MB, decoder 0,28 MB, joiner 0,16 MB).
- GPU recomendadas: no aplica; el destino es CPU de telefono o dispositivo embebido mediante ONNX Runtime. En escritorio puede ejecutarse en cualquier CPU.
- Cabe en cualquier GPU de consumo y en practicamente cualquier dispositivo movil; no requiere aceleracion dedicada.
- Opciones de despliegue: sherpa-onnx (clase `KeywordSpotter`), ONNX Runtime; tambien existe la CLI de sherpa-onnx para tokenizar frases (`sherpa-onnx-cli text2token --tokens en/tokens.txt --tokens-type bpe --bpe-model en/bpe.model`).
- Latencia y throughput: no disponibles en la informacion proporcionada; la configuracion de streaming (chunk 16, left context 64) condiciona la latencia de deteccion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ipsilondev/sherpa-onnx-kws-zipformer (este) | 3,3 M | streaming (chunk 16, left 64) | en | Apache 2.0 | Hugging Face, espejo de k2-fsa |
| k2-fsa/sherpa-onnx (upstream) | 3,3 M | streaming | en | Apache 2.0 | GitHub releases (`kws-models`), ModelScope |
| jguerrisi/sherpa-onnx-kws-zipformer-es-3M-2026-08-08 | ~3 M | no disponible | es | Apache 2.0 (declarada) | Hugging Face; calidad y datos no verificados |
| jguerrisi/sherpa-onnx-kws-zipformer-fr-3M-2026-08-08 | ~3 M | no disponible | fr | Apache 2.0 (declarada) | Hugging Face; calidad y datos no verificados |
| ipsilondev/moonshine-attention-ort-es | no disponible | no disponible | es | no disponible | Hugging Face; usado por el autor para espanol en lugar de KWS |

## Limitaciones y advertencias

- Solo soporta ingles; no hay carpeta `es/` y el autor remite a Moonshine ES para espanol.
- Los espejos comunitarios de KWS en espanol y frances no se incluyen porque su calidad y datos de entrenamiento no han sido verificados.
- Los parametros deben ajustarse por palabra clave: el rendimiento varia con la frase, el acento y el ruido ambiente, y no se publican metricas de falsos positivos.
- Riesgo de falsas activaciones y de falsos negativos en entornos ruidosos; los sufijos `:boost` y `#threshold` requieren calibracion manual.
- El modelo no transcribe audio ni comprende lenguaje; solo detecta las frases configuradas.
- El espejo excluye los pesos fp32 y la carpeta `test_wavs/`, por lo que no permite reproducir el test upstream tal cual.
- La licencia del modelo es Apache 2.0, pero GigaSpeech tiene sus propios terminos de acceso y licencias de contenido fuente; el autor no evaluo esos terminos en detalle.
- El archivo original no contiene fichero LICENSE o NOTICE separado; el `LICENSE` del espejo se copia del repositorio de sherpa-onnx.
- No se han publicado benchmarks ni cifras de latencia o throughput en la informacion disponible.

## Enlaces

- Repositorio del espejo: https://huggingface.co/ipsilondev/sherpa-onnx-kws-zipformer
- Modelo base: https://huggingface.co/k2-fsa/sherpa-onnx
- Release upstream (`kws-models`): https://github.com/k2-fsa/sherpa-onnx/releases/download/kws-models/sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01.tar.bz2
- Model card original en ModelScope: https://www.modelscope.cn/pkufool/sherpa-onnx-kws-zipformer-gigaspeech-3.3M-2024-01-01
- Motor de inferencia sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia Apache 2.0 de referencia: https://github.com/k2-fsa/sherpa-onnx/blob/4ef1e51d7f177e426bf5e72243604b1249ec315c/LICENSE
- GigaSpeech (terminos de acceso): https://github.com/SpeechColab/GigaSpeech
- Moonshine ES usado por el autor para espanol: https://huggingface.co/ipsilondev/moonshine-attention-ort-es
- KWS comunitario en espanol (no verificado): https://huggingface.co/jguerrisi/sherpa-onnx-kws-zipformer-es-3M-2026-08-08
- KWS comunitario en frances (no verificado): https://huggingface.co/jguerrisi/sherpa-onnx-kws-zipformer-fr-3M-2026-08-08
