# DimQ1/gigaam-multilingual-v2-onnx

## Resumen

`DimQ1/gigaam-multilingual-v2-onnx` es una conversión a ONNX del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, desarrollado originalmente por SberDevices (GigaAM) y publicado con licencia MIT. El repositorio no reentrena ni modifica los pesos: únicamente cambia el formato y aplica cuantización *weight-only* (INT4 e INT8) para ejecutar el modelo sobre CPU con ONNX Runtime, sin GPU. El modelo base tiene 776 millones de parámetros y cubre 21 idiomas, entre ellos ruso, inglés, español, francés, alemán o portugués.

La pieza más relevante es `int4-v2/`, una build de 503 MB en disco que ejecuta el modelo en su modo de contexto completo sobre una ventana deslizante con contexto izquierdo cacheado (62 filas de 80 ms, unos 5 s), en lugar del modo troceado (*chunked*) de las builds `int4/` e `int8/`. En Common Voice 17 TEST sobre nueve idiomas, `int4-v2` obtiene un WER agregado del 6,62 % frente al 8,47 % de `int4`, con un *real-time factor* de 0,16 sobre CPU. Incluye estimación de marcas temporales por palabra y no necesita detector de pausas externo, lo que simplifica el despliegue en aplicaciones de dictado y transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RNN-T con ZapFormer (arquitectura del modelo base, no disponible en detalle en la model card) |
| Parametros totales | 776 M (modelo base) |
| Parametros activos | No es MoE |
| Longitud de contexto | Ventana de streaming: paso de 0,64 s, contexto derecho de 1,28 s, contexto izquierdo cacheado de unas 5 s (62 filas de 80 ms) |
| Tipos de cuantizacion | INT4 (MatMulNBits, bloque 32, simetrico); INT8 (MatMulNBits, bloque 32, accuracy_level 4); decodificadores y joints en fp32 |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT (pesos derivados de ai-sage/GigaAM-Multilingual-v2, MIT; Silero VAD, MIT) |
| Formato de pesos | ONNX (onnxruntime); `encoder-model.onnx` + `.onnx.data`, `decoder_joint-model.onnx`, `nemo128.onnx`, `vocab.txt`, `config.json` |

| Variante | Encoder | Tamano en disco | Memoria en streaming |
|---|---|---:|---:|
| `int4-v2/` | Contexto completo sobre ventana, MatMulNBits 4 bits | 503 MB | 614 MB privados en clips cortos; 761 MB en una grabacion de una hora |
| `int4/` | MatMulNBits 4 bits, modo troceado | 521 MB | unos 650 MB de *working set* (565 MB privados) |
| `int8/` | MatMulNBits 8 bits, modo troceado | 906 MB | unos 1,2 GB de *working set* (1,1 GB privados) |

## Arquitectura y entrenamiento

El modelo base `ai-sage/GigaAM-Multilingual-v2` sigue la arquitectura RNN-T con encoder ZapFormer descrita en la model card del repositorio convertido. El modelo fue entrenado sin troceado (*chunking*), por lo que opera mejor en modo de contexto completo; la build `int4-v2/` aprovecha ese régimen mediante una ventana deslizante de 0,64 s con 1,28 s de contexto derecho, recodificando los fotogramas posteriores a la frontera comprometida en cada paso y avanzando la frontera solo tras palabras finales. Se cachean las claves, los valores con compuerta y las entradas de convolución de los fotogramas ya comprometidos.

La conversión no incluye entrenamiento: los pesos son los del modelo original cuantizados a 4 y 8 bits con MatMulNBits. El idioma se pasa como entrada explícita del encoder (`language_vector`, 32 posiciones: 0 automático y 21 idiomas, con reparto equitativo cuando se indican varios). Tras una pausa, el contexto se reinicia (`fresh_context_after_pause`), lo que reduce el WER en clips encadenados con silencio del 27,9 % al 10,1 %. La model card no detalla el tamaño del corpus de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de voz en streaming en 21 idiomas, con detección automática de idioma o indicación explícita de uno o varios.
- Estimación de marcas temporales por palabra directamente desde el decodificador (desplazadas 0,18 s); error mediano de inicio de palabra de +1 ms en inglés y +69 ms en ruso sobre grabaciones alineadas.
- Funcionamiento en modo de contexto completo sobre ventana (`int4-v2`) o en modo troceado (`int4`, `int8`).
- Ejecución íntegra en CPU con ONNX Runtime, sin GPU.
- Diseño de "caché explícita" compatible con el layout de exportaciones Parakeet TDT (el reconocedor `ParakeetTdtRecognizer` puede ejecutar la carpeta `int4-v2/`).
- Reinicio de contexto tras pausas, que evita transcripciones espurias después de una frase terminada.
- Compatibilidad con el repositorio VoiceType / SpeechLib (`libraries/SpeechLib/src/SpeechLib.Providers/GigaAm`).

## Casos de uso

- Dictado y voz a texto en escritorio: ejecutar `int4-v2/` en CPU con un consumo de 614 MB permite dictado en tiempo real (RTF 0,16) en portátiles sin GPU, con marcas temporales por palabra para resaltar el texto.
- Transcripción de reuniones y grabaciones largas: el consumo crece a 761 MB privados en una hora de audio, lo que hace viable procesar sesiones completas en memoria modesta.
- Subtitulado y sincronización: las marcas temporales por palabra permiten alinear subtítulos sin un aligner adicional.
- Aplicaciones multilingües en Europa del Este y Asia Central: cobertura de ruso, kazajo, kirguís, uzbeko, tártaro, georgiano, armenio y azerbaiyano en un único modelo, útil para localización de productos.
- Transcripción de contenido en español, francés, alemán, italiano, portugués y neerlandés: WER de 4,4 % a 9,2 % en Common Voice 17 con `int4-v2`, adecuado para actas, podcasts o atención al cliente.
- Integración en aplicaciones .NET: al seguir el layout de Parakeet TDT y estar consumido por SpeechLib, permite añadir ASR a aplicaciones C# sin dependencias de Python.
- Pipelines de voz en tiempo real con VAD: aunque `int4-v2/` no requiere detector de pausas, las builds `int4/` e `int8/` incorporan `silero_vad.onnx` para el filtrado de silencios.

