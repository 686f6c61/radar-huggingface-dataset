# Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF

## Resumen
Qwen3-ASR-0.6B-zh-TW-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW, un ajuste fino de Qwen3-ASR-0.6B orientado a mandarin de Taiwan y a habla con alternancia de codigos mandarin-ingles. Lo publica el usuario Maxkuo y esta pensado para ejecutarse con transcribe.cpp, un motor de inferencia offline para Windows, Linux y macOS que funciona con o sin GPU.

El modelo resuelve la transcripcion de voz a texto en entornos locales y sin conexion, con un tamano reducido (0,65-1,57 GB segun la cuantizacion) que permite desplegarlo en equipos de consumo. Es relevante porque cubre un nicho poco atendido, el mandarin taiwanes con caracteres tradicionales y code-switching, y porque ofrece cuantizaciones verificadas con metricas de degradacion medidas frente a la version MLX de 8 bits.

El repositorio incluye cuatro cuantizaciones (BF16, Q8_0, Q6_K y Q5_K_M) con hashes SHA-256 publicados, y advierte explicitamente de que los ficheros no son compatibles con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR basado en Qwen3-ASR (arquitectura concreta no disponible en la informacion proporcionada) |
| Parametros totales | 782.452.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (no se ofrece Q4_K_M) |
| Idiomas soportados | Zh (mandarin de Taiwan, caracteres tradicionales) y en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (compatible con transcribe.cpp) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3-ASR-0.6B especializado en mandarin de Taiwan y en habla con alternancia de codigos mandarin-ingles. La model card de esta version GGUF no detalla la arquitectura interna ni los datos de entrenamiento, y remite a la model card del modelo de precision completa (Maxkuo/Qwen3-ASR-0.6B-zh-TW) para esa informacion.

La conversion a GGUF se realizo con el script scripts/convert-qwen3_asr.py y la herramienta transcribe-quantize de transcribe.cpp (commit fcdf11c), modificando unicamente los campos de nombre, autor y licencia. El autor documenta que las cuantizaciones de 4 bits (Q4_K_M) no se ofrecen porque en algunos silencios el modelo imprime su marcador interno de etiqueta asr_text y el rendimiento en code-switching empeora entre 0,8 y 1,0 puntos.

## Capacidades
- Transcripcion de voz a texto (speech-to-text) en mandarin de Taiwan y en ingles.
- Manejo de habla con alternancia de codigos mandarin-ingles (code-switching).
- Salida en caracteres tradicionales, aunque el modelo puede emitir caracteres simplificados en algunas entradas; el autor recomienda convertir con OpenCC (s2tw).
- Ejecucion offline en Windows, Linux y macOS, con o sin GPU.
- Integracion con la aplicacion de dictado Handy.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso
- Dictado offline en escritorio: mediante la aplicacion Handy, el modelo permite transcribir voz a texto sin conexion en Windows, macOS y Linux, usando el fichero Q8_0 (0,85 GB) en la carpeta de modelos de la aplicacion.
- Transcripcion de reuniones y actas legislativas: el modelo se ha evaluado sobre el conjunto Legislative Yuan IVOD (288 enunciados), lo que lo hace adecuado para transcribir sesiones parlamentarias o reuniones en mandarin de Taiwan.
- Subtitulado de clases y conferencias: evaluado sobre las clases NTUML2021 (209 enunciados en mandarin y 188 con code-switching), sirve para generar subtitulos de material docente bilingue.
- Procesamiento de audio en servidores sin GPU: al funcionar con transcribe.cpp en modo CPU, puede desplegarse en entornos sin acelerador grafico para tareas por lotes.
- Integracion en pipelines de audio: la CLI transcribe-cli acepta ficheros WAV a 16 kHz mono (convertibles con ffmpeg), lo que facilita su inclusion en scripts de procesamiento.
- Aplicaciones de accesibilidad: la transcripcion local y sin conexion permite construir interfaces de voz para usuarios en entornos con restricciones de privacidad o conectividad.
- Evaluacion de code-switching en contextos de Hong Kong: el modelo se ha probado sobre el conjunto ASCEND (439 enunciados), aunque con tasas de error mas altas (9,29-9,52 %).

