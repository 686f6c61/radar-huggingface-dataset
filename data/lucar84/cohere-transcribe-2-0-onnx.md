# LucaR84/cohere-transcribe-2.0-onnx

## Resumen

cohere-transcribe-2.0-onnx es una conversión a formato ONNX con cuantización int8 del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs. La conversión la mantiene el usuario LucaR84 con el objetivo de ejecutar la transcripción en dispositivo (on-device) mediante onnxruntime, en concreto dentro de un fork personal de la aplicación PocketPal AI. El modelo base es un sistema ASR de arquitectura encoder-decoder con encoder Conformer y decoder transformer, orientado a transcripción multilingüe.

El paquete incluye dos grafos ONNX separados: un encoder de 48 capas Conformer con dimensión oculta 1280 que transforma las tramas log-mel normalizadas en las claves y valores de cross-attention de cada capa del decoder, y un decoder de 8 capas con dimensión oculta 1024, 8 cabezas de atención y 4 cabezas KV (GQA), dimensión de cabeza 128 y vocabulario de 16384 tokens. El tamaño total del repositorio es de 2,2 GB, dominado por el encoder int8 (aproximadamente 2 GB).

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un ASR multilingüe de calidad en entornos sin GPU, con un consumo de memoria moderado (unos 2,7 GB de pico en CPU para un clip de 35 segundos) y una fidelidad de transcripción verificada frente a las salidas del modelo original. Cubre 14 idiomas, incluido el español, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: encoder Conformer (48 capas, hidden 1280) + decoder transformer (8 capas, hidden 1024, 8 heads / 4 KV heads, head dim 128) |
| Parametros totales | no disponible (el repositorio ocupa 2,2 GB en int8; el recuento exacto de parametros del modelo base no se indica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el audio se procesa en fragmentos de hasta 35 s (corte cada 30 s en el punto mas silencioso de 100 ms) |
| Tipos de cuantizacion | int8 dinamica por canal en pesos de todas las MatMul y en el embedding de tokens; convoluciones depthwise, normalizaciones y softmax en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), grafos int8; tokenizer.json, config.json y processor_config.json sin cambios respecto al repositorio original |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura encoder-decoder típica de los sistemas ASR modernos basados en atención. El encoder es un Conformer de 48 capas con dimensión oculta 1280, que combina convoluciones y auto-atención para capturar dependencias locales y globales en la señal acústica. El decoder es un transformer de 8 capas con dimensión oculta 1024, 8 cabezas de atención y 4 cabezas KV (atención con consultas agrupadas), dimensión de cabeza 128 y vocabulario de 16384 tokens, que genera la transcripción de forma autorregresiva condicionada por las claves y valores de cross-attention producidos por el encoder.

La conversión se realizó desde los safetensors originales usando transformers (arquitectura cohere_asr_v2, versión de desarrollo 5.28) y PyTorch con atención eager (se advierte que sdpa en GPUs de Apple puede producir un primer token incorrecto). La exportación a ONNX se hizo con torch.onnx (exportador TorchScript) a opset 17, seguida de cuantización dinámica con onnxruntime: pesos int8 por canal en todas las MatMul y en el embedding, con las convoluciones 1x1 del encoder exportadas como MatMul para que también se cuantizaran. Los scripts de exportación y verificación están en `tools/cohere-onnx/` del fork de PocketPal. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF/DPO).

El front-end de audio replica el procesador original sin dither: pre-énfasis 0,97; STFT centrada con n_fft 512, ventana Hann simétrica de 400 muestras y hop 160; espectro de potencia; 128 filtros mel Slaney de 0 a 8 kHz; log(x + 2^-24); normalización por clip (media y desviación típica muestral + 1e-5). La entrada es mono a 16 kHz. La decodificación es greedy con un prompt fijo que incluye etiquetas de contexto, transcripción, puntuación, verbatim y idioma; se ejecuta el prompt completo en una llamada al decoder y después un token por llamada hasta la etiqueta de fin de texto.

## Capacidades

