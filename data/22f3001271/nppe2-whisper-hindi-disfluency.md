# 22f3001271/nppe2-whisper-hindi-disfluency

## Resumen

El modelo `22f3001271/nppe2-whisper-hindi-disfluency` es un ajuste fino de `openai/whisper-small` desarrollado por el usuario 22f3001271 en el contexto de la competicion DLP 26T3 · NPPE-2. Su tarea no es la transcripcion automatica convencional, sino la restauracion de disfluencias en hindi: dado un audio y una transcripcion parcialmente limpiada (con las muletillas y pausas llenas eliminadas), el modelo reconstruye la transcripcion verbatim insertando las disfluencias que faltan, como `हम्म`, `उम्म`, `अह` o `हां`.

Tecnicamente es un transformer encoder-decoder de tipo Whisper con 241,7 millones de parametros, derivado de la variante `small` de OpenAI. La innovacion operativa es que la transcripcion dada se inyecta como `prompt_ids` del decodificador, de modo que el modelo genera la version verbatim condicionada a ese texto. Un paso posterior de alineacion por palabras conserva cada palabra del texto original y solo inserta los rellenos ausentes.

Es relevante para investigadores en procesamiento de habla que trabajen con transcripcion verbatim en hindi, evaluacion de ASR en condiciones de habla espontanea o pipelines que necesiten recuperar la fidelidad literal de una transcripcion limpiada. El modelo es pequeno, se publica con licencia Apache 2.0 y esta entrenado sobre un corpus reducido de 900 clips, por lo que su alcance es acotado y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper small, 30 s por clip) |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16 en safetensors; el autor no documenta cuantizaciones GGUF/INT8) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo de `openai/whisper-small`, es decir, la arquitectura estandar de Whisper: un encoder convolucional mas transformer que procesa espectrogramas log-Mel de 80 canales y un decoder autorregresivo transformer. El modelo recibe el audio como `input_features` y la transcripcion parcial como `prompt_ids`; genera la transcripcion verbatim tras los tokens especiales `<|startoftranscript|><|hi|><|transcribe|><|notimestamps|>`.

El entrenamiento se realizo sobre 900 clips de hindi de aproximadamente 10 segundos cada uno, procedentes de la competicion NPPE-2, con transcripciones verbatim. Los prompts se corrompieron de la misma forma que las entradas de test (eliminacion de un tipo aleatorio de relleno mediante reemplazo de subcadenas) y se remuestrearon en cada epoca. Se uso ajuste fino completo con AdamW, learning rate 1e-5, calentamiento lineal del 10 %, precision fp16 y SpecAugment, durante 10 epocas sobre los 900 clips. El numero de epocas y la estrategia de insercion se eligieron sobre un split de validacion de 90 clips. La validacion reporta un WER medio por clip de 0,109 con la configuracion final y el merge limitado, frente a 0,202 al copiar el texto dado.

La innovacion principal es el uso del decoder prompt como condicionamiento sobre la transcripcion limpiada y la estrategia de merge `all_cap2`, que limita a 2 rellenos insertados por hueco y por clip. Ademas, un paso de alineacion por palabras repara palabras danadas por la limpieza por subcadenas del dataset (por ejemplo, `ै → है`) y garantiza que ninguna palabra dada se pierda.

## Capacidades

- Restauracion de disfluencias en hindi: inserta pausas llenas y vacilaciones (`हम्म`, `उम्म`, `अह`, `हां`) en una transcripcion parcialmente limpiada.
- Transcripcion ASR condicionada: acepta un prompt de texto y genera la transcripcion verbatim correspondiente al audio.
- Reparacion de palabras danadas por limpieza por subcadenas mediante alineacion por palabras.
- Generacion de transcripcion con marcas de tiempo desactivadas (`<|notimestamps|>`).
- Soporte de inferencia via `transformers` con `WhisperForConditionalGeneration` y `WhisperProcessor`.
- Capacidad multilingue limitada al hindi; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni vision.

## Casos de uso

- Transcripcion verbatim para linguistica de corpus: recuperar la forma literal del habla espontanea en hindi a partir de transcripciones ya limpiadas, util para estudios de disfluencias y analisis conversacional.
- Evaluacion de sistemas ASR: generar referencias verbatim para comparar el comportamiento de modelos ASR en habla espontanea frente a habla leida.
- Pipelines de subtitulado fiel: producir subtitulos que conserven las muletillas cuando el objetivo es la fidelidad literal, no la legibilidad.
- Investigacion en competiciones de speech: servir como baseline reproducible para la tarea NPPE-2 de restauracion de disfluencias, con hiperparametros y estrategia de merge documentados.
- Anotacion asistida de corpus: insertar candidatos de relleno en transcripciones limpiadas para que un anotador humano los revise, reduciendo el coste de anotacion manual.
- Analisis de patrones de vacilacion: cuantificar la frecuencia y posicion de pausas llenas en entrevistas o dialogos en hindi a partir de la salida verbatim.
- Prototipado de herramientas de accesibilidad: generar transcripciones literales de audio en hindi para sistemas que necesiten preservar la informacion paralinguistica textual.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| WER medio por clip (validacion, 90 clips, prompts tipo test) | 0,109 | Configuracion final (10 epocas, merge con tope `all_cap2`) |
| WER medio por clip (baseline copiar el texto dado) | 0,202 | Mismo split de validacion |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (241,7 M de parametros) mas memoria para el encoder y las activaciones; en la practica, 2-3 GB son suficientes para un clip de 30 s.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` (documentado por el autor), y por compatibilidad de arquitectura Whisper small, tambien `vLLM` (soporte ASR), `whisper.cpp` o `faster-whisper` previa conversion de pesos, aunque el autor no documenta estas rutas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 22f3001271/nppe2-whisper-hindi-disfluency | 241,7 M | ventana de audio de 30 s | Restauracion de disfluencias en hindi | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventana de audio de 30 s | ASR multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventana de audio de 30 s | ASR multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | ventana de audio de 30 s | ASR multilingue | Apache 2.0 | Hugging Face |

La diferencia clave frente a los Whisper originales es la tarea: los modelos base transcriben audio a texto, mientras que este ajuste reconstruye disfluencias a partir de una transcripcion ya limpiada. No se dispone de comparativas con otros modelos especificos de restauracion de disfluencias en hindi en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 900 clips de aproximadamente 10 segundos, lo que limita la generalizacion a dominios, acentos o duraciones distintas.
- El idioma soportado es unicamente el hindi; no se ha validado en otros idiomas ni en code-switching.
- La estrategia de merge limita a 2 rellenos insertados por hueco y por clip, lo que puede infraestimar disfluencias en habla muy vacilante.
- Depende de un paso externo de alineacion por palabras y de la estrategia `all_cap2` para conservar las palabras dadas; sin ese pipeline, la salida puede diferir.
- Riesgo de alucinacion propio de los modelos generativos: puede insertar rellenos inexistentes o alterar palabras si el prompt es ambiguo.
- No se documentan sesgos especificos, pero al derivar de Whisper small hereda los sesgos del modelo base en cuanto a acentos y calidad de audio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es experimental y no se ha validado en produccion.
- No se documentan cuantizaciones ni formatos alternativos de pesos; el despliegue esta pensado para `transformers` con safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22f3001271/nppe2-whisper-hindi-disfluency
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
