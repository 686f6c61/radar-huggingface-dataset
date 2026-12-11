# anusoft/parakeet-rnnt-th-pathumma-114m-mlx

## Resumen

Parakeet RNNT Thai Pathumma 114M MLX es una conversión de formato del modelo de reconocimiento automático del habla (ASR) `nectec/Pathumma-stt-th-fastconformer-rnnt-large`, desarrollado por NECTEC (Centro Nacional de Electrónica y Tecnología Informática de Tailandia). El modelo original emplea una arquitectura FastConformer combinada con un decodificador RNNT (Recurrent Neural Network Transducer) y cuenta con unos 114 millones de parámetros, especializados exclusivamente en transcripción de audio en tailandés. La aportación de esta ficha (repositorio de `anusoft`) es una conversión de los pesos del checkpoint NeMo original a formato MLX en precisión float16, sin reentrenamiento, para su ejecución eficiente en hardware Apple Silicon.

El interés práctico del modelo reside en su reducido tamaño (221 MB en fp16, 0,2 GB de repositorio) y su bajo consumo de memoria medido (~1,0 GB de pico en un Apple M1 Max), lo que lo sitúa como una opción viable para transcripción local en portátiles y equipos de sobremesa con chip Apple. En las mediciones publicadas por el conversor, supera en precisión a un modelo ASR genérico mucho mayor (Qwen3-ASR-0.6B en 4 bits) sobre dos conjuntos de evaluación en tailandés, con un CER de 10,30 en TVSpeech y 6,01 en FLEURS frente a 16,96 y 16,54 respectivamente.

