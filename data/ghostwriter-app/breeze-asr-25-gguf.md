# ghostwriter-app/Breeze-ASR-25-gguf

## Resumen

Breeze-ASR-25-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla MediaTek-Research/Breeze-ASR-25, un fine-tune de OpenAI Whisper large-v2 desarrollado por MediaTek Research. Esta variante concreta la publica el usuario ghostwriter-app para su uso con la librería transcribe.cpp, una implementación en C++ orientada a inferencia local eficiente. El modelo resuelve el problema del reconocimiento de voz en mandarín taiwanés (emitiendo caracteres tradicionales) y en inglés, con soporte explícito de code-switching mandarín-inglés tanto intra como interoracional.

Arquitectónicamente es idéntico a Whisper large-v2: un transformer encoder-decoder con ventanas de 30 segundos y decodificación troceada para audio largo. Cuenta con 1.543.321.440 parámetros y conserva el tokenizador multilingüe de Whisper (99 idiomas), aunque solo el mandarín y el inglés están optimizados y validados. Su relevancia actual radica en que ofrece una alternativa Apache-2.0, ejecutable en CPU y GPU de consumo mediante cuantización, para transcripción de alta calidad en contextos chino-inglés donde los Whisper genéricos rinden peor.

El interés práctico de esta conversión GGUF es que permite desplegar un modelo ASR de 1.500 millones de parámetros en hardware modesto: la cuantización Q4_K_M ocupa 997 MB y mantiene una tasa de error prácticamente idéntica a la referencia BF16, lo que facilita su integración en aplicaciones de subtitulado, transcripción de reuniones y pipelines locales sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1.543.321.440 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | ventanas de 30 segundos con decodificacion troceada para audio largo |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | zh (mandarin taiwanes, salida en caracteres tradicionales) y en; tokenizador de 99 idiomas pero solo zh/en optimizados |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con la misma topología que Whisper large-v2: procesa audio en ventanas de 30 segundos y emplea decodificación troceada para secuencias largas. La conversión a GGUF no altera la arquitectura, solo el formato y la precisión numérica de los pesos. El modelo base fue entrenado por MediaTek Research sobre aproximadamente 11.749 horas de audio: 10.000 horas de mandarín sintético (ODC Synth), 1.738 horas de inglés (CommonVoice17) y 11 horas de code-switching real (NTUML2021).

La innovación principal del fine-tune es la optimización específica para mandarín taiwanés con salida en caracteres tradicionales y para escenarios de mezcla de idiomas intra e interoracional, además de una mejora en la alineación de marcas temporales orientada a la generación automática de subtítulos. Esta conversión GGUF fue portada desde el commit upstream cffe7cc y validada contra la referencia de transformers en el commit 3848875 de transcribe.cpp.

## Capacidades

- Transcripción de voz a texto en mandarín taiwanés, con salida en caracteres chinos tradicionales.
- Transcripción de inglés con calidad competitiva (WER de 2,29 % en LibriSpeech test-clean).
- Code-switching mandarín-inglés, tanto dentro de una misma frase como entre frases.
- Detección de idioma (lang_detect activado en la configuración de transcribe.cpp).
- Traducción (translate activado en la configuración de transcribe.cpp).
- Marcas temporales a nivel de segmento (timestamps: segment), adecuadas para subtitulado.
- Tokenizador multilingüe heredado de Whisper (99 idiomas), aunque fuera del alcance validado.
- No soporta streaming (streaming: false en la configuración).

## Casos de uso

- Subtitulado automático de vídeo en mandarín taiwanés: el modelo emite caracteres tradicionales de forma nativa y marcas temporales por segmento, lo que permite generar ficheros de subtítulos alineados sin postprocesado de conversión de escritura.
- Transcripción de reuniones bilingües chino-inglés: el soporte de code-switching intra e interoracional evita los errores típicos de los modelos monolingües cuando los hablantes alternan idiomas en una misma intervención.
- Generación de actas y notas en entornos corporativos taiwaneses: el modelo puede ejecutarse localmente con la cuantización Q8_0 (1,67 GB) en un portátil, manteniendo los datos de audio dentro de la organización.
- Atención al cliente con análisis de llamadas: la transcripción de grabaciones permite alimentar sistemas de análisis de sentimiento o extracción de entidades, con la ventaja de que el modelo cabe en GPU de consumo y no requiere servicios externos.
- Investigación en lingüística computacional del mandarín: la salida en tradicional y la alineación temporal facilitan estudios de variación dialectal y de alternancia de código.
- Pipelines de accesibilidad en tiempo casi real: aunque no soporta streaming nativo, el procesamiento por lotes de segmentos de 30 segundos con la cuantización Q4_K_M (997 MB) permite desplegar transcripción en dispositivos con recursos limitados.
- Archivado y búsqueda de contenido audiovisual: la transcripción con marcas temporales permite indexar y buscar dentro de archivos de audio y vídeo en mandarín e inglés.

