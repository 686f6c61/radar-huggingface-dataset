# Lulu300/gemma-4-e4b-dictation-fr-4bit

## Resumen

Gemma 4 E4B French Dictation Cleanup es un ajuste fino del modelo instructivo google/gemma-4-E4B-it, publicado por el usuario Lulu300, orientado especificamente a la limpieza de dictado por voz en frances y a la reparacion de errores foneticos introducidos por sistemas ASR (reconocimiento automatico del habla). El modelo no transcribe audio: recibe el texto crudo producido por un motor ASR como Parakeet, Whisper o Apple Dictation y devuelve una version corregida, puntuada y normalizada del mismo. Su uso previsto es como componente de postprocesado dentro de la aplicacion Sasayaki, un entorno de dictado local para Apple Silicon.

Se distribuye en formato MLX cuantizado a 4 bits (group_size=64), con un peso en disco de aproximadamente 4,0 GB y 7.481.297.962 parametros segun los safetensors del repositorio. Incluye un stub de vision reducido a 5 tensores y sin torre de audio, lo que permite cargarlo mediante VLMModelFactory de mlx-swift-lm y habilitar el drafter especulativo de Google (mlx-community/gemma-4-E4B-it-assistant-bf16) para acelerar la decodificacion aproximadamente 2x.

El interes de esta ficha es doble: por un lado, documenta un caso de uso muy concreto (postprocesado ASR en frances sobre hardware Apple) con metricas de WER reportadas por el autor; por otro, ilustra el patron de especializacion de un modelo base grande mediante ajuste fino con datos sinteticos y cuantizacion agresiva para despliegue en dispositivo. El modelo se publico el 7 de diciembre de 2026 y no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4, variante E4B) con stub de vision reducido; no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 7.481.297.962 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits con group_size=64 (MLX) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,3 GB |
| Modelo base | google/gemma-4-E4B-it |
| Libreria de inferencia | mlx |
| Tamano en disco | aproximadamente 4,0 GB (segun model card) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B Instruct, un transformer decoder-only de la familia Gemma 4. El ajuste fino conserva la arquitectura del modelo base y sustituye la torre de vision por un stub de 5 tensores sin capas de vision ni torre de audio, de modo que el grafo se pueda instanciar a traves de VLMModelFactory en mlx-swift-lm sin cargar modulos multimodales innecesarios. La cuantizacion a 4 bits con group_size=64 reduce el peso a unos 4 GB y esta pensada para inferencia en Apple Silicon mediante MLX.

El entrenamiento se realizo exclusivamente con datos sinteticos y neutros: 7.642 pares de ASR multi-motor generados a partir de Parakeet, Whisper y Apple Dictation, complementados con pares foneticos y homofonos y con pistas de vocabulario tecnico general. La model card declara explicitamente que no se utilizaron datos privados de usuarios. El modelo admite en el prompt pistas opcionales de vocabulario (campo Vocabulary:) y de confianza ASR (campo Uncertain:), y esta disenado para combinarse con un adaptador LoRA personal por hablante que se entrena localmente en Sasayaki. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Limpieza y normalizacion de texto dictado en frances: puntuacion, mayusculas, separacion de frases y correccion de muletillas.
- Reparacion de errores foneticos y homofonos tipicos de ASR (por ejemplo, confusions entre palabras que suenan igual).
- Aceptacion de pistas de vocabulario en el prompt para sesgar la correccion hacia terminos tecnicos o nombres propios.
- Aceptacion de marcas de incertidumbre del ASR (campo Uncertain:) para decidir que segmentos revisar con mas agresividad.
- Procesamiento en dos modos: llamada unica sobre el texto completo o procesamiento por fragmentos (chunked) para dictados largos.
- Compatibilidad con decodificacion especulativa mediante el drafter gemma-4-E4B-it-assistant-bf16, con una aceleracion reportada de aproximadamente 2x.
- Integracion con un adaptador LoRA personal por hablante para adaptar el estilo y el vocabulario del usuario.
- No realiza transcripcion de audio; no dispone de torre de audio ni de vision funcional (el stub de vision es solo para compatibilidad de carga).
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Postprocesado de dictado en frances en escritorio: el modelo recibe la salida cruda de Apple Dictation o Whisper y devuelve texto puntuado y corregido, aprovechando su entrenamiento especifico sobre errores foneticos en frances.
- Correccion de actas y notas de reunion: dictados largos procesados por fragmentos con el modo chunked, que el autor evalua con 4,8% WER en dictados de 4.160 palabras.
- Entrada de texto por voz en aplicaciones de accesibilidad: al ejecutarse en local sobre Apple Silicon con MLX, permite dictado sin enviar audio ni texto a servicios externos.
- Normalizacion de transcripciones ASR en pipelines de subtitulado: el modelo puede limpiar la salida de Parakeet o Whisper antes de publicar subtitulos en frances, reduciendo el WER bruto del 4,4% al 3,7% en la evaluacion del autor.
- Personalizacion por hablante con LoRA: en Sasayaki se combina con un adaptador LoRA local entrenado con el estilo del usuario, de modo que la correccion respeta vocabulario y expresiones recurrentes.
- Reparacion de vocabulario tecnico en dictado profesional: mediante el campo Vocabulary: del prompt se pueden inyectar terminos de dominio (medicina, derecho, ingenieria) para que el modelo priorice esas formas en la correccion.
- Preprocesado de corpus de voz para entrenamiento: limpieza masiva de transcripciones ASR en frances antes de usarlas como datos de entrenamiento de otros modelos.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la evaluacion ciega del autor sobre dictados reales en frances con el drafter activo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Conjunto de evaluacion | Dictados | Palabras | WER ASR bruto | WER modelo (llamada unica) | WER modelo (chunked) |
|---|---|---|---|---|---|
| gold.jsonl | 22 | 3.078 | 4,4% | 3,7% | 3,9% |
| verbatim-ten.jsonl | 10 | 4.160 | 6,1% | 4,8% | 4,8% |

