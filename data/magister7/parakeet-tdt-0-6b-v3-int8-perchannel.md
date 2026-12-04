# Magister7/parakeet-tdt-0.6b-v3-int8-perchannel

## Resumen

Parakeet-TDT 0.6B v3 int8 per-channel es una exportación cuantizada del modelo de reconocimiento automático del habla (ASR) multilingüe de NVIDIA, Parakeet-TDT 0.6B v3, preparada por el proyecto WhoSpoke (publicada bajo el identificador Magister7) para su uso con la librería sherpa-onnx. El modelo original cubre 25 lenguas europeas y emplea una arquitectura transducer TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parámetros. Esta versión concreta no reentrena ni modifica la arquitectura: solo recuantiza el codificador en formato ONNX int8 con escala por canal de salida, manteniendo el decodificador, el joiner y el vocabulario idénticos byte a byte a la exportación int8 oficial de sherpa-onnx.

El problema que resuelve es práctico: la exportación int8 per-tensor de sherpa-onnx degrada notablemente la precisión del ASR en comparación con fp32, mientras que fp32 ocupa 2,55 GB y consume más memoria. Esta variante per-channel conserva una precisión prácticamente idéntica a fp32 (según las mediciones del autor) con un tamaño de descarga de 900 MB y un pico de memoria de trabajo de 1,83 GB, lo que la hace viable para transcripción en dispositivo (on-device) en CPU, incluso en portátiles y equipos de sobremesa sin GPU dedicada.

