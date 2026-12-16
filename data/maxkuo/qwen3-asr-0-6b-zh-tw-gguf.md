# Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF

## Resumen

Qwen3-ASR-0.6B-zh-TW-GGUF es la version cuantizada en formato GGUF de Maxkuo/Qwen3-ASR-0.6B-zh-TW, un modelo de reconocimiento automatico del habla (ASR) derivado de Qwen3-ASR-0.6B y ajustado para mandarin de Taiwan y cambio de codigo mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse con transcribe.cpp, un motor de transcripcion offline disponible para Windows, Linux y macOS, con o sin GPU.

El modelo resuelve la transcripcion de voz en entornos sin conexion y con recursos limitados: con 782,45 millones de parametros y archivos de entre 0,65 GB y 1,57 GB segun cuantizacion, cabe en equipos de consumo. Es relevante porque ofrece una alternativa local a los servicios de ASR en la nube para audio en chino tradicional y conversaciones mixtas chino-ingles, un caso frecuente en Taiwan.

La ficha se centra en los pesos GGUF; los detalles de entrenamiento, datos y limitaciones del modelo base se remiten a la model card de Maxkuo/Qwen3-ASR-0.6B-zh-TW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR basado en Qwen3-ASR-0.6B; arquitectura concreta no detallada en la informacion) |
| Parametros totales | 782.452.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (no se ofrece Q4_K_M) |
| Idiomas soportados | zh (mandarin de Taiwan, chino tradicional), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (para transcribe.cpp; no compatible con llama.cpp, Ollama ni LM Studio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Maxkuo/Qwen3-ASR-0.6B-zh-TW, que a su vez es un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y cambio de codigo mandarin-ingles. Los pesos se convirtieron con `scripts/convert-qwen3_asr.py` y se cuantizaron con `transcribe-quantize` de transcribe.cpp (commit `fcdf11c`); solo se modificaron los campos de nombre, autor y licencia.

No se detalla en la informacion disponible la arquitectura interna (tipo de encoder/decoder, atencion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Esos datos se remiten a la model card del modelo de precision completa. Como innovacion practica, el modelo se distribuye en GGUF para ejecucion offline en CPU o GPU mediante transcribe.cpp, con backend CUDA o Vulkan.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en mandarin de Taiwan y chino tradicional.
- Reconocimiento de cambio de codigo mandarin-ingles (code-switching) dentro de una misma intervencion.
- Transcripcion de ingles, con tasas de error superiores a las del mandarin.
- Ejecucion offline en Windows, Linux y macOS, con o sin GPU.
- Compatibilidad con la aplicacion de dictado Handy (escanea la carpeta `models` en busca de archivos `.gguf`), aunque no se ha probado en ella.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y actas en mandarin de Taiwan: el modelo procesa audio mono a 16 kHz y puede transcribir intervenciones de varias personas, incluyendo fragmentos en ingles, con un archivo Q8_0 de 0,85 GB que cabe en cualquier portatil.
- Subtitulado offline de videos y podcasts: al ejecutarse con transcribe.cpp sin conexion, permite generar subtitulos en chino tradicional en equipos sin GPU, util para contenido local o confidencial.
- Dictado por voz en aplicaciones de escritorio: integrable en herramientas como Handy para dictar texto en chino tradicional o mezclado con ingles, con latencia baja gracias al tamano reducido del modelo.
- Analisis de sesiones parlamentarias o academicas: los resultados en Legislative Yuan IVOD (6,51-6,68 % de error) y NTUML2021 (4,90-5,10 % en mandarin) indican que es adecuado para transcribir grabaciones formales de larga duracion.
- Procesamiento de audio en entornos con recursos limitados: la version Q5_K_M (0,65 GB) permite desplegar ASR en dispositivos de borde o contenedores pequenos, a costa de un empeoramiento de 1,27 puntos en ingles.
- Sistemas de accesibilidad y transcripcion en tiempo real: al no depender de la nube, se puede usar en aplicaciones de asistencia para personas con discapacidad auditiva en contextos sin conectividad.
- Pipeline de datos para entrenamiento de modelos de lenguaje: transcripcion masiva de corpus de audio en mandarin de Taiwan para generar texto etiquetado, con la advertencia de convertir caracteres simplificados a tradicionales con OpenCC (`s2tw`).

## Benchmarks y rendimiento

Tasas de error en porcentaje (chino por caracter, ingles por palabra; puntuacion y mayusculas ignoradas, simplificado convertido a tradicional). Medido con transcribe.cpp `fcdf11c` y backend CUDA en una RTX 3060 Ti, una locucion cada vez. La linea base es la version MLX 8-bit del mismo modelo.

| Conjunto de prueba | Locuciones | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 4,98 | 4,85 | 4,85 | 4,88 | 4,81 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 6,66 | 6,60 | 6,63 | 6,68 | 6,51 |
| NTUML2021 clases, mandarin | 209 | 4,85 | 4,95 | 4,95 | 5,10 | 4,90 |
| NTUML2021 clases, code-switching | 188 | 7,48 | 7,65 | 7,54 | 7,54 | 7,71 |
| ASCEND (code-switching, Hong Kong) | 439 | 9,41 | 9,44 | 9,39 | 9,29 | 9,52 |
| GigaSpeechBench mandarin | 400 | 4,81 | 4,81 | 4,92 | 4,85 | 4,80 |
| Frases en ingles (media de 3 conjuntos) | 600 | 16,20 | 16,13 | 16,27 | 16,82 | 17,47 |

Diferencia media frente a la version MLX 8-bit (puntos, IC 95 %): BF16 +0,04 (-0,08 a +0,16); Q8_0 0,00 (-0,12 a +0,12); Q6_K +0,01 (-0,13 a +0,14); Q5_K_M +0,04 (-0,16 a +0,26). El ingles sufre mas la cuantizacion: Q6_K empeora 0,62 puntos y Q5_K_M 1,27 puntos. Ninguno de los archivos invento frases en 153 silencios reales extraidos de Common Voice ni entro en bucles de repeticion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,65 GB (Q5_K_M) y 1,57 GB (BF16) solo para los pesos; con overhead del runtime, aproximadamente 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor midio con una RTX 3060 Ti usando el backend CUDA. Para GPUs no NVIDIA, transcribe.cpp ofrece backend Vulkan.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050 o superior, RTX 20/30/40, integradas con Vulkan) y tambien en CPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y libreria), con flags `-DTRANSCRIBE_CUDA=ON` o `-DTRANSCRIBE_VULKAN=ON`; la aplicacion Handy puede cargar los `.gguf`. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no se han publicado mediciones de velocidad; el autor indica explicitamente que no se comparo la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-GGUF (este) | 782,45 M | No disponible | zh, en | CC BY-SA 4.0 | GGUF / transcribe.cpp |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW (base full precision) | No disponible | No disponible | zh, en | CC BY-SA 4.0 | Pesos originales |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8 | No disponible | No disponible | zh, en | CC BY-SA 4.0 | MLX 8-bit (Apple Silicon) |

