# Lulu300/gemma-4-e4b-dictation-fr-4bit

## Resumen

Gemma 4 E4B French Dictation Cleanup es un ajuste fino del modelo instructivo google/gemma-4-E4B-it, desarrollado por Lulu300, orientado a la limpieza de dictado por voz en frances y a la reparacion de errores foneticos producidos por sistemas ASR (reconocimiento automatico del habla). El modelo no transcribe audio: recibe texto ya transcrito por un motor ASR y lo corrige, normaliza y completa alli donde el reconocedor ha fallado por homofonia o confusion fonetica. Su integracion nativa es la aplicacion Sasayaki, un entorno de dictado local para Apple Silicon.

El modelo se distribuye cuantizado a 4 bits (group_size=64) en formato MLX, con un tamano en disco de 4,0 GB y 7.481.297.962 parametros en los tensores safetensors, lo que permite ejecucion local en equipos con chip de Apple. Incorpora un stub de vision minimo (5 tensores, cero capas de vision, sin torre de audio) que permite cargarlo mediante VLMModelFactory de mlx-swift-lm y aprovechar el drafter especulativo de Google para acelerar la decodificacion aproximadamente al doble.

Es relevante porque aborda un problema practico poco cubierto por los modelos generalistas: la posedicion de transcripciones ASR en frances con vocabulario tecnico, correcciones autoinducidas y pistas de confianza. Su licencia Apache 2.0 y su naturaleza totalmente sintetica en los datos de entrenamiento facilitan su adopcion sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino del modelo instructivo base; stub de vision minimo sin capas de vision ni torre de audio |
| Parametros totales | 7.481.297.962 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (group_size=64), formato MLX |
| Idiomas soportados | Frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4,0 GB en disco; repo de 8,5 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y se ha ajustado para una tarea concreta de posprocesado de texto. La distribucion es una cuantizacion a 4 bits con group_size=64 pensada para MLX en Apple Silicon. El autor incorpora un stub de vision de cinco tensores y cero capas efectivas de vision, sin torre de audio, con el objetivo de que el modelo cargue a traves de VLMModelFactory de mlx-swift-lm y pueda combinarse con el drafter especulativo mlx-community/gemma-4-E4B-it-assistant-bf16, que acelera la generacion aproximadamente 2x.

El entrenamiento se realizo exclusivamente con datos sinteticos y neutros: 8.035 pares multi-motor de ASR generados con Parakeet, Cohere 2.0 / Nano, Voxtral Realtime, Whisper, Qwen3-ASR y Apple Dictation, complementados con variantes foneticas y homofonas, autocorrecciones del tipo "pardon" y pistas de vocabulario tecnico general. No se emplearon datos privados de usuarios. El modelo admite pistas opcionales en el prompt mediante las etiquetas `Vocabulary:` y `Uncertain:` para orientar la correccion segun el vocabulario esperado y la confianza del ASR. Esta disenado para combinarse con un adaptador LoRA personal local de Sasayaki para personalizacion por hablante.

## Capacidades

- Limpieza y normalizacion de transcripciones de dictado en frances: puntuacion, mayusculas, muletillas y segmentacion.
- Reparacion de errores foneticos y homofonos tipicos de motores ASR, incluyendo confusiones entre palabras de sonido similar.
- Procesamiento de autocorrecciones habladas (por ejemplo, el hablante corrige con "pardon" o reformula).
- Aceptacion de pistas opcionales en el prompt: `Vocabulary:` para vocabulario esperado y `Uncertain:` para indicar fragmentos de baja confianza del ASR.
- Manejo de vocabulario tecnico general inyectado mediante pistas.
- Compatibilidad con decodificacion especulativa mediante el drafter de Google, con ganancia aproximada de 2x en velocidad.
- Carga a traves de VLMModelFactory de mlx-swift-lm gracias al stub de vision.
- Soporte de un adaptador LoRA personal por hablante para personalizacion local.
- No realiza transcripcion de audio ni vision real: el stub de vision existe solo para compatibilidad de carga.

## Casos de uso

