# jenila-ai/explore-this-final0-onnx

## Resumen

Explore This! final0 es un modelo de seguimiento de pulso y compás (beat and downbeat tracking) derivado de Beat This!, un sistema desarrollado en el Institute of Computational Perception de la JKU Linz. La variante publicada por jenila-ai no es un modelo de lenguaje, sino un export de inferencia del checkpoint final0 a formato ONNX (fp32) y Core ML (FP16, ML Program), pensado para ejecutar la detección de pulsos musicales fuera de PyTorch, sobre CPU y en entornos de producción ligeros.

El modelo recibe un espectrograma log-mel de 1 x 1500 x 128 (22,05 kHz, hop 441, 50 fotogramas por segundo, equivalente a fragmentos de 30 segundos) y devuelve máscaras y activaciones de pulso y de primer pulso de compás. La decodificación de la rejilla y subrejilla (grid y subgrid) está integrada en el propio grafo, de modo que la salida ya contiene la decisión umbralizada, sin necesidad de post-procesado en Python.

Su relevancia actual es práctica: permite integrar el seguimiento de pulso de un modelo de investigación (ISMIR 2026) en aplicaciones de análisis musical, sincronización o producción audiovisual mediante ONNX Runtime o Core ML, con licencia MIT y un repositorio de 0,1 GB. El tamaño exacto en parámetros no se detalla en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de seguimiento de pulso derivada de Beat This! (detalles de capas no disponibles); entrada fija 1 x 1500 x 128 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 30 segundos por fragmento (1500 fotogramas a 50 fps) |
| Tipos de cuantizacion | ONNX fp32; Core ML FP16 (ML Program); versiones FP32 anteriores disponibles en el commit 49e2c55 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18) y Core ML `.mlpackage` (manifest JSON, `.mlmodel` y `.bin`) |

## Arquitectura y entrenamiento

La información disponible describe el modelo como un seguidor de pulso y compás que aprende una rejilla de tatum, fork de Beat This! (JKU Linz) y presentado en ISMIR 2026 por Robert Kihlborg, André Holzapfel y Jan Schlüter. La entrada es el espectrograma log-mel propio de Beat This! (22,05 kHz, hop 441, 50 fotogramas por segundo). La salida son cuatro tensores de 1 x 1500: `beat_mask`, `downbeat_mask`, `beat_activation` y `downbeat_activation`. La decodificación de rejilla y subrejilla con umbral se ejecuta dentro del grafo.

El export se realizó desde el commit upstream `408db038b41bdc18104e70c5a8ac8daabd9cd496` mediante `torch.onnx.export` con opset 18, y las máscaras coinciden con las de PyTorch en las entradas de prueba. La versión Core ML se convirtió desde PyTorch con el max pooling y la máscara de la decodificación reescritos en una forma aceptada por Core ML y la misma aritmética, pensada para ejecución `cpuOnly`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Seguimiento de pulso (beat tracking) sobre audio musical con entrada de 30 segundos por fragmento.
- Detección de primer pulso de compás (downbeat tracking).
- Salida de máscaras binarias por fotograma (0 o 1) y activaciones continuas para pulso y downbeat.
- Decodificación de rejilla y subrejilla integrada en el grafo, con umbralización incluida.
- Export a ONNX (fp32, opset 18) y a Core ML (FP16, ML Program) con la misma interfaz de entrada y salida.
- Ejecución en CPU mediante Core ML `cpuOnly`; en tres registros de referencia encuentra todos los pulsos y downbeats que encuentra PyTorch FP32, con una tolerancia de un fotograma y como máximo cuatro más por registro.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de audio especializado.

## Casos de uso

