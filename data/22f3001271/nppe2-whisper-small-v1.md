# 22f3001271/nppe2-whisper-small-v1

## Resumen

El modelo `22f3001271/nppe2-whisper-small-v1` es un ajuste fino de `openai/whisper-small` orientado a una tarea muy concreta: la restauracion de disfluencias en transcripciones de audio en hindi. A diferencia de un sistema de reconocimiento de voz convencional, que tiende a producir una transcripcion limpia, este modelo recibe como entrada un audio y una transcripcion parcialmente limpiada (pasada como `prompt_ids` al decoder) y devuelve la transcripcion verbatim, reinsertando muletillas y vacilaciones como `हम्म`, `उम्म`, `अह` o `हां` que el proceso de limpieza habia eliminado.

Lo desarrolla el autor `22f3001271` en el contexto de la competicion NPPE-2 (DLP 26T3), y esta publicado con licencia Apache 2.0. Se trata de un modelo pequeno: 241.734.912 parametros reales en safetensors, derivados de la arquitectura Whisper small de OpenAI, con un repositorio de aproximadamente 1 GB. Su relevancia es acotada pero clara: cubre un nicho poco atendido, la transcripcion literal con preservacion de disfluencias para hindi, util para investigacion linguistica, anotacion de corpus orales y evaluacion de sistemas ASR.

El modelo no es un ASR generalista ni un modelo conversacional: es una pieza de un pipeline de postprocesado que combina generacion condicionada por prompt y un paso posterior de alineacion de palabras. Su adopcion es todavia muy baja (19 descargas, 0 likes), lo que conviene tener en cuenta al evaluar su robustez en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es la arquitectura Whisper small de OpenAI, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con normalizacion de features de audio a 16 kHz y decodificacion autorregresiva con tokens especiales de idioma, tarea y marcas de tiempo. El ajuste fino es completo (no LoRA ni adaptadores), con AdamW, tasa de aprendizaje 1e-5, calentamiento lineal del 10 %, entrenamiento en fp16 y aumento de datos SpecAugment, durante 8 epocas.

Los datos de entrenamiento son 900 clips de audio en hindi de aproximadamente 10 segundos cada uno, procedentes de la competicion NPPE-2, con transcripciones verbatim. Los prompts de entrenamiento son esas transcripciones con todas las muletillas listadas eliminadas a nivel de palabra, es decir, texto completamente limpiado. La innovacion tecnica clave no esta en la arquitectura sino en el uso del modelo: se emplea el mecanismo de prompt del decoder de Whisper para condicionar la generacion sobre una transcripcion dada, y se anade despues un paso de alineacion de palabras que conserva cada palabra del prompt (reparando palabras danadas por la limpieza por subcadenas del dataset, por ejemplo `ै → है`) e inserta solo las muletillas que faltan. La estrategia de insercion elegida en inferencia es `repair_empty`: reparar palabras danadas y anadir muletillas solo en clips cuyo prompt esta vacio. La seleccion de epoca y estrategia se hizo sobre una particion de validacion de 90 clips.

## Capacidades

- Restauracion de disfluencias en hindi: reinserta vacilaciones y pausas llenas en transcripciones previamente limpiadas.
- Generacion de transcripcion verbatim condicionada por prompt de texto (`prompt_ids`).
- Reconocimiento automatico del habla en hindi como capacidad subyacente heredada de Whisper small.
- Reparacion de palabras danadas por procesos de limpieza por subcadenas, mediante alineacion de palabras posterior.
- Manejo de clips de audio de aproximadamente 10 segundos, coherente con los datos de entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR.
- No se documenta modo de razonamiento explicito ni capacidades multilingues mas alla del hindi.

## Casos de uso

