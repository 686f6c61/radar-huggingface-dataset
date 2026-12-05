# aiparkmsg/qwen3-tts-12hz-1.7b-base

## Resumen

Qwen3-TTS 12Hz 1.7B Base es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Alibaba Qwen, distribuido aquí como un pack GGUF para llama.cpp por el usuario aiparkmsg. El modelo convierte texto en audio PCM a 24 kHz y, de forma destacada, permite clonación de voz a partir de una muestra corta de referencia (3-10 segundos) sin necesidad de transcripción de dicha muestra. Con 1.733.157.888 parámetros, está pensado para inferencia local en CPU, incluyendo dispositivos Android.

La relevancia de esta ficha concreta reside en su empaquetado: es una conversión a GGUF de la rama de llama.cpp que incorpora el pipeline `mtmd` con `gen_audio`, lo que permite ejecutar el modelo en entornos sin GPU (host x86_64, Waydroid, teléfonos arm64). Soporta diez idiomas (chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso) y opera a 12 fotogramas por segundo, donde cada token de audio equivale a 40 ms de señal.

El modelo resuelve el problema de la síntesis de voz multilingüe con clonación de timbre en hardware de consumo, a costa de una latencia relativamente alta (RTF cercano a 2,5 en 8 hilos x86_64). Su licencia Apache-2.0 y su formato GGUF lo hacen directamente utilizable en pipelines de producción sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone "talker" de 28 capas, dimensión 2048) + code predictor + vocoder code2wav; arquitectura GGUF `qwen3tts` |
| Parametros totales | 1.733.157.888 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (n_ctx en la app de referencia); 1 token = 40 ms de audio, aprox. 1,5-2 minutos de voz por intervención |
| Tipos de cuantizacion | Q4_K_M (1,04 GB), Q8_0 (1,85 GB); mmproj en Q8_0 (0,45 GB) |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), ficheros `talker-*.gguf` y `mmproj-*.gguf` |

## Arquitectura y entrenamiento

El modelo se articula en tres componentes: un backbone "talker" de 28 capas y dimensión 2048 que procesa el texto tokenizado y emite tokens de audio a 12 Hz; un code predictor que expande cada paso en 15 códigos; y un vocoder code2wav que convierte los códigos en PCM a 24 kHz. La clonación de voz se implementa mediante un codificador de audio (`mmproj`) que comprime una muestra de referencia en un único vector de hablante, el cual se inyecta en el prompt junto al token `tts_pad`. Esto implica que el timbre se transfiere sin necesidad de transcribir la referencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. El pack GGUF no modifica los pesos originales: los ficheros `talker-*.gguf` y `mmproj-*.gguf` solo se renombran, y el commit del repositorio original queda fijado en `pack.json` y `MANIFEST.json`. La conversión y el runtime corresponden a ggml-org/llama.cpp (MIT).

## Capacidades

- Síntesis de voz multilingüe en diez idiomas (zh, en, de, it, pt, es, ja, ko, fr, ru) con salida PCM a 24 kHz.
- Clonación de voz por muestra corta (3-10 s) mediante vector de hablante; no requiere transcripción de la referencia.
- Entrada de referencia en WAV, MP3 o FLAC.
- Generación de audio condicionada por texto con control de idioma a través de la propia referencia.
- Inferencia local en CPU mediante llama.cpp con el pipeline `mtmd`/`gen_audio`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente TTS.
- No se documentan capacidades de visión, audio de entrada como ASR ni modo thinking.

## Casos de uso

- Clonación de voz para audiolibros: se toma una muestra de 3-10 s del narrador y se sintetizan capítulos completos por intervenciones de hasta 1,5-2 minutos, encadenando segmentos para respetar el límite de contexto de 2048 tokens.
- Localización de contenidos a diez idiomas: el mismo texto puede sintetizarse en español, alemán o japonés usando una referencia en el idioma destino para evitar el efecto de ralentización que produce una referencia en otro idioma.
- Asistentes de voz en dispositivos Android: el pack está dimensionado para ejecutarse en teléfonos arm64/NEON con Q4_K_M, lo que permite integrar TTS offline sin llamadas a la nube.
- Prototipado de doblaje y previsualización: con RTF ~2,5 en 8 hilos x86_64, sirve para generar borradores de voz antes de una grabación profesional definitiva.
- Accesibilidad: lectura en voz alta de textos con una voz personalizada clonada del propio usuario, útil para personas con pérdida de habla.
- Pruebas de UX de voz en CI: el modelo puede invocarse desde scripts de validación para comprobar pronunciación y consistencia de timbre en distintos idiomas, verificando la similitud del embedding de hablante (coseno 0,85-0,87 en las pruebas del autor).
- Generación de voces para videojuegos y contenido interactivo: un único vector de hablante por personaje permite mantener el timbre a lo largo de múltiples líneas de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo TTS. El autor sí reporta mediciones de latencia y calidad en ejecuciones reales:

