# DimQ1/parakeet-ultra-onnx

## Resumen

Parakeet Ultra ONNX es una exportación a ONNX Runtime del modelo de reconocimiento automático del habla moondream/parakeet-ultra, que a su vez es una versión post-entrenada de nvidia/parakeet-tdt-0.6b-v3. El modelo original emplea una arquitectura FastConformer combinada con decodificación TDT (Token-and-Duration Transducer) y cuenta con aproximadamente 0,6 mil millones de parámetros. Esta versión, publicada por el usuario DimQ1, cuantiza los pesos a 4 bits para reducir el tamaño del repositorio a entre 477 MB y 731 MB según la variante, manteniendo el mismo diseño de ficheros que la exportación previa del modelo base v3.

El modelo resuelve el problema de la transcripción de voz multilingüe en 25 idiomas europeos, con especial atención a lenguas eslavas y bálticas, y está pensado para despliegue en CPU mediante ONNX Runtime en modo streaming. La relevancia actual radica en que ofrece una alternativa ligera y cuantizada de un modelo de reconocimiento de voz de alto rendimiento, con una mejora medible en la tasa de error de palabras (WER) respecto a su predecesor directo, especialmente en ruso.

La ficha describe únicamente lo que consta en la model card y los metadatos del repositorio. No se dispone de información sobre el proceso de post-entrenamiento aplicado por Moondream, ni sobre los datos exactos utilizados en esa fase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer + TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (aproximado, heredado del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de streaming de 0,32 s con 0,96 s de look-ahead según la evaluación) |
| Tipos de cuantizacion | INT4 (MatMulNBits, bloque 32, simétrico); INT4 compact (convoluciones pointwise también a 4 bits, k-quant con puntos cero) |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder-model.onnx, decoder_joint-model.onnx, nemo128.onnx) |

## Arquitectura y entrenamiento

El modelo se basa en FastConformer, un codificador convolucional con atención, acoplado a un decodificador TDT que predice tanto tokens como duraciones. Esta combinación permite transcripción en streaming con latencia controlada. La exportación a ONNX replica la estructura de grafos de la versión FP32 de parakeet-tdt-0.6b-v3: los tensores se mapean uno a uno, las capas BatchNorm se pliegan en las convoluciones depthwise y las puertas de la LSTM se reordenan para ONNX. Según el autor, aplicar el mismo procedimiento con los pesos de v3 reproduce el grafo publicado con una tolerancia de 1e-6.

La cuantización INT4 utiliza recetas idénticas a las de las carpetas int4 e int4-compact del repositorio v3, que según el autor reconstruyen esos ficheros byte a byte. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la fase de post-entrenamiento de Moondream. La cabeza VAD del modelo original no se ha exportado.

## Capacidades

- Reconocimiento automático del habla en streaming y en modo offline.
- Transcripción multilingüe en 25 idiomas europeos, incluidos ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finlandés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés.
- Decodificación TDT con predicción conjunta de tokens y duraciones.
- Funcionamiento en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Compatibilidad directa con cualquier runtime que cargue el repositorio parakeet-tdt-0.6b-v3-onnx (mismo layout de ficheros).
- Front-end log-mel incluido (nemo128.onnx).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones en tiempo real: el modelo procesa audio en pasos de 0,32 s con 0,96 s de look-ahead, lo que permite generar subtítulos en vivo durante videoconferencias con hablantes de varios idiomas europeos.
- Subtitulado de vídeo multilingüe: la cobertura de 25 idiomas permite generar pistas de subtítulos para contenido en lenguas eslavas, bálticas y nórdicas sin cambiar de modelo.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse en CPU con ONNX Runtime y ocupar entre 477 MB y 731 MB, puede integrarse en aplicaciones locales sin GPU dedicada.
- Atención al cliente con transcripción de llamadas: la mejora en ruso (WER del 5,51 % frente al 6,67 % del v3 en INT4) lo hace adecuado para centros de contacto con clientes rusohablantes.
- Indexación y búsqueda de archivos de audio: la transcripción por lotes en CPU permite procesar grandes volúmenes de grabaciones sin infraestructura GPU.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos con hablantes de múltiples lenguas europeas.
- Asistentes de voz embebidos: el tamaño reducido de la variante compact (477 MB) facilita su despliegue en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Evaluación sobre Common Voice 17 test, 250 clips en inglés y 250 en ruso (4.321 palabras), ejecutada en CPU con ONNX Runtime en modo streaming (pasos de 0,32 s, look-ahead de 0,96 s, con previsualización en vivo). El RTF incluye las pasadas de previsualización.

