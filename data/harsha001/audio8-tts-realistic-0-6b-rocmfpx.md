# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b-ROCmFPX es una conversion a GGUF de Edge0/Audio8-TTS-Realistic-0.6b, un modelo small de sintesis de voz (text-to-speech) multilingue creado por el usuario Harsha001. Su objetivo es permitir la inferencia de un modelo TTS de 0.6b parametros mediante el fork ROCmFPX de llama.cpp, en C++ nativo (ggml), sin Python ni PyTorch, con soporte para CPU, Vulkan (AMD Strix Halo y otras GPU) y CUDA. El modelo resuelve la generacion de audio realista a partir de texto en 28 idiomas y variantes, en un rango de tamano que cabe en equipos consumer y miniservidores.

El pipeline consta de tres componentes: un modelo de texto tipo Qwen2 (24 capas) que elige el token principal de cada frame de audio (21.5 frames por segundo), un code predictor de 4 capas que completa los 9 codigos restantes por frame, y un decoder de audio (codec arktts) que convierte 10 codigos por frame en audio de 44.1 kHz. El modelo es relevante porque demuestra que TTS realista de 0.6b puede ejecutarse en Strix Halo, una iGPU AMD, mediante cuantizacion ROCmFPX de 6 y 8 bits con perdida minima frente al original en PyTorch.

Advertencia importante: el autor ha archivado la pagina. Los archivos de pesos se eliminaron el 31 de diciembre de 2026 y ya no se pueden descargar desde este repositorio. La pagina se mantiene solo como documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Text model tipo Qwen2 (24 capas, GGUF llama); code predictor de 4 capas y decoder de audio arktts (44.1 kHz) en mmproj |
| Parametros totales | 0.6b (según nombre del modelo; no se ha verificado recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX 8-bit (Q8_0), ROCmFPX 6-bit (Q6_K), ROCmFP4 4-bit (Q4_0 para Strix Halo) |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La arquitectura de ejecucion es de tres modulos encadenados: un text model tipo Qwen2 de 24 capas que predice el token principal de cada frame, un code predictor de 4 capas que completa los otros 9 codigos del frame y un decoder de audio del codec arktts que sintetiza audio a 44.1 kHz. El sampling sigue la referencia del modelo original: top-k 50, top-p 0.9 y temperatura 0.7, con la regla RAS contra repeticiones.

Las cuantizaciones ROCmFPX incluyen escalas por tensor y requieren el fork ROCmFPX (commit 8a705e2f7 o posterior). El autor matiza que en una prueba de teacher forcing en ingles (113 frames) la cuantizacion Q8_0 estandar era ligeramente mas exacta que la ROCmFPX 8-bit. En cuanto a fidelidad frente al original en PyTorch, la tabla de similitud coseno de logits de texto y aciertos del token semantico es: F32 0.9999993 (114/114), BF16 0.999997 (114/114), Q8_0 0.99987 (113/114), Q6_K_ROCMFPX 0.99949 (105/114) y Q4_0_ROCMFP4_STRIX 0.9952 (93/114). El decoder de audio coincide a coseno 0.9999998.

## Capacidades

- Sintesis de voz (text-to-speech) realista a partir de texto en 28 idiomas y variantes (incluido cantonés, yue).
- Generacion de hasta aproximadamente 47 segundos de audio por llamada (1024 frames).
- Reproducibilidad determinista: la opcion `-s <seed>` produce el mismo audio en cada ejecucion.
- Salida de audio a 44.1 kHz mediante el decoder arktts.
- Ejecucion nativa en C++ (ggml), sin dependencias de Python ni PyTorch, lo que facilita despliegues sin entorno Python.
- Aceleracion por CPU, Vulkan (AMD Strix Halo y otros) y CUDA.
- No soporta clonacion de voz a partir de una grabacion de referencia en este runtime; el modelo habla con su propia voz.
- No dispone de conmutador de idioma: el idioma de salida se infiere del texto de entrada.

## Casos de uso

- Locucion automatizada de articulos y noticias: el modelo convierte texto en audio natural en 28 idiomas con una sola llamada de hasta 47 segundos, lo que encaja en boletines cortos, resumenes de noticias y podcasts generados por lotes.
- Sintesis para asistentes de voz en local: al ejecutarse en C++ con Vulkan/CUDA y cuantizaciones de 6 u 8 bits, puede integrarse en un asistente domestico o un dispositivo sin conexion a la nube.
- Narracion automatica en sistemas de e-learning y accesibilidad: se puede generar audio para lecturas en pantalla o cursos en practicamente cualquier combinacion de los 28 idiomas soportados.
- Generacion de locuciones para contenido multimedia en servidor: el runtime llama-tts acepta el texto y un tamano de contexto de audio definido por la longitud, por lo que se puede encadenar en pipelines de video con salida WAV estandar.
- Prototipado TTS en equipos con iGPU AMD Strix Halo: al estar optimizado con ROCmFPX y Vulkan, permite evaluar TTS en hardware integrado sin GPU dedicada.
- Aplicaciones de fisioterapia o entrenamiento guiado con indicaciones habladas: la reproducibilidad por semilla permite regenerar instrucciones identicas entre versiones y validar el contenido de forma determinista.
- Doblaje de bajo coste en entornos de investigacion: las cuantizaciones 6-bit y 8-bit mantienen alta fidelidad respecto al original en PyTorch (coseno > 0.999) y reducen los requisitos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, GSM8K, ASR) en la informacion disponible. La model card incluye, en cambio, verificaciones de fidelidad frente a la referencia en PyTorch y pruebas con Whisper:

