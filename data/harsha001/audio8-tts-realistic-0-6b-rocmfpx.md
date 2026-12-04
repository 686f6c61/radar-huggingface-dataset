# Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX

## Resumen

Audio8-TTS-Realistic-0.6b-ROCmFPX es una distribucion en formato GGUF del modelo de sintesis de voz Edge0/Audio8-TTS-Realistic-0.6b, publicada por el usuario Harsha001 y empaquetada especificamente para ROCmFPX, un fork de llama.cpp orientado a GPUs AMD (en particular Strix Halo) con kernels propios. El modelo original es un TTS multilingue pequeno, con 497.473.504 parametros reales, que cubre 24 idiomas y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion es de infraestructura mas que de modelado: permite ejecutar un TTS multilingue en C++ nativo sobre ggml, sin Python ni PyTorch, en CPU, Vulkan (AMD Strix Halo y otras GPUs) y CUDA. El repositorio incluye cuantizaciones de 8, 6 y 4 bits del modelo de texto, mas un fichero mmproj en BF16 que contiene el code predictor y el decodificador de audio, necesario en todos los casos.

La arquitectura se descompone en tres piezas: un modelo de texto tipo Qwen2 de 24 capas que predice el token de habla principal de cada frame (21,5 frames por segundo de audio), un code predictor de 4 capas que rellena los otros 9 codigos del frame y un decodificador de audio del codec arktts que genera la onda a 44,1 kHz. Una llamada produce como maximo unos 47 segundos de audio (1024 frames).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS en tres etapas: modelo de texto tipo Qwen2 (24 capas) + code predictor (4 capas) + decodificador de audio arktts |
| Parametros totales | 497.473.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_0 (variante ROCmFP4 para Strix Halo); mmproj en BF16 |
| Idiomas soportados | zh, en, ja, ko, de, fr, es, it, ru, ar, fi, hi, id, ms, nl, no, pl, pt, sv, th, tr, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de tokenizacion acustica por frames: el modelo de texto, de tipo Qwen2 con 24 capas y exportado como GGUF estandar de llama, lee el texto de entrada y elige el token de habla principal de cada frame de audio a una tasa de 21,5 frames por segundo. Un code predictor de 4 capas, incluido en el fichero mmproj, completa los 9 codigos restantes de cada frame, y el decodificador de audio del codec arktts convierte los 10 codigos por frame en audio PCM a 44,1 kHz.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF o DPO. El muestreo replica la configuracion de la referencia: top-k 50, top-p 0,9, temperatura 0,7 y una regla RAS contra repeticiones. La innovacion practica de esta publicacion es el runtime: kernels ROCmFPX con escalas por tensor, ejecucion nativa en C++ sobre ggml y soporte de Vulkan y CUDA sin dependencias de Python.

## Capacidades

- Sintesis de voz multilingue en 24 idiomas, incluyendo espanol, ingles, chino, japones, coreano, aleman, frances, italiano, ruso, arabe, hindi, portugues y yue.
- Generacion de audio de hasta aproximadamente 47 segundos por llamada (1024 frames).
- Reproducibilidad mediante semilla: la misma semilla produce el mismo audio.
- Seleccion automatica del idioma segun el texto de entrada, sin conmutador explicito de idioma.
- Ejecucion en CPU, Vulkan y CUDA mediante el runtime ROCmFPX.
- No soporta clonacion de voz a partir de una grabacion de referencia en este runtime; el modelo habla con su propia voz.
- No dispone de tool calling, capacidades de agente ni vision.

## Casos de uso

- Narracion de articulos y documentacion tecnica: el modelo convierte texto plano en audio a 44,1 kHz en una sola llamada de hasta 47 segundos, adecuado para fragmentos de parrafo en pipelines de publicacion.
- Locucion de interfaces de accesibilidad: integracion en aplicaciones de escritorio o moviles que necesiten leer contenido en varios idiomas sin depender de servicios en la nube, gracias a la ejecucion local en C++.
- Generacion de avisos y mensajes pregrabados: su naturaleza determinista con semilla fija permite producir el mismo audio en cada compilacion o despliegue, util para sistemas de megafonia o notificaciones verificables.
- Doblaje de contenido corto: con 24 idiomas cubiertos y sin conmutador de idioma, se puede generar la misma frase en varios idiomas escribiendo el texto en cada uno.
- Prototipado de asistentes de voz en hardware AMD: pensado para Strix Halo y otras GPUs mediante Vulkan, permite validar experiencias de voz en equipos sin GPU NVIDIA.
- Pruebas de regresion de pipelines TTS: las cuantizaciones Q8_0, Q6_K y Q4_0 permiten comparar fidelidad frente a la referencia PyTorch con el mismo conjunto de codigos de entrada.

