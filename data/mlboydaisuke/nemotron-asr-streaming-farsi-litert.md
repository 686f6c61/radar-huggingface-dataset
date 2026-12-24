# mlboydaisuke/nemotron-asr-streaming-farsi-LiteRT

## Resumen

nemotron-asr-streaming-farsi-LiteRT es una conversión a LiteRT (`.tflite`) del modelo de reconocimiento automático de voz en streaming para persa/farsi `mehdi-hf/nemotron-asr-streaming-farsi`, a su vez un ajuste fino de `nvidia/nemotron-3.5-asr-streaming-0.6b`. El autor de la conversión es `mlboydaisuke` y el objetivo es ejecutar transcripción de audio persa en dispositivos Android, aprovechando NPU, GPU o CPU mediante la API C de LiteRT, sin dependencia de NeMo en tiempo de inferencia.

El modelo mantiene el diseño streaming del original: un encoder FastConformer con caches, un decodificador RNN-T y un prompt de idioma (`fa-IR`), con un tokenizador persa de 1.024 piezas y decodificador nuevos. Procesa audio de 16 kHz en trozos de 320 ms con un look-ahead de 0,32 s (lookahead 3) y devuelve 4 frames del encoder por chunk. Según la model card, en un Galaxy S26 un chunk tarda una mediana de 26,6 ms en NPU, 60,3 ms en GPU y 58,5 ms en CPU con aritmética float16; en las 852 utterances del split de test persa de FLEURS obtiene un WER del 9,138 % en NPU frente al 9,045 % del original en float32 con PyTorch.

