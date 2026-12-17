# geobasinas/tinyasr-el-onnx

## Resumen

tinyasr-el-onnx es una conversión a formato ONNX del checkpoint oficial TinyASR para griego (código de idioma `el`), publicado por el usuario geobasinas. Se trata de un modelo de reconocimiento automático del habla (ASR) basado en arquitectura TDT (Token-and-Duration Transducer), la misma familia empleada por modelos como NVIDIA Parakeet TDT, pero en una variante compacta orientada a inferencia ligera.

El repositorio contiene tres grafos ONNX separados que reproducen el pipeline completo del transducer: un encoder que recibe características mel de 80 bins y produce tramas, un predictor que toma los últimos tokens de contexto y devuelve el estado del decodificador, y un joiner que combina trama y estado para emitir logits de token y de duración. El vocabulario se distribuye aparte en un fichero `tokens.json` que mapea identificadores a piezas de texto.

Su relevancia radica en que permite ejecutar ASR en griego sin depender de PyTorch ni de frameworks pesados, lo que facilita el despliegue en entornos con recursos limitados o en pipelines de inferencia en el borde. El tamaño del repositorio es de 0,3 GB y la licencia es GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT transducer (encoder + predictor + joiner) en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (conversion desde pesos float32) |
| Idiomas soportados | griego (el) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (encoder.onnx, predictor.onnx, joiner.onnx) + tokens.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT (Token-and-Duration Transducer), un transducer que predice conjuntamente el token emitido y su duración, lo que permite saltar tramas de audio y reducir el coste computacional frente a transducers clásicos. La conversión a ONNX separa el modelo en tres grafos: el encoder procesa entradas mel de 80 bins y devuelve representaciones por trama; el predictor consume los tokens de contexto previos y produce el estado del decodificador; y el joiner combina ambos para generar logits de token y de duración.

Según la model card, la conversión se realizó únicamente a partir de los pesos oficiales en `float32`, y se recomienda verificar el resultado mediante decodificación greedy contra la transcripción de referencia del repositorio de entrenamiento. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en griego moderno.
- Decodificación greedy con predicción conjunta de token y duración (TDT).
- Inferencia mediante ONNX Runtime, sin dependencia de PyTorch.
- Pipeline de tres grafos que permite ejecutar cada componente por separado.
- Mapeo de identificadores a piezas de texto mediante `tokens.json`.
- No se documentan capacidades de tool calling, agentes, visión, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripción de audio en griego en aplicaciones de escritorio o móviles: al estar en ONNX, el modelo puede integrarse en clientes ligeros que no dispongan de GPU ni de PyTorch, ejecutando los tres grafos con ONNX Runtime.
- Subtitulado y generación de actas en entornos con recursos limitados: el tamaño compacto del repositorio (0,3 GB) permite desplegar el modelo en servidores pequeños o dispositivos embebidos para transcribir reuniones o grabaciones en griego.
- Pipelines de procesamiento por lotes en CPU: la separación en encoder, predictor y joiner facilita encadenar la inferencia sobre lotes de audio sin cargar un framework de deep learning completo.
- Integración en sistemas de atención al cliente en griego: el modelo puede alimentar un módulo de transcripción previo a un sistema de gestión de conversaciones, siempre que se valide la precisión con la transcripción de referencia.
- Investigación y reproducción de resultados: al ser una conversión verificable contra el checkpoint oficial, sirve como base para experimentos de decodificación o comparativas de rendimiento en ONNX Runtime.
- Evaluación de despliegue en el borde: permite medir latencia y consumo en dispositivos sin GPU antes de optar por variantes cuantizadas o modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,3 GB en disco y el modelo es compacto, por lo que es probable que quepa en memoria de CPU, pero no se documenta la huella exacta.
- GPU recomendadas: no disponible; al ser ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño del repositorio sugiere que sí.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyasr-el-onnx | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX) |
| Whisper (variantes pequeñas) | no disponible en la informacion | no disponible | no disponible | MIT (según versión) | Hugging Face |
| NVIDIA Parakeet TDT | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face / NGC |

No se dispone de datos comparativos de rendimiento en la información proporcionada; la comparativa se limita a la categoría (ASR en griego, arquitectura transducer) y al formato de despliegue.

## Limitaciones y advertencias

- Solo soporta griego (`el`); no se documentan otros idiomas.
- La licencia GPL-3.0 impone obligaciones de copyleft para uso comercial y distribución de derivados; conviene revisar su compatibilidad con el producto final.
- La model card recomienda verificar la conversión mediante decodificación greedy contra la transcripción de referencia; no se aportan métricas de precisión (WER/CER).
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en un único idioma puede presentar sesgos propios del corpus de entrenamiento.
- Riesgo de alucinación en audio con ruido, acentos no representados o vocabulario técnico fuera del dominio de entrenamiento; no se cuantifica.
- No se especifican limitaciones de longitud de contexto ni de duración máxima de audio.
- Al ser una conversión de terceros, la trazabilidad y el soporte dependen del autor del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/geobasinas/tinyasr-el-onnx
- Repositorio de entrenamiento de referencia: no disponible en la información proporcionada.
- Paper o blog del modelo: no disponible en la información proporcionada.
