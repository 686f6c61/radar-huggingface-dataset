# marcosremar2/parakeet-ultra-onnx

## Resumen

parakeet-ultra-onnx es una exportación ONNX cuantizada a int8 del modelo de reconocimiento automático del habla parakeet-tdt-0.6b-v3-ultra, un fine-tune de NVIDIA Parakeet-TDT-0.6B-v3 publicado por moondream. La conversión la mantiene el usuario marcosremar2 y está pensada para la app de escritorio ucast.me, que transcribe en local en equipos poco potentes. Resuelve el problema de ejecutar ASR multilingüe con calidad de servidor en CPU doméstica, sin GPU ni conexión de red.

Se distribuye en dos variantes: una con el encoder en int8 (840 MB) y otra en `q8/` con las convoluciones pointwise también en 8 bits (614 MB repartidos entre dos ficheros). Ambas comparten decoder_joint en int8 y un vocabulario de 8193 tokens. El modelo cubre 25 idiomas europeos y se enmarca en la familia Conformer-TDT de NVIDIA (arquitectura híbrida convolucional + atención con predicción conjunta transducer).

La relevancia actual es práctica: con ONNX Runtime 1.22 en CPU sin VNNI, procesa clips de 10,8 s en unos 894 ms mediana con 4 núcleos y consume entre 1,45 y 1,50 GB de RAM, con un WER de 4,46 % en inglés, 4,73 % en francés y 5,32 % en portugués en FLEURS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (transducer con predicción conjunta, 128 características mel, submuestreo 8) |
| Parametros totales | Aproximadamente 600 M (modelo base parakeet-tdt-0.6b-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio por clip; clips medidos de 10,8 s) |
| Tipos de cuantizacion | int8 dinámico (pesos UINT8 per-channel en MatMul); variante q8 con convoluciones pointwise en 8 bits |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, variante con .onnx.data) más vocab.txt y config.json |

## Arquitectura y entrenamiento

El modelo es un transducer TDT (Token-and-Duration Transducer) sobre backbone Conformer, la arquitectura de NeMo para ASR. Incluye un encoder con bloques convolucionales y capas de atención, un decoder_joint que predice tokens y duraciones, y un vocabulario de 8193 entradas con blank en el índice 8192. La configuración ONNX (`nemo-conformer-tdt`) especifica 128 características mel y factor de submuestreo 8.

La ficha no detalla el entrenamiento del modelo base: no hay datos sobre número de tokens, composición del dataset, RLHF/DPO ni otros métodos de ajuste. El fine-tune procede de moondream sobre NVIDIA parakeet-tdt-0.6b-v3. La innovación de esta publicación es la cuantización: se aplica `quantize_dynamic` de onnxruntime con `per_channel=True`, `QuantType.QUInt8` y `op_types_to_quantize=["MatMul"]`, de modo que solo las multiplicaciones de matrices pasan a MatMulInteger y las convoluciones permanecen en fp32. La variante `q8/` cuantiza también las 48 convoluciones pointwise del encoder, reduciendo la lectura de 840 MB a 614 MB.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos, con puntuación y capitalización generadas por el modelo.
- Reconocimiento de audio de duración variable en bloques tipo clip; los benchmarks usan clips de 10,8 s de media.
- Ejecución en CPU con ONNX Runtime, sin GPU ni servicios externos.
- Salida determinista por token con decodificación TDT (predice token y duración simultáneamente).
- No informa del idioma hablado detectado: el idioma debe conocerse o inferirse externamente.
- No se documentan tool calling, agentes, visión ni otras modalidades.

## Casos de uso

- Transcripción local en escritorio: la app ucast.me usa esta variante para dictado y notas de voz en equipos sin GPU, con 894 ms por clip de 10,8 s en 4 núcleos y 1,45–1,50 GB de RAM.
- Actas de reuniones multilingües: el modelo cubre 25 idiomas, por lo que puede transcribir reuniones en español, francés, alemán o polaco con el mismo binario y sin cambiar de modelo.
- Subtitulado de vídeos en servidores sin GPU: el formato ONNX y la cuantización int8 permiten desplegar en instancias CPU, con WER de 4–5 % en lenguas principales.
- Archivado de audio histórico: el modelo genera puntuación y mayúsculas, lo que reduce el postprocesado necesario sobre grabaciones antiguas.
- Pipelines de ASR en entornos con poca memoria: la variante `q8/` lee 614 MB en lugar de 840 MB, útil en contenedores con límite de RAM ajustado.
- Evaluación rápida de modelos ASR en español: los datos de FLEURS (3,53 % WER en español con 100 clips) permiten comparar esta cuantización contra Parakeet-TDT-0.6B-v3 y Canary-1B-v2 en el mismo hardware.

