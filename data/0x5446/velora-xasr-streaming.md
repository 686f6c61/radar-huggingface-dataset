# 0x5446/Velora-XASR-Streaming

## Resumen

Velora-XASR-Streaming es un espejo en Hugging Face del modelo X-ASR de la suite `sherpa-onnx` de k2-fsa: un transductor Zipformer en modo streaming con ventana de 480 ms, cuantizado a int8 y entrenado para reconocimiento automatico del habla bilingue chino-ingles (ZH-EN) con puntuacion. El modelo original se distribuye en el proyecto `k2-fsa/sherpa-onnx` bajo licencia Apache-2.0; el repositorio `0x5446/Velora-XASR-Streaming` lo reempaqueta con exportacion ONNX y nombres de archivo individuales para permitir descargas reanudables con verificacion SHA-256 por archivo.

El problema que resuelve es el ASR continuo de baja latencia en entornos con recursos limitados: al operar en modo streaming con 480 ms de ventana, puede emitir hipotesis parciales mientras el audio sigue llegando, lo que lo hace adecuado para subtitulacion en vivo, transcripcion telefónica o dictado en tiempo real. Su formato ONNX e integracion nativa con `sherpa-onnx` permiten desplegarlo en CPU sin depender de frameworks de Python pesados, tanto en servidores como en dispositivos embebidos, movil o escritorio.

Es relevante ahora porque la distribucion oficial en China puede ser lenta o interrumpirse, y este espejo (0,2 GB, creado el 2026-12-26) facilita el acceso reproducible desde cualquier region, incluida China continental via `hf-mirror.com`, con hashes verificables. La ficha, en cualquier caso, debe evaluarse con cautela: el autor no documenta datos de entrenamiento, parametros, idiomas ni benchmarks propios, de modo que las cifras efectivas dependen del artefacto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor Zipformer (encoder streamable + predictor + joint network) en modo streaming con ventana de 480 ms |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana acustica de 480 ms en streaming) |
| Tipos de cuantizacion | Int8 |
| Idiomas soportados | Chino (ZH) e ingles (EN), bilingue segun el nombre upstream `zh-en` |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (compatible con `sherpa-onnx`) |

## Arquitectura y entrenamiento

El modelo es un transductor end-to-end de tipo Zipformer, la arquitectura de encoder propuesta por k2-fsa que sustituye los bloques Transformer clasicos por una pila asimetrica de bloques Zipformer con resoluciones temporales decrecientes y recurrentes acoplados, lo que reduce el coste computacional en secuencias largas. El modo streaming con ventana de 480 ms implica un diseno de atencion limitada y estados recurrentes que permiten emitir resultados parciales sin revisar todo el audio previo; la componente `transducer` agrupa el contador de prediccion y la red conjunta que alinea etiquetas de texto con frames acusticos.

El artefacto publicado es una cuantizacion int8 del modelo original, orientada a inferencia CPU. La model card no documenta numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles de la etapa de puntuacion (punct). Toda la informacion tecnica disponible en el repositorio proviene del nombre del archivo upstream `sherpa-onnx-x-asr-480ms-streaming-zipformer-transducer-zh-en-punct-int8-2026-06-05.tar.bz2` y de las etiquetas del propio repositorio.

## Capacidades

- Reconocimiento automatico del habla en streaming (streaming ASR) con ventana de 480 ms, con emision de hipotesis parciales e incrementales.
- Transcripcion bilingue chino-ingles dentro del mismo flujo de audio.
- Puntuacion (punct) integrada segun declara el nombre upstream.
- Inferencia sobre audio en tiempo real con `sherpa-onnx` en CPU, GPU, movil, escritorio y dispositivos embebidos.
- Ejecucion a traves de ONNX Runtime, sin requerir un entorno de Python completo.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica a un modelo ASR.
- Capacidades de vision o audio generativo: no disponibles; la salida es texto transcrito.

## Casos de uso

