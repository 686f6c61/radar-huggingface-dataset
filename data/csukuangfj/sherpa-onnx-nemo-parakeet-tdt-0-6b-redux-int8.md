# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8

## Resumen

sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8 es un paquete de reconocimiento automatico del habla (ASR) listo para produccion, exportado a ONNX por el proyecto sherpa-onnx a partir de los pesos de Moondream Parakeet Redux, una version ternaria (1,58 bits) del modelo NVIDIA parakeet-tdt-0.6b-v3. El modelo resuelve la transcripcion de audio de 16 kHz mono en 25 idiomas europeos, con una arquitectura transducer TDT (Token-and-Duration Transducer) que integra encoder, decoder y joiner en un unico grafo offline.

La relevancia de este paquete esta en su formato: al no existir kernels ternarios en ONNX Runtime, la exportacion decodifica el empaquetado ternario a un grafo denso y lo cuantiza a int8, produciendo un transducer ONNX convencional que se ejecuta en CPU sin dependencias de GPU. El resultado es un paquete de aproximadamente 328 MB comprimido (unos 670 MB descomprimido) con un vocabulario de 8193 tokens, pensado para despliegues en entornos con recursos limitados.

El modelo base conserva la misma arquitectura y tokenizador que parakeet-tdt-0.6b-v3 (unos 600 millones de parametros), pero sustituye los pesos lineales del encoder por valores -1, 0 o +1 con una escala por grupo de 128 columnas. Esta ficha describe la variante int8; el autor publica tambien una version fp32 con mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer transducer TDT (encoder, decoder y joiner) |
| Parametros totales | aproximadamente 0,6 mil millones (heredados de parakeet-tdt-0.6b-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio offline; se recomienda dividir en fragmentos de 15-20 s) |
| Tipos de cuantizacion | int8 (este paquete); fp32 en el paquete hermano |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) con tokens.txt |
| Entrada de audio | 16 kHz mono, float32 |
| Vocabulario | 8193 tokens |
| Tamano del paquete | 327.736.417 bytes comprimido; aproximadamente 670 MB descomprimido |
| Libreria de inferencia | sherpa-onnx (Apache-2.0) |

## Arquitectura y entrenamiento

El modelo es un transducer TDT offline con encoder, decoder y joiner. El encoder procesa la señal acustica y el decoder predice tokens, mientras que el joiner TDT combina ambos estados y decide simultaneamente el token y su duracion, lo que reduce el numero de pasos de decodificacion frente a un transducer convencional. El exportador escribe metadatos con la marca `tdt` en el campo `url`, de modo que sherpa-onnx carga el joiner como TDT y no como transducer simple.

Los pesos originales fueron entrenados por Moondream a partir de la arquitectura y el tokenizador de NVIDIA parakeet-tdt-0.6b-v3, con cuantizacion ternaria en todas las capas lineales y convoluciones pointwise del encoder: cada peso vale -1, 0 o +1 con una escala por grupo de 128 columnas, empaquetado segun la regla `thrush-ternary-v2` documentada en el propio checkpoint. El empaquetado ternario es lo que reduce el checkpoint original a 178 MB. Como ONNX Runtime no dispone de kernels ternarios, la exportacion de sherpa-onnx decodifica ese empaquetado a un grafo denso y aplica cuantizacion int8 dinamica por canal. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto offline en 25 idiomas europeos con un unico modelo.
- Procesamiento de audio de 16 kHz mono en formato float32.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion con la API `OfflineRecognizer.from_transducer` de sherpa-onnx en Python (y en los demas bindings de la libreria).
- Reconocimiento de habla continua con puntuacion y mayusculas segun la salida del modelo base (la evaluacion publicada elimina puntuacion y mayusculas para el calculo de WER).
- No soporta identificacion de idioma: transcribe, pero no informa de que lengua ha escuchado.
- No dispone de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Subtitulado y transcripcion de reuniones: el modelo convierte grabaciones de 16 kHz en texto para actas o subtitulos; conviene dividir el audio en fragmentos de 15-20 s cortados en silencios para evitar degradacion y crecimiento de memoria.
- Atencion al cliente con analitica de llamadas: transcripcion por lotes de conversaciones telefonicas en varios idiomas europeos para alimentar sistemas de analisis de sentimiento o control de calidad, aprovechando que el paquete int8 cabe en servidores modestos.
- Dictado en aplicaciones de escritorio: al ejecutarse en CPU con sherpa-onnx, puede integrarse en herramientas de dictado local sin enviar audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de archivos de audio para construir indices de texto buscables en archivos corporativos o mediatecas multilingues.
- Accesibilidad: generacion de subtitulos en directo o diferidos para videos y eventos, con soporte de 25 idiomas que cubre la mayoria de lenguas oficiales de la UE.
- Investigacion en ASR de bajo coste: el paquete sirve como referencia reproducible para estudiar el impacto de la cuantizacion ternaria e int8 en la precision, comparando con el paquete fp32 y con parakeet-tdt-0.6b-v3.
- Despliegue en dispositivos embebidos o edge: el tamano de descarga reducido (328 MB) y la inferencia en CPU permiten ejecutarlo en equipos sin GPU dedicada, aunque con la penalizacion de precision descrita.

