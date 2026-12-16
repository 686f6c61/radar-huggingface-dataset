# Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF

## Resumen

Qwen3-ASR-1.7B-zh-TW-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla Maxkuo/Qwen3-ASR-1.7B-zh-TW, un fine-tuning de Qwen3-ASR-1.7B orientado a mandarin de Taiwan y a code-switching entre mandarin e ingles. Lo publica el usuario Maxkuo y esta empaquetado especificamente para transcribe.cpp, un motor de inferencia offline para Windows, Linux y macOS con o sin GPU.

El modelo resuelve la transcripcion de audio a texto en escenarios donde el habla mezcla mandarin (preferentemente en variante taiwanesa) con terminos en ingles, un caso frecuente en reuniones tecnicas, clases universitarias y sesiones parlamentarias en Taiwan. Con 2.038.078.608 parametros (~1,7B) y cuatro niveles de cuantizacion (BF16, Q8_0, Q6_K y Q5_K_M), el rango de tamano va de 4,08 GB a 1,52 GB, lo que permite ejecutarlo en equipos de consumo.

Su relevancia practica radica en que ofrece una alternativa offline y reproducible para ASR bilingue zh-TW/en, con metricas de degradacion por cuantizacion publicadas y verificadas contra la version MLX 8-bit, y con la advertencia explicita de que estos ficheros no son compatibles con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; arquitectura concreta no detallada en la informacion proporcionada) |
| Parametros totales | 2.038.078.608 (~1,7B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M (Q4_K_M no se ofrece) |
| Idiomas soportados | zh (mandarin de Taiwan), en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (para transcribe.cpp; incompatible con llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-1.7B ni el proceso de entrenamiento del fine-tuning Maxkuo/Qwen3-ASR-1.7B-zh-TW (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es que se trata de un fine-tuning de Qwen3-ASR-1.7B especializado en mandarin de Taiwan y en code-switching mandarin-ingles, y que esta version GGUF se ha obtenido convirtiendo el modelo con `scripts/convert-qwen3_asr.py` y cuantizando con `transcribe-quantize` de transcribe.cpp (commit `fcdf11c`). En la conversion solo se modificaron los campos de nombre, autor y licencia.

El detalle tecnico mas relevante de esta publicacion es el formato: los ficheros GGUF siguen el layout de modelos de audio de transcribe.cpp, distinto del que usan llama.cpp, Ollama o LM Studio, por lo que no son intercambiables con esas herramientas. El autor publica hashes SHA-256 de los cuatro ficheros y metricas de degradacion por cuantizacion frente a la version MLX 8-bit, ademas de comprobar que ninguno de los ficheros inventa frases sobre 153 silencios reales extraidos de grabaciones de Common Voice y que ninguno entra en bucles de repeticion en los conjuntos evaluados.

## Capacidades

- Transcripcion de audio a texto (ASR) en mandarin de Taiwan y en ingles.
- Code-switching mandarin-ingles dentro de una misma intervencion.
- Ejecucion offline en Windows, Linux y macOS, con o sin GPU (backend CUDA para NVIDIA, Vulkan para otras GPU).
- Salida en caracteres tradicionales o simplificados segun la entrada; el autor advierte que puede producir caracteres simplificados en algunos casos y recomienda convertir con OpenCC (`s2tw`) si se necesita tradicional.
- Procesamiento de una intervencion cada vez (una utterance por pasada, segun la metodologia de evaluacion).
- Compatibilidad prevista con la aplicacion de dictado offline Handy, que escanea su carpeta `models` en busca de ficheros `.gguf` personalizados (no probado por el autor).
- No se documentan capacidades de vision, audio generation, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion de reuniones tecnicas bilingues: el modelo esta ajustado para code-switching mandarin-ingles, por lo que puede transcribir intervenciones donde se mezclan terminos tecnicos en ingles con frases en mandarin sin cambiar de modelo a mitad de la reunion.
- Actas de sesiones parlamentarias o reuniones institucionales en Taiwan: el conjunto de evaluacion Legislative Yuan IVOD (288 intervenciones, tasa de error 5,44% con Q8_0) indica que el modelo esta calibrado para este tipo de audio formal con sustituciones y eliminaciones.
- Apuntes de clases universitarias: el conjunto NTUML2021 (209 intervenciones en mandarin, 4,65% de error con Q8_0; 188 en code-switching, 8,88%) muestra su utilidad para grabaciones docentes con terminologia mixta.
- Dictado offline en escritorio: integrado en transcribe.cpp o en Handy, permite dictar en mandarin de Taiwan sin conexion a internet y sin GPU dedicada, usando el fichero Q5_K_M de 1,52 GB en equipos con recursos limitados.
- Transcripcion en entornos sin GPU: los backends CPU y Vulkan de transcribe.cpp permiten desplegar el modelo en portatiles y estaciones de trabajo sin NVIDIA, con el coste de velocidad no medido por el autor.
- Procesado por lotes de corpus de audio en investigacion: al ser offline y con licencia CC BY-SA 4.0, se puede usar para transcribir corpus de evaluacion o datasets propios de habla taiwanesa, siempre que se respete la licencia de compartir igual.
- Subtitulado o indexacion de archivos de audio en ingles: el modelo tambien transcribe ingles (tasa de error media de 13,62% en tres conjuntos con Q8_0), aunque con peor rendimiento que en mandarin.

## Benchmarks y rendimiento

Los datos publicados comparan cada cuantizacion con la version MLX 8-bit del modelo base, sobre subconjuntos muestreados de los conjuntos de prueba. Las tasas de error estan en porcentaje: caracteres para chino, palabras para ingles; se ignoran puntuacion y mayusculas, y los caracteres simplificados se convierten a tradicionales.

| Conjunto de prueba | Intervenciones | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 3,58 | 3,58 | 3,58 | 3,64 | 3,64 |
| Legislative Yuan IVOD (sustituciones + eliminaciones) | 288 | 5,43 | 5,46 | 5,44 | 5,47 | 5,58 |
| NTUML2021 clases, mandarin | 209 | 4,60 | 4,70 | 4,65 | 4,70 | 4,50 |
| NTUML2021 clases, code-switching | 188 | 8,53 | 8,70 | 8,88 | 8,29 | 8,59 |
| ASCEND (code-switching, Hong Kong) | 439 | 8,52 | 8,47 | 8,67 | 8,57 | 8,62 |
| GigaSpeechBench mandarin | 400 | 4,00 | 3,85 | 3,87 | 3,94 | 3,87 |
| Frases en ingles, media de 3 conjuntos | 600 | 13,52 | 13,67 | 13,62 | 14,03 | 13,88 |

Diferencia media frente a MLX 8-bit, en puntos (IC 95%), promedio de mandarin de Taiwan y code-switching:

| Cuantizacion | Tamano | Diferencia media (puntos) |
|---|---|---|
| BF16 | 4,08 GB | +0,05 (−0,03 a +0,16) |
| Q8_0 | 2,19 GB | +0,14 (+0,01 a +0,28) |
| Q6_K | 1,69 GB | −0,01 (−0,19 a +0,17) |
| Q5_K_M | 1,52 GB | +0,06 (−0,16 a +0,29) |

El ingles se degrada mas con la cuantizacion que el mandarin: Q6_K empeora 0,50 puntos en ingles. Los ficheros de 4 bits (Q4_K_M) no se ofrecen porque en algunos silencios imprimen el marcador interno de texto ASR del modelo y el code-switching empeora entre 0,8 y 1,0 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: proporcional al tamano del fichero; aproximadamente 4,1 GB para BF16, 2,2 GB para Q8_0, 1,7 GB para Q6_K y 1,5 GB para Q5_K_M, mas el overhead del runtime de transcribe.cpp.
- GPU recomendadas: el autor evaluo con una RTX 3060 Ti y backend CUDA; no se especifican otras GPU recomendadas. Para GPU no NVIDIA se compila con `-DTRANSCRIBE_VULKAN=ON`.
- Cabe en GPU de consumo: si, con Q8_0 o inferiores cabe en tarjetas con 4 GB o mas de VRAM; BF16 requiere al menos 4-5 GB.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` y aplicacion Handy). No es compatible con llama.cpp, Ollama ni LM Studio.
- Latencia y throughput: no disponibles. El autor indica explicitamente que la velocidad no se comparo y que no se probaron reuniones en este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-GGUF (este) | ~1,7B (2.038.078.608) | no disponible | 3,58% CER en Common Voice 19 zh-TW (Q8_0); 8,88% en code-switching NTUML2021 | CC BY-SA 4.0 | GGUF para transcribe.cpp |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW (modelo base) | ~1,7B | no disponible | Referencia de plena precision; el autor remite a su model card para los resultados completos | CC BY-SA 4.0 | Pesos originales (formato no detallado) |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8 | ~1,7B | no disponible | Linea base de la comparativa: 3,58% en Common Voice 19 zh-TW | CC BY-SA 4.0 | Formato MLX 8-bit (Apple Silicon) |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de formato: los ficheros no funcionan con llama.cpp, Ollama ni LM Studio, que usan otro layout para modelos de audio.
- Caracteres simplificados: el modelo puede emitir caracteres simplificados en algunas entradas; si se necesita tradicional hay que convertir con OpenCC (`s2tw`).
- Cuantizacion de 4 bits descartada: Q4_K_M no se ofrece por artefactos (impresion del marcador interno de texto ASR en silencios) y por una degradacion de 0,8 a 1,0 puntos en code-switching.
- Degradacion en ingles: la cuantizacion afecta mas al ingles que al mandarin; Q6_K pierde 0,50 puntos en ingles.
- Velocidad no evaluada: el autor no comparo tiempos de inferencia ni probo reuniones en este formato.
- Evaluacion sobre subconjuntos: los resultados se obtuvieron sobre subconjuntos muestreados de los conjuntos de prueba, por lo que no son directamente comparables con los de la model card de plena precision.
- Licencia CC BY-SA 4.0: cualquier version modificada debe publicarse bajo CC BY-SA 4.0 o una licencia compatible BY-SA, con atribucion al modelo, a su modelo padre y a sus fuentes, indicando los cambios. Es una licencia de compartir igual, no permisiva como Apache 2.0 o MIT.
- Cobertura linguistica limitada a zh (mandarin de Taiwan) e ingles; no se documenta soporte para otros idiomas ni para variedades de mandarin distintas de la taiwanesa.
- Integracion con Handy no probada por el autor.
- No se dispone de informacion sobre sesgos del modelo, riesgo de alucinacion mas alla de la prueba de silencios, ni longitud de contexto maxima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Modelo base (plena precision): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version MLX 8-bit (linea base de la comparativa): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicacion de dictado Handy: https://github.com/cjpais/Handy
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencias compatibles BY-SA: https://creativecommons.org/share-your-work/licensing-considerations/compatible-licenses/