Es relevante ahora porque demuestra que la conversión de pesos especializados a MLX permite obtener ASR de calidad en idiomas de recursos medios con un coste computacional mínimo, aunque con las limitaciones propias de un modelo mono-idioma, sin puntuación y con muestras de evaluación reducidas (primeras 100 locuciones de cada conjunto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNNT (decoder transducer) |
| Parametros totales | 115.422.209 (~114M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16 (fp16); el repo solo incluye pesos fp16 |
| Idiomas soportados | tailandes (th) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (MLX, fp16) |
| Tamano del repositorio | 0,2 GB (pesos ~221 MB) |
| Libreria de inferencia | mlx-audio (implementacion Parakeet RNNT) |
| Modelo base | nectec/Pathumma-stt-th-fastconformer-rnnt-large |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo original de NECTEC sigue la arquitectura FastConformer: un encoder convolucional-aumentado de tipo Conformer con submuestreo agresivo de la secuencia de audio, acoplado a un decodificador RNNT (transducer) que combina una red de predicción y una red conjunta para emitir tokens de forma autorregresiva. Esta combinación es habitual en ASR de producción porque el RNNT permite decodificación en streaming y alineamiento implícito sin necesidad de un modelo de lenguaje externo. El conversor no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino supervisado o RLHF; la model card solo indica que los pesos provienen del checkpoint NeMo original y que la conversión no implica reentrenamiento.

La innovación técnica de este repositorio es puramente de formato: se transforman los tensores del archivo `.nemo` al layout esperado por MLX. En concreto, se transpone Conv2d de (O,I,H,W) a (O,H,W,I), Conv1d de (O,I,K) a (O,K,I), se renombran los pesos LSTM de `weight_ih_l*`/`weight_hh_l*` a `Wx`/`Wh`, se combinan los sesgos `bias_ih + bias_hh` en un único `bias`, se descartan `num_batches_tracked` y los buffers del preprocesador, y se guarda `model_config.yaml` como `config.json`. No se documenta ninguna técnica de decodificación especulativa ni atención lineal más allá de la propia arquitectura FastConformer.

## Capacidades

- Transcripción de voz a texto en tailandés (ASR) a partir de audio.
- Decodificación RNNT con alineamiento implícito, apta para audio continuo.
- Ejecución en Apple Silicon mediante MLX (mlx-audio), con carga directa desde el repositorio.
- Inferencia local con bajo consumo de memoria (~1,0 GB de pico medido).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: únicamente tailandés.
- No dispone de modo thinking, visión ni audio de entrada más allá del propio ASR.
- La salida carece prácticamente de espaciado y no incluye puntuación.

## Casos de uso

- Transcripción local de reuniones en tailandés: el modelo procesa audio en un portátil con Apple Silicon usando ~1 GB de memoria, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automático de vídeo en tailandés: dado su bajo coste de inferencia, puede ejecutarse en lote sobre archivos de audio y generar transcripciones base que después se puntúan y segmentan con un postprocesador.
- Asistentes de voz en tailandés para aplicaciones móviles o de escritorio: el tamaño de 221 MB permite empaquetar el modelo en una app macOS nativa con MLX, manteniendo la latencia baja en hardware de consumo.
- Indexación y búsqueda de archivos de audio: transcribir grabaciones de centros de llamadas o archivos históricos en tailandés para habilitar búsqueda por texto sobre el contenido hablado.
- Investigación en ASR de bajos recursos: sirve como línea base ligera para comparar técnicas de adaptación o cuantización en tailandés, dado su reducido tamaño y su licencia permisiva CC BY 4.0.
- Prototipado rápido de pipelines ASR en MLX: al cargarse con `mlx_audio.stt.utils.load_model`, permite validar integraciones de audio a texto en entornos Apple sin depender de CUDA ni de infraestructura GPU.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido hablado en tailandés, con la salvedad de que la ausencia de puntuación exige un paso de normalización posterior.

## Benchmarks y rendimiento

Datos publicados por el conversor sobre las primeras 100 locuciones de cada conjunto, en Apple M1 Max con mlx-audio 0.6.10 / mlx 0.32.5, normalización NFKC, minúsculas y solo letras, marcas y dígitos Unicode. CER menor es mejor. Muestras pequeñas, tratar como indicativas.

| Modelo | Tamano | TVSpeech (th) CER | FLEURS th CER | Memoria pico |
|---|---|---|---|---|
| mlx-community/Qwen3-ASR-0.6B-4bit | 0,68 GB | 16,96 | 16,54 | ~2,0 GB |
| parakeet-rnnt-th-pathumma-114m-mlx (este) | 0,22 GB | 10,30 | 6,01 | ~1,0 GB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el modelo es exclusivamente de reconocimiento de voz. No se ha comparado la salida con el runtime NeMo original y se desconoce si el modelo fuente vio FLEURS durante el entrenamiento. No medido en iPhone ni iPad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,0 GB de pico en inferencia fp16 (medido en Apple M1 Max).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte CUDA para este repositorio concreto.
- Cabe en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: mlx-audio (CLI `python -m mlx_audio.stt.generate` y API Python `load_model`). No se documenta vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles de forma explícita; el conversor solo publica memoria pico y CER. No medido en iPhone ni iPad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER TVSpeech (th) | CER FLEURS th | Licencia | Formato |
|---|---|---|---|---|---|---|
| parakeet-rnnt-th-pathumma-114m-mlx | ~114M | no disponible | 10,30 | 6,01 | CC BY 4.0 | MLX safetensors fp16 |
| mlx-community/Qwen3-ASR-0.6B-4bit | ~0,6B | no disponible | 16,96 | 16,54 | no disponible en la informacion | MLX 4-bit |
| nectec/Pathumma-stt-th-fastconformer-rnnt-large (original) | ~114M | no disponible | no disponible | no disponible | CC BY 4.0 | NeMo (.nemo) |

El modelo original de NECTEC es la referencia directa, pero no se han publicado CER comparables en la información disponible. Frente a Qwen3-ASR-0.6B en 4 bits, este modelo obtiene mejor CER en tailandés con menos de un tercio del tamaño y la mitad de memoria pico, aunque la comparación se limita a 100 locuciones por conjunto.

## Limitaciones y advertencias

- Modelo mono-idioma: solo transcribe tailandés; no soporta otros idiomas.
- La salida tiene poco o ningún espaciado y carece de puntuación, lo que obliga a postprocesar para usos editoriales o de subtitulado.
- Riesgo de alucinación y errores en audio con ruido, acentos no estándar o vocabulario técnico; no se documentan métricas en dominios específicos.
- Las métricas publicadas se basan en 100 locuciones por conjunto y deben tratarse como indicativas, no como evaluación robusta.
- Se desconoce si el modelo fuente incluyó FLEURS en entrenamiento, lo que podría inflar el CER de 6,01 en ese conjunto.
- No se ha comparado la salida con el runtime NeMo original; pueden existir diferencias numéricas por la conversión a fp16.
- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado por NECTEC, puede reflejar sesgos del corpus tailandés utilizado.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a NECTEC y al conversor.
- El nombre del directorio local debe conservar "parakeet" para que mlx-audio detecte la arquitectura correctamente.
- No medido en iPhone ni iPad; el rendimiento en dispositivos móviles Apple no está verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anusoft/parakeet-rnnt-th-pathumma-114m-mlx
- Modelo base: https://huggingface.co/nectec/Pathumma-stt-th-fastconformer-rnnt-large
- Modelo de comparación: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-4bit
- Librería de inferencia mlx-audio: https://github.com/Blaizzy/mlx-audio
- Documentación de MLX: https://github.com/ml-explore/mlx