## Benchmarks y rendimiento

Datos medidos en FLEURS test, 100 clips por idioma, ONNX Runtime 1.22 en CPU, Xeon E5-2650 v4 sin VNNI, sesiones sin CPU arena:

| Modelo | WER en / fr / pt | WER es / de | ms por clip p50 (2 / 4 núcleos) | RAM pico |
|---|---|---|---|---|
| parakeet-ultra-onnx (este modelo) | 4,46 / 4,73 / 5,32 | 3,53 / 4,75 | 1433 / 894 | 1,45–1,50 GB |
| Canary-1B-v2 (uint8 per-channel) | 5,07 / 5,18 / 5,80 | 3,33 / 3,60 | 2512 / 1596 | 1,91–1,94 GB |
| Parakeet-TDT-0.6B-v3 (misma receta) | 4,83 / 5,02 / 6,02 | 3,61 / 5,61 | 1381 / 854 | 1,34–1,42 GB |

La variante `q8/` mantiene el WER en inglés, español, italiano y portugués (100 clips cada uno) y sube 0,67 puntos en francés (4,46 frente a 3,79 %, 50 clips). No se midió en alemán, neerlandés, polaco ni ruso, ni en grabaciones largas. El encoder int8 publicado con MatMulNBits tiene el mismo WER pero es aproximadamente 1,5× más lento en CPU sin VNNI.

## Requisitos de hardware

- VRAM: no aplica, el modelo está pensado para CPU. Los datos publicados miden RAM, no VRAM.
- RAM pico: 1,45–1,50 GB en la variante base; la variante `q8/` lee 614 MB de encoder más el decoder de 18 MB.
- GPU: no se documentan requisitos ni pruebas con GPU.
- CPU: Xeon E5-2650 v4 sin VNNI, 2 o 4 núcleos; las CPU con VNNI deberían reducir la latencia del MatMulInteger.
- Despliegue: ONNX Runtime 1.22 (Python). La ficha no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR ONNX.
- Throughput aproximado: 7 clips de 10,8 s por segundo con 2 núcleos y 11,2 con 4 núcleos en el hardware medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | WER en (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-ultra-onnx | ~600 M (int8) | Clips; 128 mel, submuestreo 8 | 4,46 % | CC-BY-4.0 | ONNX en HF |
| Parakeet-TDT-0.6B-v3 | ~600 M | Igual | 4,83 % | CC-BY-4.0 | HF (NVIDIA) |
| Canary-1B-v2 | ~1 B (uint8) | Audio ASR (y traducción) | 5,07 % | No disponible en la ficha | HF (NVIDIA) |

## Limitaciones y advertencias

- No detecta el idioma hablado; el idioma debe fijarse externamente.
- La cuantización `q8/` sube el WER en francés 0,67 puntos y no se ha evaluado en alemán, neerlandés, polaco ni ruso.
- La variante `q8/` exige mantener juntos `encoder-model.int8.onnx` y `encoder-model.int8.onnx.data` en la misma carpeta.
- Solo hay mediciones con clips de 10,8 s; el comportamiento en grabaciones largas está sin evaluar.
- Licencia CC-BY-4.0: el uso comercial está permitido con atribución a NVIDIA (modelo original), moondream (fine-tune), Olicorne (exportación ONNX) y marcosremar2 (cuantización).
- Riesgo de alucinación y errores en audio con ruido, acentos fuertes o solapamiento de voces no cuantificado en la ficha.
- Requiere ONNX Runtime y el pipeline `onnx-asr`; no es un modelo de texto, por lo que no admite generación libre ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcosremar2/parakeet-ultra-onnx
- Modelo base: https://huggingface.co/moondream/parakeet-tdt-0.6b-v3-ultra
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación ONNX de referencia: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Aplicación que lo usa: ucast.me (sin URL en la información disponible)
