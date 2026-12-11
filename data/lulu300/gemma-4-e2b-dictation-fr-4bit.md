# Lulu300/gemma-4-e2b-dictation-fr-4bit

## Resumen

Gemma 4 E2B French Dictation Cleanup es un ajuste fino del modelo instructivo google/gemma-4-E2B-it, desarrollado por el usuario Lulu300, orientado a la limpieza de dictado por voz en frances y a la reparacion de errores foneticos procedentes de sistemas ASR (reconocimiento automatico del habla). El modelo no transcribe audio: actua como posprocesador de texto, tomando la salida cruda de un motor ASR y devolviendo una version corregida y legible. Se distribuye cuantizado a 4 bits en formato MLX para Apple Silicon, con un tamano en disco de aproximadamente 2,5 GB.

El modelo parte de la arquitectura Gemma 4 en su variante E2B (effective 2B), con 4.646.067.491 parametros totales segun los pesos safetensors del repositorio. El ajuste se ha realizado exclusivamente con datos sinteticos y neutros: 8.035 pares ASR multi-motor generados a partir de Parakeet, Cohere 2.0/Nano, Voxtral Realtime, Whisper, Qwen3-ASR y Apple Dictation, incluyendo gemelos foneticos y homofonos, autocorrecciones del tipo "pardon" y pistas de vocabulario tecnico. No se han utilizado datos privados de usuarios.

Su relevancia actual radica en que resuelve un problema concreto de los pipelines de dictado local en macOS: reducir la tasa de error de palabra (WER) de la transcripcion sin enviar audio ni texto a la nube. El autor reporta mejoras sustanciales en evaluacion ciega sobre dictados reales en frances, pasando de un WER bruto de entre 4,4% y 8,3% a un WER final de entre 3,4% y 5,5% segun el conjunto de prueba y la modalidad de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B), ajuste fino instructivo con stub de vision recortado |
| Parametros totales | 4.646.067.491 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group_size=64 (MLX) |
| Idiomas soportados | frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,3 GB de repositorio, ~2,5 GB en disco |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre google/gemma-4-E2B-it, la variante instructiva de la familia Gemma 4 con 4,6 mil millones de parametros totales. La model card indica que se ha injertado un "stub de vision" recortado (5 tensores, 0 capas de vision, sin torre de audio) para que el modelo cargue limpiamente a traves de `VLMModelFactory` de `mlx-swift-lm`; esto permite que el drafter especulativo de Google (`mlx-community/gemma-4-E2B-it-assistant-bf16`) funcione a aproximadamente el doble de velocidad. No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO posteriores al ajuste.

El entrenamiento se realizo con 8.035 pares sinteticos de ASR multi-motor, combinando salidas de Parakeet, Cohere 2.0/Nano, Voxtral Realtime, Whisper, Qwen3-ASR y Apple Dictation. Los pares incluyen variantes foneticas y homofonas, autocorrecciones explicitas con la palabra "pardon" y pistas de vocabulario tecnico. El modelo admite de forma opcional pistas en el prompt mediante las etiquetas `Vocabulary:` y `Uncertain:` para indicar vocabulario esperado y niveles de confianza del ASR. Esta disenado para combinarse con un adaptador LoRA personal local por hablante dentro de la aplicacion Sasayaki.

## Capacidades

- Limpieza y correccion de texto dictado en frances procedente de motores ASR, incluyendo reparacion de errores foneticos y homofonos.
- Procesamiento de autocorrecciones habladas (por ejemplo, el hablante dice "pardon" y repite una palabra) para consolidar la version final.
- Aceptacion de pistas opcionales en el prompt: `Vocabulary:` para vocabulario esperado y `Uncertain:` para marcas de confianza del ASR.
- Inferencia en Apple Silicon mediante MLX, con soporte de decodificacion especulativa a traves del drafter de Gemma 4 E2B.
- Compatibilidad con `mlx-swift-lm` y su `VLMModelFactory` gracias al stub de vision recortado.
- Integracion prevista con adaptadores LoRA personales por hablante para personalizacion local.
- Capacidades multilingues limitadas al frances; no se documentan otras lenguas.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso mas alla del posprocesado de texto.

## Casos de uso