Es relevante ahora porque permite desplegar ASR multilingüe de calidad cercana a fp32 en entornos Windows/Linux con CPU y sin dependencia de la nube, un escenario habitual en transcripción de reuniones, subtitulado y pipelines de audio en producción. El modelo base está bajo licencia CC-BY-4.0, lo que facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer TDT (Token-and-Duration Transducer) de NeMo, exportado a ONNX |
| Parametros totales | Aproximadamente 0,6 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s por segmento (corte en puntos de silencio) |
| Tipos de cuantizacion | int8 dinamica per-channel en el codificador (QUInt8, solo MatMul); decodificador y joiner int8 de sherpa-onnx |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (25 lenguas europeas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA entrenado con NeMo, una variante de transducer que predice conjuntamente tokens y duraciones, lo que reduce el número de pasos de decodificación frente a un transducer convencional. Consta de tres componentes: codificador (encoder), decodificador de predicción (decoder) y joiner. Esta exportación mantiene esa estructura en formato ONNX para sherpa-onnx.

El proceso de cuantización lo realizó el proyecto WhoSpoke a partir de la exportación fp32 de sherpa-onnx (revisión `5fcc0122fe87e8365e339e467af90c67b746218f`). Se aplicó cuantización dinámica de ONNX Runtime 1.32.0 sobre el codificador, con `per_channel=True`, `weight_type=QuantType.QUInt8`, `op_types_to_quantize=["MatMul"]` y `extra_options={"MatMulConstBOnly": True}`. Las activaciones se cuantizan en tiempo de ejecución (dinámica) y las convoluciones permanecen en fp32. La receta es determinista: dos ejecuciones desde descargas limpias produjeron archivos idénticos byte a byte (SHA-256 verificables). El autor documenta que el uso de `QuantType.QInt8` con los mismos ajustes produce salidas corruptas en CPUs x64 con AVX-512 sin VNNI (observado en un Intel Xeon W-2145), probablemente por saturación de las sumas intermedias de 16 bits en la multiplicación matricial u8s8 de ONNX Runtime; de ahí el uso de pesos sin signo (QUInt8).

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 25 lenguas europeas, incluidas eslavas, bálticas, nórdicas, románicas y germánicas.
- Transcripción de audio en ventanas de hasta 30 s cortadas en puntos de silencio, adecuada para reuniones y audio de larga duración segmentado.
- Decodificación greedy mediante transducer TDT en sherpa-onnx (API C, Python, etc.).
- Ejecución en CPU sin GPU, con proveedor `cpu` de ONNX Runtime.
- Compatibilidad drop-in con la exportación int8 oficial de sherpa-onnx: mismos nombres de archivo, entradas, salidas y metadatos.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en dispositivo: el modelo procesa pistas de audio de hasta 30 s por segmento con un factor de tiempo real de 0,085-0,123 en CPU, lo que permite transcribir una reunión de 18 minutos en pocos minutos sin enviar audio a la nube. Es el caso de uso original del proyecto WhoSpoke.
- Subtitulado y generación de actas: al cubrir 25 lenguas europeas y mantener buena precisión en audio conversacional, sirve para producir transcripciones base que luego se revisan o se traducen.
- Pipelines de audio en producción sin GPU: con 900 MB de descarga y 1,83 GB de pico de memoria de trabajo, se puede desplegar en servidores modestos o contenedores con CPU, integrándose en flujos de ingesta de audio.
- Aplicaciones de escritorio Windows: el autor lo probó con sherpa-onnx 2.0.3 y ONNX Runtime 1.28.2 en CPU, un entorno típico para herramientas de dictado o notas locales.
- Dictado y asistentes de voz: la baja latencia (factor de tiempo real inferior a 0,15) permite transcripción casi en tiempo real de micrófono tras cancelación de eco.
- Investigación en ASR multilingüe: al ser una variante cuantizada determinista y reproducible, sirve para comparar el impacto de la cuantización per-channel frente a per-tensor y fp32 en condiciones controladas.

## Benchmarks y rendimiento

El autor publica mediciones sobre una reunión real de 18 minutos en ucraniano y ruso (dos pistas: micrófono tras cancelación de eco y audio de los demás participantes), con sherpa-onnx 2.0.3 y ONNX Runtime 1.28.2 en CPU, ventanas de hasta 30 s. La referencia es una transcripción en la nube de la misma reunión. "Bag" es la proporción de palabras de la referencia encontradas en la salida; "aligned", la proporción coincidente en orden; "precision", la proporción de palabras de la salida presentes en la referencia.

| Codificador | Pista de micrófono: bag / aligned / precision | Pista de los demás: bag / aligned / precision |
|---|---|---|
| sherpa-onnx int8 (per-tensor) | 39,3% / 37,5% / 75,1% | 63,4% / 59,6% / 82,1% |
| sherpa-onnx fp32 | 61,4% / 60,0% / 87,3% | 75,6% / 73,3% / 87,7% |
| Este modelo (int8 per-channel) | 63,0% / 61,1% / 85,3% | 75,5% / 73,2% / 87,6% |

Coste en un Intel Xeon W-2145 (8 núcleos, AVX-512 sin VNNI), 2 hilos, cada pista ejecutada por separado:

| Codificador | Descarga | Carga | Factor de tiempo real (mic / demás) | Memoria comprometida pico | Working set pico |
|---|---|---|---|---|---|
| sherpa-onnx int8 | 671 MB | 4,1-4,3 s | 0,098 / 0,147 | 1,86 GB | 1,54 GB |
| sherpa-onnx fp32 | 2,55 GB | 5,6 s en caliente, 13,7 s en frío | 0,107 / 0,135 | 3,43 GB | 3,40 GB |
| Este modelo | 900 MB | 3,7-4,6 s | 0,085 / 0,123 | 2,09 GB | 1,83 GB |

El autor advierte que son cifras de una sola reunión en una sola máquina, no un benchmark. Además, el codificador int8 per-tensor de sherpa-onnx introdujo muchas más palabras en inglés: 57 palabras en alfabeto latino en la pista de micrófono, frente a 18 con este codificador y 12 con fp32.

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, Common Voice, FLEURS, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el modelo está pensado para ejecución en CPU con ONNX Runtime.
- Memoria de trabajo estimada: pico de working set de 1,83 GB y pico de memoria comprometida de 2,09 GB en la prueba del autor.
- GPU recomendadas: no se documentan; el autor lo probó exclusivamente en CPU. Cabe en cualquier GPU consumer si se usa un proveedor CUDA de ONNX Runtime, pero no hay datos publicados.
- CPU: funciona en x64 con AVX-512 sin VNNI (probado en Intel Xeon W-2145); se recomienda evitar pesos QInt8 en esas CPUs por el problema de saturación documentado.
- Opciones de despliegue: sherpa-onnx (API C, Python, etc.) con ONNX Runtime; compatible drop-in con la exportación int8 oficial de sherpa-onnx.
- Latencia y throughput: factor de tiempo real de 0,085 (pista de micrófono) y 0,123 (pista de los demás) con 2 hilos en el Xeon W-2145; carga del modelo en 3,7-4,6 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Parakeet-TDT 0.6B v3 int8 per-channel) | ~0,6 B | ventanas de hasta 30 s | 25 europeas | CC-BY-4.0 | ONNX (sherpa-onnx) | Precisión cercana a fp32, 900 MB |
| nvidia/parakeet-tdt-0.6b-v3 (fp32) | ~0,6 B | ventanas de hasta 30 s | 25 europeas | CC-BY-4.0 | NeMo / ONNX fp32 | Referencia de precisión, 2,55 GB |
| csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8 | ~0,6 B | ventanas de hasta 30 s | 25 europeas | CC-BY-4.0 | ONNX int8 per-tensor | 671 MB, precisión notablemente inferior en la prueba del autor |
| Whisper large-v3 (referencia cualitativa) | ~1,55 B | 30 s | multilingüe amplio | MIT | múltiples | No comparado en la información disponible |

## Limitaciones y advertencias

- Las mediciones de precisión y rendimiento provienen de una única reunión en ucraniano y ruso en una sola máquina; no constituyen un benchmark representativo.
- La cuantización per-channel se aplicó solo al codificador; el decodificador y el joiner son los int8 per-tensor de sherpa-onnx, sin cambios.
- El uso de pesos QInt8 con la misma receta produce salidas corruptas en CPUs x64 con AVX-512 sin VNNI; hay que usar la variante QUInt8 publicada.
- El modelo está orientado a CPU y a sherpa-onnx; no se documenta soporte para otros runtimes ni para GPU.
- Riesgo de alucinación y de inserciones en otro idioma: el autor observó que el codificador int8 per-tensor generaba muchas más palabras en inglés; aunque esta variante lo reduce, persiste cierto riesgo en audio ruidoso o con cambio de idioma.
- Cobertura limitada a 25 lenguas europeas; no se documentan otras lenguas ni capacidades multimodales.
- Licencia CC-BY-4.0: permite uso comercial con atribución a NVIDIA (modelo base) y al proyecto WhoSpoke (cuantización); hay que conservar los avisos de atribución.
- El repositorio tiene pocas descargas (21) y ningún like en el momento de la consulta; conviene validar la calidad en el dominio propio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Magister7/parakeet-tdt-0.6b-v3-int8-perchannel
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación int8 oficial de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Exportación fp32 de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