## Benchmarks y rendimiento

Resultados de WER (%) en el split de test de FLEURS, 300 clips deterministas por idioma, sin puntuacion ni mayusculas, medidos por el propio proyecto sherpa-onnx (no comparables directamente con benchmarks publicados por los autores):

| Idioma | Redux int8 (este paquete) | Redux fp32 | v3 int8 | Ultra int8 |
|---|---|---|---|---|
| Ingles | 13,86 | 7,62 | 11,16 | 8,51 |
| Aleman | 11,00 | — | 6,84 | 5,20 |
| Frances | 10,97 | — | 8,69 | 7,48 |
| Espanol | 5,04 | — | 4,55 | 3,81 |
| Maltes | 39,74 | — | 56,41 | 44,74 |
| Griego | 49,46 | — | 46,64 | 45,19 |
| Media de los seis | 21,68 | — | 22,38 | 19,16 |

Redux int8 supera a v3 int8 en maltes por 16,7 puntos y queda por detras en ingles, aleman, frances y griego; la media de los seis idiomas es ligeramente mejor que la de v3 int8. Frente a Ultra int8 pierde en todos los idiomas salvo maltes. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no requeridas; puede ejecutarse en CPU. No se dispone de datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el paquete descomprimido ocupa aproximadamente 670 MB y la inferencia en CPU es viable en portatiles convencionales.
- Opciones de despliegue: sherpa-onnx (Python y otros bindings), con los ficheros ONNX y tokens.txt; tambien puede ejecutarse con ONNX Runtime directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER medio (6 idiomas, FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| Redux int8 (este paquete) | aproximadamente 0,6 B | 25 | 21,68 | CC BY 4.0 | ONNX int8 |
| Redux fp32 | aproximadamente 0,6 B | 25 | no disponible (mejor en ingles: 7,62) | CC BY 4.0 | ONNX fp32 |
| parakeet-tdt-0.6b-v3 int8 | aproximadamente 0,6 B | 25 | 22,38 | CC BY 4.0 | ONNX int8 |
| Ultra int8 | no disponible | no disponible | 19,16 | CC BY 4.0 | ONNX int8 |

La comparativa se limita a las variantes publicadas por el mismo proyecto en la model card. No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion int8 penaliza mas la precision en Redux que en v3 o Ultra: en ingles, Redux mide 7,62 % en fp32 y 13,86 % en int8, frente a 5,33 % y 8,51 % de Ultra. Las escalas por grupo de 128 columnas de los pesos ternarios no se representan bien con un cuantizador dinamico por canal, y la salida del encoder diverge. Usar el paquete fp32 cuando la precision sea prioritaria y el disco lo permita.
- El audio largo debe dividirse en silencios en fragmentos de 15-20 s; decodificar una grabacion completa como un solo clip degrada la calidad y aumenta el consumo de memoria. Esta limitacion se hereda del decoder offline de v3 y no es especifica de Redux.
- El modelo no identifica el idioma: transcribe pero no informa de la lengua detectada.
- Las entradas de muy baja amplitud se ven afectadas por un problema de frontend registrado en k2-fsa/sherpa-onnx#4024; conviene normalizar la ganancia antes de la inferencia.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Moondream y NVIDIA. Ni NVIDIA ni Moondream respaldan este paquete exportado por sherpa-onnx.
- Riesgo de alucinacion en audio ruidoso o con solapamiento de hablantes, comun en modelos ASR; no se han publicado tasas especificas.
- No se dispone de informacion sobre sesgos demograficos o acentuales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux-int8
- Modelo base Moondream Parakeet Redux: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Script de exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/parakeet-tdt-0.6b-redux
- Workflow de publicacion: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-parakeet-tdt-0.6b-v2.yaml
- Incidencia de frontend en audio de baja amplitud: https://github.com/k2-fsa/sherpa-onnx/issues/4024
- Licencia sherpa-onnx (Apache-2.0): https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
