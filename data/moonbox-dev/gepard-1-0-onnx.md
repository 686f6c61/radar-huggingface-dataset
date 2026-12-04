# moonbox-dev/gepard-1.0-ONNX

## Resumen

Gepard 1.0 ONNX es la conversión a ONNX Runtime del modelo de síntesis de voz Gepard 1.0, desarrollado originalmente por nineninesix y empaquetado por Moonbox para su uso en dispositivo (CPU, CUDA, DirectML). Se trata de un sistema de text-to-speech con clonación de voz que genera audio a 22,05 kHz a partir de unos pocos segundos de audio de referencia, sin necesidad de transcripción del mismo. El modelo cubre inglés, español, portugués y neerlandés, y está pensado para síntesis con flujo de streaming.

El modelo base combina un backbone tipo transformer Qwen3.5 de 14 capas con atención completa, 1024 dimensiones y 8 cabezas de consulta frente a 2 de clave-valor, junto con un códec neuronal NVIDIA NeMo NanoCodec que opera a 21,5 frames por segundo. La conversión a ONNX separa el sistema en seis grafos independientes (llm, embed, frame_embed, ref_compressor, codec_enc y codec_dec) más un script `pipeline.py` en numpy que reproduce el bucle de generación del runtime original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de clonación de voz en hardware modesto sin depender de PyTorch, con una degradación de calidad acotada y medida. El repositorio ocupa 1,3 GB y la build fp16 mantiene un WER de 2,51 % frente al 1,91 % del original en el conjunto de evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (14 capas de atención completa, 1024 de ancho, 8 cabezas de consulta / 2 de clave-valor de 256) + códec NVIDIA NeMo NanoCodec + Q-Former de 2 bloques para el compresor de referencia |
| Parametros totales | no disponible (el repo pesa 1,3 GB; la build fp16 ocupa 1,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos en fp16 con aritmética fp32); se probó una build con pesos MatMul del backbone en 4 bits (MatMulNBits, bloque 32) que no se publicó |
| Idiomas soportados | inglés, español, portugués, neerlandés |
| Licencia | apache-2.0-and-nvidia-open-model-license (ver NOTICE) |
| Formato de pesos | ONNX (seis grafos: llm, embed, frame_embed, ref_compressor, codec_enc, codec_dec) + tokenizer.json + pipeline.py |

## Arquitectura y entrenamiento

La arquitectura consta de un backbone autorregresivo Qwen3.5 con 14 capas de atención completa, dimensión oculta de 1024, 8 cabezas de consulta y 2 de clave-valor de 256 dimensiones cada una, con salida de atención con compuerta (gated attention output). Sobre el backbone se añaden 32 cabezas de codebook y una cabeza de parada que operan en la última posición. El códec es NVIDIA NeMo NanoCodec a 22,05 kHz, 21,5 frames por segundo, con 8 grupos de 4 dimensiones FSQ, lo que produce 32 códigos por frame. El compresor de referencia es un Q-Former de 2 bloques que convierte los códigos de un clip de referencia [1, T, 32] en 8 tokens de hablante [1, 8, 1024].

El bucle de generación muestrea cada uno de los 32 códigos por frame de forma independiente con temperatura 0,3, y se detiene cuando la probabilidad de la cabeza de parada supera 0,5, con un máximo de 2000 frames. El pipeline realiza la carga y remuestreo del audio de referencia (soxr de alta calidad, equivalente a `librosa.load`), recorta a 15 segundos y aplica el tokenizador con el esquema de repetición de texto corto del checkpoint. La guía de texto opcional del modelo original (`cfg_scale` mayor que 1, desactivada por defecto) no está portada a esta build. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a 22,05 kHz en inglés, español, portugués y neerlandés.
- Clonación de voz a partir de unos pocos segundos de audio de referencia, sin necesidad de transcripción del mismo.
- Codificación de referencia reutilizable: `encode_reference` permite codificar una voz una vez y reutilizarla en múltiples síntesis.
- Generación con semilla reproducible en numpy (misma semilla produce el mismo audio en esta build, aunque no coincide con el resultado de PyTorch con la misma semilla).
- Síntesis orientada a streaming (el modelo base se describe como streaming-first).
- Ejecución en CPU, CUDA y DirectML mediante ONNX Runtime.
- No incluye tool calling, function calling, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para audiolibros y narración: el modelo permite generar narraciones con una voz concreta a partir de una muestra corta de referencia, manteniendo coherencia de timbre entre capítulos gracias a la reutilización de los códigos de referencia codificados una sola vez.
- Atención al cliente con voz sintética personalizada: se puede generar una voz de marca consistente para respuestas automatizadas en inglés, español, portugués o neerlandés, ejecutando el modelo en CPU o GPU local sin depender de servicios en la nube.
- Generación de locuciones para vídeo y publicidad: la síntesis a 22,05 kHz y el soporte multilingüe permiten producir pistas de voz para contenido en varios idiomas desde un mismo pipeline ONNX.
- Accesibilidad y lectura de textos: conversión de documentos y contenido web a audio con una voz clonada del propio usuario, útil para personas con dificultades de lectura o visión.
- Prototipado de asistentes de voz en dispositivo: la build ONNX con ONNX Runtime (CPU, CUDA, DirectML) permite integrar TTS en aplicaciones de escritorio o edge sin PyTorch, con un footprint de 1,2 GB en fp16.
- Doblaje y localización de contenido: el soporte de cuatro idiomas y la clonación de voz facilitan generar versiones localizadas de un mismo material preservando las características del hablante original.
- Investigación en síntesis de voz: la separación en seis grafos ONNX y el pipeline en numpy facilitan la inspección y modificación del bucle de muestreo, el códec o el compresor de referencia.

