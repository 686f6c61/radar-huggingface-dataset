# aiparkmsg/qwen3-tts-12hz-0.6b-base

## Resumen

Qwen3-TTS 12Hz 0.6B Base es un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por Alibaba Qwen, con 602 millones de parámetros y una salida de audio a 24 kHz con una tasa de 12 tramas por segundo. Este repositorio concreto, publicado por el usuario aiparkmsg, no contiene los pesos originales en formato safetensors, sino una conversión a GGUF para el pipeline `mtmd` de llama.cpp, pensada para ejecución local en dispositivos con memoria limitada, como teléfonos Android.

El paquete ofrece dos cuantizaciones del componente principal (talker): Q4_0 (0,35 GB) y Q8_0 (0,65 GB), junto con un módulo mmproj de 0,45 GB que actúa como codificador de audio de referencia y vocoder code2wav. El conjunto completo ronda los 0,8 GB en la variante por defecto. Su rasgo diferencial es la clonación de voz a partir de un único vector de hablante extraído de una muestra de 3 a 10 segundos de audio limpio.

La relevancia de este paquete es práctica: permite síntesis de voz multilingüe (10 idiomas, incluido el ruso) y clonación de voz en hardware de gama baja, con un pico de proceso de aproximadamente 1 GB, frente a los ~2,2 GB que requiere la variante de 1.7B parámetros. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con talker de 28 capas y dimensión 1024, más code_predictor de 5 capas (15 códigos) y vocoder code2wav |
| Parametros totales | 602.341.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en la configuración de la aplicación; 1 token equivale a 40 ms de audio (≈1,5–2 minutos de voz por réplica) |
| Tipos de cuantizacion | Q4_0 (talker, 0,35 GB), Q8_0 (talker, 0,65 GB), mmproj Q8_0 (0,45 GB); los cuantizados K (Q4_K_M, Q5_K_M, Q6_K) rompen la generación |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3, `general.architecture=qwen3tts`), más pack.json, MANIFEST.json y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en cascada: un tokenizador de texto alimenta un talker de 28 capas con dimensión 1024, que produce códigos acústicos a 12 Hz; un code_predictor de 5 capas genera 15 códigos por paso, y un vocoder code2wav convierte los códigos en PCM a 24 kHz. En paralelo, el módulo mmproj incluye un codificador de audio que comprime una muestra de referencia en un único vector de hablante, el cual se inyecta en el prompt junto al token `tts_pad`. El texto de la referencia no es necesario: solo el audio define el timbre.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la model card proporcionada. La conversión a GGUF se realizó con `convert_hf_to_gguf.py` de llama.cpp en bf16 y `llama-quantize` para Q4_0 y Q8_0, con el commit del repositorio original fijado en `pack.json` y `MANIFEST.json`. Destaca la advertencia del autor de que los cuantizados K (Q4_K_M, Q5_K_M, Q6_K, incluso con `--imatrix`) producen fallos reproducibles en modelos de 0.6B: alrededor de 0,8 s de audio seguido de 9 s de silencio sin EOS, o ruido.

## Capacidades

- Síntesis de voz multilingüe en 10 idiomas: chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Clonación de voz mediante un único vector de hablante extraído de una muestra de 3 a 10 segundos en WAV, MP3 o FLAC.
- Salida de audio PCM a 24 kHz con tasa de 12 tramas por segundo.
- Aceptación de referencias de voz sin transcripción del texto de la muestra.
- Ejecución local en CPU mediante llama.cpp con el pipeline `mtmd` (`gen_audio`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en los tags del repositorio).
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de visión.

## Casos de uso