- Reconocimiento automático del habla (transcripción) multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección automática de idioma mediante la etiqueta unklang, fiable en clips de 4 segundos o más.
- Control de estilo de transcripción: modo verbatim (conserva muletillas y repeticiones) o modo clean (las elimina).
- Control de puntuación y mayúsculas mediante la etiqueta pnc.
- Procesamiento de audio largo mediante fragmentación en trozos de hasta 35 segundos, cortando en el punto más silencioso de 100 ms.
- Inferencia en CPU con onnxruntime, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones móviles: el modelo cabe en unos 2,7 GB de memoria pico en CPU y procesa clips de hasta 35 segundos, lo que permite integrarlo en apps on-device como PocketPal AI sin depender de la nube.
- Subtitulado y generación de actas multilingües: al cubrir 14 idiomas con detección automática, se puede transcribir audio en varios idiomas sin especificar el idioma de antemano, útil en entornos corporativos internacionales.
- Dictado por voz en herramientas de productividad: el modo clean elimina muletillas y repeticiones, lo que produce texto más limpio para insertar directamente en editores o formularios.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones largas fragmentándolas en trozos de 30-35 segundos permite construir índices de texto searchable sobre archivos de audio y vídeo.
- Atención al cliente y análisis de llamadas: la transcripción con puntuación facilita el análisis posterior de conversaciones grabadas para control de calidad o extracción de temas, ejecutándose en infraestructura CPU.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones de escritorio o móvil, aprovechando la cuantización int8 para reducir requisitos de hardware.
- Procesamiento por lotes en servidores sin GPU: al usar onnxruntime en CPU, se puede desplegar en contenedores estándar para transcribir grandes volúmenes de audio sin coste de GPU.

## Benchmarks y rendimiento

La model card documenta una verificación sobre los 28 clips de FLEURS del repositorio original (dos por idioma), comparando con las transcripciones de referencia del propio modelo de Cohere:

| Prueba | Resultado |
|---|---|
| Grafos float32 vs. transcripciones de Cohere | 28/28 idénticas |
| Grafos int8 vs. transcripciones de Cohere | 25/28 idénticas; las 3 diferencias son de puntuación (dos comas extra en árabe y español, paréntesis en lugar de comas en chino) |
| WER int8 frente a referencias FLEURS | 11,25 % (igual que las salidas propias de Cohere con normalización simple) |
| int8 con detección automática de idioma | 22/28 idénticas; +0,09 puntos de error |
| Memoria pico en CPU (clip de 35 s) | aproximadamente 2,7 GB |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2,7 GB de memoria pico en CPU para un clip de 35 segundos con onnxruntime; el encoder int8 ocupa unos 2 GB en disco y el decoder unos 152 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con onnxruntime. Cualquier GPU con soporte de onnxruntime podría acelerar la inferencia, pero no se documentan cifras.
- Cabe en GPU de consumo: sí, por tamaño de memoria (2,7 GB), aunque la model card no valida explícitamente el rendimiento en GPUs de consumo como RTX 4090.
- Opciones de despliegue: onnxruntime (CPU verificado); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles; solo se documenta el uso de memoria pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-onnx (esta ficha) | no disponible (2,2 GB int8) | clips de hasta 35 s | 14 | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0 (base) | no disponible | clips de hasta 35 s | 14 | Apache 2.0 | safetensors |
| Whisper large-v3 (referencia habitual) | 1550 M | ventana de 30 s | ~99 | MIT | safetensors, GGUF, etc. |
| Otros ASR multilingües de tamano medio | no disponible | no disponible | variable | variable | variable |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de datos de benchmarks comparativos directos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización int8 introduce diferencias menores de puntuación en algunos idiomas (comas extra en árabe y español, paréntesis en chino) respecto al modelo original.
- La detección automática de idioma solo es fiable en clips de 4 segundos o más; en clips más cortos conviene especificar el idioma manualmente.
- El audio debe fragmentarse en trozos de hasta 35 segundos; no se documenta el comportamiento en audio muy largo sin fragmentar.
- La conversión no está afiliada ni respaldada por Cohere; la responsabilidad del mantenimiento recae en el autor del repositorio (LucaR84), con 0 descargas y 0 likes en el momento de la consulta.
- No se dispone de información sobre sesgos del modelo base ni sobre tasas de alucinación en ASR; como todo sistema de transcripción, puede producir errores en audio con ruido, acentos marcados o vocabulario técnico.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente a Cohere y al autor de la conversión.
- El rendimiento en GPU no está verificado; el uso previsto es CPU con onnxruntime.

## Enlaces

- Hugging Face: https://huggingface.co/LucaR84/cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Fork de PocketPal AI con scripts de conversión (`tools/cohere-onnx/`): no disponible como URL en la información proporcionada