| Prueba | Resultado |
|---|---|
| Similitud coseno de logits de texto (F32 / BF16) | 0.9999993 / 0.999997 |
| Similitud coseno de logits de texto (Q8_0 / Q6_K_ROCMFPX / Q4_0) | 0.99987 / 0.99949 / 0.9962 |
| Aciertos del token semantico (Q8_0 / Q6_K / Q4_0) | 113/114 / 105/114 / 93/114 |
| Aciertos del code predictor (Q8_0 / Q6_K / Q4_0) | 963/1017 / 930/1017 / 720/1017 |
| Similitud coseno del decoder de audio frente a PyTorch | 0.9999998 |
| Transcripcion con Whisper (ingles, dos frases, varias semillas) | Palabra por palabra, en todos los archivos |

El autor indica que la velocidad solo se ha medido en una CPU ocupada y que no dispone de cifras de GPU publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: los archivos GGUF del modelo de texto ocupan entre 0.35 GB (Q4_0) y 0.52 GB (Q8_0), y el mmproj de prediccion y decoder de audio ocupa 0.58 GB en BF16. El repositorio completo mide 2.4 GB.
- GPU recomendadas: no disponible. La model card recomienda, para el runtime, CPU, Vulkan (incluida la iGPU AMD Strix Halo) y CUDA.
- Ejecucion en GPU consumer: no confirmada por el autor; el modelo se plantea sobre todo para CPU, Strix Halo (Vulkan) y CUDA.
- Opciones de despliegue: llama-tts del fork ROCmFPX (compilado con `-DGGML_VULKAN=ON`), binario nativo GGUF; no se mencionan integraciones con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: no disponibles; solo se menciona una medicion en CPU ocupada sin cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de TTS multilingue del mismo rango (0.6b) con los que contrastar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- Repositorio archivado: los archivos de pesos se eliminaron el 31 de diciembre de 2026. El modelo no se puede descargar desde esta pagina; la informacion de descargas y likes debe interpretarse a fecha de retirada (5,419 descargas historicas en el momento del archivo).
- Clonacion de voz no soportada: el modelo habla siempre con su propia voz. Para casos que requieran una identidad de hablante concreta, no es adecuado.
- Sin conmutador de idioma: el idioma de salida depende exclusivamente del texto introducido. No se ha verificado el comportamiento en idiomas distintos del ingles; el autor indica que solo se probo con Whisper en ingles.
- Limite de longitud: una llamada genera como maximo unos 47 segundos de audio (1024 frames), por lo que textos largos requieren fragmentacion manual.
- Dependencia del fork: las cuantizaciones ROCmFPX necesitan el fork ROCmFPX en el commit 8a705e2f7 o superior; no funciona con el llama.cpp estandar.
- Riesgo de degradacion con cuantizacion baja: Q4_0 pierde el 18% de aciertos del code predictor frente al original y el 18% de tokens semanticos (93/114); para produccion se recomienda Q6_K o Q8_0.
- Riesgo de alucinacion en el audio: aunque Whisper transcribe correctamente el contenido en ingles, no se ha validado la inteligibilidad en los otros 27 idiomas.
- Licencia: Apache 2.0, permisiva para uso comercial del modelo; el runtime ROCmFPX hereda la licencia MIT de llama.cpp.
- Poco mantenimiento: el repositorio tiene un unico like y el autor lo ha archivado, por lo que no cabe esperar actualizaciones ni soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HV3002/ROCmFPX
- llama.cpp (base del runtime): https://github.com/ggml-org/llama.cpp
- Modelo recomendado por el autor para Strix Halo (DeepSeek-V4.1-Flash-1214, 128 GB): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
