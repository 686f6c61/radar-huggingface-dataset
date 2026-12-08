# infosave/Kandinsky-S2V-1.0-Pro-distill-cmf

## Resumen

Kandinsky S2V 1.0 Pro-distill es un modelo de generación de vídeo que convierte una única imagen de referencia y una pista de audio de voz en un vídeo de avatar donde se mueve la figura completa, no solo la cabeza. Lo desarrolla el equipo de Kandinsky (kandinskylab) y esta versión concreta es una cuantización publicada por el usuario infosave bajo el formato CMF, empaquetada para el motor de inferencia cortiq, escrito en Rust y sin dependencias de Python ni de frameworks de aprendizaje automatico.

El modelo original es una pipeline de difusion con un transformer de difusion (DiT) como columna vertebral, acompañado de codificadores de voz y texto, un CLIP y un VAE. Esta ficha cubre la variante cuantizada, que empaqueta el DiT, los codificadores, CLIP y el VAE en un unico fichero CMF con pesos de 4 y 8 bits, reduciendo los requisitos de VRAM hasta 16,2 GB en la variante q4tp a 512x512.

La relevancia actual reside en que permite ejecutar generación de vídeo con avatar en hardware de consumo y en GPUs profesionales de gama media (L40S, RTX A5000, RTX 5090, Apple Silicon), con backend Vulkan, CUDA y Metal, y con una licencia MIT que facilita su uso comercial. El repositorio ocupa 56,3 GB e incluye dos ficheros de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (transformer de difusion) con codificadores de voz y texto, CLIP y VAE; empaquetado en formato CMF |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el codificador de voz se detiene a 300 s de audio) |
| Tipos de cuantizacion | q4tp (DiT 4 bits), q8 (DiT 8 bits); bloques de voz y prompt del DiT, Thinker y torre de audio en 8 bits; VAE en 16 bits |
| Idiomas soportados | en, ru, zh |
| Licencia | MIT |
| Formato de pesos | CMF (fichero unico para cortiq); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una pipeline de difusion basada en un DiT que genera latentes de vídeo condicionados por una imagen de referencia y por la pista de voz. El modelo incorpora un codificador de voz (torre de audio), un codificador de texto de 7B (Qwen2.5-Omni Thinker, segun la model card), un CLIP y un VAE (HunyuanVideo VAE) para decodificar los latentes a fotogramas. La generacion se organiza en segmentos de 5 segundos (chunks de 125 fotogramas a 25 fps) y cada segmento se condiciona en el anterior, lo que permite procesar pistas de audio largas.

El proceso de difusion usa 16 pasos por segmento (segmentos pi-Flow) y el modelo base es la variante distill del original, lo que reduce el numero de pasos necesarios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de esta version es el empaquetado CMF y la cuantizacion selectiva: los bloques sensibles (voz, prompt, Thinker, torre de audio) se mantienen en 8 bits y el VAE en 16 bits, mientras el DiT se comprime a 4 bits, logrando una similitud coseno de 0,9996 frente al original en latentes finales y 40,9 dB PSNR en fotogramas decodificados del primer segmento.

## Capacidades

- Generacion de vídeo de avatar a partir de una imagen de referencia y una pista de voz: anima la figura completa, no solo la cabeza.
- Entrada de imagen en PNG o JPEG y audio en WAV (otros formatos via ffmpeg).
- Generacion de vídeo en resoluciones 512x512, 768x512 y 512x768 (bucket de 512 mas cercano a la imagen de entrada).
- Salida en AVI con MJPEG y pista de audio a 25 fps; conversion a mp4 mediante ffmpeg.
- Procesamiento de audio largo por segmentos de 5 segundos, cada uno condicionado en el anterior; el codificador de voz se detiene a 300 s.
- Soporte de prompt de texto personalizado que describe el movimiento (carga el codificador de texto de 7B); por defecto usa un prompt de referencia almacenado en el fichero.
- Modo borrador a 256x256 para previsualizacion rapida (mantiene voz y movimiento, pierde detalle en cara y manos; esta fuera de los tamanos entrenados).
- Ejecucion en Vulkan, CUDA y Metal; tambien en CPU con `CMF_GPU=0` (horas por paso).
- Soporte de seed para reproducibilidad y control de pasos de difusion.

## Casos de uso

- Generacion de avatares para videos corporativos: a partir de un retrato del ponente y una locucion grabada, se produce un video donde la figura se mueve de forma natural, adecuado para formacion interna y comunicaciones sin necesidad de estudio.
- Doblaje y localizacion de contenido: sustituir la pista de audio de un video por una locucion en otro idioma (en, ru, zh) manteniendo la imagen de referencia, util para marketing multilingue.
- Prototipado rapido de personajes animados: usar el modo borrador a 256x256 para iterar sobre el movimiento y la sincronizacion antes de renderizar a 512x512 o 768x512, reduciendo el tiempo de iteracion de minutos a decenas de segundos en GPU.
- Presentadores virtuales para e-learning: generar lecciones con un avatar que se mueve mientras explica el contenido, con soporte de audio de hasta 300 s por tramo y encadenamiento de segmentos para clases completas.
- Creacion de contenido para redes sociales: producir clips cortos de avatar a partir de una foto y una voz, con salida AVI convertible a mp4 para plataformas, en hardware de consumo como Apple Silicon o RTX 5090.
- Pruebas de concepto de sintesis de video en produccion: integrar el motor cortiq (Rust, sin Python) en pipelines de CI/CD para validar la generacion de avatar con un unico binario y un unico fichero de modelo, sin dependencias de frameworks de ML.
- Investigacion en generacion condicionada por audio: usar la variante q8 (coseno 0,9999 frente al original) como referencia cercana al modelo completo para experimentos que requieran alta fidelidad.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia, no de benchmarks academicos (MMLU, HumanEval, GSM8K no aplican a un modelo de generacion de video). Se presentan las mediciones publicadas en la model card.