- Lectura de textos en aplicaciones Android: el paquete está dimensionado para dispositivos con poca memoria (pico de ~1 GB), de modo que un lector de noticias o de libros puede sintetizar párrafos en el propio teléfono sin conexión.
- Clonación de voz para asistentes personales: a partir de una muestra de 3–10 s del usuario, el modelo reproduce su timbre en respuestas habladas, útil en interfaces de accesibilidad.
- Doblaje de contenido breve: con contextos de 2048 tokens (≈1,5–2 minutos de voz), se pueden generar segmentos de audio para vídeos cortos o pódcast fragmentados en réplicas.
- Localización multilingüe de mensajes: al soportar diez idiomas, un mismo flujo puede generar avisos o locuciones en español, inglés, ruso o japonés sin cambiar de modelo.
- Prototipado de productos de voz en entornos con GPU limitada: la variante Q4_0 permite iterar en CPU (RTF 2–3 en núcleos débiles) antes de escalar a la variante de 1.7B.
- Generación de audiolibros por capítulos: dividiendo el texto en fragmentos que respeten la ventana de contexto, se mantiene la coherencia de timbre entre segmentos mediante el mismo vector de hablante.
- Pruebas de integración en pipelines llama.cpp: el formato GGUF y el manifiesto con sumas SHA-256 facilitan la verificación y el despliegue reproducible en sistemas CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí incluye mediciones de latencia en Waydroid x86_64 con AVX2, 8 hilos y una referencia de 4,5 s, sintetizando la frase «Привет! Это проверка синтеза на телефоне.»:

| Variante | Tramas | Audio generado | Talker | Vocoder | Total |
|---|---:|---:|---:|---:|---:|
| Q4_0 | 56 | 4,48 s | 4,2 s (13,4 trama/s) | 4,7 s | 8,9 s |
| Q8_0 | 55 | 4,40 s | 3,9 s (14,1 trama/s) | 4,5 s | 8,6 s |
| Q4_K_M (roto) | 120/120 | 9,6 s, silencio | 13,8 s | 4,6 s | 18,5 s |

El autor indica que la calidad de hablante y la inteligibilidad de Q4_0 y Q8_0 no se distinguen al oído.

## Requisitos de hardware

- VRAM/RAM estimada: talker Q4_0 ≈0,35 GB, talker Q8_0 ≈0,65 GB, mmproj ≈0,45 GB; pico de proceso de aproximadamente 1 GB con Q4_0 (frente a ~2,2 GB de la variante 1.7B).
- GPU recomendadas: no se especifican; el paquete está orientado a CPU (probado en Waydroid x86_64 con AVX2 y 8 hilos).
- Cabe en GPU de consumo: sí, por tamaño; no hay datos de despliegue en GPU en la información disponible.
- Opciones de despliegue: llama.cpp con el pipeline `mtmd` (`gen_audio`) y el conversor `conversion/qwen3tts.py`; no se mencionan vLLM, TGI ni Ollama.
- Latencia: RTF 2–3 en núcleos débiles; en la prueba de referencia, 8,9 s para generar 4,48 s de audio con Q4_0 y 8,6 s con Q8_0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS 12Hz 0.6B Base (este paquete GGUF) | 602 M | 2048 tokens (≈1,5–2 min de audio) | 10 | Apache 2.0 | GGUF en llama.cpp |
| Qwen3-TTS 12Hz 1.7B Base | 1,7 B (según el autor) | no disponible | no disponible | Apache 2.0 (según el autor) | pesos originales; talker Q4_K_M ≈1,04 GB |
| Otros modelos TTS de la familia Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a la variante de 1.7B citada en la model card, que ofrece mayor expresividad en frases largas a cambio de más memoria (~2,2 GB de pico). No se dispone de datos de benchmarks que permitan comparar calidad objetiva entre ambas.

## Limitaciones y advertencias

- La clonación captura únicamente el timbre mediante un vector de hablante; no reproduce la manera de hablar ni el ritmo.
- El modelo de 0.6B comete más errores de expresividad en frases largas que el de 1.7B; se recomienda dividir el texto.
- La ventana de 2048 tokens limita cada réplica a unos 1,5–2 minutos de voz (1 token = 40 ms).
- Los cuantizados K (Q4_K_M, Q5_K_M, Q6_K) rompen la generación en este tamaño, con silencios o ruido reproducibles; solo Q4_0 y Q8_0 son viables.
- Ejecución solo en CPU en las pruebas del autor; el rendimiento en GPU no está documentado.
- Riesgo de alucinación acústica o artefactos en textos largos o poco habituales, derivado del tamaño reducido del modelo.
- No se documentan sesgos específicos de idioma, género o acento en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de atribución a Alibaba Qwen incluido en `NOTICE`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; la conversión es de un tercero, no oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aiparkmsg/qwen3-tts-12hz-0.6b-base
- Modelo original: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