| Modelo | WER total | ru | en | RTF |
|---|---:|---:|---:|---:|
| parakeet-tdt-0.6b-v3 INT4 | 9,12 % | 6,67 % | 11,36 % | 0,49 |
| parakeet-ultra INT4 | 8,31 % | 5,51 % | 10,87 % | 0,43 |
| parakeet-tdt-0.6b-v3 INT4 compact | 8,96 % | 6,48 % | 11,23 % | 0,41 |
| parakeet-ultra INT4 compact | 8,56 % | 5,71 % | 11,19 % | 0,43 |

Por clip, la variante ultra mejora claramente en ruso: en INT4 es mejor en 26 clips y peor en 10; en compact, mejor en 24 y peor en 11. La diferencia en inglés queda dentro del ruido estadístico en este conjunto. La latencia del texto en vivo es la misma que en v3.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el modelo está pensado para ONNX Runtime en CPU. En GPU, el tamaño de los pesos (477-731 MB) permite inferencia con muy poca memoria, aunque no se documentan requisitos de VRAM concretos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probable por el tamaño reducido de los pesos, pero no confirmado en la model card.
- Opciones de despliegue: ONNX Runtime (principal); cualquier runtime que cargue el layout de parakeet-tdt-0.6b-v3-onnx; el autor menciona VoiceType (https://github.com/DimQ1/nemotron-speech-csharp) como entorno de evaluación en streaming.
- Latencia y throughput: RTF de 0,43 en INT4 y 0,43 en INT4 compact sobre CPU, medido en modo streaming con previsualización.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER (ru, INT4) | WER (en, INT4) | Licencia | Formato |
|---|---|---|---|---|---|---|
| parakeet-ultra ONNX (este) | ~0,6 B | 25 europeos | 5,51 % | 10,87 % | CC-BY-4.0 | ONNX INT4 |
| parakeet-tdt-0.6b-v3 ONNX | ~0,6 B | 25 europeos | 6,67 % | 11,36 % | CC-BY-4.0 | ONNX INT4 |
| moondream/parakeet-ultra | ~0,6 B | 25 europeos | no disponible | no disponible | CC-BY-4.0 | no disponible |

La comparativa se limita a las variantes del mismo linaje, ya que la información disponible no incluye datos de otros modelos de ASR. No se dispone de cifras del modelo original moondream/parakeet-ultra sin cuantizar.

## Limitaciones y advertencias

- La evaluación se realizó sobre solo 500 clips (250 en inglés, 250 en ruso) de Common Voice 17; la diferencia en inglés queda dentro del ruido y no hay datos para los otros 23 idiomas.
- No se han publicado métricas de sesgo, robustez ante acentos o ruido de fondo.
- Riesgo de alucinación inherente a los modelos de ASR, especialmente en audio con ruido o habla solapada.
- La cabeza VAD del modelo original no está exportada, por lo que la detección de actividad de voz debe gestionarse externamente.
- La licencia CC-BY-4.0 exige atribución tanto a Moondream como a NVIDIA; es apta para uso comercial con esa condición.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay validación independiente de la conversión.
- El autor indica que la reproducibilidad byte a byte se verificó contra las carpetas v3, pero no se aportan hashes ni scripts de verificación en la información disponible.
- No se documentan requisitos de hardware para GPU ni comportamiento en otros runtimes distintos de ONNX Runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DimQ1/parakeet-ultra-onnx
- Modelo base (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Exportación ONNX de referencia v3: https://huggingface.co/DimQ1/parakeet-tdt-0.6b-v3-onnx
- VoiceType (entorno de evaluación en streaming): https://github.com/DimQ1/nemotron-speech-csharp
