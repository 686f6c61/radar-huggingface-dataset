# futo-org/asr4all-m-es

## Resumen

asr4all-m-es es un modelo de reconocimiento automático del habla (ASR) en castellano desarrollado por FUTO, una organización centrada en software de código abierto y privacidad. Se trata de un modelo de 55,7 millones de parámetros (50,3 M acústicos y 5,3 M para el módulo PCEC) diseñado específicamente para inferencia en dispositivos de borde, móviles y CPU, con modos de streaming de baja y alta latencia a partir de los mismos pesos. Su relevancia radica en que ofrece un rendimiento competitivo en WER (4,65 % de media en los conjuntos de prueba del Open ASR Leaderboard en español) con un factor de tiempo real (RTFx) muy superior al de modelos de tamaño comparable, gracias a una arquitectura propietaria optimizada para operaciones SIMD y NEON.

El modelo se distribuye junto con un pequeño modelo de lenguaje auxiliar (PCEC) que aplica puntuación, mayúsculas y corrección ligera de errores, y con un detector de actividad de voz (VAD) ultraligero de 2.537 parámetros basado en kiloVAD. La arquitectura combina bloques convolucionales DFSMN con atención LDSA y de ventana deslizante, en modalidad causal, con decodificación CTC sobre un vocabulario BPE de 256 tokens más blank, operando sobre características mel a 25 Hz. Está destilado de un profesor Granite-Speech CTC adaptado al español.

La licencia es futo-ethical-use-1.0, que permite uso comercial con restricciones éticas (por ejemplo, prohíbe la vigilancia masiva). El modelo solo soporta español y se exporta en múltiples formatos y cuantizaciones para transformers, ONNX y ExecuTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFSMN conv superblocks + LDSA y atención de ventana deslizante, causal squeeze-excitation (SE); CTC sobre BPE-256+blank; características mel a 25 Hz |
| Parametros totales | 55.732.961 (50,3 M acústicos + 5,3 M PCEC) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming con cachés de contexto izquierdo por capa; latencia configurable en tiempo de ejecución) |
| Tipos de cuantizacion | int8, fp32, bf16, fp16 (según backend y plataforma) |
| Idiomas soportados | español (es) |
| Licencia | futo-ethical-use-1.0 |
| Formato de pesos | safetensors, ONNX, ExecuTorch |

## Arquitectura y entrenamiento

La arquitectura es propietaria y combina bloques convolucionales DFSMN (Deep Feedforward Sequential Memory Networks) con atención LDSA (Long-term Dynamic Self-Attention) y atención de ventana deslizante, todo en modalidad causal con squeeze-excitation (SE) causal. La decodificación se realiza mediante CTC sobre un vocabulario BPE de 256 tokens más el token blank, con características mel extraídas a 25 Hz. El streaming se implementa mediante cachés de contexto izquierdo por capa, de modo que cada fotograma de audio se codifica una sola vez, lo que permite modos de baja y alta latencia configurables en tiempo de ejecución a partir de los mismos pesos.

El entrenamiento se basa en destilación de conocimiento (KD) desde un profesor Granite-Speech CTC adaptado al español, usando pérdida sobre logits y sobre estados ocultos. Los datos de entrenamiento incluyen los conjuntos espnet/yodas3, espnet/yodas-granary, facebook/voxpopuli, facebook/multilingual_librispeech, gttsehu/basque_parliament_1 y basis-ai/basis-conversations-1500. No se especifica en la información disponible el número total de tokens de audio ni si hubo etapas de RLHF o DPO (no aplica habitualmente en ASR). Como innovación destacable, el modelo incluye un VAD ultraligero de 2.537 parámetros basado en kiloVAD (arXiv:2607.25870), que procesa 1 segundo de audio y devuelve 21 predicciones a intervalos de 40 ms con 200 ms de contexto cada una.

## Capacidades

- Reconocimiento automático del habla en español con decodificación CTC.
- Streaming con latencia configurable en tiempo de ejecución (modos de baja y alta latencia desde los mismos pesos).
- Puntuación, capitalización y corrección ligera de errores mediante el módulo PCEC (modelo de lenguaje auxiliar).
- Detección de actividad de voz (VAD) ultraligera e independiente del ASR, útil para wake detection o activación del ASR.
- Inferencia optimizada para CPU con delegación a operaciones SIMD y NEON.
- Exportación a múltiples runtimes: transformers, ONNX, ExecuTorch, OpenVINO, CUDA.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo puramente ASR).
- Capacidad multilingüe limitada al español exclusivamente.

## Casos de uso

- Transcripción en dispositivos móviles: el modelo cabe en un teléfono y funciona con ExecuTorch int8 en CPU, con RTFx de 7,6 a 17,5 en Pixel 4 y Pixel 10 respectivamente, lo que permite dictado y notas de voz sin conexión.
- Subtitulado en tiempo real: el modo streaming de baja latencia (stream_c16r4) permite generar subtítulos con retardo mínimo en aplicaciones de videollamada o retransmisión, gracias a las cachés de contexto izquierdo por capa.
- Asistentes de voz embebidos: la combinación de VAD ultraligero (2.537 parámetros) y ASR permite implementar wake detection y activación por voz en dispositivos de bajo consumo sin depender de la nube.
- Transcripción de reuniones y conversaciones: el módulo PCEC añade puntuación y mayúsculas, lo que mejora la legibilidad de las transcripciones largas en aplicaciones de productividad.
- Análisis de llamadas en centros de contacto: el modelo puede transcribir audio telefónico en español en servidores CPU (RTFx de 24,6 a 64,7 en i9-12900K con ExecuTorch int8) para análisis posterior de calidad y cumplimiento.
- Accesibilidad para personas con discapacidad auditiva: integración en aplicaciones de transcripción en vivo sobre Raspberry Pi 4 (RTFx de 1,2 a 2,4) para paneles informativos o quioscos de bajo coste.
- Procesamiento por lotes en GPU: con CUDA y batch 16 en RTX 6000 Max-Q se alcanza un RTFx de aproximadamente 28.000, adecuado para transcribir grandes volúmenes de archivos de audio en pipelines de datos.