Rendimiento en L40S con Vulkan, segmento de 5 s (125 fotogramas, 16 pasos):

| Tamano | Tokens | Tiempo por paso | VAE por segmento | 5 s de video | VRAM pico (q4tp) |
|---|---:|---:|---:|---:|---:|
| 512x512 | 36736 | 19,7 s | 8,3 s | 5,6 min | 16,2 GB |
| 768x512, 512x768 | 55104 | 36,9 s | 12,6 s | 10 min | 20,2 GB |
| 256x256 (borrador) | 9184 | 3,3 s | 2,9 s | 64 s | no disponible |

Rendimiento en RTX A5000 (24 GB), q4tp, 512x512:

| Backend | Tiempo por paso | VAE por segmento | 5 s de video | VRAM pico |
|---|---:|---:|---:|---:|
| CUDA | 36,9 s | 31,5 s | 10,5 min | 22,9 GB |
| Vulkan | 50,6 s | 17,9 s | 13,9 min | 15,5 GB |

Rendimiento en MacBook Air M4 (GPU de 10 nucleos, 24 GB, sin ventilador), Metal, q4tp:

| Tamano | Tokens | Tiempo por paso | VAE por segmento | 5 s de video | Memoria pico |
|---|---:|---:|---:|---:|---:|
| 512x512 | 36736 | 955-1047 s | 362 s | 4,45 h | 14,6 GB |
| 256x256 (borrador) | 9184 | 134-149 s | 98 s | ~39 min | 4,7 GB |

Fidelidad frente al original: coseno de 0,9996 (q4tp) y 0,9999 (q8) en latentes finales; 40,9 dB PSNR en fotogramas del primer segmento (q4tp); 50,0-51,6 dB PSNR entre CUDA y Vulkan. En RTX 5090, q8 a 16,8 s por paso con 6,8 s de VAE por segmento.

## Requisitos de hardware

- VRAM estimada: 16,2 GB (q4tp, 512x512, Vulkan), 20,2 GB (q4tp, 768x512), 22,9 GB (q4tp, CUDA, 512x512), 23,7 GB (q8, 512x512), 14,6 GB en memoria unificada en Apple Silicon (512x512).
- GPU recomendadas: NVIDIA L40S, RTX A5000 (24 GB), RTX 5090; cualquier NVIDIA con 24 GB o mas con soporte de cooperative matrix para Vulkan.
- Cabe en GPU de consumo: si, en RTX 5090; en tarjetas de 24 GB con CUDA o Vulkan. En Apple Silicon con Metal (M4 y superiores) tambien es viable.
- Opciones de despliegue: motor cortiq (CLI `cortiq s2v`), con backend Vulkan, CUDA o Metal; CPU con `CMF_GPU=0` (muy lento, horas por paso). Requiere cortiq 0.8.55 o superior (0.8.85+ para CUDA). No hay soporte de vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: en L40S, 5,6 min por cada 5 s de video a 512x512; en RTX A5000, 10,5-13,9 min; en MacBook Air M4, 4,45 h. El modo borrador reduce a 64 s (L40S) o ~39 min (M4).

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | VRAM pico (512x512) | Licencia | Formato |
|---|---|---|---|---|---|
| Kandinsky S2V 1.0 Pro-distill CMF (q4tp) | Avatar speech-to-video | 4 bits | 16,2 GB (Vulkan) | MIT | CMF |
| Kandinsky S2V 1.0 Pro-distill CMF (q8) | Avatar speech-to-video | 8 bits | 23,7 GB | MIT | CMF |
| Kandinsky S2V 1.0 Pro-distill (original) | Avatar speech-to-video | bf16 | no disponible | MIT | Diffusers |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de avatar (como alternativas de speech-to-video) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo anima a una persona real a partir de una fotografia con una voz que puede no ser la suya: riesgo claro de suplantacion de identidad y deepfakes. La model card exige consentimiento del sujeto y prohibe presentar el resultado como grabacion genuina.
- Riesgo de alucinacion visual: el movimiento generado puede no corresponder con la voz o producir artefactos; el modo 256x256 pierde detalle en cara y manos (esta fuera de los tamanos entrenados).
- Limitacion de audio: el codificador de voz se detiene a 300 s; pistas mas largas requieren segmentacion.
- Idiomas soportados limitados a en, ru y zh; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion q4tp introduce una pequena perdida de fidelidad frente al original (coseno 0,9996; 40,9 dB PSNR), aceptable para la mayoria de usos pero no identica al modelo completo.
- Dependencia del motor cortiq y del formato CMF: no es compatible con ecosistemas estandar (Diffusers, ComfyUI) sin conversion; requiere cortiq 0.8.55+.
- Componentes con licencias propias: el Thinker Qwen2.5-Omni y el VAE HunyuanVideo incluidos en el fichero tienen sus propias licencias, que pueden imponer restricciones adicionales al uso comercial aunque el modelo global sea MIT.
- En CPU la inferencia es impractical (horas por paso); en Apple Silicon el tiempo es de horas para 5 s de video a 512x512.
- No se dispone de informacion sobre sesgos demograficos del modelo base ni sobre su evaluacion en ese aspecto.

## Enlaces

- Hugging Face (esta version cuantizada): https://huggingface.co/infosave/Kandinsky-S2V-1.0-Pro-distill-cmf
- Modelo base original: https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Pro-distill-Diffusers
- Repositorio del formato CMF y motor cortiq: https://github.com/infosave2007/cmf
- Releases de cortiq (binarios Linux, macOS, Windows): https://github.com/infosave2007/cmf/releases
