# mahadegg/Omnilingual-ASR-CTC-1B-v2-CoreML-FP16-10s

## Resumen

Omnilingual-ASR-CTC-1B-v2-CoreML-FP16-10s es una conversion no oficial a Core ML del checkpoint Omnilingual ASR CTC 1B v2 de Meta (identificador `omniASR_CTC_1B_v2`, 975M parametros, mas de 1.600 idiomas). La publica el usuario mahadegg y no es un lanzamiento de Meta: el proceso de conversion solo cambia el formato de los pesos, sin ningun ajuste fino adicional. El modelo resultante es un sistema de reconocimiento automatico del habla (ASR) basado en CTC que transcribe audio mono a 16 kHz en ventanas fijas de 10 segundos.

La relevancia de esta ficha es practica: permite ejecutar un modelo ASR multilingue de casi mil millones de parametros directamente en dispositivos Apple (macOS 15, iOS 18 o posterior) usando Core ML con pesos y computo en FP16, sin depender de servicios en la nube. En una Mac con chip M4, una ventana de 10 segundos se procesa en aproximadamente 0,39 s y la carga del modelo tarda unos 3 s.

El modelo no acepta indicacion de idioma y decodifica con CTC voraz (greedy). Esta pensado para transcripcion en mas de 1.600 idiomas, aunque la model card solo aporta mediciones de precision para bangla (bn). El repositorio ocupa 2,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza CTC (Omnilingual ASR CTC); conversion a programa ML de Core ML |
| Parametros totales | 975M (1B nominal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana fija de 10 s de audio (160.000 muestras a 16 kHz); audio mas largo se trocea en ventanas |
| Tipos de cuantizacion | FP16 (pesos y computo); existe build ONNX int8 alternativa para otras plataformas |
| Idiomas soportados | Multilingue, mas de 1.600 idiomas; validacion publicada solo para bangla (bn) |
| Licencia | Apache 2.0 (Copyright Meta Platforms, Inc. and affiliates) |
| Formato de pesos | `.mlmodelc` compilado (Core ML); `weight.bin` de 1.951.401.504 bytes; tokenizer SentencePiece `tokenizer.model` (10.288 piezas) |

## Arquitectura y entrenamiento

El checkpoint original es `omniASR_CTC_1B_v2` de Meta, un modelo de reconocimiento del habla con arquitectura transformer encoder y cabeza de clasificacion CTC, entrenado para cubrir mas de 1.600 idiomas. La conversion a Core ML se realizo con fairseq2 0.6, omnilingual-asr 0.2.0, PyTorch 2.8.0 y coremltools 9.0. Durante la conversion se plegó (folded) la normalizacion de pesos del codificador posicional convolucional dentro de los pesos, y el modelo se trazó con una entrada fija `[1, 160000]` para generar un programa ML con pesos y computo FP16, con objetivo minimo macOS 15. Posteriormente se compilo con `xcrun coremlcompiler compile`.

La entrada `audio` es Float32 de forma `[1, 160000]`: 10 s de audio mono a 16 kHz, normalizado a media cero y varianza unitaria (varianza + 1e-5 bajo la raiz cuadrada) y rellenado con ceros hasta 160.000 muestras. La salida `logits` es Float16 de forma `[1, 499, 10288]`, con una trama cada 20 ms. La decodificacion es CTC voraz: se toma el mejor token de cada trama para las primeras `samples / 320 + 2` tramas (como maximo 499), se fusionan tokens repetidos y se elimina el blank, que es el token 0 (`<s>`, no `<pad>`). Una pieza que empieza por `▁` inicia una palabra nueva. No se aportan datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla multilingue en mas de 1.600 idiomas, sin indicacion explicita de idioma.
- Transcripcion de audio mono a 16 kHz en ventanas de hasta 10 segundos; audio mas largo se procesa por trozos.
- Decodificacion CTC voraz con tokenizer SentencePiece de 10.288 piezas, con marcas de inicio de palabra (`▁`).
- Procesamiento local en dispositivo con Core ML, sin conexion a servicios externos.
- Ejecucion en GPU mediante `.cpuAndGPU`; no recomendado en Neural Engine.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No dispone de modo thinking, vision ni audio de entrada mas alla del propio audio a transcribir.

## Casos de uso

- Transcripcion local en macOS e iOS: integrar el `.mlmodelc` en una app Swift para convertir notas de voz o reuniones en texto sin enviar audio a la nube, aprovechando los 0,39 s por ventana de 10 s en M4.
- Subtitulado de contenido multimedia: trocear pistas de audio en ventanas de 10 s o menos, preferiblemente en partes silenciosas (por ejemplo el tramo mas silencioso de 0,2 s entre los segundos 6 y 10), para mantener palabras completas y generar subtitulos.
- Dictado multilingue en aplicaciones: usar la cobertura de mas de 1.600 idiomas para dictado en lenguas minoritarias, con la cautela de que el modelo puede escribir un idioma en un alfabeto incorrecto y conviene filtrar tokens por script en el decodificador.
- Investigacion en ASR de bajos recursos: emplear el modelo como linea base reproducible en dispositivos Apple para experimentos con idiomas poco representados, dado que la conversion conserva el checkpoint original sin ajuste fino.
- Prototipado rapido en entornos Apple: cargar el modelo compilado en unos 3 s para pruebas de concepto de transcripcion en apps de macOS 15 o iOS 18, sin infraestructura de servidores GPU.
- Despliegue en otras plataformas: para Windows, Linux o Android, usar el build ONNX del mismo checkpoint, por ejemplo el de sherpa-onnx int8, en lugar de esta version Core ML.

## Benchmarks y rendimiento

| Prueba | Este modelo (CTC 1B v2, Core ML FP16) | Omnilingual CTC 300M v2 (Core ML, 8 bits) |
|---|---|---|
| FLEURS `bn_in` test, 50 clips, 984 palabras: palabras correctas | 75,2 % | 63,6 % |
| FLEURS `bn_in` test, 50 clips, 984 palabras: letras correctas | 94,0 % | 90,0 % |

Mediciones con decodificacion CTC voraz sin modelo de lenguaje en una Mac M4. La salida Core ML coincide con el modelo PyTorch: mismo texto en todos los clips de prueba y mismo mejor token en el 99,8 % de las tramas. No se han publicado resultados de benchmarks para otros idiomas distintos del bangla en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo de pesos ocupa 1.951.401.504 bytes (aproximadamente 1,95 GB) en FP16; el repositorio completo son 2,0 GB.
- Plataformas: macOS 15 o posterior, iOS 18 o posterior (objetivo minimo de despliegue del programa ML).
- GPU recomendadas: GPU integrada de Apple Silicon; el autor valida el rendimiento en una Mac con chip M4 (unos 0,39 s por ventana de 10 s, carga de unos 3 s).
- No usar el Neural Engine (`.all` o `.cpuAndNeuralEngine`): en M4 la compilacion para Neural Engine no termino en 25 minutos y el compilador del sistema siguio ejecutandose durante horas, bloqueando otros modelos Core ML.
- Consumer GPU: al ser un formato Core ML, no aplica a GPUs NVIDIA o AMD; para esas plataformas se recomienda el build ONNX int8 de sherpa-onnx.
- Opciones de despliegue: Core ML con `.cpuAndGPU` en apps Swift; para Windows, Linux o Android, sherpa-onnx con el build ONNX int8 del mismo checkpoint.
- Latencia y throughput: aproximadamente 0,39 s por ventana de 10 s en M4, lo que equivale a un factor de tiempo real de unas 25 veces.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Precision (FLEURS bn_in, palabras) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omnilingual-ASR-CTC-1B-v2-CoreML-FP16-10s | 975M | 10 s fijos | 75,2 % | Apache 2.0 | Core ML (macOS 15, iOS 18) |
| Omnilingual CTC 300M v2 (Core ML, 8 bits) | 300M | No disponible | 63,6 % | Apache 2.0 | Core ML |
| sherpa-onnx Omnilingual ASR 1600 idiomas 1B CTC v2 int8 | 1B | No disponible | No disponible | Apache 2.0 | ONNX (Windows, Linux, Android) |

## Limitaciones y advertencias

- Conversion no oficial: no es un lanzamiento de Meta y no ha pasado por validacion del autor original; el proceso solo cambia el formato, sin ajuste fino.
- Precision validada unicamente en bangla; no hay mediciones publicadas para el resto de los mas de 1.600 idiomas en la informacion disponible.
- El modelo no acepta indicacion de idioma y puede escribir un idioma en un alfabeto incorrecto; se recomienda filtrar tokens por script en el decodificador.
- Ventana fija de 10 s: el audio mas largo debe trocearse, preferiblemente en tramos silenciosos para no cortar palabras.
- Decodificacion voraz sin modelo de lenguaje: la calidad puede ser inferior a la de sistemas con LM externo.
- No usar el Neural Engine: riesgo de compilaciones extremadamente lentas y bloqueo de otros modelos Core ML.
- Riesgo de alucinacion y errores en audio con ruido, acentos o solapamientos no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de copyright de Meta Platforms, Inc. and affiliates.
- Requiere macOS 15 o iOS 18 o posterior; no es compatible con versiones anteriores del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahadegg/Omnilingual-ASR-CTC-1B-v2-CoreML-FP16-10s
- Checkpoint original: https://dl.fbaipublicfiles.com/mms/omniASR-CTC-1B-v2.pt
- Proyecto Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Build ONNX alternativo (sherpa-onnx): https://huggingface.co/csukuangfj2/sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-v2-int8-2026-02-05