- Dictado local en macOS y iOS: integrado en Sasayaki, el modelo recibe la salida cruda de Apple Dictation o de otro motor ASR y devuelve texto limpio con puntuacion y correcciones, todo en el dispositivo.
- Posedicion de transcripciones de reuniones: se encadena tras Whisper o Parakeet para reducir la tasa de error de palabra (WER) de las actas antes de archivarlas o resumirlas.
- Correccion de notas clinicas o de campo dictadas: con la pista `Vocabulary:` cargada con terminos del dominio, el modelo corrige terminos tecnicos mal reconocidos por el ASR.
- Subtitulado y transcripcion de contenido en frances: el modelo normaliza segmentacion y corrige homofonos antes de generar subtitulos, mejorando la legibilidad sin intervencion manual.
- Asistentes de voz para atencion al cliente en frances: se situa entre el motor ASR y el modulo de comprension para garantizar que las consultas lleguen con la menor distorsion posible.
- Pipelines de accesibilidad: personas con movilidad reducida que dictan texto largo se benefician de la correccion automatica de errores foneticos y de la gestion de autocorrecciones habladas.
- Prototipado rapido en Apple Silicon: al ocupar 4,0 GB y cargar en MLX, sirve para experimentar con posprocesado ASR en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion ciega del autor (ronda 16, dictados reales en frances, con drafter activo):

| Conjunto | Dictados | Palabras | WER ASR bruto | WER una llamada | WER por fragmentos |
|---|---|---|---|---|---|
| gold.jsonl | 22 | 3.078 | 4,4 % | 3,3 % (2 disparos de guarda) | 3,8 % |
| verbatim-ten.jsonl | 10 | 4.160 | 6,1 % | 4,7 % | 4,8 % |
| verbatim-six.jsonl | 6 | 1.557 | 8,3 % | 5,3 % | 5,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria unificada estimada: 4,0 GB en disco para los pesos a 4 bits; en ejecucion conviene reservar entre 5 y 6 GB de memoria unificada para pesos, cache KV y overhead.
- Hardware objetivo: chips de Apple Silicon (series M1, M2, M3, M4 y posteriores) con al menos 8 GB de memoria unificada; 16 GB recomendables para trabajar con contexto amplio y el drafter activo.
- GPU NVIDIA: no es el objetivo del formato MLX; para CUDA seria necesario reconvertir los pesos a otro formato, no disponible en el repo.
- Cabe en GPU de consumo de Apple Silicon; en GPUs de consumo NVIDIA no se distribuye formato compatible.
- Despliegue: MLX y mlx-swift-lm (VLMModelFactory); opcionalmente con el drafter mlx-community/gemma-4-E4B-it-assistant-bf16 para decodificacion especulativa.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta una aceleracion aproximada de 2x con el drafter especulativo activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lulu300/gemma-4-e4b-dictation-fr-4bit | 7,48 B (4 bits) | no disponible | Posedicion ASR en frances, MLX | Apache 2.0 | Hugging Face, 37 descargas |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | Modelo instructivo generalista | Gemma (terminos propios) | Hugging Face |
| Motores ASR como Whisper o Parakeet | no disponible | no disponible | Transcripcion de audio a texto | variable | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en frances: no se ha entrenado ni evaluado para otros idiomas.
- No transcribe audio: requiere un motor ASR previo; su calidad depende de la calidad de la transcripcion de entrada.
- Riesgo de alucinacion y de sobrerreccion: el modelo puede introducir cambios no deseados en el texto cuando la pista de vocabulario o la confianza del ASR son ambiguas.
- El stub de vision no aporta capacidad visual real; cargarlo como modelo multimodal puede inducir a error si se espera procesamiento de imagenes.
- Formato MLX: no es directamente utilizable en ecosistemas CUDA, vLLM, TGI o llama.cpp sin conversion, no disponible en el repositorio.
- Los benchmarks reportados son evaluaciones internas del autor sobre conjuntos propios, no comparables con resultados publicos estandarizados.
- El modelo esta disenado para combinarse con el LoRA personal de Sasayaki; sin ese adaptador, la personalizacion por hablante no esta incluida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede estar sujeto a los terminos de Gemma; conviene revisarlos antes de un despliegue comercial.
- Repositorio con pocas descargas (37) y sin likes: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Lulu300/gemma-4-e4b-dictation-fr-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter especulativo: https://huggingface.co/mlx-community/gemma-4-E4B-it-assistant-bf16
- Repositorio de Sasayaki: https://git.simonl.fr/Lulu300/sasayaki