## Benchmarks y rendimiento

La model card publica una comparacion por teacher forcing contra la referencia PyTorch con una frase de prueba en ingles de 113 frames. No se aportan resultados de benchmarks estandar de TTS como MOS, WER o SIM.

| Modelo de texto (mmproj BF16) | Coseno de logits de texto | Aciertos del token semantico | Aciertos del code predictor |
|---|---|---|---|
| F32 (mmproj F32) | 0,9999993 | 114 / 114 | 1010 / 1017 |
| BF16 | 0,999997 | 114 / 114 | 1008 / 1017 |
| Q8_0 | 0,99987 | 113 / 114 | 963 / 1017 |
| Q6_K_ROCMFPX | 0,99949 | 105 / 114 | 930 / 1017 |
| Q4_0_ROCMFP4_STRIX | 0,9952 | 93 / 114 | 720 / 1017 |

El decodificador de audio alcanza un coseno de 0,9999998 frente a PyTorch. Whisper transcribe palabra por palabra la salida libre de todos los ficheros del repositorio en ingles (dos frases, varias semillas); otros idiomas no se probaron. La velocidad solo se midio en una CPU con carga, sin cifras publicadas de GPU.

## Requisitos de hardware

- VRAM estimada: el modelo de texto ocupa entre 0,35 GB (Q4_0) y 0,52 GB (Q8_0); el mmproj BF16 anade 0,58 GB, por lo que el conjunto completo ronda 0,93-1,10 GB.
- GPU recomendadas: AMD Strix Halo (objetivo principal de la variante ROCmFP4), otras GPUs AMD via Vulkan y GPUs NVIDIA via CUDA.
- Cabe holgadamente en cualquier GPU de consumo con al menos 2 GB de memoria; tambien funciona en CPU.
- Despliegue: binario `llama-tts` del fork ROCmFPX (commit `8a705e2f7` o posterior), compilado con `-DGGML_VULKAN=ON` para Vulkan. No es compatible con llama.cpp upstream sin los kernels ROCmFPX.
- Latencia y throughput: no disponibles; el autor solo midio en una CPU con carga y solicita cifras de GPU a la comunidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Audio8-TTS-Realistic-0.6b-ROCmFPX | 497 M | no disponible | 24 | Apache 2.0 | GGUF |
| Edge0/Audio8-TTS-Realistic-0.6b (original) | 497 M | no disponible | 24 | Apache 2.0 | safetensors / PyTorch |
| Alternativas TTS pequenas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento objetiva.

## Limitaciones y advertencias

- No soporta clonacion de voz en este runtime; la voz es fija y propia del modelo.
- Limite de aproximadamente 47 segundos de audio por llamada (1024 frames); textos mas largos requieren fragmentacion.
- Solo se ha validado la inteligibilidad de la salida en ingles; el resto de los 24 idiomas no se probo.
- La cuantizacion Q4_0 reduce de forma notable la fidelidad del code predictor (720 / 1017 aciertos frente a 1008 / 1017 en BF16), lo que puede degradar la calidad acustica.
- Requiere el fork ROCmFPX; los ficheros no cargan en llama.cpp upstream ni en otras herramientas GGUF estandar.
- Riesgo de artefactos y repeticiones en la sintesis, mitigado parcialmente por la regla RAS pero no eliminado.
- No se han publicado mediciones de latencia ni throughput en GPU.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del codec arktts por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Audio8-TTS-Realistic-0.6b-ROCmFPX
- Modelo base: https://huggingface.co/Edge0/Audio8-TTS-Realistic-0.6b
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp: https://github.com/ggml-org/llama.cpp
