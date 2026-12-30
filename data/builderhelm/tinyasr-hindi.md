# BuilderHelm/TinyASR-Hindi

## Resumen

TinyASR-Hindi es una variante multilingue del reconocedor de voz TinyASR de Telegram, publicada por BuilderHelm como copia sin modificar para su aplicacion de dictado ZenVoice (macOS). El modelo transcribe audio en hindi, marati y urdu y funciona de forma completamente offline sobre CPU, sin GPU y sin conexion a red, con una huella en disco de 45 MB repartida entre el reconocedor cuantizado en INT4 y el detector de voz Silero VAD.

Su relevancia radica en la combinacion de tamano minimo, licencia permisiva (Apache 2.0) y ejecucion en CPU con latencia de decenas de milisegundos, lo que lo hace apto para dictado en escritorio, integracion en aplicaciones nativas y despliegue en dispositivos con recursos muy limitados. El recognizer se distribuye como fichero descomprimido (`.tzf`) para que las aplicaciones puedan verificarlo y cargarlo directamente, junto con el VAD en formato ONNX.

La model card solo reporta mediciones de precision para hindi con busqueda greedy (beam 1); no hay datos publicados para marati ni urdu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reconocedor ASR; empaquetado con Silero VAD v6.3 como detector de voz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 |
| Idiomas soportados | Hindi (hi-Deva, hi), marati (mr-Deva, mr), urdu (ur) |
| Licencia | Apache 2.0 (TinyASR); Silero VAD bajo MIT |
| Formato de pesos | `.tzf` (42.916.681 bytes) y `silero_vad.onnx` (2.204.103 bytes); sumas SHA256 en `SHA256SUMS` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del recognizer: la model card no describe capas, tipo de red (transformer, Conformer, etc.), numero de parametros ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). El modelo base es `TelegramMessenger/TinyASR`, y esta publicacion es una copia sin modificar cuantizada a INT4 que se distribuye como fichero descomprimido para verificacion en el cliente.

El pipeline combina el recognizer con Silero VAD v6.3, que segmenta la voz antes de la transcripcion. El uso previsto es mediante la libreria C `tinyasr` (version 10, repositorio `dkaraush/tinyasr`). Un detalle practico relevante es que el codigo de idioma controla el alfabeto de salida: `hi-Deva` fuerza todo el hindi a devanagari, mientras que `hi` permite palabras en ingles en alfabeto latino; el mismo esquema se aplica a `mr-Deva`/`mr` para marati, y `ur` para urdu. El modelo escribe los numeros como digitos.

## Capacidades

- Transcripcion de voz a texto (ASR) en hindi, marati y urdu.
- Inferencia completamente offline sobre CPU, sin GPU ni acceso a red.
- Seleccion de alfabeto de salida mediante codigo de idioma (`hi-Deva` frente a `hi`, `mr-Deva` frente a `mr`, `ur`).
- Deteccion de actividad de voz (VAD) integrada mediante Silero VAD v6.3 para localizar los segmentos de habla.
- Escritura de numeros como digitos.
- Salida con busqueda greedy (beam 1) o con beam configurable en la libreria (por defecto, 4).
- No se documentan capacidades de tool calling, agentes, vision, audio bidireccional ni traduccion.

## Casos de uso

- Dictado en escritorio (macOS): ZenVoice integra el modelo y el VAD para transcribir voz en hindi, marati o urdu sin enviar audio a la nube; el tamano de 45 MB y la ejecucion en CPU lo permiten dentro de una aplicacion nativa sin dependencias externas.
- Aplicaciones moviles o de escritorio con requisitos de privacidad: al no requerir red, el audio permanece en el dispositivo; encaja en escenarios regulados donde no se admite salida de datos.
- Transcripcion por lotes de grabaciones en servidores sin GPU: los ficheros se procesan por CPU con throughput medido de 185 veces tiempo real en un Apple M5 con cuatro nucleos, lo que permite procesar horas de audio en minutos.
- Subtitulado y actas de reuniones: el VAD segmenta la voz y el recognizer transcribe cada segmento; la latencia mediana de 51 ms en clips de 4 a 8 segundos encaja en flujos casi en tiempo real.
- Asistentes de voz y comandos hablados en hindi o marati: la ejecucion en CPU y la baja latencia permiten alimentar un modulo de intenciones o un motor de comandos sin latencia de red.
- Linea base de evaluacion y prototipado multilingue para investigacion: al estar publicado en Apache 2.0 con checksums y ficheros descomprimidos, sirve como referencia reproducible en hindi, marati y urdu.
- Integracion en aplicaciones C/C++: la libreria `tinyasr` expone una API C (`tinyasr_load_file`, `tinyasr_file_new`) facil de incrustar en software nativo.

## Benchmarks y rendimiento

