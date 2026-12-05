# kita0811/eigo-phoneme-lite

## Resumen

eigo-phoneme-lite es una version cuantizada y empaquetada en ONNX del modelo vitouphy/wav2vec2-xls-r-300m-timit-phoneme, orientada a reconocimiento de fonemas del ingles directamente en el navegador mediante Transformers.js. Lo publica el usuario kita0811 y su proposito declarado es servir de motor a una aplicacion web gratuita y no comercial de practica de pronunciacion para estudiantes japoneses de ingles. El modelo no se ha reentrenado: solo se ha reducido la precision de almacenamiento de los pesos para bajar el tamano y el consumo de memoria en inferencia WASM.

La relevancia practica esta en el empaquetado: frente a la build int8 de 355 MB que requiere unos 1,2 GB de memoria en onnxruntime-web con un solo hilo, esta version ocupa 175 MB y baja a unos 0,65 GB, lo que la hace viable en navegadores de escritorio sin backend. La salida son 44 logits por fotograma sobre un inventario IPA de 39 fonemas derivado de TIMIT, con CTC y blank en el token [PAD] (id 41), igual que el modelo base. El ambito linguistico es exclusivamente ingles.

Se trata de un artefacto de despliegue mas que de un modelo de investigacion: no aporta mejoras de calidad sobre el base, y su evaluacion publicada es una comprobacion sintetica pequena (60 enunciados TTS) que el propio autor califica como no equivalente a un benchmark. Su interes para desarrolladores esta en el patron de cuantizacion hibrida (MatMul en 4 bits, Conv en int8) aplicado a un modelo de reconocimiento fonetico para entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + atencion), exportado a ONNX |
| Parametros totales | no disponible (modelo base de 300M de parametros, segun la nomenclatura del ID) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio a 16 kHz; ventana de audio no especificada) |
| Tipos de cuantizacion | MatMul en 4 bits (MatMulNBits, simetrica, block size 128); Conv en int8 por canal de salida con DequantizeLinear; build alternativa int8 (355 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnx/model_q4.onnx), consumible via Transformers.js |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura wav2vec2 del base vitouphy/wav2vec2-xls-r-300m-timit-phoneme, un modelo de 300M de parametros afinado sobre TIMIT para reconocimiento de fonemas. La cabeza de salida emite 44 logits por fotograma sobre un inventario IPA de 39 fonemas derivado de TIMIT, con decodificacion CTC y blank asignado al token [PAD] (id 41). No hay reentrenamiento ni ajuste fino adicional: el autor declara explicitamente que solo ha cambiado la precision de almacenamiento de los pesos.

La cuantizacion es hibrida. Los pesos de las capas MatMul se almacenan en 4 bits con MatMulNBits (simetrica, block size 128) usando el MatMulNBitsQuantizer de ONNX Runtime. Los pesos de las convoluciones (extractor de caracteristicas y convolucion posicional) se guardan en int8 por canal de salida y se restauran a float con DequantizeLinear justo antes de la convolucion, que se ejecuta en float. Los ficheros de tokenizer y configuracion proceden de robg/speako-phoneme-recognizer (Apache-2.0), que fue lo que permitio cargar el modelo base en Transformers.js. No se documentan datos de entrenamiento propios, ni RLHF/DPO, ni innovaciones de decodificacion mas alla del CTC estandar.

## Capacidades

- Reconocimiento de fonemas del ingles a partir de audio PCM float32 a 16 kHz.
- Salida de 44 logits por fotograma sobre inventario IPA de 39 fonemas, decodificable con CTC.
- Ejecucion en navegador mediante Transformers.js y onnxruntime-web (backend WASM).
- Deteccion de errores de pronunciacion tipicos de aprendices japoneses de ingles (L/R, th, insercion vocalica, s/sh), segun la evaluacion del autor.
- Inferencia en un solo hilo WASM con huella de memoria reducida (~0,65 GB).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: solo ingles.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion fonetica.
- No genera texto libre: la salida es una secuencia de fonemas, no una transcripcion ortografica.

## Casos de uso

