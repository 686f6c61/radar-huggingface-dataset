# Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF

## Resumen
Qwen3-ASR-0.6B-zh-TW-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado al mandarin de Taiwan y al cambio de codigo mandarin-ingles. Lo publica el usuario Maxkuo y esta empaquetado para transcribe.cpp, un motor de inferencia offline que funciona en Windows, Linux y macOS, con o sin GPU.

El modelo resuelve un problema concreto: la transcripcion de audio en el que se mezclan terminos en ingles con mandarin taiwanes, un escenario frecuente en clases universitarias, sesiones parlamentarias y reuniones tecnicas. Frente al Qwen3-ASR-0.6B original reduce la tasa de error en clases con terminos en ingles del 9,66 % al 5,78 % y en conversacion con cambio de codigo del 11,79 % al 9,57 %, segun los datos del autor de la model card.

Es relevante porque ofrece pesos de 0,65 a 1,57 GB segun cuantizacion, aptos para equipos sin GPU dedicada, y porque los ficheros GGUF permiten ejecucion local sin conexion. El repo acumula 1.797 descargas desde el 16 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla basado en Qwen3-ASR (detalle interno no disponible en la informacion proporcionada) |
| Parametros totales | 782.452.240 segun metadatos del Hub (etiquetado como 0.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M |
| Idiomas soportados | zh (mandarin de Taiwan, caracteres tradicionales), en |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (diseno especifico para transcribe.cpp) |

## Arquitectura y entrenamiento
El modelo base es Qwen3-ASR-0.6B, sobre el que Maxkuo ha realizado un ajuste fino para mandarin taiwanes y cambio de codigo mandarin-ingles. La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible indica unicamente que el modelo conversacional se evalua mediante transcripcion de una sola locucion por pasada.

Los ficheros GGUF se han generado para transcribe.cpp con un diseno que no es compatible con llama.cpp ni con Ollama; para esos motores el autor publica una version alternativa en Maxkuo/Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF. El uso de Q8_0 como recomendacion por defecto y la comparacion de cuantizaciones frente a una version MLX de 8 bits sugieren un proceso de conversion y validacion cuantitativa, sin datos adicionales sobre el entrenamiento.

## Capacidades
- Transcripcion de voz a texto en mandarin de Taiwan, con salida preferente en caracteres tradicionales (puede emitir simplificados en algunas entradas; el autor recomienda convertir con OpenCC s2tw).
- Reconocimiento de cambio de codigo mandarin-ingles, con mejora sustancial en terminos tecnicos en ingles.
- Transcripcion en ingles.
- Reconocimiento de voz conversacional y de conferencias.
- Ejecucion offline en Windows, Linux y macOS, con backend CUDA o Vulkan opcional y modo sin GPU.
- Integracion como modelo en la aplicacion de dictado Handy.
- No se documentan en la informacion disponible capacidades de vision, audio generativo, tool calling ni razonamiento por etapas.

## Casos de uso
- Dictado local en escritorio: con Q8_0 (0,85 GB) el modelo puede instalarse en la carpeta de modelos de Handy y transcribir dictado en mandarin taiwanes sin conexion, sin depender de servicios en la nube.
- Transcripcion de clases universitarias en Taiwan: los datos del autor muestran un 5,78 % de error en NTUML2021 frente al 9,66 % del original, lo que lo hace adecuado para apuntes de asignaturas impartidas en mandarin con terminologia tecnica en ingles.
- Actas de sesiones parlamentarias: con un 6,60-6,68 % de tasa de error en el Legislative Yuan IVOD, sirve de primer paso para generar borradores de actas revisables por humanos.
- Analisis de reuniones tecnicas bilingues: el modelo reconoce mezcla de mandarin e ingles (9,57 % de error en ASCEND), util en equipos que trabajan con terminologia en ingles dentro de conversaciones en mandarin.
- Subtitulado y archivado de contenido en mandarin de Taiwan: puede procesar lotes de audio con ffmpeg a 16 kHz mono y convertir la salida con OpenCC para garantir caracteres tradicionales.
- Despliegue en equipos sin GPU: la version Q5_K_M ocupa 0,65 GB y funciona en el backend CPU de transcribe.cpp, lo que permite transcripcion en portatiles modestos o entornos air-gapped.
- Comparacion de calidad de cuantizaciones: los datos publicados permiten elegir entre BF16 y Q8_0 con diferencias de 0,04 puntos de error en la media de taiwan mandarin y cambio de codigo, util para decidir el compromiso entre tamano y precision.

## Benchmarks y rendimiento
Resultados del modelo base (Maxkuo/Qwen3-ASR-0.6B-zh-TW) en servidor vLLM con fp8, tasa de error en porcentaje (menor es mejor):

| Conjunto de prueba | Qwen3-ASR-0.6B | Este modelo |
|---|---|---|
| NTUML2021, clases con terminos en ingles | 9,66 | 5,78 |
| Common Voice 19, lectura en mandarin taiwanes | 5,78 | 4,46 |
| ASCEND, cambio de codigo mandarin-ingles | 11,79 | 9,57 |
| Frases en ingles (media de 3 conjuntos) | 18,48 | 16,96 |
| GigaSpeechBench, mandarin general en 12 dominios | 4,89 | 4,94 |

Resultados de los GGUF de esta pagina con transcribe.cpp (commit fcdf11c) y backend CUDA en una RTX 3060 Ti, frente a la version MLX de 8 bits. Tasa de error en porcentaje: caracteres para chino, palabras para ingles, sin puntuacion ni mayusculas y simplificado plegado a tradicional. Son subconjuntos muestreados, no comparables directamente con la tabla anterior.

| Conjunto de prueba | Enunciados | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 4,98 | 4,85 | 4,85 | 4,88 | 4,81 |
| Legislative Yuan IVOD (sustituciones y omisiones) | 288 | 6,66 | 6,60 | 6,63 | 6,68 | 6,51 |
| NTUML2021, mandarin | 209 | 4,85 | 4,95 | 4,95 | 5,10 | 4,90 |
| NTUML2021, cambio de codigo | 188 | 7,48 | 7,65 | 7,54 | 7,54 | 7,71 |
| ASCEND (cambio de codigo, Hong Kong) | 439 | 9,xx (dato truncado en la model card) | - | - | - | - |

Diferencias agregadas frente a MLX 8-bit (puntos, intervalo de confianza del 95 %): BF16 +0,04 (-0,08 a +0,16), Q8_0 0,00 (-0,12 a +0,12), Q6_K +0,01 (-0,13 a +0,14), Q5_K_M +0,04 (-0,16 a +0,26). El ingles se degrada mas con la cuantizacion: Q6_K empeora 0,62 puntos y Q5_K_M 1,27 puntos.

## Requisitos de hardware
- Tamano en disco: 1,57 GB (BF16), 0,85 GB (Q8_0), 0,69 GB (Q6_K) y 0,65 GB (Q5_K_M); el repo completo ocupa 3,8 GB.
- VRAM estimada: no disponible como cifra oficial; con estos tamanos el modelo cabe en GPUs consumer de 4 GB o superiores usando Q8_0 o inferior.
- GPU recomendadas: el autor ha probado Q8_0 en una RTX 3060 Ti con backend CUDA y en Handy 0.10.3 bajo Windows 11; no se documentan pruebas en A100, H100 ni RTX 4090.
- Ejecucion sin GPU: disponible mediante el backend CPU de transcribe.cpp.
- Motores de despliegue: transcribe.cpp (CLI y libreria, con backend CUDA o Vulkan) y la aplicacion Handy. No compatible con llama.cpp ni con Ollama; para esos existe el repo gemelo Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF.
- Latencia y throughput: no disponibles; las mediciones publicadas se hicieron locucion a locucion, sin cifras de rendimiento.
- Compilacion: `cmake -B build && cmake --build build`, con `-DTRANSCRIBE_CUDA=ON` para NVIDIA o `-DTRANSCRIBE_VULKAN=ON` para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF (este) | 782 M | GGUF (transcribe.cpp) | zh, en | CC-BY-SA-4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF | no disponible | GGUF (llama.cpp) | zh, en | no disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW | 782 M | pesos originales | zh, en | no disponible | Hugging Face |
| Qwen3-ASR-0.6B | 0,6 B | original | mandarin general, ingles | no disponible | base de este ajuste |

La comparativa de calidad frente al Qwen3-ASR-0.6B original figura en la tabla de benchmarks: el ajuste de Maxkuo mejora entre 0,88 y 3,88 puntos en los conjuntos taiwaneses y de cambio de codigo, con una diferencia de +0,05 puntos en GigaSpeechBench.

## Limitaciones y advertencias
- Puede emitir caracteres simplificados en algunas entradas; es necesario aplicar OpenCC (s2tw) si se requiere chino tradicional en la salida.
- La cuantizacion afecta mas al ingles que al mandarin: Q5_K_M empeora 1,27 puntos en ingles.
- Los ficheros de este repo tienen un diseno GGUF propio y no funcionan en llama.cpp ni en Ollama; usar el repo llama.cpp-GGUF para esos motores.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia, y los pesos proceden de un modelo base cuyas condiciones reutiliza el autor.
- No se documenta el contexto maximo del modelo, y el autor advierte que algunas entradas pueden producir caracteres simplificados o errores en terminos en ingles.
- La demo en el navegador ejecuta la version de 1.7 B, no este modelo de 0,6 B.
- La comparativa con MLX 8-bit se realizo sobre subconjuntos muestreados (entre 188 y 439 enunciados) y no es directamente comparable con los resultados a precision completa.
- Riesgo de alucinacion o de transcripcion inventada en audio con ruido, musica o voces superpuestas: no se documentan tasas en esas condiciones.
- La evaluacion del modo Handy solo se hizo en Windows 11 con GPU NVIDIA; otros sistemas no estan probados.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Repo compatible con llama.cpp y Ollama: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-llama.cpp-GGUF
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- App Handy: https://github.com/cjpais/Handy
- Demo de la version 1.7 B: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
