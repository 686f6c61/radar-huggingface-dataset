# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b-ROCmFPX es una conversión a GGUF del modelo de texto a voz Edge0/Audio8-TTS-Realistic-0.6b, publicada por el usuario Harsha001 para el fork ROCmFPX de llama.cpp. Se trata de un modelo TTS multilingüe de 0,6 B de parámetros (497.473.504 pesos según los metadatos del Hub) que convierte texto en audio a 44,1 kHz mediante una arquitectura en tres etapas: un modelo de texto tipo Qwen2 de 24 capas que predice el token de habla principal de cada trama, un predictor de códigos de 4 capas y un decodificador de audio basado en el códec arktts.

Su relevancia práctica está en que elimina la dependencia de Python y PyTorch: el runtime es C++ nativo (ggml) y funciona en CPU, Vulkan (incluida la iGPU AMD Strix Halo) y CUDA. Con cuantizaciones de 4 a 8 bits que ocupan entre 0,35 y 0,52 GB más 0,58 GB del mmproj, es desplegable en equipos sin GPU dedicada. El repositorio tiene un aviso de borrado de los ficheros de pesos previsto para finales de diciembre de 2026, por lo que la disponibilidad futura de los GGUF no está garantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto tipo Qwen2 (24 capas) + predictor de codigos (4 capas) + decodificador de audio arktts |
| Parametros totales | 497.473.504 (0,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (ROCmFPX 8-bit), Q6_K (ROCmFPX 6-bit, recomendada), Q4_0 (ROCmFP4, especifica para Strix Halo); mmproj en BF16 |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue (25) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se organiza en tres componentes. El modelo de texto es un transformer tipo Qwen2 de 24 capas, empaquetado como GGUF estándar de llama, que lee el texto de entrada y elige el token de habla principal de cada trama de audio a 21,5 tramas por segundo. El predictor de códigos, de 4 capas pequeñas e incluido en el fichero mmproj, completa los otros 9 códigos de cada trama. El decodificador de audio, también en el mmproj y basado en el códec arktts, convierte los 10 códigos por trama en audio a 44,1 kHz.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los parámetros de muestreo que reproduce la implementación son los de la referencia: top-k 50, top-p 0,9, temperatura 0,7 y una regla RAS anti-repeticiones. La conversión ROCmFPX añade escalas por tensor y requiere el fork de llama.cpp en el commit `8a705e2f7` o posterior. La fidelidad frente a la referencia PyTorch se documenta con teacher forcing: coseno de logits de texto de 0,99949 para Q6_K y 0,9952 para Q4_0, con 105/114 y 93/114 aciertos del token semántico principal respectivamente.

## Capacidades

- Síntesis de voz multilingüe en 25 idiomas, incluido castellano, con el texto escrito en el idioma deseado (no hay conmutador de idioma).
- Generación de audio a 44,1 kHz con un máximo de aproximadamente 47 segundos (1024 tramas) por llamada.
- Salida determinista mediante semilla (`-s <seed>`): la misma entrada produce el mismo audio.
- Inferencia nativa en C++ sobre ggml, sin Python ni PyTorch, en CPU, Vulkan y CUDA.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No soporta clonación de voz a partir de una grabación de referencia en este runtime; el modelo habla con su propia voz.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento.

## Casos de uso

- Narración de artículos y documentación en castellano: el modelo sintetiza párrafos completos en una llamada de hasta 47 segundos de audio, adecuado para generar locuciones de blogs o manuales sin infraestructura Python.
- Audiolibros y contenido largo por fragmentos: troceando el texto en segmentos de menos de 47 segundos y encadenando llamadas con la misma semilla se mantiene la consistencia de voz entre fragmentos.
- Sistemas de accesibilidad en equipos modestos: al ejecutarse en CPU o en la iGPU Strix Halo con ficheros de 0,35-0,52 GB, puede integrarse en lectores de pantalla o aplicaciones de escritorio sin GPU dedicada.
- Avisos y prompts de voz en aplicaciones de escritorio: la salida determinista con semilla permite pregenerar y cachear locuciones fijas (menús, alertas, confirmaciones) con calidad reproducible.
- Doblaje multilingüe de contenido corto: con 25 idiomas soportados y entrada de texto en el idioma destino, sirve para generar versiones localizadas de anuncios o clips breves.
- Prototipado de asistentes conversacionales: el runtime llama-tts se puede orquestar desde un pipeline C++ junto a un LLM GGUF, evitando la pila PyTorch en entornos embebidos o de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, WER, MOS, etc.) en la información disponible. La model card sí incluye una verificación de fidelidad frente a la referencia PyTorch con teacher forcing (frase en inglés, 113 tramas):