## Benchmarks y rendimiento

Resultados en Common Voice 17 TEST (250 clips por idioma, idioma indicado, `tools/WerEval --streaming`, CPU; "ё" cuenta como "е", sin ajuste sobre estos clips):

| Idioma | `int4` (errores) | `int4-v2` (errores) |
|---|---:|---:|
| en | 13,23 % (298) | 11,50 % (259) |
| ru | 3,77 % (78) | 3,34 % (69) |
| de | 6,45 % (152) | 5,39 % (127) |
| es | 5,40 % (129) | 5,02 % (120) |
| fr | 9,77 % (256) | 9,20 % (241) |
| it | 6,91 % (175) | 5,29 % (134) |
| nl | 15,97 % (342) | 8,31 % (178) |
| pt | 5,52 % (87) | 4,44 % (70) |
| pl | 8,56 % (157) | 6,05 % (111) |
| **agregado 9 idiomas** | **8,47 % (1674)** | **6,62 % (1309)** |

| Otras pruebas | `int4` | `int4-v2` |
|---|---:|---:|
| Ingles, 26 grabaciones de 77 a 90 s | 3,10 % | 2,67 % (p = 0,12) |
| Ruso, 20 grabaciones de 8 a 60 s | 5,56 % | 4,46 % (p = 0,008) |
| Ruido babble a 15 dB, 6 grabaciones con pausas (errores) | 280 | 297 (ru 125 -> 82, en 155 -> 215) |
| Ruido rosa a 12 dB, mismas 6 grabaciones (errores) | 83 | 69 |
| *Real-time factor*, 80 clips cortos | 0,11 | 0,16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible; los datos anteriores son métricas de ASR específicas del repositorio.

## Requisitos de hardware

- Ejecución únicamente en CPU mediante ONNX Runtime; no requiere GPU.
- Memoria: 614 MB privados en clips cortos con `int4-v2/`, 761 MB en una grabación de una hora; 650 MB de *working set* con `int4/`; 1,2 GB con `int8/`.
- Tamano en disco: 503 MB (`int4-v2`), 521 MB (`int4`), 906 MB (`int8`); el repositorio completo ocupa 1,9 GB.
- GPU recomendadas: no aplica; la model card no reporta uso de GPU.
- Despliegue: ONNX Runtime directo; compatible con el layout Parakeet TDT que consume `ParakeetTdtRecognizer`, y con el proveedor `SpeechLib.Providers.GigaAm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,16 con `int4-v2` y 0,11 con `int4` sobre 80 clips cortos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | WER (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DimQ1/gigaam-multilingual-v2-onnx` (`int4-v2`) | 776 M | Ventana de streaming con 5 s de contexto izquierdo cacheado | 6,62 % agregado en 9 idiomas (Common Voice 17 TEST) | MIT | Hugging Face, ONNX para CPU |
| `ai-sage/GigaAM-Multilingual-v2` | 776 M | Modelo original sin cuantizar; contexto completo | No disponible en esta ficha | MIT | Hugging Face |
| Build `int4` del mismo repositorio | 776 M | Modo troceado, 0,64 s por delante | 8,47 % agregado en 9 idiomas | MIT | Incluido en el mismo repositorio |
| Build `int8` del mismo repositorio | 776 M | Modo troceado, 0,64 s por delante | No disponible en la información proporcionada | MIT | Incluido en el mismo repositorio |

## Limitaciones y advertencias

- El punto débil declarado de `int4-v2/` es el ruido de otras voces en segundo plano: en inglés llega a transcribir parte del habla de fondo, mientras que `int4/` permanece más a menudo en silencio.
- En ruido babble a 15 dB el número de errores empeora de 280 a 297 con `int4-v2` respecto a `int4`, aunque mejora en ruso (125 a 82 errores).
- No se han medido telefonía, macOS, micrófono en directo ni los 12 idiomas sin fila en la tabla de benchmarks; el rendimiento en ellos es desconocido.
- El repositorio es una conversión de formato y cuantización, sin reentrenamiento: hereda los sesgos y errores del modelo base.
- Riesgo de alucinación en ASR: la transcripción puede incluir habla o texto no presentes en el audio (especialmente en inglés con voz de fondo).
- Las builds `int4/` e `int8/` existen por compatibilidad con versiones ya publicadas de la aplicación; para nuevos despliegues se recomienda `int4-v2/`.
- Licencia MIT en todo el paquete (pesos GigaAM y Silero VAD), sin restricciones comerciales declaradas, pero conviene conservar los ficheros `LICENSE` incluidos.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta y creado en diciembre de 2026: soporte de la comunidad limitado; el mantenimiento depende del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DimQ1/gigaam-multilingual-v2-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Silero VAD (dependencia de las builds `int4/` e `int8/`): https://github.com/snakers4/silero-vad
- Licencia Silero VAD: https://raw.githubusercontent.com/snakers4/silero-vad/master/LICENSE