- Subtitulacion en tiempo real: el modelo emite hipotesis parciales cada 480 ms, lo que permite mostrar subtitulos de baja latencia en streaming de video, presentaciones o retransmisiones en vivo con habla que mezcle chino e ingles.
- Transcripcion de llamadas y atencion al cliente: al ejecutarse en CPU via ONNX Runtime, se puede desplegar en borde junto al gateway telefonico sin GPU, procesando flujos de audio continuos por chunks y devolviendo textos parciales al CRM.
- Dictado y asistentes de voz en escritorio y movil: `sherpa-onnx` cubre Windows, Linux, macOS, Android e iOS, por lo que el modelo sirve para apps de dictado offline que necesiten funcionar sin red.
- Reconocimiento de comandos y voz en dispositivos embebidos (Raspberry Pi, smart speakers, kioscos): el artefacto int8 de ~0,2 GB permite inferencia en CPU de gama baja con latencia de ventana fija de 480 ms.
- Pipeline de transcripcion para contenidos mixtos ZH-EN: reuniones, webinars y podcasts en los que los hablantes alternan chino e ingles; al ser un modelo bilingue, evita segmentar por idioma o encadenar dos ASR separados.
- Prototipado y evaluacion de ASR: el repositorio espejo con nombres por archivo y SHA-256 facilita scripts de descarga reproducibles para benchmarks comparativos entre modelos Zipformer stream y no-stream.
- Transcripcion en entornos con conectividad restringida a China: el espejo y el acceso via `hf-mirror.com` simplifican el aprovisionamiento de dependencias y pesos en despliegues con red limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto se distribuye en int8 y disenado para inferencia en CPU, donde el consumo de memoria es del orden de cientos de MB (tamano del repo 0,2 GB), aunque la cifra exacta de pico de RSS no esta documentada.
- GPU recomendadas: no disponibles en la informacion. El formato ONNX y `sherpa-onnx` permiten ejecucion en CPU y, segun backend, en GPU a traves de ONNX Runtime, pero no se listan modelos concretos (A100, H100, RTX 4090, etc.) ni resultados de throughput.
- Cabida en GPU de consumo: no se dispone de datos especificos; en CPU es el escenario objetivo declarado y no requiere GPU dedicada.
- Opciones de despliegue: `sherpa-onnx` (C++, Python, C#, Go, Rust, Java/Android, Swift/iOS, Node, etc.) sobre ONNX Runtime. No hay indicacion de soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un transductor ASR de este tipo.
- Latencia y throughput estimados: no disponibles. El diseno streaming implica un horizonte de 480 ms de ventana acustica, pero no hay mediciones de RTF ni WER publicadas en el propio repositorio.

## Comparativa con modelos similares

| Modelo | Arquitectura | Streaming | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| Velora-XASR-Streaming (espejo sherpa-onnx X-ASR) | Zipformer transducer int8 | Si (480 ms) | ZH-EN | ONNX | Apache-2.0 |
| Otros paquetes sherpa-onnx streaming zh-en | Zipformer transducer | Si | ZH-EN | ONNX | Apache-2.0 |
| Whisper (openai/whisper) | Transformer encoder-decoder | No en versiones base; chunked por segmentos | Multilingue | PyTorch/CT2/ONNX | MIT |
| Hugging Face Wav2Vec2 / MMS | Transformer CTC | No streaming nativo | Multilingue | PyTorch | Apache-2.0 / CC-BY-NC |

Nota: no se han publicado cifras comparativas de WER, latencia o parametros en la informacion disponible para este repositorio; las filas de alternativas son descriptivas a nivel arquitectonico y no sustituyen a una comparativa medida.

## Limitaciones y advertencias

- El repositorio es un espejo no oficial de `k2-fsa/sherpa-onnx X-ASR`; el mantenimiento, las correcciones y los cambios de version dependen del upstream, no del autor `0x5446`.
- La model card no documenta parametros, datos de entrenamiento, composicion del corpus, WER ni benchmarks; cualquier evaluacion de calidad requiere medir directamente sobre el audio objetivo.
- El soporte de idiomas se limita a chino e ingles segun el nombre upstream; el campo de idiomas del repo figura como "no disponibles", sin garantia de comportamiento fuera de esas lenguas.
- Al ser streaming con ventana de 480 ms, la precision puede ser inferior a la de modelos no-stream que ven el audio completo; la puntuacion y el reconocimiento bilingue dependen de la cuantizacion int8.
- No se dispone de datos sobre sesgos, manejo de acentos, hablantes no nativos, ruido o habla solapada; no se deben asumir prestaciones en esos escenarios sin validacion.
- Riesgo de alucinacion: en ASR se manifiesta como palabras insertadas o puntuacion espuria en silencios o audio de baja calidad; conviene aplicar umbrales de confianza y logs de revisión.
- La licencia Apache-2.0 permite uso comercial; sin embargo, verifique la procedencia del modelo original (k2-fsa) y la licencia de los datos de entrenamiento del proyecto upstream antes de desplegar.
- Para produccion, fije una version y verifique el SHA-256 de cada archivo; no dependa de descargas sin comprobacion.
- No se ha confirmado el estado de las dependencias de runtime (`sherpa-onnx`) compatibles con esta version del modelo; respete las versiones declaradas por el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-XASR-Streaming
- Proyecto upstream sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Repositorio del espejo: https://github.com/0x5446/velora
- Espejo de Hugging Face para China continental: https://hf-mirror.com
- Archivo upstream citado en la model card: `sherpa-onnx-x-asr-480ms-streaming-zipformer-transducer-zh-en-punct-int8-2026-06-05.tar.bz2`
