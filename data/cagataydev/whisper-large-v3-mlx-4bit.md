# cagataydev/whisper-large-v3-mlx-4bit

## Resumen

`cagataydev/whisper-large-v3-mlx-4bit` es una cuantizacion a 4 bits del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3`, convertida al formato MLX para su ejecucion eficiente en hardware de Apple (chips M-series y dispositivos iOS). El autor del artefacto es el usuario de Hugging Face `cagataydev`, mientras que el modelo original pertenece a OpenAI. El problema que resuelve es el de ejecutar un ASR de gran tamano en entornos con memoria unificada limitada: el repositorio ocupa 0,9 GB y el autor indica un peso de 878 MB para la version de 4 bits, frente a los 1645 MB de la variante de 8 bits.

La relevancia practica esta en que Whisper large-v3 es un modelo multilingue de referencia (99 idiomas declarados en la model card) y esta cuantizacion permite desplegarlo en local, sin GPU dedicada, sobre Macs y dispositivos Apple. La model card reporta ademas una tasa de error por palabra (WER) medida con `mlx-audio` 0.6.10 sobre los primeros 100 clips de FLEURS: 5,5 % en turco y 4,1 % en ingles para la version de 4 bits, frente a 6,1 % y 4,2 % del original sin cuantizar.

No se dispone de informacion sobre el proceso de calibracion de la cuantizacion, el numero de grupos ni los parametros exactos del esquema de cuantizacion empleado. La informacion disponible es la de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base `openai/whisper-large-v3`); pesos convertidos a MLX y cuantizados a 4 bits |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 segundos; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | 4 bits (esta variante); existe una variante de 8 bits del mismo autor |
| Idiomas soportados | 99 idiomas declarados en la model card (en, es, zh, de, ru, fr, ja, pt, ca, gl, eu, entre otros) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `mlx`; el repositorio incluye tambien etiquetas `pytorch`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `openai/whisper-large-v3`, que emplea la arquitectura encoder-decoder transformer propia de la familia Whisper, disenada para transcripcion y traduccion de voz. Esta version no reentrena ni modifica la arquitectura: aplica conversion al formato MLX y cuantizacion a 4 bits sobre los pesos originales. El repositorio tiene un tamano de 0,9 GB, coherente con una representacion de 4 bits del modelo.

No se dispone de informacion sobre el dataset de cuantizacion, el numero de tokens de audio empleados en el ajuste posterior ni sobre si se aplico calibracion especifica. La model card unicamente documenta la evaluacion de precision con `mlx-audio` 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS (frases leidas, audio limpio), con deteccion de idioma por parte del modelo, ignorando mayusculas, puntuacion y normalizando cifras. El autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden ser atribuibles al azar.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 99 idiomas, con deteccion automatica del idioma.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper large-v3, no verificada de forma independiente en esta cuantizacion).
- Ejecucion en Apple Silicon mediante MLX, incluida la orientacion a iOS indicada en las etiquetas del repositorio.
- Integracion con la libreria `mlx-audio` para carga y generacion de transcripciones.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso; no aplican a un modelo ASR.
- No se documentan capacidades de vision ni audio mas alla del ASR estandar de Whisper.

## Casos de uso

- Transcripcion local en Mac: cargar el modelo con `mlx_audio.stt.load` y transcribir ficheros WAV en un Mac con chip M-series, sin GPU dedicada ni conexion a servicios externos, gracias al peso de 878 MB.
- Subtitulado de contenido audiovisual: generar transcripciones de audio en castellano o en cualquiera de los 99 idiomas declarados para alimentar pipelines de subtitulado.
- Prototipado rapido de aplicaciones de voz: usar la API de `mlx-audio` en cuadernos o scripts para validar ideas de ASR antes de invertir en infraestructura.
- Aplicaciones iOS experimentales: las etiquetas del repositorio apuntan a iOS, por lo que puede servir para pruebas de transcripcion en dispositivo con memoria limitada.
- Investigacion en cuantizacion: comparar la precision de la variante de 4 bits frente a la de 8 bits y al original usando el protocolo de evaluacion descrito en la model card.
- Transcripcion multilingue de reuniones: el modelo detecta el idioma automaticamente, lo que facilita procesar grabaciones en varios idiomas sin preconfigurar el idioma de entrada.
- Evaluacion de calidad ASR en idiomas de bajos recursos: el amplio conjunto de idiomas declarado permite probar la transcripcion en lenguas como gallego, euskera o catalan, aunque la model card solo aporta cifras de turco e ingles.

## Benchmarks y rendimiento

La model card reporta la tasa de palabras erroneas (WER, menor es mejor) sobre los primeros 100 clips de FLEURS, con `mlx-audio` 0.6.10:

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 6,1 % | 4,2 % |
| 8 bits | 6,4 % | 4,2 % |
| 4 bits (esta version) | 5,5 % | 4,1 % |

El autor advierte que con 100 clips las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 0,9 GB y el autor indica 878 MB para la version de 4 bits; se requiere memoria unificada suficiente para cargar el modelo y procesar el audio.
- Hardware objetivo: chips de Apple (M-series) mediante MLX; las etiquetas incluyen iOS. No se documenta soporte para GPU NVIDIA.
- GPU consumer: no aplica en el sentido habitual; el modelo esta pensado para memoria unificada de Apple Silicon, no para tarjetas graficas dedicadas.
- Despliegue: libreria `mlx-audio` (carga con `mlx_audio.stt.load`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `cagataydev/whisper-large-v3-mlx-4bit` | no disponible | no disponible | 99 | apache-2.0 | safetensors (MLX, 4 bits) |
| `cagataydev/whisper-large-v3-mlx-8bit` | no disponible | no disponible | 99 | apache-2.0 | safetensors (MLX, 8 bits) |
| `openai/whisper-large-v3` | no disponible | no disponible | 99 | apache-2.0 | safetensors (sin cuantizar) |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de otros modelos ASR alternativos. En terminos de precision, la variante de 4 bits obtiene 5,5 % de WER en turco y 4,1 % en ingles, frente a 6,1 % y 4,2 % del original y 6,4 % y 4,2 % de la de 8 bits, segun la medicion del autor.

## Limitaciones y advertencias

- La evaluacion se realizo sobre solo 100 clips por idioma y unicamente en turco e ingles; el autor advierte que diferencias de aproximadamente un punto pueden ser azar.
- No hay datos de precision para el resto de los 99 idiomas declarados, incluido el castellano.
- La evaluacion usa audio limpio de frases leidas (FLEURS); el rendimiento en audio ruidoso, conversacional o con acentos no esta documentado.
- No se especifica el esquema de cuantizacion (grupos, calibracion), lo que dificulta reproducir o auditar el proceso.
- Riesgo de alucinacion y de errores en segmentos de silencio o audio de baja calidad, inherente a los modelos Whisper; no se cuantifica en la informacion disponible.
- La licencia apache-2.0 se hereda del modelo original de OpenAI; el autor indica que se aplican los mismos terminos.
- El modelo esta orientado a MLX y hardware Apple; no se documenta su uso en otras plataformas.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/whisper-large-v3-mlx-4bit
- Variante de 8 bits: https://huggingface.co/cagataydev/whisper-large-v3-mlx-8bit
- Modelo base: https://huggingface.co/openai/whisper-large-v3