Es relevante porque demuestra que un ASR streaming de calidad puede desplegarse íntegramente en un móvil con pesos cuantizados a float16 y grafos separados por backend, lo que facilita aplicaciones offline de transcripción persa con baja latencia. El repositorio ocupa 6,0 GB e incluye variantes float16 para CPU, GPU y NPU, además de una variante float32 para escritorio, el tokenizador, la configuración del procesador, un runner de línea de comandos para Android y scripts auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer cache-aware en streaming (24 capas, 1.024 dimensiones) con decodificador RNN-T (prediction network y joint network) y prompt de idioma |
| Parametros totales | No disponible de forma exacta; el modelo base se denomina nemotron-3.5-asr-streaming-0.6b (referencia a ~0,6 B); el conformer float32 ocupa 2.350.467.936 bytes y el decodificador 33.159.144 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No es un modelo de contexto de texto; ventana de streaming con look-ahead de 0,32 s, chunks de 320 ms y caches de atención de 56 frames por capa |
| Tipos de cuantizacion | Float16 (con reescalado de entradas de LayerNorm para evitar desbordamiento) y float32; no se documentan int8 ni otras cuantizaciones |
| Idiomas soportados | Persa/farsi (`fa`), con prompt `fa-IR` |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`, etiqueta `license: other` en el repo) |
| Formato de pesos | LiteRT / TFLite (`.tflite`) para mel, preprocesado, conformer y decoder; `tokenizer.json` y `processor_config.json` en el host |

## Arquitectura y entrenamiento

La arquitectura es un encoder FastConformer de 24 capas con atención y convoluciones cache-aware, seguido de un decodificador RNN-T. El pipeline de inferencia es: audio mono a 16 kHz, troceado en chunks de 320 ms, extracción de log-mel, submuestreo 8x y conformer con caches de atención (claves y valores de los últimos 56 frames por capa) y de convolución. Cada cache es entrada y salida del grafo, de modo que el host propaga el estado entre chunks. El decodificador RNN-T aplica decodificación greedy sobre la salida del encoder (`enc_proj`, 640 dimensiones por frame).

El modelo base fue entrenado por NVIDIA (`nvidia/nemotron-3.5-asr-streaming-0.6b`) y ajustado al persa por `mehdi-hf`, que introdujo un tokenizador persa nuevo de 1.024 piezas y un decodificador nuevo, manteniendo el prompt `fa-IR` del modelo base. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La conversión a LiteRT se realizó con `litert-torch 0.10.0` y `ai-edge-quantizer 0.10.0` para LiteRT 2.3.0. Los grafos son módulos PyTorch que leen los pesos del checkpoint sin NeMo. Para la variante float16 en CPU, los matmuls de posición relativa se reescriben como capas totalmente conectadas para que XNNPACK ejecute la aritmética en float16 (4.090 de los 4.093 nodos del grafo; las tres concatenaciones finales quedan en kernels CPU propios de LiteRT). En NPU se fusionan `pre` y el conformer en un único grafo (`conformer_pre`).

Los ficheros incluidos son: `nemotron_asr_mel.tflite` (964.732 bytes), `nemotron_asr_pre.tflite` (18.402.700 bytes), `nemotron_asr_conformer_f16_cpu.tflite` (1.217.291.232 bytes), `nemotron_asr_conformer_pre_f16.tflite` (1.191.615.072 bytes, NPU), `nemotron_asr_conformer_f16.tflite` (1.182.197.680 bytes, GPU), `nemotron_asr_conformer_f32.tflite` (2.350.467.936 bytes, escritorio), `nemotron_asr_decoder_f32.tflite` (33.159.144 bytes), `tokenizer.json`, `processor_config.json`, `nemotron_stream_runner.cc`, `build_android.sh`, `rnnt_text.py`, `LICENSE` y `NOTICE`. Los conjuntos recomendados por el autor son: CPU de teléfono con `mel`, `pre`, `conformer_f16_cpu` y `decoder_f32` (1,27 GB); NPU con `mel`, `conformer_pre_f16` y `decoder_f32` (1,23 GB); GPU con `mel`, `pre`, `conformer_f16` y `decoder_f32` (1,23 GB); escritorio en Python con `mel`, `pre`, `conformer_f32` y `decoder_f32` (2,40 GB).

## Capacidades

- Reconocimiento automático de voz en streaming para persa/farsi, con chunks de 320 ms y look-ahead de 0,32 s.
- Transcripción incremental en tiempo real con propagación de caches de atención y convolución entre chunks.
- Funcionamiento offline en dispositivos Android mediante LiteRT, con backend seleccionable entre CPU, GPU y NPU.
- Decodificación greedy RNN-T con tokenizador persa de 1.024 piezas.
- Uso de prompt de idioma (`fa-IR`) para condicionar la transcripción al persa.
- Inferencia en float16 (CPU, GPU, NPU) y float32 (escritorio), con grafos optimizados para XNNPACK en CPU.
- Runner de línea de comandos en C++ para Android (`nemotron_stream_runner.cc`) y script de construcción (`build_android.sh`).
- Conversión de IDs de token a texto mediante `rnnt_text.py`.

## Casos de uso

- Transcripción en directo en aplicaciones Android: el modelo procesa audio en chunks de 320 ms con un retardo de 0,32 s, lo que permite mostrar subtítulos en tiempo real en un móvil sin conexión a red.
- Asistentes de voz offline en persa: al ejecutarse en NPU o GPU del dispositivo con latencias medianas de 26,6 ms (NPU) y 60,3 ms (GPU) por chunk en un Galaxy S26, es viable integrar dictado y comandos de voz locales.
- Notas de reuniones y grabaciones de entrevistas en persa: la transcripción por streaming permite generar actas o subtítulos de audio de larga duración sin enviar datos a servicios en la nube, importante por privacidad.
- Atención al cliente en centros de llamadas persas: el bajo coste por chunk y la ejecución en dispositivo o en edge permiten transcribir llamadas para análisis de calidad o búsqueda posterior.
- Accesibilidad para personas sordas o con discapacidad auditiva: subtitulado en tiempo real de conversaciones o vídeos en persa mediante el runner de Android.
- Integración en pipelines de procesado de audio en edge: el runner C++ y los `.tflite` permiten construir servicios de transcripción desplegados en dispositivos con NPU, sin depender de NeMo en producción.
- Evaluación comparativa de backend: los grafos separados por backend (CPU float16, GPU float16, NPU `conformer_pre`, CPU float32) permiten medir WER y latencia por dispositivo para elegir la configuración óptima.

## Benchmarks y rendimiento

Datos publicados en la model card: WER en las 852 utterances del split de test persa de FLEURS, con la normalización de texto original del modelo base, y latencia por chunk en un Galaxy S26 (mediciones del 2026-11-08, tiradas cortas de 10 a 25 utterances).

| Benchmark | Configuracion | Resultado |
|---|---|---|
| FLEURS persa (test, 852 utterances), WER | LiteRT en NPU del Galaxy S26 | 9,138 % |
| FLEURS persa (test, 852 utterances), WER | Original en float32 con PyTorch | 9,045 % |
| Latencia por chunk (320 ms de audio) | NPU del Galaxy S26 (float16 con submuestreo y conformer en NPU) | mediana 26,6 ms |
| Latencia por chunk (320 ms de audio) | GPU del Galaxy S26 (float16) | mediana 60,3 ms |
| Latencia por chunk (320 ms de audio) | CPU del Galaxy S26 (float16) | mediana 58,5 ms |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a un ASR) en la información disponible. Las latencias corresponden a los `.tflite` de este repositorio ejecutados con la API C de LiteRT 2.3.0, no a LiteRT-LM ni a otras conversiones.

## Requisitos de hardware

- VRAM/RAM según configuración documentada por el autor: CPU de teléfono 1,27 GB (`mel`, `pre`, `conformer_f16_cpu`, `decoder_f32`); NPU 1,23 GB (`mel`, `conformer_pre_f16`, `decoder_f32`); GPU 1,23 GB (`mel`, `pre`, `conformer_f16`, `decoder_f32`); escritorio Python 2,40 GB (`mel`, `pre`, `conformer_f32`, `decoder_f32`). El repositorio completo ocupa 6,0 GB.
- GPU/SoC recomendados según la model card: dispositivo Android con NPU (probado en Galaxy S26), con alternativa en GPU o CPU del mismo dispositivo. Para escritorio se incluye ejemplo en Python con el conformer float32.
- Cabe en hardware de consumo: sí, en móviles Android modernos (memoria de trabajo en torno a 1,2–1,3 GB) y en cualquier PC con 2,4 GB libres para la variante float32 de escritorio.
- Opciones de despliegue: LiteRT 2.3.0 mediante API C en Android (runner `nemotron_stream_runner.cc`), ejemplo en Python para escritorio, y los grafos `.tflite` pueden ejecutarse con herramientas LiteRT/TFLite. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un ASR en `.tflite`).
- Latencia y throughput estimados: mediana de 26,6 ms por chunk en NPU, 60,3 ms en GPU y 58,5 ms en CPU en un Galaxy S26; cada chunk añade 5.120 muestras (320 ms) de audio y genera 4 frames del encoder, por lo que los tres backends superan el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nemotron-asr-streaming-farsi-LiteRT (este) | Base ~0,6 B; conformer float32 2,35 GB | Streaming, look-ahead 0,32 s, chunks de 320 ms | WER 9,138 % en FLEURS persa (NPU) | OpenMDW 1.1 | Repo HF con `.tflite`, runner Android |
| mehdi-hf/nemotron-asr-streaming-farsi | Base ~0,6 B | Streaming, misma arquitectura | WER 9,045 % en float32 PyTorch (según la model card del conversor) | OpenMDW 1.1 (según el repo base) | Repo HF del modelo original |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ~0,6 B (nombre de referencia) | Streaming, modelo base | No disponible en la información | No disponible en la información | Repo HF de NVIDIA |

No se dispone en la información proporcionada de otros ASR persas comparables con datos verificables; la comparativa principal es frente a su modelo base (mismo WER con una diferencia de +0,093 puntos porcentuales en NPU frente a float32 PyTorch) y frente al antecesor de NVIDIA.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; al estar especializado solo en persa (`fa`), no debe esperarse buen rendimiento en otros idiomas.
- Riesgo de alucinación: como todo ASR, puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos no vistos o dominio fuera del datos de entrenamiento; no se documenta evaluación fuera de FLEURS persa.
- Limitaciones de idioma y contexto: solo persa/farsi con prompt `fa-IR`; el contexto es limitado por diseño a la ventana de streaming con caches de 56 frames y look-ahead de 0,32 s.
- Restricciones de licencia: OpenMDW 1.1 (`openmdw-1.1`); debe revisarse el texto de `LICENSE` y `NOTICE` antes de uso comercial, ya que la etiqueta de Hugging Face es `license: other`.
- Rendimiento: las cifras de latencia y WER provienen de tiradas cortas (10 a 25 utterances) y de un único dispositivo (Galaxy S26); el autor indica que la velocidad sigue ajustándose.
- Advertencia de uso: las latencias publicadas corresponden solo a los `.tflite` de este repositorio con LiteRT 2.3.0 y la API C; no son extrapolables a LiteRT-LM ni a otras conversiones.
- Despliegue: los grafos float16 requieren el reescalado de LayerNorm incluido; sustituir knots o reexportar sin ese ajuste puede provocar desbordamiento numérico.
- Compatibilidad: la decodificación requiere mantener caches de atención `[24, 8, 56, 128]`, caches de convolución `[24, 1024, 8]` y la máscara `neg_mask` `[1, 1, 4, 60]` con inicialización específica por chunk; errores en el manejo del estado degradan la transcripción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/nemotron-asr-streaming-farsi-LiteRT
- Modelo base convertido: https://huggingface.co/mehdi-hf/nemotron-asr-streaming-farsi
- Modelo original de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW 1.1: incluida en `LICENSE` dentro del repositorio (sin URL externa en la información disponible)
- Paper, blog, repos de código o demos adicionales: no disponibles en la información proporcionada
