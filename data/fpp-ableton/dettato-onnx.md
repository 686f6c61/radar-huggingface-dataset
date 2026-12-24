# fpp-ableton/dettato-onnx

## Resumen

`dettato-onnx` es una exportación a ONNX Runtime de la pipeline de transcripción musical automática (audio a MIDI) del proyecto **dettato**, desarrollado originalmente por KobiMusic (Nathan Mills) bajo licencia Apache-2.0. El repositorio, publicado por el usuario `fpp-ableton`, empaqueta en cuatro grafos ONNX las cuatro etapas del pipeline: un transcriptor de notas con tono (88 teclas de piano, dos voces por tecla), un modelo de percusión (batería y percusión orquestal), un reparador de evidencias que corrige notas erróneas y un agrupador que asigna cada nota a una pista de instrumento.

El objetivo de esta exportación es ejecutar la pipeline completa en CPU sin depender de PyTorch, por ejemplo mediante `onnxruntime-node`. Los pesos y la red son idénticos a los del modelo original; los cambios se limitan al formato de exportación y a algunos ajustes de front-end. El repositorio ocupa 0,3 GB en total y los grafos están en fp32.

Su relevancia radica en que permite integrar transcripción musical polifónica de alta fidelidad en entornos sin GPU (estaciones de audio digital, plugins, herramientas web o servidores modestos) manteniendo la arquitectura y el comportamiento del modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 4 redes neuronales (transcriptor con front-end log-frecuencia armónico, red de batería con router y 3 expertos orquestales, reparador de evidencias tipo transformer a nivel de nota, agrupador de pistas) |
| Parametros totales | No disponible (tamaños de grafo: transcriber 81,9 MB, drums 47,6 MB, transcriber-taps 81,9 MB, grouper 32,1 MB + head JSON 0,8 MB, evidence 20,0 MB, todos fp32) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventanas de 8 s (transcriptor y reparador), 24 s (agrupador) y longitud variable con atención sobre toda la grabación (batería) |
| Tipos de cuantizacion | No disponible (los grafos están exportados en fp32) |
| Idiomas soportados | No disponible (modelo de audio a MIDI, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecutado con onnxruntime / onnxruntime-node) |

## Arquitectura y entrenamiento

La pipeline se compone de cuatro etapas encadenadas. El **transcriptor** procesa ventanas de 8 s a 16 kHz mono (`audio` de forma `[1, 128000]`) con un front-end de log-frecuencia armónico integrado en el grafo y produce mapas de probabilidad `[1, 6, 400, 88]` para onset, frame y offset en dos voces por tecla (MIDI 21 a 108). El **modelo de batería** recibe audio a 44,1 kHz y 16 kHz, incorpora normalización −18 dBFS y tres front-ends de log-espectrograma, y combina una red de kit de batería con tres expertos orquestales seleccionados mediante un router; su atención opera sobre toda la grabación, por lo que la memoria crece de forma cuadrática con la duración. El **reparador de evidencias** es un transformer a nivel de nota que recibe características de vecindad entre notas, recibe también fase de rejilla de beat y correcciones de onset, duración e inserciones. El **agrupador** clasifica notas en 73 clases de instrumento y produce embeddings de pista de 32 dimensiones a partir de estados ocultos del transcriptor (`transcriber-taps.onnx`).

No se dispone de información sobre el conjunto de entrenamiento, número de tokens, composición del dataset ni si se empleó RLHF o DPO: el repositorio es únicamente una exportación. Como detalle diferencial respecto al original, el suavizador PCEN del agrupador se implementa como un FIR causal exacto en lugar de una convolución FFT, lo que introduce una diferencia de ~0,2 en logits de magnitud ~17 (concordancia de argmax del 99–100 % en entradas aleatorias) sin impacto apreciable en los resultados de extremo a extremo. También se incluye un script de exportación para los grafos principal y del reparador.

## Capacidades

- Transcripción polifónica de audio a MIDI con 88 teclas de piano y dos voces simultáneas por tecla.
- Detección de golpes de batería (kit) y percusión orquestal (timpani y expertos orquestales) con gestión de velocidades.
- Agrupación de notas en pistas de instrumento (73 clases) y generación de embeddings de pista.
- Reparación de evidencias: eliminación de notas falsas, corrección de onsets y duraciones, inserción de notas omitidas.
- Procesamiento por ventanas solapadas con ponderación Hann y decodificación por picos (onset ≥ 0,25, segunda voz ≥ 0,3, offset ≥ 0,3, frame ≥ 0,4).
- Ejecución en CPU sin PyTorch, compatible con `onnxruntime` y `onnxruntime-node`.
- No se documentan capacidades de generación de texto, razonamiento, visión ni tool calling: el modelo es estrictamente de transcripción musical.

## Casos de uso

