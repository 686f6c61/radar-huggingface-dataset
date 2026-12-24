# DimQ1/redimnet2-plus-onnx

## Resumen

ReDimNet2+ en ONNX es una exportación cuantizada a int8 del modelo de verificación de hablante ReDimNet2+ (variante b6), desarrollado originalmente por LAB260 y Palabra.ai y convertido por DimQ1 para su uso en procesadores de consumo. El modelo recibe una forma de onda mono de 16 kHz de longitud arbitraria y devuelve un vector de embedding de hablante de 192 dimensiones, con el front-end de extracción de características integrado dentro del grafo ONNX, lo que elimina la necesidad de código de preprocesado adicional.

El modelo no está pensado para transcripción ni clasificación de audio general, sino para reconocimiento biométrico de voz: comparar locutores mediante similitud coseno entre embeddings. El ReDimNet2+ original se entrenó adicionalmente sobre condiciones degradadas (líneas telefónicas, codecs, ruido y eco), lo que explica su robustez en esos escenarios.

Su relevancia actual es práctica: se distribuye como un único archivo ONNX de 23,86 MB con pesos int8 y fp16, con un rendimiento medido de aproximadamente 230 ms para 3 s de audio en un solo núcleo de CPU de portátil y 137 MB de pico de memoria. Está integrado en VoiceType, una aplicación de reconocimiento de voz offline, y su licencia MIT permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2 b6 (red neuronal convolucional con Time-Pooled Dimension Reshaping), exportada a ONNX |
| Parametros totales | No disponible (el archivo ONNX ocupa 23.863.814 bytes; 5.696 unidades ocultas antes de podar 397) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada de audio mono de 16 kHz de longitud arbitraria (mínimo recomendado 0,5 s, óptimo desde 3 s) |
| Tipos de cuantizacion | Convoluciones 2D en int8; resto de pesos en fp16; sin cuantización del front-end, integrado en el grafo |
| Idiomas soportados | No depende del idioma (es un modelo de embedding de hablante); evaluado en ruso e inglés |
| Licencia | MIT (Copyright 2026 LAB260 y 2026 Palabra.ai); Apache 2.0 en la página de Hugging Face del checkpoint |
| Formato de pesos | ONNX (`model.onnx`, SHA-256 `5ec3ec809720e6203654f54aaf853078a4f01089031d2e03496812de00458092`) |

## Arquitectura y entrenamiento

El modelo subyacente es ReDimNet2 b6, descrito en el artículo "ReDimNet2: Scaling Speaker Verification via Time-Pooled Dimension Reshaping" (Yakovlev y Okhotnikov, Interspeech 2026). ReDimNet2+ es la variante descrita en "ReDimNet2+ for Robust Speaker Verification under Channel and Codec Shift" (Borodin, Kudryavtsev y Mkrchian, 2026), entrenada adicionalmente sobre condiciones de canal y codec degradados: líneas telefónicas, codecs de compresión, ruido y eco. La conversión ONNX no reentrena el modelo.

El proceso de conversión realizada por DimQ1 (`optimize.py`) comprende tres pasos: reescritura del grafo para eliminar trabajo redundante (sin tramas repetidas entre etapas, BatchNorm fusionada en convoluciones vecinas con constantes exactas para el borde, y poda de 397 de las 5.696 unidades ocultas que nunca responden); cuantización a 8 bits de las convoluciones de los bloques 2D, llevando todos los canales de un tensor a un rango común y compensando el error medio en el sesgo; y almacenamiento del resto de pesos en media precisión. La calibración empleó 33 clips cortos de 33 personas, sin reentrenamiento. Tras el paso de reescritura, los embeddings coinciden con el modelo PyTorch con similitud coseno ≥ 0,9999; el archivo final alcanza una coseno media de 0,998 frente al modelo original.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio mono de 16 kHz, con el front-end incluido en el grafo ONNX (no requiere código de extracción de características).
- Verificación e identificación de hablante por similitud coseno entre embeddings; umbral sugerido publicado para bibliotecas de L personas y 3 s de habla: `0.311 + 0.104 * log10(max(L, 20))` para ruso y `0.300 + 0.076 * log10(max(L, 20))` para inglés.
- Robustez específica ante líneas telefónicas, codecs, ruido (evaluado a 10 dB) y eco de sala.
- Soporte de batch 1 por ejecución; múltiples grabaciones de una persona se gestionan promediando sus vectores unitarios.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión ni modo thinking: es un extractor de embeddings, no un modelo de lenguaje.
- No tiene capacidad multilingüe en sentido lingüístico; es independiente del idioma del habla.

