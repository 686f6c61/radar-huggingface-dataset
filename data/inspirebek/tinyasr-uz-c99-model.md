# inspirebek/tinyasr-uz-c99-model

## Resumen

TinyASR UZ C99 es un sistema de reconocimiento automatico del habla (ASR) para uzbeko, empaquetado como un unico binario estatico en C99 sin dependencias externas. Lo desarrolla el usuario inspirebek a partir del proyecto upstream TinyASR de dkaraush (Rust), y esta disenado especificamente para ejecutarse en CPUs de gama baja, incluyendo telefonos economicos como el Snapdragon 665, sin GPU ni conexion a la nube.

El modelo subyacente es un Zipformer2 con decodificador TDT (Token-and-Duration Transducer) e hibrido LSTM, con 64,1 millones de parametros y un vocabulario compartido de 4128 tokens. Los pesos ocupan 39,2 MB en su version original y 36,4 MB en la variante cuantizada a int4 (q4g16). Soporta cuatro variantes linguisticas con un solo archivo: uzbeko en alfabeto latino, uzbeko en cirilico, uzbeko mixto con rusismos e ingles.

Su relevancia actual reside en la eficiencia: alcanza un WER de 0,0995 en FLEURS uzbeko (862 clips), practicamente identico al motor de referencia en Rust (0,1001), pero con un 42% menos de tiempo de proceso en audio de una hora y un consumo de RAM de carga de aproximadamente 7 MB. Esto lo hace adecuado para centros de llamadas y servidores pequenos donde el coste por nucleo de CPU es el factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 con decodificador TDT e hibrido LSTM |
| Parametros totales | 64,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos con VAD) |
| Tipos de cuantizacion | int4 group-16 (variante q4g16), pesos originales sin cuantizar |
| Idiomas soportados | uzbeko latino (uz-Latn), uzbeko cirilico (uz-Cyrl), uzbeko mixto con ruso (uz-Latin-Russian), ingles (en) |
| Licencia | GPL-3.0 |
| Formato de pesos | .tzf (formato propio del motor TinyASR); VAD en ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2, una evolucion del transformer con atencion eficiente orientada a ASR, combinada con un decodificador TDT (Token-and-Duration Transducer) que predice conjuntamente tokens y duraciones, lo que permite emision de timestamps a nivel de palabra. Incluye un componente hibrido LSTM en el decodificador y un vocabulario compartido de 4128 tokens entre las cuatro variantes linguisticas.

Los pesos son los originales del proyecto TinyASR upstream (dkaraush/tinyasr), distribuidos bajo GPL-3.0-or-later. El trabajo de este repositorio consiste en un motor de inferencia C99 traducido desde la implementacion de referencia en Rust, con paridad estricta de calidad como criterio de aceptacion. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo etapas de RLHF o ajuste fino especifico. La cuantizacion q4g16 re-cuantiza los tensores grandes a int4 con grupos de 16, con calidad estadisticamente identica segun el autor.

## Capacidades