## Benchmarks y rendimiento
Las metricas se midieron con transcribe.cpp (commit fcdf11c) y su backend CUDA sobre una RTX 3060 Ti, un enunciado cada vez. La linea base es la version MLX de 8 bits. Las tasas de error estan en porcentaje: chino por caracter, ingles por palabra, ignorando puntuacion y mayusculas, con simplificado convertido a tradicional. Son subconjuntos muestreados de los conjuntos de prueba de la model card del modelo de precision completa, por lo que no son directamente comparables con ella.

| Conjunto de prueba | Enunciados | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 4,98 | 4,85 | 4,85 | 4,88 | 4,81 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 6,66 | 6,60 | 6,63 | 6,68 | 6,51 |
| NTUML2021 clases, mandarin | 209 | 4,85 | 4,95 | 4,95 | 5,10 | 4,90 |
| NTUML2021 clases, code-switching | 188 | 7,48 | 7,65 | 7,54 | 7,54 | 7,71 |
| ASCEND (code-switching, Hong Kong) | 439 | 9,41 | 9,44 | 9,39 | 9,29 | 9,52 |
| GigaSpeechBench mandarin | 400 | 4,81 | 4,81 | 4,92 | 4,85 | 4,80 |
| Frases en ingles, media de 3 conjuntos | 600 | 16,20 | 16,13 | 16,27 | 16,82 | 17,47 |

Ninguno de los ficheros invento una frase en 153 silencios reales extraidos de grabaciones de Common Voice, ni se quedo repitiendo en los conjuntos anteriores. El ingles sufre mas la cuantizacion que el mandarin: Q6_K empeora 0,62 puntos y Q5_K_M 1,27 puntos.

## Requisitos de hardware
- VRAM estimada: no se publica una cifra explicita; el tamano de los ficheros (0,65 GB para Q5_K_M hasta 1,57 GB para BF16) indica que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: el autor solo documenta pruebas en una RTX 3060 Ti con backend CUDA. transcribe.cpp soporta CUDA para NVIDIA y Vulkan para otras GPU.
- Cabe en GPU de consumo: si, con cuantizaciones de 0,65-1,57 GB; tambien funciona en CPU sin GPU.
- Opciones de despliegue: transcribe.cpp (CLI transcribe-cli), aplicacion Handy (0.10.3 probada en Windows 11 con GPU NVIDIA), backend CUDA o Vulkan. No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no se han publicado datos; el autor indica que la velocidad no se comparo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-GGUF (este) | 782.452.240 | No disponible | 4,81-9,52 % en mandarin/code-switching; 16,13-17,47 % en ingles (segun cuantizacion) | CC BY-SA 4.0 | Hugging Face, formato GGUF para transcribe.cpp |
| Qwen3-ASR-0.6B-zh-TW (precision completa) | No disponible | No disponible | Conjuntos de prueba completos en su model card | No disponible en la informacion proporcionada | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW-mlx-q8 | No disponible | No disponible | Linea base de referencia (4,81-16,20 % en los conjuntos muestreados) | No disponible en la informacion proporcionada | Hugging Face, formato MLX |
| Otros modelos ASR de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo puede emitir caracteres simplificados en algunas entradas; para chino tradicional es necesario convertir con OpenCC (s2tw).
- Las cuantizaciones de 4 bits no se ofrecen: Q4_K_M imprime el marcador interno de etiqueta asr_text en algunos silencios y empeora el code-switching entre 0,8 y 1,0 puntos.
- El ingles se degrada mas con la cuantizacion que el mandarin (hasta 1,27 puntos en Q5_K_M).
- Los ficheros no funcionan con llama.cpp, Ollama ni LM Studio, que usan otro formato para modelos de audio.
- El rendimiento se midio en subconjuntos muestreados, no comparables directamente con los resultados de la model card del modelo de precision completa.
- No se comparo la velocidad y no se probaron reuniones en este formato.
- La licencia CC BY-SA 4.0 impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; conviene revisar su compatibilidad con el uso comercial previsto.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en audio ruidoso ni limitaciones de contexto en la documentacion proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-GGUF
- Modelo base (precision completa): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Version MLX de 8 bits: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-mlx-q8
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion Handy: https://github.com/cjpais/Handy
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