## Benchmarks y rendimiento

Datos del conjunto de evaluación TTS de Moonbox (clonación de voz de frases en inglés y chino a partir de un prompt de LibriSpeech y otro de AISHELL-1), comparando la build fp16 con el modelo PyTorch original:

| Metrica | fp16 ONNX | Original PyTorch |
|---|---|---|
| WER (inglés, seeds 0-23) | 2,51 % | 1,91 % |
| Similitud de hablante | 0,866 | 0,869 |
| DNSMOS | 3,03 | 3,08 |
| Clips desbocados (runaway) | 2 de 144 | 2 de 144 |
| RTF (CUDA) | 0,51 | 1,36 |
| Teacher forced sobre frames del original | 99,2 % de coincidencia en el mismo sorteo; ninguna decisión de parada cambió | referencia |

La build de 4 bits probada y no publicada alcanzó un WER de 4,3 %. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: la build fp16 ocupa 1,2 GB en disco; en inferencia, la carga de los seis grafos más las cachés de clave-valor requiere del orden de 1,5 a 2,5 GB de memoria, aunque no se especifica una cifra oficial.
- GPU recomendadas: no se indican modelos concretos; el autor valida CUDA y DirectML, por lo que son aptas GPU NVIDIA con soporte CUDA y GPU con DirectML en Windows.
- Cabe en GPU de consumo: sí, por el tamaño de los grafos (el mayor es `embed.onnx` con 508,6 MB y `llm.onnx.data` con 514,3 MB), es viable en GPU de consumo con al menos 4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU), onnxruntime-gpu (CUDA) y DirectML; el pipeline requiere numpy, onnxruntime, tokenizers, soundfile y soxr.
- Latencia y throughput: RTF de 0,51 en CUDA (frente a 1,36 del original), es decir, aproximadamente el doble de rápido que tiempo real en la GPU de prueba. No se proporcionan cifras para CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan características estructurales con alternativas habituales de TTS con clonación de voz, marcando como no disponible lo que no se ha podido verificar:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Gepard 1.0 ONNX (esta ficha) | no disponible (repo 1,3 GB) | no disponible | inglés, español, portugués, neerlandés | apache-2.0 + NVIDIA open model | ONNX |
| Gepard 1.0 (PyTorch, original) | no disponible | no disponible | inglés, español, portugués, neerlandés | no disponible | PyTorch |
| Alternativas de TTS con clonación | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La guía de texto opcional del original (`cfg_scale` mayor que 1) no está portada, por lo que no se puede ajustar la fidelidad al texto mediante ese parámetro.
- La reproducibilidad por semilla no coincide con la de PyTorch: una misma semilla da el mismo audio en esta build, pero no el mismo que el modelo original.
- El WER empeora ligeramente respecto al original (2,51 % frente a 1,91 %) y la similitud de hablante y DNSMOS bajan de forma marginal.
- Se observaron 2 clips desbocados de 144 en la evaluación, igual que en el original; conviene monitorizar la duración de salida en producción.
- No se dispone de información sobre sesgos del modelo, riesgo de alucinación en la transcripción ni limitaciones de contexto o idioma más allá de los cuatro idiomas declarados.
- La licencia combina Apache 2.0 con la NVIDIA Open Model License, lo que impone condiciones adicionales para uso comercial; es necesario revisar el archivo NOTICE antes de desplegar.
- El modelo base es de terceros (nineninesix); esta build es una cuantización/comversión no oficial del autor original.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.
- El recorte del audio de referencia a 15 segundos limita la cantidad de información de hablante disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moonbox-dev/gepard-1.0-ONNX
- Modelo base: https://huggingface.co/nineninesix/gepard-1.0
- Licencia (NOTICE): https://huggingface.co/moonbox-dev/gepard-1.0-ONNX/blob/main/NOTICE
- Referencias arXiv citadas en los tags: arXiv:2609.04222, arXiv:2309.06180, arXiv:2307.08691, arXiv:2508.05835, arXiv:2309.15505, arXiv:2406.17957, arXiv:2207.12598, arXiv:2305.18290, arXiv:2405.14734, arXiv:2301.12597, arXiv:2004.11362, arXiv:2505.19462, arXiv:2212.04356, arXiv:2501.15907, arXiv:2506.09827, arXiv:2110.13900