| Banco de pruebas | Variante | Hilos | Fotogramas | Audio generado | Tiempo total |
|---|---|---:|---:|---:|---:|
| x86_64 (host CLI) | Q8_0 | 8 | 58 | 4,64 s | 8,7 s (prompt 0,34 + talker 5,52 + vocoder 2,80) |
| x86_64 (host CLI) | Q4_K_M | 8 | 67 | 5,36 s | 9,8 s |
| Waydroid x86_64 (AVX2) | Q4_K_M | 8 | 53 | 4,24 s | 8,7 s (0,22 + 3,93 + 4,54) |
| Waydroid x86_64 (AVX2) | Q8_0 | 8 | 58 | 4,64 s | 10,3 s (0,66 + 5,41 + 4,28) |
| Waydroid x86_64 (SSE4.2) | Q4_K_M | 2 | 53 | 4,2 s | 29 s (0,22 + 6,35 + 20,4) |

Control de calidad: la transcripción con faster-whisper base (ru) reconoce el texto de forma literal; la similitud coseno del embedding de hablante (3D-Speaker CAM++ 16k) entre referencia y síntesis es de 0,85-0,87, frente a 0,92 entre dos ejecuciones del mismo texto y 0,61-0,67 para voz ajena.

## Requisitos de hardware

- VRAM: no aplica en el modo documentado (CPU-only); en GPU la huella sería aproximadamente la del fichero GGUF más overhead, pero no se proporcionan datos.
- GPU recomendadas: no disponible (el pack está orientado a CPU).
- CPU: x86_64 con AVX2 recomendado; sin AVX2 (SSE4.2) el rendimiento cae 3-4 veces. En arm64/NEON el autor indica que el rendimiento se aproxima a la fila AVX2.
- Hilos: 8 hilos para RTF ~2,5 (x86_64); con 2 hilos el RTF sube a ~5-7.
- Cabe en hardware de consumo: sí; Q4_K_M (1,04 GB) + mmproj Q8_0 (0,45 GB) suman ~1,5 GB, apto para Android y equipos modestos.
- Despliegue: llama.cpp (rama con pipeline `mtmd`/`gen_audio`), CLI de host y Waydroid en x86_64; no se documentan vLLM, TGI, Ollama ni llama.cpp estándar sin `mtmd`.
- Latencia: RTF ~2,5 en x86_64 con 8 hilos y AVX2; ~5-7 con 2 hilos; ~29 s para 4,2 s de audio en SSE4.2 con 2 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3-TTS 12Hz 1.7B Base (este pack) | 1,73 B | 2048 tokens (~1,5-2 min de audio) | 10 | Apache-2.0 | GGUF (llama.cpp) | Clonación por vector de hablante, CPU-only documentado |
| Qwen3-TTS 12Hz 1.7B Base (original) | 1,73 B | no disponible | 10 | Apache-2.0 | safetensors (repo Qwen) | Pesos sin cuantizar; requiere runtime propio |
| Alternativas TTS de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos TTS (XTTS, Bark, Piper, etc.) sin inventar datos; los datos de dichos sistemas no figuran en la información proporcionada.

## Limitaciones y advertencias

- La clonación transfiere únicamente el timbre, no la manera de hablar ni el tempo; el resultado puede sonar más neutro que la referencia.
- Referencias de más de 10 s o en un idioma distinto al de síntesis pueden producir habla ralentizada; se recomienda usar 3-10 s de voz limpia en el idioma de salida.
- Límite de contexto de 2048 tokens: aproximadamente 1,5-2 minutos de voz por intervención; textos más largos requieren segmentación.
- Inferencia CPU-only en el modo documentado; sin AVX2 el rendimiento cae 3-4 veces, lo que puede hacer inviable el uso interactivo.
- Riesgo de uso indebido de la clonación de voz (suplantación); la licencia Apache-2.0 no impone restricciones de uso, por lo que la responsabilidad ética y legal recae en el integrador.
- No se documentan sesgos específicos por idioma o demografía; al ser un modelo multilingüe entrenado por Alibaba, es esperable un sesgo hacia el chino e inglés, aunque no se aportan datos.
- Riesgo de alucinación acústica (pronunciación incorrecta, artefactos en fonemas poco frecuentes) no cuantificado en la información disponible.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de Qwen, aunque los pesos no se modifican.
- Para uso comercial: Apache-2.0 permite uso comercial con atribución; deben conservarse `LICENSE-APACHE-2.0.txt` y `NOTICE`.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/aiparkmsg/qwen3-tts-12hz-1.7b-base
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- llama.cpp (rama con pipeline `mtmd`/`gen_audio`): https://github.com/ggml-org/llama.cpp
- Ficheros de verificación incluidos en el repo: `pack.json`, `MANIFEST.json`, `SHA256SUMS`
- Paper, blog o demo oficial de Qwen3-TTS: no disponible en la información proporcionada.
