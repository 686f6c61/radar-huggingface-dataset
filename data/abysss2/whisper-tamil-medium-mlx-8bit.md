# abysss2/whisper-tamil-medium-mlx-8bit

## Resumen

`whisper-tamil-medium-mlx-8bit` es una version cuantizada a 8 bits en formato MLX del modelo de reconocimiento automatico del habla Whisper medium adaptado al tamil por Vasista Sai Lodagala (`vasista22/whisper-tamil-medium`). El modelo lo publica el usuario `abysss2` como copia reducida de su conversion previa en float16 (`abysss2/whisper-tamil-medium-mlx`), pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-whisper`.

La aportacion de este repositorio es exclusivamente de despliegue: aplica cuantizacion de 8 bits con tamano de grupo 64 a todas las capas Linear y Embedding del modelo, reduciendo el peso del repositorio de 1,53 GB (float16) a 0,82 GB. El modelo base mantiene la arquitectura encoder-decoder transformer de Whisper en su variante medium y reconoce unicamente tamil (`ta`).

Es relevante para desarrolladores que necesitan transcripcion de voz en tamil sobre portatiles y equipos Apple Silicon con memoria unificada limitada: la cuantizacion practicamente no degrada la tasa de error de palabra (WER de 59,35 frente a 59,38 del float16 en IndicVoices) y reduce el uso pico de memoria MLX de 2,24 GB a 1,53 GB, con un factor de tiempo real de 0,162.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper medium (encoder-decoder transformer) |
| Parametros totales | no disponible (variante medium de Whisper; el autor no declara el recuento exacto) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como ventana de tokens; Whisper procesa audio en ventanas de 30 s |
| Tipos de cuantizacion | 8 bits, tamano de grupo 64, en todas las capas Linear y Embedding; la tabla de posiciones del encoder permanece en float16 (existe tambien una version float16 de 1,53 GB) |
| Idiomas soportados | tamil (`ta`) |
| Licencia | Apache-2.0 (la misma que el modelo original) |
| Formato de pesos | MLX (libreria `mlx`); no se ofrecen pesos GGUF ni safetensors en este repositorio |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium: un encoder-decoder transformer con atencion completa, disenado para transcripcion de audio en ventanas de 30 segundos. El modelo base `vasista22/whisper-tamil-medium` fue ajustado al tamil por Vasista Sai Lodagala; este repositorio no modifica ni reentrena los pesos, solo aplica cuantizacion de 8 bits mediante `nn.quantize` de MLX partiendo de la conversion float16 intermedia.

Los detalles de entrenamiento del modelo base (numero de tokens de audio, composicion del dataset, posible uso de RLHF o ajuste supervisado) no estan disponibles en la informacion proporcionada. Como innovacion tecnica del repositorio destaca el proceso de validacion de la cuantizacion: se fijo a priori un umbral de como maximo +0,5 puntos de WER frente a float16 y ningun bucle ni cuelgue adicional, y la version se publico tras superar ese criterio con un intervalo de confianza del 95 % de -0,08 a +0,00 puntos de WER obtenido mediante bootstrap emparejado por hablante.

## Capacidades

- Reconocimiento automatico del habla en tamil (`ta`) a partir de audio de 16 kHz mono; el propio ejemplo de la model card usa `load_audio` con ffmpeg.
- Transcripcion de clips largos mediante la ventana de 30 s de Whisper y el parametro `sample_len` ajustado al tamano del audio.
- Decodificacion con control de temperatura (`temperature=0.0` en el ejemplo de referencia) y desactivacion de condicionamiento sobre texto previo (`condition_on_previous_text=False`).
- Ejecucion nativa en Apple Silicon a traves de `mlx-whisper` (probado con 0.4.3 y MLX 0.33.0).
- No consta soporte de tool calling, function calling, agentes, vision ni audio de entrada multilingue; el modelo esta orientado unicamente a transcripcion en tamil.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en tamil en portatiles Mac: el modelo cabe en 1,53 GB de memoria pico MLX y procesa audio a un factor de tiempo real de 0,162 (mediana de 0,78 s por clip), lo que permite transcripciones casi en tiempo real sin GPU dedicada.
- Subtitulado de contenido audiovisual en tamil: integrado en un pipeline offline que invoca `mlx_whisper.transcribe` sobre clips segmentados, con la ventaja de no requerir servicios en la nube y de mantener los datos en el dispositivo.
- Investigacion linguistica sobre tamil hablado: generacion de transcripciones anotadas sobre corpus como IndicVoices para estudios de variacion dialectal, aceptando el WER de referencia de 59,35 en texto normalizado.
- Asistentes de voz locales en Apple Silicon: el modelo puede actuar como etapa ASR en una aplicacion de dictado o de notas de voz para hablantes de tamil, reduciendo el peso de 1,53 GB a 0,82 GB en disco.
- Prototipado de sistemas de atencion al cliente en tamil: un equipo puede evaluar la calidad de Whisper medium en tamil antes de decidir si migra a un modelo mayor o a un servicio gestionado.
- Pipelines de documentacion accesible: transcripcion de grabaciones academicas o institucionales en tamil en entornos sin conexion, aprovechando la licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de IndicVoices en tamil (config `tamil`, split `valid`; 5.276 clips, 8,26 horas, publicado despues del modelo; metricas marcadas como no verificadas en el model-index). La comparativa se realiza frente al mismo modelo en float16, ejecutado en un Apple M5 con 24 GB:

| Metrica | float16 | 8-bit |
|---|---|---|
| WER | 59,38 | 59,35 |
| CER | 26,07 | 26,02 |
| WER (verbatim) | 56,08 | 56,04 |
| Bucles | 19 | 18 |
| Cuelgues | 0 | 0 |
| Factor de tiempo real | 0,197 | 0,162 |
| Mediana de segundos por clip | 0,93 | 0,78 |
| Memoria pico MLX | 2,24 GB | 1,53 GB |

La diferencia de WER frente a float16 es de -0,04 puntos (calculada antes del redondeo), con un intervalo del 95 % de -0,08 a +0,00 mediante bootstrap emparejado por hablante. La carga del repositorio pasa de 1,53 GB a 0,82 GB al aplicar la cuantizacion de 8 bits.

## Requisitos de hardware

- Memoria pico MLX medida: 1,53 GB durante la inferencia del modelo cuantizado (2,24 GB en la version float16).
- Hardware de referencia: Apple M5 con 24 GB de memoria unificada; la model card solo documenta ejecucion en Apple Silicon.
- No es compatible directamente con GPUs NVIDIA ni con llama.cpp, Ollama o vLLM: el formato es MLX y el runtime esperado es `mlx-whisper` (v0.4.3, MLX 0.33.0).
- Despliegue: paquete `mlx-whisper` desde PyPI, con dependencia de ffmpeg para la carga del audio.
- Rendimiento medido: factor de tiempo real de 0,162, mediana de 0,78 segundos por clip y 18 bucles en 5.276 clips, sin cuelgues.
- Requisitos de GPU concreta (A100, H100, RTX 4090) no disponibles, al estar orientado a Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `abysss2/whisper-tamil-medium-mlx-8bit` | Whisper medium (recuento no disponible) | ventanas de 30 s | WER 59,35 / CER 26,02 en IndicVoices tamil valid | Apache-2.0 | Hugging Face, formato MLX |
| `abysss2/whisper-tamil-medium-mlx` (float16) | Whisper medium (recuento no disponible) | ventanas de 30 s | WER 59,38 / CER 26,07, memoria pico 2,24 GB | Apache-2.0 | Hugging Face, formato MLX |
| `vasista22/whisper-tamil-medium` (base) | Whisper medium (recuento no disponible) | ventanas de 30 s | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, pesos sin cuantizar |
| OpenAI Whisper medium (original) | Whisper medium (recuento no disponible) | ventanas de 30 s | no disponible en la informacion proporcionada | MIT | Hugging Face y runtime original |

El modelo original de OpenAI es multilingue y no esta ajustado especificamente al tamil; la comparacion de WER frente a el en IndicVoices tamil no figura en la informacion proporcionada.

## Limitaciones y advertencias

- El WER absoluto en tamil es alto: 59,35 en IndicVoices con referencia normalizada, lo que exige revision humana en casos de uso sensibles.
- El modelo solo soporta tamil (`ta`); no se ha entrenado ni evaluado para otros idiomas.
- La cuantizacion introduce una variacion minima pero no nula: el intervalo de confianza del 95 % de la diferencia de WER llega a +0,00 puntos, por lo que en algunos dominios podria degradarse ligeramente frente a float16.
- Se observan 18 bucles (repeticiones) en 5.276 clips; conviene aplicar mecanismos de deteccion de repeticiones en produccion.
- Las metricas del model-index estan marcadas como no verificadas; son resultados declarados por el autor.
- Ligado al ecosistema MLX y a Apple Silicon: no hay conversion a GGUF ni compatibilidad probada con vLLM, TGI o llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el modelo original de OpenAI Whisper es MIT y la model card pide citar y acreditar a los autores originales; el dataset IndicVoices se distribuye bajo CC BY 4.0.
- El autor advierte de que este repositorio es solo una copia convertida: la precision del modelo es responsabilidad de los autores del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/abysss2/whisper-tamil-medium-mlx-8bit
- Version float16 y documentacion completa: https://huggingface.co/abysss2/whisper-tamil-medium-mlx
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-medium
- Runtime `mlx-whisper`: https://pypi.org/project/mlx-whisper/
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Licencia CC BY 4.0 de IndicVoices: https://creativecommons.org/licenses/by/4.0/