| Modelo de texto (mmproj BF16) | Coseno de logits de texto | Aciertos semánticos | Aciertos del predictor de códigos |
|---|---|---|---|
| F32 (mmproj F32) | 0,9999993 | 114 / 114 | 1010 / 1017 |
| BF16 | 0,999997 | 114 / 114 | 1008 / 1017 |
| Q8_0 | 0,99987 | 113 / 114 | 963 / 1017 |
| Q6_K_ROCMFPX | 0,99949 | 105 / 114 | 930 / 1017 |
| Q4_0_ROCMFP4_STRIX | 0,9952 | 93 / 114 | 720 / 1017 |

El decodificador de audio alcanza un coseno de 0,9999998 frente a PyTorch. Whisper transcribe palabra por palabra la salida libre de todos los ficheros del repositorio en inglés (dos frases, varias semillas); otros idiomas no se han probado. No se han publicado mediciones de velocidad en GPU; la única medición de velocidad se hizo en una CPU con carga.

## Requisitos de hardware

- VRAM/RAM para inferencia: entre 0,35 GB (Q4_0) y 0,52 GB (Q8_0) del modelo de texto, más 0,58 GB del mmproj BF16; en total, aproximadamente 0,93-1,1 GB.
- GPU recomendadas: no hay datos específicos; el runtime soporta Vulkan (AMD Strix Halo y otras GPU) y CUDA.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 1-2 GB de memoria libre es suficiente en teoría, aunque no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (objetivo `llama-tts`, compilado con `-DGGML_VULKAN=ON` o CUDA); no se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han publicado cifras de GPU y la única medición fue en CPU con carga.

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks frente a otros modelos TTS en la información proporcionada. A nivel de especificaciones, la comparación cualitativa es la siguiente:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b ROCmFPX (este) | 0,6 B | No disponible | 25 | Apache 2.0 | GGUF / llama.cpp (ROCmFPX) |
| Edge0/Audio8-TTS-Realistic-0.6b (base) | 0,6 B | No disponible | 25 | Apache 2.0 | Pesos originales (no detallado) |
| Otros modelos TTS de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Aviso del autor (13 de diciembre de 2026): los ficheros de pesos del repositorio se eliminarán en una o dos semanas; solo permanecerán el README y el repositorio como documentación. Quien necesite los GGUF debe descargarlos antes.
- No soporta clonación de voz en este runtime: el modelo habla siempre con su propia voz.
- No hay conmutador de idioma: el texto debe escribirse en el idioma que se quiera sintetizar.
- Límite de aproximadamente 47 segundos (1024 tramas) de audio por llamada.
- La validación de calidad con Whisper solo se realizó en inglés; el resto de idiomas (incluido el castellano) no está verificado.
- La cuantización Q4_0 para Strix Halo degrada notablemente el predictor de códigos (720/1017 aciertos frente a 930/1017 en Q6_K), por lo que puede afectar a la calidad del audio.
- Requiere el fork ROCmFPX en el commit `8a705e2f7` o posterior; los ficheros no son compatibles con llama.cpp estándar.
- No hay mediciones de rendimiento en GPU publicadas; el rendimiento real en producción es desconocido.
- Riesgo de alucinación o artefactos de audio no cuantificado; no se documentan sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base y del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
