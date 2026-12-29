# csukuangfj/sherpa-onnx-tiny-asr-zipformer-en-int8

## Resumen

`sherpa-onnx-tiny-asr-zipformer-en-int8` es una exportación a ONNX con cuantización dinámica INT8 del modelo de reconocimiento automático del habla TinyASR, desarrollado originalmente por Telegram Messenger. El modelo base es un checkpoint multilingüe (inglés, español, italiano y portugués) del que esta variante se centra en el reconocimiento de inglés. La exportación la firma `csukuangfj` dentro del ecosistema sherpa-onnx, el runtime de inferencia de k2-fsa orientado a despliegues ligeros en producción.

La relevancia de esta ficha radica en que muestra un pipeline de conversión completo: pesos FP32 en safetensors del repositorio original, exportación de los tres componentes del modelo (encoder, decoder y joiner) a grafos ONNX y cuantización dinámica posterior con ONNX Runtime para obtener archivos `*.int8.onnx`. El resultado es un paquete de unos 0,1 GB pensado para inferencia en CPU y dispositivos con recursos limitados mediante sherpa-onnx.

Se trata, por tanto, de un modelo de ASR tipo Zipformer, no de un modelo de lenguaje: su tarea es transcribir audio en inglés a texto y su interfaz es la de un sistema de reconocimiento de voz, con licencia GPL-3.0 que condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder-joiner, ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR, no de texto) |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica con ONNX Runtime) |
| Idiomas soportados | ingles (el checkpoint base cubre en, es, it y pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx`, encoder, decoder y joiner) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | TelegramMessenger/TinyASR |
| Pipeline | automatic-speech-recognition |
| Runtime de inferencia | sherpa-onnx (con soporte TinyASR Zipformer) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer, una variante de transformer eficiente para reconocimiento automático del habla que organiza el encoder en varias escalas temporales con bloques de atención y convolución que reducen el coste de cómputo frente a un transformer estándar. La estructura típica de este tipo de ASR incluye un encoder, un decoder y un joiner, que es exactamente lo que el exportador `scripts/tiny_asr/export_onnx.py` de sherpa-onnx genera como tres grafos ONNX independientes.

La exportación parte del checkpoint multilingüe `en-es-it-pt` en formato safetensors del repositorio TelegramMessenger/TinyASR, con digest SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`. Los grafos FP32 se convierten a INT8 mediante cuantización dinámica de ONNX Runtime, y el archivo `tokens.json` del modelo original se transforma en `tokens.txt`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO, dado que se trata de un modelo de ASR y la model card no los detalla.

## Capacidades

- Reconocimiento automático del habla en inglés: transcripción de audio a texto.
- Inferencia sobre audio convertido a PCM de 16 bits, según el ejemplo de la model card con un archivo de Google FLEURS.
- Ejecución mediante ONNX Runtime, lo que permite despliegue en CPU y dispositivos de borde.
- Cuantización INT8 que reduce el tamaño y el coste computacional respecto al checkpoint FP32.
- Compatibilidad con builds de sherpa-onnx que incluyan el soporte TinyASR Zipformer (PR 4641).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio generativo; el modelo es exclusivamente de transcripción.

## Casos de uso

- Transcripción de audio en tiempo casi real en dispositivos de borde: al ser un modelo INT8 de unos 0,1 GB y ejecutarse con sherpa-onnx, puede integrarse en aplicaciones de escritorio o móviles para dictado y notas de voz sin depender de la nube.
- Subtitulado de contenido en inglés: el modelo convierte audio PCM de 16 bits en texto, lo que permite generar subtítulos en pipelines de procesamiento de vídeo.
- Asistentes de voz locales: la baja huella de memoria permite incrustar el reconocedor en asistentes domésticos o aplicaciones de accesibilidad que requieren privacidad y funcionamiento offline.
- Indexación y búsqueda de grabaciones: transcripción por lotes de llamadas, reuniones o podcasts en inglés para alimentar sistemas de búsqueda textual.
- Validación de pipelines de exportación ONNX: el repositorio sirve como referencia reproducible para convertir checkpoints TinyASR a ONNX cuantizado con el script de sherpa-onnx.
- Prototipado de sistemas de atención al cliente con reconocimiento de voz: al ser un modelo pequeño, permite iterar rápidamente en entornos de desarrollo con CPU antes de escalar a modelos mayores.
- Evaluación comparativa de cuantización: el par FP32/INT8 permite medir la degradación de precisión introducida por la cuantización dinámica en tareas de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB en INT8, por lo que la huella en memoria es muy reducida y cabe holgadamente en CPU y en GPUs de gama baja.
- GPU recomendadas: no se especifican; al ejecutarse con ONNX Runtime y sherpa-onnx, el despliegue típico es en CPU, aunque puede acelerarse con GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: sí, con gran margen, dado el tamaño del paquete (0,1 GB); no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: sherpa-onnx (runtime nativo con soporte TinyASR Zipformer), ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de ASR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zipformer-en-int8 | ASR Zipformer ONNX INT8 | 0,1 GB (repo) | en | GPL-3.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint base) | ASR Zipformer FP32 | no disponible | en, es, it, pt | según repositorio base | Hugging Face |
| Whisper (variantes small/base) | ASR transformer | no disponible en esta ficha | multilingüe | MIT (según versión) | Hugging Face / OpenAI |

La comparativa se limita a estos datos porque la información proporcionada no incluye métricas de precisión ni detalles de otros modelos de ASR. El checkpoint base de TinyASR cubre cuatro idiomas frente al inglés único de esta exportación, y Whisper es la alternativa de referencia en ASR multilingüe, aunque con una licencia y un ecosistema de despliegue distintos.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft que pueden afectar a la distribución de productos comerciales que incorporen el modelo; conviene revisar el LICENSE del repositorio y el del modelo base.
- Solo inglés: aunque el checkpoint original cubre en, es, it y pt, esta exportación está orientada al inglés y no se documenta el rendimiento en otros idiomas.
- Riesgo de errores de transcripción y alucinación en audio con ruido, acentos marcados o vocabulario técnico; no se publican métricas de WER que permitan cuantificarlo.
- Dependencia de una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores del runtime no podrán cargar el modelo.
- La cuantización dinámica INT8 puede degradar la precisión respecto al checkpoint FP32 original; no se documenta la magnitud de esa degradación.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación ética del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-en-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Soporte TinyASR Zipformer en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/en_us/audio/test.tar.gz