## Casos de uso

- Autenticación biométrica de voz en aplicaciones offline: el modelo calcula un embedding de 192 valores que permanece en el dispositivo, y la verificación se resuelve con una multiplicación de punto entre vectores unitarios. Encaja en VoiceType, el caso de uso ya existente.
- Reconocimiento de locutores en grabaciones telefónicas o de centro de llamadas: el entrenamiento adicional de ReDimNet2+ sobre líneas telefónicas lo hace adecuado para audio con codecs de compresión (precisión del 89,4 % en ruso y 96,1 % en inglés en la evaluación con librería de 100 personas).
- Diarización ligera de reuniones o entrevistas: segmentar el audio y comparar los embeddings de cada segmento contra una biblioteca de hablantes conocidos, con umbrales ajustados según el tamaño de la librería.
- Control de acceso en dispositivos de borde o Raspberry Pi: al caber en un único archivo de 23,86 MB y 137 MB de pico de memoria, se ejecuta en CPU sin GPU ni dependencias de PyTorch.
- Transcripción atribuida por hablante en aplicaciones de actas o subtitulado: puntuar cada turno transcrito con su embedding y asignar identidad, combinado con un ASR separado.
- Verificación de identidad en grabaciones de calidad variable (llamadas, mensajería de voz): los datos publicados con eco y ruido a 10 dB (85,6 % y 87,9 % en ruso; 93,3 % y 95,2 % en inglés) respaldan su uso en entornos no controlados.
- Deduplicación de voces o detección de repetición de locutores en archivos de audio históricos o corpora de investigación.

## Benchmarks y rendimiento

Los datos publicados miden personas identificadas correctamente sobre una librería de 100, con 3 s de habla y un clip corto por persona, usando Common Voice 17 con hablantes no vistos en el ajuste de umbrales y el modelo previo a la cuantización. "b3" es el modelo ReDimNet2 b3 más pequeño.

| Condición de audio | Ruso, b3 | Ruso, ReDimNet2+ | Inglés, b3 | Inglés, ReDimNet2+ |
|---|---|---|---|---|
| Limpio | 90,3 % | 93,7 % | 97,1 % | 98,7 % |
| Ruido, 10 dB | 81,7 % | 87,9 % | 92,4 % | 95,2 % |
| Eco de sala | 78,2 % | 85,6 % | 90,8 % | 93,3 % |
| Otras voces, 10 dB | 82,8 % | 86,4 % | 93,8 % | 94,8 % |
| Teléfono | 66,8 % | 89,4 % | 80,1 % | 96,1 % |

Con la regla de umbral única publicada para aplicaciones: 93,3 % (ruso) y 98,7 % (inglés) en habla limpia; 85,7 % y 95,1 % en ruido.

Coste de la cuantización a 8 bits (240 hablantes rusos, 1.647 ventanas, tasa de error igual):

| | Limpio | Ruido 10 dB | Teléfono | Eco + ruido | Otras voces |
|---|---|---|---|---|---|
| PyTorch | 0,85 % | 1,45 % | 0,90 % | 2,20 % | 1,57 % |
| Este archivo | 0,85 % | 1,63 % | 0,90 % | 2,43 % | 1,35 % |

