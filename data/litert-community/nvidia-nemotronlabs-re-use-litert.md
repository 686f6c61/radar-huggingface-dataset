# litert-community/NVIDIA-NemotronLabs-RE-USE-LiteRT

## Resumen

NVIDIA NemotronLabs RE-USE para LiteRT es una conversión del modelo universal de mejora del habla `nvidia/NVIDIA-NemotronLabs-RE-USE` al formato LiteRT (TFLite), realizada por la comunidad `litert-community` con la herramienta litert-torch 0.9.4. El modelo original, desarrollado por NVIDIA, resuelve con una única red neuronal de 9,6 millones de parámetros la restauración de voz degradada por múltiples tipos de corrupción: ruido aditivo, reverberación, recorte (clipping), limitación de banda, artefactos de códec y pérdida de paquetes. Esta conversión concreta restringe la inferencia a 16 kHz y a fragmentos de 2 segundos.

La relevancia de esta ficha radica en que se trata de un modelo pensado para ejecución en dispositivo (on-device), con soporte explícito para Android y aceleración por GPU. El repositorio incluye dos variantes del grafo (principal y fastload) y el código Kotlin necesario para el preprocesado STFT y el postprocesado en el host. El modelo base emplea una arquitectura basada en Mamba bidireccional sobre tiempo y frecuencia, lo que supone una alternativa a los transformers clásicos en tareas de audio.

El modelo no genera texto ni mantiene conversaciones: es un modelo de audio a audio especializado en restauración de voz. Su tamaño reducido (54 MB el archivo principal) y su licencia OpenMDW-1.1 lo hacen adecuado para integración en aplicaciones móviles, aunque su velocidad medida en un Galaxy S26 (2,697 s por segundo de audio) indica que no es apto para procesamiento en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba bidireccional (30 bloques sobre tiempo y frecuencia) con codificador y decodificadores de magnitud y fase |
| Parametros totales | 9,6 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fragmentos de 2 s de audio a 16 kHz (entrada [1, 2, 401, 321]) |
| Tipos de cuantizacion | float32 (pesos fp32); no se ofrecen variantes cuantizadas en el repo |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | TFLite (LiteRT); el modelo base original en safetensors |
| Tamano del repositorio | 0,1 GB |
| Frecuencia de muestreo | 16 kHz mono (el original soporta 8, 16, 22.05, 24, 32, 44.1 y 48 kHz) |
| STFT | n_fft 640, hop 80 (5 ms), ventana Hann periódica de 640, padding reflectante, 321 bins por trama |
| Archivos principales | `reuse_16k_2s_fp32.tflite` (54.155.412 bytes, 91.014 ops) y `reuse_16k_2s_fastload_fp32.tflite` (44.289.500 bytes, 33.114 ops) |

## Arquitectura y entrenamiento

El modelo original es una red de mejora universal del habla que procesa la señal en el dominio espectral. La conversión a LiteRT reproduce el codificador, los 30 bloques de Mamba bidireccional que operan tanto sobre el eje temporal como sobre el eje de frecuencia, y los decodificadores de magnitud y fase, reimplementados para GPU de modo que calculan la misma función en float32. La entrada del grafo apila log1p(|X|) y angle(X) con forma [1, 2, tramas, 321], y la salida [1, 3, tramas, 321] contiene una magnitud comprimida m y la fase como par (x_r, x_i), argumentos del atan2 final del modelo original.

Los dos archivos TFLite difieren únicamente en el orden del escaneo temporal dentro de los bloques Mamba: el archivo principal procesa una trama cada vez, mientras que el fastload procesa bloques de 8 tramas, lo que reduce el número de operaciones (33.114 frente a 91.014) y acelera la carga a costa de mayor latencia por fragmento en GPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card original indica que el modelo está entrenado para preservar al hablante principal y suprimir a otros hablantes en caso de solapamiento, y que los clips de entrenamiento son inferiores a 10 s.

## Capacidades

- Restauración de voz degradada por ruido aditivo, reverberación, recorte, limitación de banda, artefactos de códec y pérdida de paquetes con una sola red.
- Procesamiento de audio a audio en el dominio espectral (STFT, inferencia del grafo, inversa STFT).
- Supresión de hablantes secundarios preservando al hablante principal en solapamientos.
- Ejecución on-device en Android con aceleración por GPU mediante LiteRT.
- Inferencia por fragmentos con solapamiento (0,25 s entre fragmentos contiguos) para grabaciones largas.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; es exclusivamente un modelo de audio.
- Capacidades multilingües: no disponible (el procesamiento es acústico y no depende del idioma).

## Casos de uso

