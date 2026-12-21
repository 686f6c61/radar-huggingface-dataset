# KTrox/VoxNexus-ASR-zh-28M-v1-mnn

## Resumen

VoxNexus-ASR-zh-28M-v1-mnn es un espejo desempaquetado de los pesos oficiales MNN de 8 bits del modelo VoxNexus-ASR-zh-28M-v1, un sistema de reconocimiento automático del habla (ASR) en streaming para mandarín, diseñado para ejecutarse exclusivamente en CPU. Lo publica el usuario KTrox a partir del modelo base de voxnexusai, y su propósito es facilitar la descarga directa fichero a fichero desde clientes como Attunz sin modificaciones en los pesos ni en la licencia.

Se trata de un modelo transducer Zipformer2 de aproximadamente 28 millones de parámetros, con un peso en disco de 32,5 MiB más 4,65 MiB de runtime MNN, y un pico de RAM de 84,4 MB sobre el conjunto completo de FLEURS en chino. Su relevancia actual radica en que ofrece una alternativa de huella mínima (unas 17 veces menor que Qwen3-0,6B y 94 veces menor que FireRedASR2-AED) para dictado y entrada de voz en chino en equipos con poca memoria, sin ocupar la GPU.

El modelo está orientado a aplicaciones de voz offline en macOS con Apple Silicon y 8 GB de RAM o menos, donde la latencia de respuesta y la ausencia de alucinaciones en silencio son críticas. No obstante, su alcance lingüístico se limita estrictamente al mandarín.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer en streaming) |
| Parámetros totales | ~28 M (según el nombre del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de ASR en streaming, no de texto) |
| Tipos de cuantización | 8 bits (pesos MNN oficiales) |
| Idiomas soportados | chino (mandarín) únicamente |
| Licencia | voxnexus-asr-community-1.0 |
| Formato de pesos | MNN (`encoder.mnn`, `decoder.mnn`, `joiner.mnn`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2 en configuración de transducer para ASR en streaming, con tres componentes separados empaquetados como ficheros MNN: encoder, decoder y joiner. La inferencia se realiza mediante el runtime sherpa-mnn (versión 0.1.1) con configuración de streaming: `sample_rate=16000`, `feature_dim=80`, `decoding_method=modified_beam_search`, `max_active_paths=4`, `blank_penalty=0.6` y `num_threads=2`.

No se dispone de información detallada sobre el conjunto de datos de entrenamiento, el número de tokens o si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica que todos los créditos de arquitectura, entrenamiento y exportación a MNN de 8 bits pertenecen al equipo de VoxNexus. Este repositorio es un espejo sin cambios en los pesos, con los seis ficheros desempaquetados para permitir descargas directas por fichero con verificación de bytes y reanudación.

## Capacidades

- Reconocimiento automático del habla en mandarín en modo streaming, con chunks de 60 ms.
- Ejecución exclusiva en CPU (0 % de uso de GPU), pensada para liberar la GPU/Metal en Apple Silicon.
- Latencia de carga en frío de 32 ms y latencia mediana de finalización (stop-to-final flush) de 17,4 ms.
- Tasa de falsos disparos en silencio del 0,0 %.
- Precisión de 9,31 % CER en las 945 locuciones completas de FLEURS en chino, 3,0 % CER en benchmarks de mandarín limpio y 76,6 % de precisión en 171 grabaciones reales de dictado.
- No soporta inyección de hotwords ni corrección hablada robusta (tasa de autocorrección del 16,0 %).
- No soporta otros idiomas distintos del mandarín: el WER en inglés en FLEURS completo es del 42,86 %, con fallos de salida vacía.

## Casos de uso

- Dictado offline en Macs con 8 GB de RAM o menos: el modelo funciona como motor de entrada de voz siempre disponible con un consumo de RAM de unos 100 MB y sin tocar la GPU, ideal para equipos con memoria limitada.
- Entrada de voz en aplicaciones de chat en chino: la latencia de 17,4 ms en el cierre de frase y la tasa nula de alucinación en silencio lo hacen adecuado para dictado de frases cortas con respuesta inmediata.
- Desarrollo concurrente con LLM locales: al ejecutarse en 2 hilos de CPU y unos 100 MB de RAM, no compite por la memoria Metal con modelos de lenguaje locales, Xcode o edición de vídeo.
- Transcripción de audio en streaming en dispositivos embebidos: el peso de 32,5 MiB y el runtime de 4,65 MiB permiten integrarlo en clientes ligeros con descarga directa por fichero y verificación de bytes.
- Sistemas de accesibilidad para usuarios de mandarín: ofrece entrada de voz sin dependencia de servicios en la nube, con un consumo estático de 60,9 MB en 2 hilos de CPU.
- Aplicaciones de notas de voz en tiempo real: el modelo procesa el audio en chunks de 60 ms y puede integrarse en pipelines de transcripción continua con sherpa-mnn.

## Benchmarks y rendimiento

Los datos proceden de la comparación publicada en la model card (Apple Silicon, MNN 2 núcleos de CPU, 1.901 clips de audio):

| Métrica | VoxNexus-ASR-zh-28M-v1 (MNN CPU) | Nemotron-3.5-0.6B-8bit (MLX GPU) | Qwen3-0.6B-a8t4 (MLX GPU) | Qwen3-1.7B-TermFT-a8t8 (MLX GPU) |
|---|---:|---:|---:|---:|
| Huella en disco | 32,5 MiB (+4,65 MiB runtime) | 760 MB | 538 MB | 2,17 GB |
| Pico de RAM en FLEURS ZH | 84,4 MB | 1.440 MB | 2.831 MB (ref. 0.6B-4bit) | 3.251 MB |
| CER en FLEURS ZH (945 clips) | 9,31 % | 17,14 % | 6,86 % | 5,52 % |
| WER en FLEURS EN (647 clips) | 42,86 % (no usable) | 7,97 % | 4,71 % | 3,00 % |
| Precisión en dictado real (171 clips) | 76,6 % | 65,1 % | 79,4 % | 83,3 % |
| Tasa de alucinación en silencio | 0,0 % | — | 100 % (sin gate) | 0,0 % |

## Requisitos de hardware

- VRAM: 0 GB; el modelo está diseñado para ejecutarse exclusivamente en CPU.
- RAM: 60,9 MB estáticos en 2 hilos de CPU, 84,4 MB de pico en FLEURS en chino y 110,8 MB de pico en dictado real.
- Almacenamiento: 32,5 MiB de pesos más 4,65 MiB de runtime MNN (unos 34 MB en disco).
- GPU recomendadas: no aplica; no requiere GPU y libera Metal en Apple Silicon.
- Cabe en cualquier equipo con CPU moderna, incluidos Macs de 8 GB de RAM o menos.
- Despliegue: runtime sherpa-mnn v0.1.1 con configuración de transducer Zipformer2 en streaming.
- Latencia: 32 ms de carga en frío, 17,4 ms de mediana en el cierre de frase con chunks de 60 ms.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER FLEURS ZH | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxNexus-ASR-zh-28M-v1-mnn | ~28 M | no disponible | 9,31 % | voxnexus-asr-community-1.0 | Hugging Face (espejo) |
| Nemotron-3.5-0.6B-8bit | 0,6 B | no disponible | 17,14 % | no disponible | MLX (GPU) |
| Qwen3-0.6B-a8t4 | 0,6 B | no disponible | 6,86 % | no disponible | MLX (GPU) |
| Qwen3-1.7B-TermFT-a8t8 | 1,7 B | no disponible | 5,52 % | no disponible | MLX (GPU) |

## Limitaciones y advertencias

- Solo mandarín: no debe usarse para inglés ni otros idiomas; el WER en inglés en FLEURS es del 42,86 % con salidas vacías.
- Siglas técnicas poco frecuentes en inglés, como `MLX` o `Qwen 3.8 27B`, se transcriben erróneamente con frecuencia; la tasa de acierto en terminología de dictado real es del 45,3 %.
- No soporta inyección de hotwords y la corrección hablada es débil (tasa de autocorrección del 16,0 %).
- La puntuación en chino mezcla ocasionalmente comas de ancho medio.
- Licencia voxnexus-asr-community-1.0: los despliegues comerciales deben revisar los términos, completar el registro gratuito en voxnexus.ai/community-license/register y conservar la atribución "Powered by VoxNexus".
- Es un modelo de nivel ultra ligero, complementario a modelos de 1,7 B y no un sustituto de su precisión.
- Riesgo de alucinación en silencio: 0,0 % según la model card, pero no se han publicado datos independientes.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KTrox/VoxNexus-ASR-zh-28M-v1-mnn
- Modelo base: https://huggingface.co/voxnexusai/VoxNexus-ASR-zh-28M-v1
- Runtime sherpa-mnn: https://github.com/voxnexusai/sherpa-mnn
- Registro de licencia comunitaria: https://voxnexus.ai/community-license/register
- Sitio oficial de Attunz: https://attunz.com/
- Alternativa multilingüe/inglés: https://huggingface.co/KTrox/Rumble-2-Flash-a8t8-mlx
- Alternativa de 1,7 B: https://huggingface.co/KTrox/Qwen3-ASR-1.7B-TermFT-a8t8-mlx