- Dictado por voz en macOS: el modelo recibe la transcripcion cruda de Apple Dictation o de un ASR local y devuelve el texto corregido, reduciendo el WER en dictados reales en frances a cifras de entre 3,4% y 5,5% segun el conjunto.
- Posprocesado de pipelines ASR multi-motor: al haberse entrenado con salidas de Parakeet, Cohere, Voxtral, Whisper, Qwen3-ASR y Apple Dictation, puede normalizar y corregir las salidas de cualquiera de estos motores en una capa unica.
- Aplicaciones de accesibilidad: personas con movilidad reducida que dependen del dictado pueden obtener texto mas limpio sin enviar audio a servidores externos, ya que la inferencia es local en Apple Silicon.
- Herramientas de notas y productividad: integracion en editores de texto o aplicaciones de toma de notas que necesiten convertir dictados largos en parrafos coherentes, con el modo "chunked" para dictados extensos (hasta 4.160 palabras en las pruebas del autor).
- Personalizacion por hablante: combinado con el adaptador LoRA local de Sasayaki, permite adaptar el estilo y el vocabulario a un usuario concreto sin reentrenar el modelo base.
- Reparacion de vocabulario tecnico: mediante la pista `Vocabulary:` se pueden inyectar terminos especificos de un dominio (medicina, derecho, ingenieria) para que el modelo corrija transcripciones erroneas de jerga.
- Prototipado rapido en Swift/MLX: al cargar a traves de `VLMModelFactory`, encaja en aplicaciones nativas de macOS que ya usan `mlx-swift-lm` sin necesidad de un servidor de inferencia aparte.

## Benchmarks y rendimiento

Evaluacion ciega del autor (ronda 16, dictados reales en frances, drafter activo):

| Conjunto | Dictados | Palabras | WER ASR bruto | WER una llamada | WER por fragmentos |
|---|---|---|---|---|---|
| gold.jsonl | 22 | 3.078 | 4,4% | 3,4% (2 activaciones de guarda) | 3,8% |
| verbatim-ten.jsonl | 10 | 4.160 | 6,1% | 5,0% | 4,6% |
| verbatim-six.jsonl | 6 | 1.557 | 8,3% | 5,1% | 5,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 2,5 GB en disco para los pesos a 4 bits; en Apple Silicon la memoria unificada necesaria para inferencia ronda los 3-4 GB incluyendo overhead de MLX.
- GPU recomendadas: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores) por el uso de MLX; no esta pensado para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon con 8 GB o mas de memoria unificada; el limite practico lo marca el contexto y el drafter especulativo, que anade memoria.
- Opciones de despliegue: MLX y `mlx-swift-lm` (via `VLMModelFactory`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card indica que el drafter especulativo de Google acelera la generacion aproximadamente 2x.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lulu300/gemma-4-e2b-dictation-fr-4bit | 4,65 B | no disponible | Posprocesado de dictado en frances, 4 bits MLX | Apache 2.0 | Hugging Face, 79 descargas |
| google/gemma-4-E2B-it (base) | 4,65 B (aprox.) | no disponible | Modelo instructivo generalista | Gemma (terminos de uso) | Hugging Face |
| Motores ASR puros (Whisper, Parakeet, Voxtral) | variable | variable | Transcripcion de audio a texto | variable | variable |

La comparativa directa con otros modelos de posprocesado de dictado en frances no esta disponible en la informacion proporcionada. La diferencia clave frente al modelo base es la especializacion en limpieza de dictado y la cuantizacion a 4 bits para MLX; frente a los motores ASR puros, la diferencia es que este modelo no transcribe audio, sino que corrige la salida de estos.

## Limitaciones y advertencias

- Solo soporta frances; no se ha entrenado ni evaluado para otros idiomas.
- El entrenamiento es 100% sintetico, por lo que puede generalizar peor ante estilos de habla, acentos o jergas no representados en los datos generados.
- Riesgo de alucinacion: al ser un modelo generativo, puede introducir palabras o reformulaciones no presentes en el dictado original, especialmente en pasajes ambiguos.
- La evaluacion reportada es del propio autor (evaluacion ciega interna, ronda 16), sin replicacion independiente ni benchmarks estandar.
- Dependencia de MLX y Apple Silicon: no es desplegable en GPU NVIDIA ni en entornos Linux con CUDA sin conversion adicional no documentada.
- El stub de vision recortado implica que el modelo no tiene capacidades reales de vision ni audio, a pesar de cargarse a traves de una factoria VLM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios terminos de uso que deben respetarse.
- El repositorio tiene solo 79 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es muy limitada.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar el troceado de dictados largos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Lulu300/gemma-4-e2b-dictation-fr-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Drafter especulativo: https://huggingface.co/mlx-community/gemma-4-E2B-it-assistant-bf16
- Repositorio Sasayaki: https://git.simonl.fr/Lulu300/sasayaki
