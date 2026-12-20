# Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF

## Resumen

Qwen3-ASR-1.7B-zh-TW-GGUF es la version cuantizada en formato GGUF de Maxkuo/Qwen3-ASR-1.7B-zh-TW, un modelo de reconocimiento automatico del habla (ASR) derivado de Qwen3-ASR-1.7B y ajustado especificamente para mandarin de Taiwan y para cambios de codigo mandarin-ingles (code-switching). Lo publica el usuario Maxkuo y esta pensado para ejecutarse con transcribe.cpp, un runtime de inferencia offline para Windows, Linux y macOS que funciona con o sin GPU.

El modelo resuelve la transcripcion de voz a texto en escenarios donde el mandarin de Taiwan y la mezcla de mandarin con ingles son frecuentes (reuniones, clases, actas parlamentarias, dictado personal). La relevancia practica de esta version GGUF es que reduce el peso del modelo de 4,08 GB (BF16) a 1,52 GB (Q5_K_M) con una degradacion de la tasa de error inferior a 0,2 puntos porcentuales en la mayoria de conjuntos de prueba, lo que permite desplegarlo en equipos de consumo.

El modelo tiene 2.038.078.608 parametros (aproximadamente 2,04 mil millones) y se distribuye bajo licencia CC BY-SA 4.0. No es compatible con llama.cpp, Ollama ni LM Studio, ya que estos usan una disposicion de archivo distinta para modelos de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR derivado de Qwen3-ASR-1.7B; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 2.038.078.608 (aproximadamente 2,04 mil millones) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (4,08 GB), Q8_0 (2,19 GB), Q6_K (1,69 GB), Q5_K_M (1,52 GB) |
| Idiomas soportados | zh (mandarin de Taiwan), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (formato especifico de transcribe.cpp; incompatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se sabe que Qwen3-ASR-1.7B-zh-TW es un ajuste fino de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a code-switching mandarin-ingles, y que esta version GGUF es una conversion cuantizada del mismo realizada con el script `scripts/convert-qwen3_asr.py` y la herramienta `transcribe-quantize` de transcribe.cpp (commit `fcdf11c`). Solo se modificaron los campos de nombre, autor y licencia durante la conversion.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite a la ficha del modelo a precision completa (Maxkuo/Qwen3-ASR-1.7B-zh-TW) para detalles sobre datos de entrenamiento y conjuntos de prueba.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en mandarin de Taiwan y en ingles.
- Soporte de code-switching mandarin-ingles, es decir, reconocimiento de enunciados que alternan entre ambos idiomas.
- Salida en caracteres tradicionales o simplificados (el modelo puede emitir simplificado en algunas entradas; se recomienda convertir con OpenCC `s2tw` si se necesita tradicional).
- Ejecucion offline en Windows, Linux y macOS, con o sin GPU (backend CUDA para NVIDIA, Vulkan para otras GPU).
- Integracion con la aplicacion de dictado Handy (probado con Handy 0.10.3 en Windows 11 con GPU NVIDIA).
- No se mencionan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado personal offline: el modelo se integra en la aplicacion Handy colocando el archivo GGUF en la carpeta `models` y seleccionandolo en Settings → Models; al ejecutarse en local sin conexion, es adecuado para usuarios que necesitan transcribir voz en equipos sin GPU dedicada gracias a que el archivo Q5_K_M ocupa solo 1,52 GB.
- Transcripcion de actas parlamentarias: los conjuntos de prueba incluyen Legislative Yuan IVOD con tasas de error de 5,43-5,58 por ciento (sustituciones y eliminaciones), lo que lo hace util para digitalizar sesiones legislativas en mandarin de Taiwan.
- Digitalizacion de clases universitarias: los conjuntos NTUML2021 (mandarin y code-switching) muestran tasas de error de 4,50-4,70 por ciento en mandarin y 8,29-8,88 por ciento en code-switching, adecuado para transcribir grabaciones de clase con terminologia tecnica en ingles.
- Procesamiento de audio en centros de atencion al cliente: la tasa de error de 3,58 por ciento en Common Voice 19 zh-TW permite transcribir llamadas y conversaciones en mandarin de Taiwan para analisis de calidad o generacion de actas.
- Subtitulado y transcripcion de contenido audiovisual en mandarin de Taiwan: el modelo procesa audio WAV a 16 kHz mono (convertido con ffmpeg) y puede integrarse en pipelines de postproduccion para generar subtitulos en caracteres tradicionales.
- Investigacion en ASR multilingue: al soportar code-switching mandarin-ingles y ofrecer cuatro niveles de cuantizacion con tasas de error medidas, es util como linea base para comparar tecnicas de cuantizacion en modelos de reconocimiento del habla.
- Transcripcion de reuniones en entornos empresariales de Taiwan: aunque la model card indica que las reuniones no se probaron en este formato, el modelo esta orientado a conversaciones y puede emplearse en grabaciones de reuniones con mezcla de mandarin e ingles.

## Benchmarks y rendimiento

Las tasas de error se midieron con transcribe.cpp `fcdf11c` y su backend CUDA en una RTX 3060 Ti, una locucion cada vez. La linea base es la version MLX de 8 bits (Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8) sobre las mismas locuciones. Las tasas de error estan en porcentaje: chino por caracter, ingles por palabra; se ignoran puntuacion y mayusculas, y el simplificado se pliega a tradicional.

| Conjunto de prueba | Locuciones | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 3,58 | 3,58 | 3,58 | 3,64 | 3,64 |
| Legislative Yuan IVOD, sustituciones + eliminaciones | 288 | 5,43 | 5,46 | 5,44 | 5,47 | 5,58 |
| NTUML2021 lectures, mandarin | 209 | 4,60 | 4,70 | 4,65 | 4,70 | 4,50 |
| NTUML2021 lectures, code-switching | 188 | 8,53 | 8,70 | 8,88 | 8,29 | 8,59 |
| ASCEND (code-switching, Hong Kong) | 439 | 8,52 | 8,47 | 8,67 | 8,57 | 8,62 |
| GigaSpeechBench Mandarin | 400 | 4,00 | 3,85 | 3,87 | 3,94 | 3,87 |
| Frases en ingles, media de 3 conjuntos | 600 | 13,52 | 13,67 | 13,62 | 14,03 | 13,88 |

Diferencias medias frente a la version MLX de 8 bits (en puntos, intervalo de confianza al 95 por ciento), promedio de mandarin de Taiwan y code-switching:

| Cuantizacion | Diferencia media (puntos) | IC 95% |
|---|---|---|
| BF16 | +0,05 | −0,03 a +0,16 |
| Q8_0 | +0,14 | +0,01 a +0,28 |
| Q6_K | −0,01 | −0,19 a +0,17 |
| Q5_K_M | +0,06 | −0,16 a +0,29 |

El ingles se degrada mas con la cuantizacion que el mandarin: Q6_K empeora 0,50 puntos en ingles. Ninguno de los archivos invento una frase sobre 153 silencios reales extraidos de grabaciones de Common Voice, y ninguno entro en bucles de repeticion. No se ofrecen archivos de 4 bits (Q4_K_M) porque en algunos silencios imprimen el marcador interno `<asr_text>` del modelo y el code-switching empeora entre 0,8 y 1,0 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GB para BF16, 2,2 GB para Q8_0, 1,7 GB para Q6_K y 1,5 GB para Q5_K_M (tamano del archivo de pesos; el consumo real puede ser ligeramente superior por el estado del runtime).
- GPU recomendadas: el autor probo con una RTX 3060 Ti usando el backend CUDA; cualquier GPU NVIDIA con al menos 2-4 GB de VRAM libre deberia ser suficiente segun la cuantizacion elegida. Para otras GPU se ofrece el backend Vulkan.
- Cabe en GPU de consumo: si, con Q8_0, Q6_K o Q5_K_M en tarjetas con 2-4 GB de VRAM; BF16 requiere algo mas de 4 GB.
- Opciones de despliegue: transcribe.cpp con backend CUDA (NVIDIA) o Vulkan (otras GPU); ejecucion sin GPU en CPU; integracion con la aplicacion Handy. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no se han publicado comparativas de velocidad; el autor indica explicitamente que la velocidad no se comparo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de ASR en la informacion proporcionada para realizar una comparativa cuantitativa. La unica referencia interna es la version MLX de 8 bits del mismo modelo (Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8), usada como linea base en los benchmarks anteriores.

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-GGUF (este modelo) | 2,04 mil millones | No disponible | Tasas de error de 3,58 a 13,88 por ciento segun conjunto | CC BY-SA 4.0 | Hugging Face, formato GGUF para transcribe.cpp |
| Qwen3-ASR-1.7B-zh-TW-mlx-q8 | 2,04 mil millones (aproximado) | No disponible | Linea base de los benchmarks (MLX 8 bits) | No disponible en la informacion proporcionada | Hugging Face, formato MLX |
| Qwen3-ASR-1.7B-zh-TW (precision completa) | 2,04 mil millones | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- El modelo puede emitir caracteres simplificados en algunas entradas; si se necesita tradicional, hay que convertir la salida con OpenCC (`s2tw`).
- El ingles se degrada mas que el mandarin con la cuantizacion: Q6_K empeora 0,50 puntos en ingles respecto a la version MLX de 8 bits.
- No se ofrecen archivos de 4 bits (Q4_K_M) porque en algunos silencios imprimen el marcador interno `<asr_text>` del modelo y el code-switching empeora entre 0,8 y 1,0 puntos.
- Los archivos no funcionan con llama.cpp, Ollama ni LM Studio, que usan una disposicion de archivo distinta para modelos de audio.
- La velocidad no se comparo y las reuniones no se probaron en este formato.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; es necesario revisar las implicaciones para uso comercial y distribucion de productos derivados.
- Los conjuntos de prueba son subconjuntos muestreados de los usados en la ficha del modelo a precision completa, por lo que los numeros no son directamente comparables con los de esa ficha.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en otros idiomas ni limitaciones de contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Modelo base a precision completa: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version MLX de 8 bits (linea base): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Handy: https://github.com/cjpais/Handy
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Archivo BF16: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF/resolve/main/Qwen3-ASR-1.7B-zh-TW-BF16.gguf
- Archivo Q8_0: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF/resolve/main/Qwen3-ASR-1.7B-zh-TW-Q8_0.gguf
- Archivo Q6_K: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF/resolve/main/Qwen3-ASR-1.7B-zh-TW-Q6_K.gguf
- Archivo Q5_K_M: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF/resolve/main/Qwen3-ASR-1.7B-zh-TW-Q5_K_M.gguf