## Benchmarks y rendimiento

Resultados de WER (%) en los conjuntos de prueba del Open ASR Leaderboard en español, con el normalizador propio del leaderboard (c256r32, menor es mejor):

| Conjunto de datos | CTC simple WER % | Con PCEC |
|---|---|---|
| Common Voice (CoVoST 2 test) | 5,87 | 5,79 |
| MLS | 4,19 | 4,13 |
| FLEURS | 4,10 | 4,02 |
| Media | 4,72 | 4,65 |

RTFx (un solo hilo, mayor es mejor, clip de 120 s, mediana de 3 ejecuciones):

| Plataforma | Backend | stream_c16r4 RTFx | stream_c512r8 RTFx |
|---|---|---|---|
| Pixel 4 | executorch-xnnpack int8 | 7,6 | 16,5 |
| Pixel 10 | executorch-xnnpack int8 | 17,5 | 50,3 |
| Raspberry Pi 4 | executorch-xnnpack int8 | 1,2 | 2,4 |
| i9-12900K | executorch-xnnpack int8 | 24,6 | 64,7 |
| i9-12900K | executorch-xnnpack fp32 | 14,5 | 39,8 |
| i9-12900K | openvino fp32 | 16,7 | 44,2 |
| Ryzen 7 PRO 8700GE | openvino bf16 | 24,6 | 75,8 |
| i9-12900K | openvino-igpu fp16 | 9,8 | 43,0 |
| RTX 6000 Max-Q (batch 16) | cuda | 28.412,8 | 27.988,3 |

El módulo PCEC añade entre un 2 % y un 7 % de tiempo de inferencia en x86 a un hilo. Las filas de RTFx se midieron con el modelo medium en inglés, que comparte arquitectura y coste computacional por fotograma; solo difieren los vocabularios.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 55,7 M de parámetros, los pesos en fp32 ocupan aproximadamente 223 MB, en fp16 unos 111 MB y en int8 unos 56 MB. La VRAM necesaria es mínima y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo está optimizado para CPU; en GPU se ha probado con RTX 6000 Max-Q (CUDA, batch 16). Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero el rendimiento en GPU no es el objetivo principal del diseño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en iGPU (se reporta openvino-igpu fp16 en i9-12900K).
- Opciones de despliegue: transformers (one-shot y streaming), ONNX Runtime, ExecuTorch (xnnpack), OpenVINO, CUDA. No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a este tipo de modelo ASR.
- Latencia y throughput estimados: RTFx de 1,2 a 75,8 en CPU de un solo hilo según plataforma y configuración de streaming; RTFx de aproximadamente 28.000 en RTX 6000 Max-Q con batch 16. El VAD procesa 1 s de audio por llamada con 21 predicciones a intervalos de 40 ms.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables (por ejemplo, Whisper small/medium, Wav2Vec2 en español) medidos con el mismo normalizador y en las mismas condiciones, por lo que no es posible establecer una comparativa numérica fiable. Como referencia cualitativa, el modelo compite en la categoría de ASR en español de tamaño pequeño (decenas de millones de parámetros) orientado a inferencia en CPU y dispositivos de borde, donde sus principales ventajas declaradas son el streaming nativo con latencia configurable, el bajo consumo y el alto RTFx en CPU.

| Modelo | Parámetros | Contexto | WER español | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asr4all-m-es | 55,7 M | streaming configurable | 4,65 % (media OAL) | futo-ethical-use-1.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta español; no es multilingüe.
- Es un modelo ASR puro: no soporta tool calling, agentes ni razonamiento; el módulo PCEC solo añade puntuación, mayúsculas y corrección ligera.
- Riesgo de alucinación y errores en audio con ruido, acentos no representados en el entrenamiento o solapamiento de hablantes; el WER reportado corresponde a conjuntos de prueba específicos y puede degradarse en dominios distintos.
- La licencia futo-ethical-use-1.0 permite uso comercial pero impone restricciones éticas, incluyendo la prohibición de vigilancia masiva; es necesario revisar el texto completo de la licencia antes de desplegarlo en producción.
- Los resultados de RTFx se midieron con el modelo medium en inglés de la misma familia, no directamente con este modelo en español; el autor indica que la arquitectura y el coste por fotograma son idénticos, pero solo difieren los vocabularios.
- Los benchmarks declarados en el model-index no están verificados (verified: false).
- La longitud de contexto no está especificada; el streaming depende de las cachés de contexto izquierdo por capa y de la configuración de latencia elegida.
- No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset, lo que dificulta evaluar la cobertura de acentos y dominios.

## Enlaces

- Hugging Face: https://huggingface.co/futo-org/asr4all-m-es
- Paper de kiloVAD: https://arxiv.org/abs/2607.25870
- Licencia: futo-ethical-use-1.0 (archivo LICENSE en el repositorio de Hugging Face)
- Repositorio de FUTO: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