- Anotacion de corpus orales en hindi: el modelo permite generar transcripciones literales con muletillas preservadas, utiles para estudios de linguistica de corpus y analisis del habla espontanea, partiendo de una transcripcion limpia y aplicando el modelo como paso de restauracion.
- Evaluacion de sistemas ASR: sirve para medir cuanto elimina un ASR comercial o academico de las disfluencias reales, comparando su salida limpia con la salida verbatim restaurada por este modelo.
- Investigacion en reconocimiento de voz sobre disfluencias: al ser un ajuste fino reproducible sobre Whisper small con hiperparametros documentados en `training_info.json`, es una referencia para experimentos de restauracion de vacilaciones en otras lenguas.
- Generacion de datos de entrenamiento: las transcripciones verbatim restauradas pueden alimentar posteriores ajustes de modelos ASR orientados a transcripcion literal.
- Transcripcion de entrevistas y material cualitativo en hindi: en contextos donde la literalidad importa (entrevistas sociolinguisticas, grabaciones clinicas), el modelo ayuda a recuperar pausas llenas que un transcriptor automatico suele omitir.
- Prototipado en pipelines de postprocesado ASR: integrable con la libreria `transformers` y con el ecosistema Hugging Face, permite montar rapidamente un modulo de restauracion sobre una transcripcion existente, siempre que el audio y el prompt esten alineados.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son los de validacion interna del autor, sobre 90 clips reservados y con prompts completamente limpiados:

| Metrica | Valor |
|---|---|
| WER medio por clip (modelo) | 0,114 |
| WER medio por clip (copiar el prompt) | 0,21 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de ASR como LibriSpeech o Common Voice) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 241,7 millones de parametros, en fp16 el modelo ocupa aproximadamente 0,5 GB de pesos; en fp32, alrededor de 1 GB. La VRAM total depende del framework y del tamano de lote, pero es holgada en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problema. Para lotes grandes o procesamiento masivo, una A100 o H100 aporta margen pero no es necesaria.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo reciente, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (referencia del autor), y por compatibilidad con Whisper small, tambien `whisper.cpp`, `faster-whisper`, `vLLM` (con soporte de Whisper) y `TGI` si la version lo permite; Ollama solo si existe una conversion GGUF, no documentada aqui.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y clips de unos 10 segundos, la latencia esperada es baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `22f3001271/nppe2-whisper-small-v1` | 241,7 M | clips de ~10 s (ventana Whisper de 30 s) | hindi | Apache 2.0 | Ajuste fino para restauracion de disfluencias |
| `openai/whisper-small` | 244 M | ventana de 30 s | multilingue | Apache 2.0 | Modelo base; no restaura disfluencias por si mismo |
| `openai/whisper-base` | 74 M | ventana de 30 s | multilingue | Apache 2.0 | Alternativa mas ligera, menor precision general |
| `openai/whisper-medium` | 769 M | ventana de 30 s | multilingue | Apache 2.0 | Mayor capacidad, mayor coste de inferencia |

La comparacion directa con alternativas especializadas en restauracion de disfluencias para hindi no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con 900 clips de hindi de aproximadamente 10 segundos; la generalizacion a otras duraciones, dominios o variedades dialectales del hindi no esta validada.
- El WER de validacion (0,114) se obtuvo con prompts completamente limpiados; en inferencia los prompts de la competicion estan solo parcialmente limpiados, por lo que el rendimiento real puede diferir y el autor adopta una estrategia conservadora (`repair_empty`).
- Riesgo de alucinacion y de insercion indebida de muletillas: al ser un modelo generativo condicionado por prompt, puede anadir vacilaciones donde no las hay o reparar palabras de forma incorrecta.
- Dependencia de un paso externo de alineacion de palabras y de la estrategia de insercion; el resultado final no es solo la salida del modelo.
- Cobertura linguistica limitada al hindi; no se documenta soporte de otros idiomas.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantias del autor y con adopcion muy baja (19 descargas), lo que reduce la evidencia empirica sobre su robustez.
- No hay informacion sobre sesgos, evaluacion de seguridad ni comportamiento con audio ruidoso o de baja calidad.
- El identificador del repositorio aparece de forma inconsistente en la model card (se cita `22f3001271/nppe2-whisper-hindi-disfluency` en el ejemplo de codigo); conviene verificar el ID correcto antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22f3001271/nppe2-whisper-small-v1
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de referencia de Whisper (OpenAI): https://github.com/openai/whisper
- Implementacion eficiente alternativa: https://github.com/SYSTRAN/faster-whisper
- Implementacion en C/C++: https://github.com/ggerganov/whisper.cpp