La comparativa con otros modelos ASR de tamano similar (por ejemplo, Whisper small o variantes de Qwen3-ASR sin ajuste a Taiwan) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo puede emitir caracteres simplificados en algunas entradas; es necesario convertir a tradicional con OpenCC (`s2tw`) si se requiere chino tradicional.
- La cuantizacion degrada mas el ingles que el mandarin: Q6_K pierde 0,62 puntos y Q5_K_M 1,27 puntos en ingles.
- No se ofrecen archivos de 4 bits (Q4_K_M): en algunos silencios imprimen el marcador interno `<asr_text>` del modelo y el code-switching empeora entre 0,8 y 1,0 puntos.
- Los archivos no funcionan con llama.cpp, Ollama ni LM Studio, que usan otro formato para modelos de audio.
- No se ha probado el modelo en la aplicacion Handy ni en reuniones (meetings) en este formato.
- No se han comparado velocidades ni se han publicado mediciones de latencia o throughput.
- Los resultados de benchmarks son subconjuntos muestreados de los conjuntos de prueba del modelo de precision completa, por lo que no son directamente comparables con los de su model card.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia (o una compatible BY-SA) cualquier version modificada; conviene revisar las implicaciones para uso comercial.
- Los sesgos conocidos, el riesgo de alucinacion y las limitaciones de contexto o idioma no se detallan en la informacion disponible; se remiten a la model card del modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Handy: https://github.com/cjpais/Handy
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencias compatibles BY-SA: https://creativecommons.org/share-your-work/licensing-considerations/compatible-licenses/