- Restauración de grabaciones de voz antiguas o degradadas: el modelo corrige ruido, reverberación y limitación de banda en archivos de audio pregrabados, procesándolos por fragmentos de 2 s con solapamiento.
- Limpieza de audio para podcasts y entrevistas: se aplica sobre grabaciones con micrófonos de baja calidad o entornos ruidosos, mejorando la inteligibilidad antes de la publicación.
- Preprocesado para pipelines de reconocimiento automático del habla: la señal restaurada puede alimentar un ASR posterior, reduciendo errores causados por ruido o artefactos de códec.
- Recuperación de audio dañado por transmisión VoIP: el modelo revierte parcialmente los efectos de códecs de baja tasa (por ejemplo, Opus a 8 kb/s) y la pérdida de paquetes en grabaciones de llamadas.
- Aplicaciones móviles de restauración de audio: integración mediante LiteRT en Android con el código Kotlin incluido, ejecutando la inferencia en GPU del dispositivo sin enviar audio a la nube.
- Restauración de material de archivo o forense: mejora de grabaciones con reverberación o recorte para su análisis posterior, siempre que se acepte el procesamiento por lotes y no en tiempo real.
- Mejora de audio para vídeo doméstico: limpieza de pistas de audio grabadas con micrófonos integrados de móvil o cámara antes de la edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona mediciones de velocidad y memoria, no de calidad objetiva (PESQ, STOI u otras métricas):

| Medicion | Valor |
|---|---|
| Velocidad en Galaxy S26 (archivo principal, GPU) | 2,697 s por segundo de audio (10 clips de prueba) |
| Tiempo de carga del archivo principal | más de 1 minuto en las tres teléfonos medidas |
| Tiempo de carga del archivo fastload | menos de 1 minuto |
| Memoria pico en la app de benchmark | 2,94–3,74 GB |
| Relación con tiempo real | más lento que tiempo real (no apto para llamadas en vivo) |

## Requisitos de hardware

- VRAM/RAM estimada: la app de benchmark alcanzó un pico de 2,94–3,74 GB con el archivo principal; el fastload reduce el uso de memoria y se recomienda en teléfonos con menos RAM.
- GPU recomendadas: aceleración LiteRT GPU (Metal en Mac, GPU de Android en móvil). El ejemplo en Python funciona en CPU con XNNPACK (4 hilos) o en GPU.
- ¿Cabe en GPU de consumo? Sí: el archivo principal ocupa 54 MB y el fastload 44 MB, por lo que cabe en cualquier GPU de consumo moderna; la limitación es la memoria del dispositivo móvil, no la de una GPU de escritorio.
- Opciones de despliegue: LiteRT (ai-edge-litert 2.3.0 en Python; LiteRT en Android), con código Kotlin incluido (`SpeechRestorer.kt`, `Spectral.kt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 2,697 s de cómputo por segundo de audio en Galaxy S26 con GPU; carga del modelo superior a 1 minuto con el archivo principal y menos de 1 minuto con el fastload.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia estructural, el modelo base original `nvidia/NVIDIA-NemotronLabs-RE-USE` (safetensors, soporte de 8 a 48 kHz, inferencia por fragmentos de 5 s cada 2,5 s) es la alternativa directa, mientras que esta conversión LiteRT prioriza el despliegue on-device a 16 kHz. Otras alternativas de restauración de voz no están documentadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Este modelo (LiteRT) | 9,6 M | fragmentos de 2 s a 16 kHz | OpenMDW-1.1 | TFLite |
| nvidia/NVIDIA-NemotronLabs-RE-USE | 9,6 M | fragmentos de 5 s, 8–48 kHz | OpenMDW-1.1 | safetensors |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo procesa audio a 16 kHz mono; es necesario remuestrear en el host cualquier otra frecuencia.
- No es apto para tiempo real: 2,697 s de cómputo por segundo de audio en un Galaxy S26, más lento que tiempo real. Indicado para grabaciones, no para llamadas en vivo.
- El tiempo de carga del archivo principal supera 1 minuto en los dispositivos medidos, con un pico de memoria de hasta 3,74 GB.
- La conversión solo se ha validado con fragmentos de 2 s; para grabaciones largas se requiere inferencia por fragmentos con solapamiento (0,25 s) y reconstrucción en el host.
- Riesgo de artefactos o distorsión en señales muy degradadas o fuera de la distribución de entrenamiento; no se han publicado métricas objetivas de calidad.
- Sesgos conocidos: no disponible; la model card original menciona supresión de hablantes secundarios, lo que puede eliminar voces no deseadas en solapamientos.
- Licencia OpenMDW-1.1: es necesario revisar sus términos para uso comercial; el repositorio incluye la licencia original sin cambios y la licencia Apache 2.0 de mamba_ssm.
- El modelo no genera texto ni soporta instrucciones; cualquier uso conversacional o de agentes queda fuera de su alcance.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/NVIDIA-NemotronLabs-RE-USE-LiteRT
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Paper referenciado (arxiv:2603.02641): https://arxiv.org/abs/2603.02641
- Paper referenciado (arxiv:2606.25621): https://arxiv.org/abs/2606.25621
- LiteRT: https://ai.google.dev/edge/litert
- litert-torch: no disponible en la información proporcionada