- Análisis musical automatizado: procesar fragmentos de 30 segundos para extraer la rejilla rítmica y los downbeats, útil en musicología computacional y catalogación de archivos.
- Sincronización audiovisual: alinear visuales, luces o efectos con los pulsos detectados en una pista, usando las activaciones por fotograma a 50 fps.
- Producción musical asistida: generar marcadores de compás y pulso para DAWs o herramientas de edición a partir de la máscara de downbeat.
- Aplicaciones móviles o de escritorio en macOS/iOS: el paquete Core ML permite ejecutar en CPU sin dependencias de PyTorch, adecuado para apps nativas de Apple.
- Pipelines en servidor con ONNX Runtime: desplegar el modelo en servicios de análisis de audio sin necesidad de un entorno de deep learning completo, gracias al grafo autocontenido.
- Investigación reproducible: comparar las salidas ONNX y Core ML con la referencia PyTorch sobre los mismos registros, ya que el autor documenta la equivalencia de máscaras y la tolerancia de un fotograma.
- Herramientas de DJing o entrenamiento rítmico: detección de pulso en tiempo casi real por fragmentos para visualización de compás.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una validación cualitativa: en tres registros de referencia, la versión Core ML encuentra todos los pulsos y downbeats que encuentra PyTorch FP32, dentro de un fotograma, con como máximo cuatro más por registro.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecución en CPU (Core ML `cpuOnly`) y ONNX Runtime, con un repositorio de 0,1 GB.
- GPU recomendadas: no disponibles; no se documenta uso de GPU para este export.
- ¿Cabe en GPU de consumo? No se especifica; por tamaño (0,1 GB de repositorio) es probable que quepa en cualquier GPU de consumo, pero no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (modelo `explore_this_final0.onnx`, opset 18) y Core ML en macOS/iOS (`.mlpackage` con manifest, `.mlmodel` y `.bin`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Explore This! final0 (este) | Seguidor de pulso y compás, export ONNX/Core ML | Espectrograma log-mel 1 x 1500 x 128 (30 s) | Máscaras y activaciones de beat y downbeat (1 x 1500) | MIT | Hugging Face (jenila-ai) |
| Beat This! (JKU Linz) | Seguidor de pulso original en PyTorch | Espectrograma log-mel de Beat This! | Máscaras de beat y downbeat | no disponible en la información | GitHub CPJKU/beat_this |
| Explore This! (upstream) | Seguidor de pulso y compás en PyTorch | Espectrograma log-mel de Beat This! | Máscaras de beat y downbeat | no disponible en la información | GitHub CPJKU/explore_this |

No se dispone de datos de benchmarks ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, entrada, salida y licencia.

## Limitaciones y advertencias

- Modelo especializado en audio: no es un modelo de lenguaje ni admite texto, tool calling ni razonamiento general.
- Entrada fija de 30 segundos y 1 x 1500 x 128: no admite longitudes variables sin trocear el audio y recomponer la rejilla.
- La equivalencia con PyTorch está documentada solo sobre entradas de prueba y tres registros de referencia; puede haber divergencias en otros materiales.
- La versión Core ML está pensada para CPU (`cpuOnly`); no se documenta rendimiento en GPU o Neural Engine.
- No se detallan sesgos, composición del dataset de entrenamiento ni riesgos de alucinación (no aplica al ser una tarea de detección).
- Licencia MIT: permite uso comercial, pero conviene revisar el LICENSE del repositorio y las condiciones de los modelos upstream (Beat This! y Explore This!) antes de redistribuir.
- Idiomas soportados no disponibles; al ser un modelo de audio, la cobertura depende del tipo de música del dataset de entrenamiento, no documentado.

## Enlaces

- Hugging Face: https://huggingface.co/jenila-ai/explore-this-final0-onnx
- Repositorio upstream Explore This!: https://github.com/CPJKU/explore_this
- Repositorio Beat This!: https://github.com/CPJKU/beat_this
- Licencia: https://huggingface.co/jenila-ai/explore-this-final0-onnx/blob/main/LICENSE
- Uso comercial por Jenila: https://www.jenila.com