## Benchmarks y rendimiento

| Metrica | BF16 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (en) | 2,29 % | 2,29 % | 2,27 % | 2,29 % | 2,25 % | 2,26 % |
| CER FLEURS zh (OpenCC t2s) | 8,12 % | 8,11 % | 8,10 % | 8,12 % | 8,12 % | 8,08 % |

Los benchmarks se calcularon sobre el split completo de LibriSpeech test-clean (2.620 enunciados) y sobre FLEURS cmn_hans_cn test (945 enunciados), con batch size 1, timestamps por segmento y la receta por defecto de transcribe.cpp (greedy con fallback de temperatura y suppress_tokens) sobre una GPU Modal L40S. El CER en chino se calcula tras normalizar hipótesis y referencia a simplificado con OpenCC, ya que el modelo emite tradicional y FLEURS no dispone de split en tradicional; sin esa normalización el CER bruto ronda el 35 % y carece de significado. La cuantización no degrada la precisión de forma apreciable: todas las variantes hasta Q4_K_M quedan dentro del ruido entre ejecuciones.

Rendimiento en tiempo real (RTF, menor es mejor):

| Plataforma | CPU | Metal | Vulkan |
|---|---|---|---|
| Apple M4 Max | 3,75 | 22,29 | no disponible |
| AMD Ryzen 4750U | 0,96 | no disponible | 2,02 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M, 1,7 GB con Q8_0 y 3,1 GB con BF16/F16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria; funciona en RTX 4090, A100 y H100, aunque el modelo es lo bastante pequeño para no necesitarlas.
- Cabe en GPU de consumo: sí, desde tarjetas de gama baja con 4 GB; también funciona en CPU.
- Opciones de despliegue: transcribe.cpp (librería nativa de esta conversión), con soporte de backend CPU, Metal y Vulkan. No se documentan otros runtimes en la información disponible.
- Latencia y throughput: el RTF en CPU es de 0,96 en un Ryzen 4750U y 3,75 en un M4 Max; con Metal en M4 Max el RTF es 22,29 y con Vulkan en Ryzen 4750U es 2,02. Valores de RTF inferiores a 1 indican procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Breeze-ASR-25 (este, GGUF) | 1.543 M | zh (tradicional) y en, code-switching | ventanas de 30 s | Apache-2.0 | GGUF |
| OpenAI Whisper large-v2 | 1.550 M | 99 idiomas | ventanas de 30 s | MIT | safetensors, GGUF |
| Whisper large-v3 | 1.550 M | 99 idiomas | ventanas de 30 s | MIT | safetensors, GGUF |

Frente a Whisper large-v2, del que deriva, Breeze-ASR-25 mejora el reconocimiento de mandarín taiwanés, el code-switching chino-inglés y la alineación de marcas temporales, a costa de un alcance lingüístico validado mucho más reducido. Whisper large-v3 amplía el entrenamiento multilingüe pero no está específicamente optimizado para mandarín taiwanés ni para alternancia de código. No se dispone en la información proporcionada de comparativas numéricas directas entre estos modelos.

## Limitaciones y advertencias

- Solo el mandarín y el inglés están optimizados y validados; el resto de idiomas del tokenizador quedan fuera del alcance y su calidad no está garantizada.
- El modelo emite caracteres chinos tradicionales; para comparar con referencias en simplificado es necesario normalizar con OpenCC, y sin ello las métricas de error resultan engañosas.
- No soporta streaming: el procesamiento es por lotes sobre ventanas de 30 segundos.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla no cubierta por el entrenamiento.
- El entrenamiento incluye 10.000 horas de mandarín sintético, lo que puede introducir sesgos hacia las características acústicas o lingüísticas de ese corpus.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar los términos upstream; el repositorio incluye LICENSE y NOTICE.
- Esta conversión GGUF está validada únicamente contra transcribe.cpp; otros runtimes pueden no cargar el formato o no reproducir los resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/ghostwriter-app/Breeze-ASR-25-gguf
- Modelo base: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- Repositorio de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación de modelos Whisper en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/whisper.md
- Repositorio GitHub de Breeze-ASR-25: https://github.com/mtkresearch/Breeze-ASR-25
- Paper: https://arxiv.org/pdf/2506.11130