Rendimiento: 3 s de habla en unos 230 ms en un solo núcleo de CPU de portátil (frente a 480 ms del ONNX en float publicado), con 137 MB de pico de memoria frente a 345 MB del original.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para CPU con convoluciones int8, que según el autor son más lentas en GPU que en procesador.
- Memoria: 137 MB de pico en inferencia (frente a 345 MB del ONNX en float).
- Tamaño de archivo: 23,86 MB (`model.onnx`), lo que permite desplegarlo embebido en aplicaciones de escritorio o dispositivos de borde.
- CPU: funciona en un único núcleo de portátil con ~230 ms para 3 s de audio; no se especifica el rendimiento en otras arquitecturas.
- GPU recomendadas: no aplica; el modelo no está optimizado para aceleración gráfica.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; el ejemplo de la model card usa `onnxruntime` y `soundfile`. No se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama (no aplicables a un modelo de audio).
- Batches: soporta batch 1 por ejecución; no está documentado procesamiento paralelo de múltiples clips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (limpieza, inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReDimNet2+ ONNX (este) | No disponible (archivo 23,86 MB) | Audio mono 16 kHz arbitrario | 98,7 % con librería de 100 y umbral único | MIT / Apache 2.0 | ONNX en HF |
| ReDimNet2 b3 ONNX (DimQ1) | No disponible | Audio mono 16 kHz arbitrario | 97,1 % (mismo protocolo) | No disponible | [HF](https://huggingface.co/DimQ1/redimnet2-b3-onnx) |
| ReDimNet2+ checkpoint original (LAB260) | No disponible | Audio 16 kHz | No disponible (referencia previa a cuantización) | Apache 2.0 | Repositorio upstream |
| ReDimNet2 (PalabraAI) | No disponible | Audio 16 kHz | No disponible en esta ficha | No disponible | [GitHub](https://github.com/PalabraAI/redimnet2) |

La comparación se limita a la familia ReDimNet porque los datos de rendimiento publicados se refieren al protocolo propio del autor (librería de 100 personas, umbral fijado por idioma y clase de audio).

## Limitaciones y advertencias

- Es una copia convertida y modificada por DimQ1, no una distribución oficial del proyecto upstream; debe consultarse `NOTICE.md` y los avisos de licencia (`LICENSE`, `licenses/`), donde conviven MIT y Apache 2.0.
- La cuantización introduce una pérdida medible: similitud coseno media de 0,998 frente al modelo PyTorch y un empeoramiento de la tasa de error igual en ruido y eco (1,45 % a 1,63 % en ruido a 10 dB; 2,20 % a 2,43 % en eco más ruido).
- El umbral de decisión debe elegirse según el tamaño de la librería (`0.311 + 0.104 * log10(max(L, 20))` en ruso, `0.300 + 0.076 * log10(max(L, 20))` en inglés); estos valores se ajustaron para permitir que aproximadamente un 1 % de personas ajenas reciba nombre, por lo que no sirven sin recalibrar para escenarios de alta exigencia.
- Los resultados publicados corresponden a Common Voice 17 y a condiciones sintéticas de degradación; no hay evaluación con hablantes de español, no con abundancia de datos, ni con acústica de dispositivos móviles reales.
- El modelo no transcribe ni entiende el contenido del habla: solo compara timbre de voz. No debe usarse como clasificador de audio general pese a la etiqueta `audio-classification` del pipeline.
- Requiere audio mono a exactamente 16 kHz; el remuestreo y la normalización a [-1, 1] son responsabilidad del usuario.
- Una sola grabación por ejecución; para identificaciones precisas se recomienda usar al menos 3 s (mínimo aceptado 0,5 s) y promediar embeddings de múltiples grabaciones de la misma persona.
- Las convoluciones int8 rinden peor en GPU que en CPU según el autor, por lo que no conviene forzar el despliegue con proveedores CUDA o TensorRT.
- Reputación del artefacto: 0 descargas y 0 likes en Hugging Face, creado y actualizado el 24 de diciembre de 2026; conviene validar el SHA-256 publicado antes de usarlo en producción.

## Enlaces

- [Ficha en Hugging Face](https://huggingface.co/DimQ1/redimnet2-plus-onnx)
- [ReDimNet2+ upstream (LAB260)](https://github.com/lab260ai/redimnet2-plus)
- [ReDimNet2 upstream (PalabraAI)](https://github.com/PalabraAI/redimnet2)
- [VoiceType: aplicación de ASR offline que usa el modelo](https://github.com/DimQ1/nemotron-speech-csharp)
- [Script de conversión y cuantización](https://github.com/DimQ1/nemotron-speech-csharp/blob/master/tools/converters/ReDimNet2/optimize.py)
- [Modelo ReDimNet2 b3 ONNX](https://huggingface.co/DimQ1/redimnet2-b3-onnx)