- Transcripcion de voz a texto en uzbeko (latino y cirilico) e ingles con un unico archivo de pesos.
- Manejo de habla mixta uzbeko-ruso, habitual en contextos reales de Asia Central.
- Emision de timestamps a nivel de palabra mediante el decodificador TDT (flag `--words`).
- Deteccion de actividad de voz integrada mediante Silero VAD (ONNX, 2,1 MB) para segmentacion consciente de silencios.
- Decodificacion con beam search configurable (por ejemplo, beam 4).
- Ejecucion completamente offline, sin dependencias de red ni servicios externos.
- Inferencia en CPU con kernels enteros agrupados y rutas optimizadas NEON/AVX2.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Centros de llamadas en uzbeko: el motor transcribe audio de forma offline con RTF 0,070 en CPU economica, permitiendo multiples streams por servidor sin coste de GPU ni de nube, y manteniendo las grabaciones dentro de la infraestructura propia.
- Subtitulado y transcripcion de reuniones: gracias a la emision de timestamps por palabra y al VAD de Silero, se pueden generar subtitulos sincronizados a partir de grabaciones largas segmentadas automaticamente.
- Asistentes de voz embebidos en dispositivos de gama baja: con aproximadamente 7 MB de RAM de carga y un binario estatico C99, cabe en telefonos economicos y dispositivos IoT sin sistema de dependencias complejo.
- Digitalizacion de archivos de audio historicos en uzbeko cirilico: el soporte de uz-Cyrl permite transcribir material antiguo grabado antes de la reforma ortografica.
- Procesamiento por lotes en servidores pequenos: el rendimiento de una hora de audio en aproximadamente dos minutos (Apple M5) y de 237,8 s en 16,7 s en Snapdragon 665 permite ingerir volumenes moderados con hardware modesto.
- Transcripcion de contenido bilingue uzbeko-ruso: el modo uz-Latin-Russian cubre conversaciones reales donde se mezclan ambos idiomas, frecuente en entornos laborales y comerciales de la region.
- Pipeline de analitica de voz: al ser offline y de bajo consumo, se puede integrar en sistemas de mineria de audio para clasificacion, busqueda o resumen posterior.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER FLEURS uzbeko (862 clips, 15.742 palabras), pesos stock | 0,0995 |
| WER FLEURS uzbeko, pesos q4g16 | 0,0999 |
| WER FLEURS uzbeko, referencia Rust (oracle) | 0,1001 |
| RTF en Snapdragon 665 (237,8 s de audio en 16,7 s) | 0,070 |
| Audio de 1 hora en Apple M5 (hilos por defecto) | 119,6 s (frente a 205,9 s del motor Rust) |
| Archivo de 10 min, un hilo, beam 4 | ~26 s (frente a ~35 s del motor Rust) |
| RAM de carga | ~7 MB |
| Clip dorado frente a referencia | 15/15 palabras y timestamps identicos |

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU.
- RAM: aproximadamente 7 MB para la carga del modelo; el consumo total depende del buffer de audio.
- GPU: no necesaria. No se documenta soporte GPU.
- CPU: funciona en Snapdragon 665 (telefono economico) con RTF 0,070; se beneficia de NEON (ARM) y AVX2 (x86).
- Cabe en cualquier CPU consumer actual; no requiere GPU dedicada.
- Despliegue: binario estatico C99 compilado con `make build/transcribe`; requiere los archivos `uz.tzf` (o `uz_q4g16.tzf`) y `silero_vad.onnx`.
- Latencia y throughput: 1 hora de audio en 119,6 s en Apple M5 con hilos por defecto; 10 minutos en ~26 s con un solo hilo y beam 4.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER FLEURS uzbeko | Licencia | Despliegue |
|---|---|---|---|---|---|
| TinyASR UZ C99 (este) | 64,1 M | uz-Latn, uz-Cyrl, uz mixto, en | 0,0995 | GPL-3.0 | Binario C99 estatico, CPU |
| TinyASR original (Rust) | 64,1 M | uz-Latn, uz-Cyrl, uz mixto, en | 0,1001 | GPL-3.0-or-later | Motor Rust |
| Whisper (variantes pequenas) | no disponible en la informacion | multilingue | no disponible | MIT | Python/PyTorch, GPU recomendada |
| Wav2Vec2 / MMS uzbeko | no disponible en la informacion | multilingue | no disponible | variable | PyTorch, GPU recomendada |

No se dispone de datos comparativos de WER frente a Whisper o MMS en uzbeko en la informacion proporcionada; la comparacion directa disponible es con el motor TinyASR de referencia en Rust, sobre el que este port mejora ligeramente en WER y reduce un 42% el tiempo en audio de una hora.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial es posible, pero obliga a distribuir el codigo fuente derivado bajo la misma licencia; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Solo cubre uzbeko (latino y cirilico), uzbeko mixto con ruso e ingles; no es un modelo multilingue general.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre un dataset no detallado, puede presentar peor rendimiento en acentos regionales, ruido de fondo severo o habla espontanea informal.
- Riesgo de alucinacion inherente a los modelos ASR: puede generar texto plausible en segmentos con ruido o silencio; el uso de VAD mitiga parcialmente este problema.
- No hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones fuera de FLEURS uzbeko, por lo que la generalizacion a dominios especificos (medico, legal, tecnico) no esta validada.
- El formato de pesos .tzf es propio del motor TinyASR; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en stacks estandar de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un proyecto reciente sin validacion comunitaria amplia.
- El motor C99 es una traduccion del Rust original; aunque el autor declara paridad estricta, no hay auditoria independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inspirebek/tinyasr-uz-c99-model
- Repositorio del motor C99: https://huggingface.co/inspirebek/tinyasr-uz-c99
- Proyecto upstream TinyASR (Rust): https://github.com/dkaraush/tinyasr
- Silero VAD: https://github.com/snakers4/silero-vad