## Requisitos de hardware

- VRAM/unificada estimada: aproximadamente 4,0 GB de pesos en 4 bits; con overhead de inferencia y cache KV, el consumo real es mayor y no esta cuantificado en la informacion disponible.
- Hardware objetivo: Apple Silicon con MLX (el autor no especifica chip ni memoria minima; por el tamano, un Mac con 16 GB de memoria unificada es un punto de partida razonable, aunque no confirmado).
- GPU NVIDIA: el formato es MLX, por lo que no se puede ejecutar directamente en CUDA sin conversion previa a otro formato; no se documenta dicha conversion.
- GPU de consumo: no aplica en el formato actual; requeriria conversion a GGUF o similar para su uso en llama.cpp u Ollama, no documentada.
- Opciones de despliegue: MLX y mlx-swift-lm (VLMModelFactory), con soporte del drafter especulativo gemma-4-E4B-it-assistant-bf16. vLLM, TGI, llama.cpp y Ollama no estan soportados en este formato segun la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo reporta una aceleracion aproximada de 2x con el drafter activo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Lulu300/gemma-4-e4b-dictation-fr-4bit | 7.481.297.962 | no disponible | safetensors MLX 4 bits | Apache 2.0 | Postprocesado ASR en frances |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | safetensors | licencia Gemma (segun model card del base) | Modelo instructivo general multimodal |
| mlx-community/gemma-4-E4B-it-assistant-bf16 | no disponible | no disponible | safetensors MLX bf16 | no disponible | Drafter especulativo para el base |

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado para frances; su comportamiento en otros idiomas no esta documentado y probablemente sea deficiente.
- No transcribe audio: depende de un motor ASR previo y hereda sus errores no corregidos; la mejora reportada es de 0,7 puntos de WER en gold.jsonl y 1,3 puntos en verbatim-ten.jsonl, no una correccion total.
- Los benchmarks son una evaluacion ciega interna del autor sobre dos conjuntos propios, sin comparacion con lineas base externas ni replicacion independiente; deben tomarse con cautela.
- El entrenamiento usa exclusivamente datos sinteticos, lo que puede introducir un sesgo hacia los patrones de error de los motores ASR incluidos (Parakeet, Whisper, Apple Dictation) y un rendimiento menor con otros motores.
- Riesgo de alucinacion: al ser un modelo generativo, puede reescribir contenido mas alla de la correccion de errores, especialmente en pasajes ambiguos o con pistas de vocabulario mal especificadas.
- El stub de vision no aporta capacidad visual real; no debe asumirse ningun uso multimodal.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni recetas de conversion publicadas.
- Aunque la licencia del repositorio es Apache 2.0, el modelo deriva de Gemma 4 E4B Instruct, cuyos terminos de uso pueden imponer condiciones adicionales; conviene verificar la licencia del modelo base antes de un uso comercial.
- El modelo tiene 0 descargas y 0 valoraciones en el momento de la consulta, sin validacion por parte de la comunidad.
- La fecha de publicacion (diciembre de 2026) y la ausencia de documentacion sobre el contexto maximo dificultan planificar su uso con dictados muy largos sin el modo chunked.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lulu300/gemma-4-e4b-dictation-fr-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Drafter especulativo: https://huggingface.co/mlx-community/gemma-4-E4B-it-assistant-bf16
- Repositorio de Sasayaki: https://git.simonl.fr/Lulu300/sasayaki
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-swift-lm: no disponible en la informacion proporcionada
