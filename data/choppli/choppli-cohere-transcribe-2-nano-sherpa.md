# choppli/choppli-cohere-transcribe-2-nano-sherpa

## Resumen

Cohere Transcribe 2.0 Nano (sherpa-onnx, int4) es un paquete de inferencia en formato sherpa-onnx del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y Cohere Labs. El modelo base cuenta con 450 millones de parametros, licencia Apache 2.0 y soporte para 14 idiomas. Este repositorio concreto, publicado por el usuario choppli, no modifica los pesos: solo reordena el grafo ONNX para que el decodificador int4 cargue sin fallos en ONNX Runtime 1.28.2, la version que incluyen sherpa-onnx 1.13.x y 2.0.x.

El problema que resuelve es de compatibilidad en tiempo de ejecucion. El export original en formato sherpa provocaba un SIGSEGV al crear la sesion del decodificador en ONNX Runtime 1.28.2, reproducido en macOS arm64 y Android arm64, porque los subgrafos `If` (prefill y step) referenciaban inicializadores `MatMulNBits` int4 del grafo padre. La correccion copia esos inicializadores en cada rama del `If`, lo que incrementa el fichero `decoder.onnx.data` de 99 MB a 297 MB pero mantiene intactos todos los valores de los tensores.

Es relevante para quienes despliegan ASR en dispositivos moviles o entornos embebidos con sherpa-onnx: ofrece un paquete listo para usar con cuantizacion int4, un peso total de aproximadamente 655 MB y un rendimiento medido en un Pixel 6 con RTF de 0,108 sobre una reunion de 4 minutos en japones. La ficha se centra en este paquete concreto, por lo que los datos no documentados en la model card se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder para ASR (export ONNX del modelo Cohere Transcribe 2.0 Nano); no se detalla la variante interna |
| Parametros totales | 450 M (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | audio de aproximadamente 35 s por llamada; audio mas largo requiere segmentacion con VAD |
| Tipos de cuantizacion | int4 en el decodificador (`MatMulNBits`); encoder sin cuantizacion declarada |
| Idiomas soportados | 14 idiomas en el vocabulario del modelo base; este paquete declara `ja` y el idioma es obligatorio en la interfaz sherpa |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder.onnx` + `encoder.onnx.data`, `decoder.onnx` + `decoder.onnx.data`) y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automatico del habla de 450 millones de parametros con arquitectura encoder-decoder. El encoder recibe una representacion mel de forma `[1, 128, T]` y produce las claves y valores de atencion cruzada (`cross_k`/`cross_v`) que consume el decodificador. El decodificador se exporta con la interfaz de sherpa-onnx y contiene dos subgrafos `If` correspondientes a las fases de prefill y step de la decodificacion. El vocabulario tiene 16.384 entradas y cubre los 14 idiomas del modelo.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica de este repositorio es exclusivamente de empaquetado: la copia de los inicializadores int4 en cada rama del `If` evita el fallo de carga en ONNX Runtime 1.28.2 a costa de duplicar los pesos cuantizados del decodificador. La conversion a ONNX y la cuantizacion de 4 bits las realizo el usuario `whisperian`, la republicacion `melser` y el diseno del grafo sherpa-onnx `Sporer`; choppli solo modifica la disposicion del grafo.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas, con japones como idioma declarado en este paquete y seleccion obligatoria mediante el parametro `language`.
- Dos modos de salida: transcripcion limpia con `use_itn=true` y transcripcion literal o verbatim con `use_itn=false`.
- Procesamiento por streaming mediante la API `OfflineRecognizer` de sherpa-onnx, con creacion de flujo, aceptacion de waveform y decodificacion.
- Ejecucion en CPU con multiples hilos (`num_threads`), orientada a dispositivos moviles y embebidos.
- No ofrece deteccion automatica de idioma a traves de esta interfaz.
- No proporciona marcas de tiempo por palabra a traves de la interfaz sherpa.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en japones en dispositivos moviles: el paquete esta medido sobre una reunion real de 4 minutos en un Pixel 6 con RTF 0,108 y CER del 14,9 %, lo que lo hace adecuado para actas automatizadas en el propio telefono sin enviar audio a la nube.
- Subtitulado y notas de voz en apps Android: la integracion con sherpa-onnx permite incorporar ASR offline en una aplicacion movil con un peso total de 655 MB y un pico de memoria de 1,65 GB en audio de 61 minutos.
- Procesamiento por lotes de audio largo: con segmentacion previa mediante VAD, el modelo mantiene RTF 0,137 en una hora de audio sin perdida ni duplicacion en los limites de segmento, lo que sirve para transcribir archivos de entrevistas o clases.
- Asistentes de voz embebidos: la API de streaming por flujos permite alimentar audio de forma incremental y obtener el texto al cerrar el flujo, util para interfaces de dictado en tiempo real.
- Digitalizacion de contenido audiovisual en japones: el modo ITN entrega transcripciones con numeros y formatos normalizados, apropiado para generar subtitulos legibles.
- Investigacion en ASR de bajo coste: al ser Apache 2.0 y ejecutarse en CPU, permite reproducir experimentos de reconocimiento en hardware modesto y comparar el CER frente a Whisper large-v3-turbo en el mismo dispositivo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones del autor en un Pixel 6 (Android, 4 hilos, VAD de hasta 20 s):

| Prueba | Metrica | Resultado |
|---|---|---|
| Reunion real en japones de 4 minutos | RTF | 0,108 |
| Reunion real en japones de 4 minutos | CER frente al acta oficial | 14,9 % |
| Whisper large-v3-turbo (misma prueba) | CER frente al acta oficial | 15,4 % |
| Audio de 61 minutos | RTF | 0,137 |
| Audio de 61 minutos | Pico de PSS | 1,65 GB |
| Audio de 61 minutos | Perdida o duplicacion en limites | ninguna |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: el modelo esta pensado para CPU; no se documenta uso en GPU. El paquete ocupa aproximadamente 655 MB en disco y el pico de memoria medido en Android es de 1,65 GB de PSS para audio de 61 minutos.
- GPU recomendadas: no disponible; el autor solo reporta ejecucion en CPU (Pixel 6, Android arm64 y macOS arm64).
- Cabe en hardware de consumo: si, esta disenado para moviles y equipos de escritorio con CPU; no se especifican modelos de GPU concretos.
- Despliegue: sherpa-onnx 2.0.3 (probado) mediante `OfflineRecognizer.from_cohere_transcribe`; requiere ONNX Runtime 1.28.2, que es la version incluida en sherpa-onnx 1.13.x y 2.0.x. Con ONNX Runtime 1.29 tambien carga el export original.
- Latencia y throughput: RTF 0,108 en una reunion de 4 minutos y RTF 0,137 en 61 minutos, ambos con 4 hilos en un Pixel 6.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Rendimiento medido |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este paquete) | 450 M | ~35 s por llamada, VAD para audio largo | 14 (paquete declara ja) | Apache 2.0 | ONNX int4 | CER 14,9 % en reunion ja; RTF 0,108 en Pixel 6 |
| Whisper large-v3-turbo | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | CER 15,4 % en la misma reunion ja |
| CohereLabs/cohere-transcribe-2.0-nano (original) | 450 M | no disponible | 14 | Apache 2.0 | pesos originales | no disponible |
| Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4 (export previo) | 450 M | ~35 s por llamada | 14 | Apache 2.0 | ONNX int4 | falla con SIGSEGV en ONNX Runtime 1.28.2 |

La unica comparacion cuantitativa disponible es frente a Whisper large-v3-turbo en la prueba de la reunion en japones, donde este paquete obtiene un CER ligeramente inferior (14,9 % frente a 15,4 %). No hay datos suficientes para comparar latencia, memoria o precision en otros idiomas.

## Limitaciones y advertencias

- El audio se limita a unos 35 s por llamada; sin segmentacion previa con VAD el modelo pierde contenido en audios mas largos.
- El idioma es obligatorio en la interfaz sherpa: no hay deteccion automatica, y una eleccion incorrecta degrada la transcripcion.
- No se ofrecen marcas de tiempo por palabra a traves de la interfaz sherpa.
- El paquete solo funciona correctamente con ONNX Runtime 1.28.2; con la version 1.29 debe usarse el export original, ya que este duplica los pesos int4 del decodificador (de 99 MB a 297 MB).
- El repositorio declara solo el idioma `ja`, aunque el vocabulario del modelo base cubre 14 idiomas; no se documenta el rendimiento en el resto.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o vocabulario tecnico: el CER medido del 14,9 % en una reunion real implica un margen de error apreciable para usos que requieran transcripcion literal exacta.
- No se documentan sesgos conocidos del modelo base ni evaluaciones de robustez por acento o dialecto.
- Licencia Apache 2.0: permite uso comercial, pero el autor aclara que el repositorio no esta afiliado ni respaldado por Cohere; conviene revisar `NOTICE.md` y `LICENSE` para la atribucion de los conversores y del modelo original.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/choppli/choppli-cohere-transcribe-2-nano-sherpa
- Modelo original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export sherpa-onnx int4 previo: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Conversion ONNX intermedia: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Conversion ONNX intermedia: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