- **Plugins y DAWs sin GPU**: integrar la transcripción de un clip de audio en un plugin de escritorio (por ejemplo mediante `onnxruntime-node`) para generar MIDI al instante sin depender de CUDA ni de PyTorch.
- **Separcación de pistas en proyectos musicales**: usar el agrupador y los embeddings de pista para distribuir automáticamente las notas transcritas en 73 categorías de instrumento y producir sesiones multitrack listas para mezclar.
- **Transcripción de batería y percusión para libros de partituras**: extraer eventos de batería (kit o percusión orquestal según el router) y exportarlos a notación MIDI para docentes, bateristas o productores.
- **Corrección automática de transcripciones imperfectas**: aplicar el reparador de evidencias sobre transcripciones preliminares para eliminar notas falsas, ajustar onsets y recuperar notas omitidas antes de la edición humana.
- **Archivo y digitalización de música histórica**: convertir grabaciones de piano (solas o dúos por tecla) a MIDI con ventanas de 8 s y solapamiento configurable para conservar precisión con throughput doble al hop de referencia.
- **Investigación en MIR (Music Information Retrieval)**: usar los grafos `transcriber-taps.onnx` y `grouper.onnx` como extractores de características de audio y nota en pipelines experimentales de análisis musical sin montar un stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el hop de 4 s es aproximadamente el doble de rápido que el de referencia (2 s) con una concordancia de notas del 97–100 % en los clips probados, y que el grouper exportado mantiene el 99–100 % de acuerdo de argmax con la versión PyTorch sobre entradas aleatorias.

## Requisitos de hardware

- **VRAM**: no aplica en CPU; los grafos están en fp32 con tamaños de 81,9 MB, 47,6 MB, 81,9 MB, 32,1 MB y 20,0 MB. En GPU, el cuello de botella es la memoria de activaciones, especialmente del modelo de batería (atención cuadrática en frames sobre toda la grabación).
- **GPU recomendadas**: no se especifican; el modelo está pensado para CPU. GPU consumer o profesional podría ejecutar los grafos ONNX con onnxruntime-gpu, pero no hay cifras publicadas.
- **Consumer GPU**: no hay datos de VRAM específicos; por tamaño de pesos (≈0,26 GB en fp32) cabría en cualquier GPU con ≥2 GB libres salvo por las activaciones del modelo de batería en audio largo.
- **Despliegue**: onnxruntime (Python) y onnxruntime-node (JavaScript/Node). Otros runtimes compatibles con ONNX (TGI, vLLM, llama.cpp, Ollama) no son aplicables a este tipo de modelo.
- **Latencia y throughput**: el hop de 4 s duplica la velocidad frente al de referencia (2 s) con 97–100 % de concordancia de notas; no se publican cifras absolutas de latencia ni frames por segundo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de transcripción musical ONNX; las alternativas de la misma familia (`kobimusic/dettato`, `dettato-drums`, `dettato-grouper`, `dettato-evidence`) son los modelos base a los que corresponde este repositorio.

| Modelo | Relación | Licencia | Formato |
|---|---|---|---|
| fpp-ableton/dettato-onnx | Este repositorio | Apache-2.0 | ONNX |
| kobimusic/dettato | Modelo base | Apache-2.0 | No disponible |
| kobimusic/dettato-drums | Modelo base de la parte de batería | Apache-2.0 | No disponible |
| kobimusic/dettato-grouper | Modelo base del agrupador | Apache-2.0 | No disponible |
| kobimusic/dettato-evidence | Modelo base del reparador | Apache-2.0 | No disponible |

## Limitaciones y advertencias

- **Repositorio no oficial**: el autor de la exportación (`fpp-ableton`) declara que no está afiliado ni respaldado por KobiMusic; el crédito del modelo corresponde a Nathan Mills.
- **Sin datos de entrenamiento ni evaluación**: no hay información sobre sesgos, idiomas o rendimiento en dominios concretos.
- **Fuente de audio de la batería**: el modelo explora la banda 7,8–20 kHz; solo debe usarse con fuentes grabadas a 40 kHz o más. Audio de menor tasa producirá detecciones degradadas o nulas.
- **Memoria en el modelo de batería**: la atención se ejecuta sobre toda la grabación, con crecimiento cuadrático en el número de frames; audio largo puede agotar la memoria disponible.
- **Diferencia numérica en el agrupador**: el cambio del suavizador PCEN por un FIR causal provoca desviaciones de ~0,2 en logits (~17 de magnitud) respecto a PyTorch.
- **Dependencias de posprocesado**: la decodificación de picos, agregación de ventanas, clustering y nombrado de pistas residen en código Python/JS de la referencia, no en los grados ONNX; hay que portarlas para uso en producción.
- **Licencia Apache-2.0**: permite uso comercial, pero es obligatorio conservar el fichero NOTICE con la atribución al autor original y la lista de cambios.
- **Modelo estrictamente de audio a MIDI**: no debe usarse para generación de texto u otras tareas fuera del dominio de transcripción musical.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fpp-ableton/dettato-onnx
- Modelo base: https://huggingface.co/kobimusic/dettato
- Modelo de batería: https://huggingface.co/kobimusic/dettato-drums
- Modelo agrupador: https://huggingface.co/kobimusic/dettato-grouper
- Modelo reparador de evidencias: https://huggingface.co/kobimusic/dettato-evidence
- Repositorio de código de dettato: https://github.com/kobimusic/dettato
- Decodificador del transcriptor: https://github.com/kobimusic/dettato/tree/main/src/dettato/transcriber
- Inferencia del modelo de batería: https://github.com/kobimusic/dettato/blob/main/src/dettato/drums/infer.py
- Código del agrupador: https://github.com/kobimusic/dettato/blob/main/src/dettato/grouper/core.py
- Código del reparador de evidencias: https://github.com/kobimusic/dettato/blob/main/src/dettato/evidence/model.py