Precision medida en hindi con `hi-Deva` y busqueda greedy (beam 1); tasas de error por palabra (WER), menor es mejor. Las variantes de escritura con nukta o chandrabindu se cuentan como la misma palabra.

| Conjunto | Clips | WER |
|---|---:|---:|
| Lectura en voz alta, limpia (FLEURS test) | 418 | 9,3 % |
| Lectura en voz alta con ruido (Vividh Tier D, muestra aleatoria) | 188 | 10,1 % |
| Habla casual, crowdsourced (Vividh Tier C, muestra aleatoria) | 256 | 16,3 % |

Notas de la model card: el modelo escribe numeros como digitos y las referencias los escriben con letras; las dos ultimas filas excluyen los clips en los que un modelo comparado escribio un digito.

Velocidad medida con el motor de ZenVoice en un Mac con M5 y cuatro nucleos de CPU:

| Metrica | Valor |
|---|---|
| Tiempo mediano, clips de 4 a 8 segundos | 51 ms |
| Grabaciones de ~1 minuto | 185 veces tiempo real |

No se han medido otros chips ni se han publicado resultados de MMLU, GSM8K u otros benchmarks generales.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para ejecucion en CPU. La huella en disco es de 45 MB (42,9 MB de recognizer INT4 + 2,2 MB de Silero VAD ONNX).
- Memoria RAM: no se indica un minimo en la model card; por el tamano de los ficheros, el requisito sera reducido, aunque no hay cifra oficial.
- GPU recomendadas: ninguna; no se documenta soporte GPU en la informacion disponible.
- GPU de consumo: irrelevante, el modelo no necesita GPU.
- Despliegue: libreria C `tinyasr` (version 10) desde `github.com/dkaraush/tinyasr`; el VAD se carga como `silero_vad.onnx`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51 ms de mediana en clips de 4 a 8 segundos y 185 veces tiempo real en grabaciones de un minuto, ambos en Apple M5 con cuatro nucleos de CPU. No hay mediciones en otras plataformas.

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-Hindi (este) | ASR en CPU, INT4, 45 MB con VAD | hi, mr, ur | INT4, `.tzf` + ONNX | Apache 2.0 (VAD MIT) | Hugging Face, repo propio |
| TelegramMessenger/TinyASR | Modelo base del que deriva esta variante | no disponible | no disponible | Apache 2.0 (segun la ficha) | Hugging Face |
| Whisper (variantes pequenas) | ASR basado en transformer | Multilingue | float16 / INT8 en GGUF u ONNX | MIT | Amplia |
| Silero VAD v6.3 | Detector de voz (complementario, no ASR) | N/A | ONNX | MIT | Amplia |

La comparativa cuantitativa frente a Whisper u otros ASR no esta disponible: la model card solo reporta WER para este modelo en hindi y no incluye cifras de los modelos comparados. No hay datos para marati ni urdu.

## Limitaciones y advertencias

- Solo se ha evaluado hindi; no hay mediciones de precision para marati ni urdu.
- El habla casual rinde bastante peor que la lectura: WER del 16,3 % frente al 9,3 % en FLEURS limpio.
- Con el ancho de haz por defecto de la libreria (4), 9 de 918 clips devolvieron salida vacia; con ancho de haz 1 no ocurrio.
- En clips sin voz con zumbido fuerte, se generaron algunas palabras inventadas en 2 de 16 clips solo de ruido.
- Los numeros se emiten como digitos, lo que puede discrepir con referencias que los escriben con letras; conviene normalizar en la evaluacion.
- La salida depende del codigo de idioma elegido: usar `hi` en lugar de `hi-Deva` permite palabras en alfabeto latino, lo que afecta a formato y comparabilidad.
- El modelo se distribuye como copia sin modificar para ZenVoice; BuilderHelm no tiene afiliacion con Telegram ni con Silero.
- Licencia permisiva Apache 2.0 y MIT para el VAD, sin restricciones comerciales conocidas segun la model card; no obstante, la procedencia exacta figura en `NOTICE.md` y conviene revisarla antes de redistribuir.
- No hay datos sobre sesgos linguisticos, dialectos o calidad en dominios tecnicos.
- Recomendaciones: validar en los idiomas y condiciones reales de uso (ruido, habla informal) antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/TinyASR-Hindi
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Zona de BuilderHelm en Hugging Face: https://huggingface.co/BuilderHelm
- Web de ZenVoice: https://getzenvoice.com
- Repositorio de la libreria tinyasr: https://github.com/dkaraush/tinyasr
- Dataset Vividh (hindi): https://huggingface.co/datasets/adalat-ai/vividh-test-hindi
- Ficheros referenciados en el repo: `LICENSE`, `LICENSE-SILERO-VAD.txt`, `NOTICE.md`, `SHA256SUMS`