- Practica de pronunciacion en navegador: la aplicacion carga el modelo con `dtype: "q4"` y `device: "wasm"` y compara la secuencia de fonemas reconocida con la esperada, marcando errores de articulacion; encaja por su tamano de 175 MB y su consumo de memoria de ~0,65 GB, asumible en un portatil sin GPU.
- Correccion de errores L/R y th para hablantes de japones: el modelo se entreno sobre TIMIT (habla nativa leida) y el autor valido su utilidad detectando estos errores en habla sintetica con acento de aprendiz, por lo que sirve como detector de patrones concretos en una app de feedback.
- Herramienta educativa sin backend: al ejecutarse integramente en el cliente, permite distribuir una web estatica sin costes de servidor ni envio de audio del usuario a terceros, lo que simplifica el cumplimiento de privacidad.
- Prototipado rapido de interfaces de fonetica: investigadores pueden montar demos de alineamiento fonetico en el navegador sin instalar PyTorch ni CUDA, usando la API de pipeline de Transformers.js.
- Filtro previo en pipelines de evaluacion de pronunciacion: puede actuar como primer paso barato en el cliente para descartar utterances correctas antes de enviar solo las dudosas a un modelo mayor en servidor.
- Docencia de fonetica inglesa: visualizacion en tiempo real de la transcripcion IPA de lo que pronuncia el alumno, con la ventaja de que el modelo devuelve directamente simbolos IPA en lugar de texto ortografico.

## Benchmarks y rendimiento

El autor publica una evaluacion sintetica sobre 60 enunciados TTS de ingles estadounidense, la mitad con errores tipicos de aprendices japoneses, puntuada con las reglas de alineamiento fonetico de su aplicacion. No es un benchmark estandar.

| Modelo | Tamano | Errores detectados | Falsas alarmas en habla correcta |
|---|---|---|---|
| Build int8 (MatMul int8, Conv fp32) | 355 MB | 21 / 30 | 1 / 30 |
| Este modelo (model_q4.onnx) | 175 MB | 22 / 30 | 1 / 30 |

No se han publicado resultados de benchmarks estandar (WER fonetico sobre TIMIT, PER, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria en inferencia: ~0,65 GB con onnxruntime-web en WASM y un solo hilo para la build q4; ~1,2 GB para la build int8.
- GPU: no requiere GPU; el objetivo declarado es ejecucion en navegador con backend WASM.
- GPU de consumo: irrelevante para el caso de uso previsto; no se documenta despliegue en CUDA.
- Despliegue: Transformers.js con `pipeline("automatic-speech-recognition", ..., { dtype: "q4", device: "wasm" })`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eigo-phoneme-lite (este) | base de 300M, cuantizado a 4 bits en MatMul | audio 16 kHz, salida fonetica | ONNX (q4) | Apache-2.0 | Hugging Face, 151 descargas |
| vitouphy/wav2vec2-xls-r-300m-timit-phoneme | 300M | audio 16 kHz, salida fonetica | PyTorch | Apache-2.0 | Hugging Face (modelo base) |
| robg/speako-phoneme-recognizer | no disponible | audio 16 kHz, salida fonetica | Transformers.js | Apache-2.0 | Hugging Face (origen del tokenizer) |

La comparativa se limita a la cadena de derivacion del propio modelo; no se dispone de datos de rendimiento de los alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo base se entreno sobre TIMIT, habla nativa leida en ingles estadounidense; el rendimiento sobre habla espontanea, acentos no nativos o ruido de fondo no esta documentado y probablemente degrade.
- La evaluacion publicada usa 60 enunciados TTS sinteticos, no habla real; el propio autor advierte que no es un benchmark. No debe extrapolarse a tasas de error en produccion.
- Solo admite ingles; no hay soporte multilingue.
- Riesgo de alucinacion en sentido fonetico: al ser un modelo CTC sobre inventario cerrado, puede forzar fonemas plausibles en audio ininteligible o silencio en lugar de rechazar la entrada.
- La cuantizacion a 4 bits en MatMul puede introducir degradacion no medida frente al base en dominios distintos al de la evaluacion sintetica; no se publican metricas de esa degradacion.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara que el modelo se creo para una aplicacion no comercial; conviene revisar las condiciones del modelo base y del tokenizer de terceros antes de redistribuir.
- El tokenizer y la configuracion provienen de un tercero (robg/speako-phoneme-recognizer), lo que introduce una dependencia de mantenimiento fuera del control del autor.
- No apto para transcripcion ortografica ni para tareas de texto: la salida es exclusivamente fonetica.
- El repo es pequeno (0,4 GB) y con 0 descargas verificadas en el momento de la consulta; no hay garantia de soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kita0811/eigo-phoneme-lite
- Modelo base: https://huggingface.co/vitouphy/wav2vec2-xls-r-300m-timit-phoneme
- Tokenizer y configuracion de origen: https://huggingface.co/robg/speako-phoneme-recognizer
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
