# Jay2500/whisper-tiny-ceb-lora

## Resumen

whisper-tiny-ceb-lora es un adaptador LoRA sobre el modelo base openai/whisper-tiny (37,7 millones de parametros) desarrollado por el usuario Jay2500 para reconocimiento automatico del habla (ASR) en cebuano dominante con vocabulario prestado del filipino y del ingles. El modelo aborda un problema concreto: Whisper no incluye un token de idioma para el cebuano, por lo que el autor fuerza el token `<|jw|>` (javanes) como etiqueta fija para todo el audio, independientemente del idioma real de la grabacion. Esta decision permite decodificar cebuano sin anadir vocabulario nuevo al tokenizador, a costa de reutilizar una etiqueta linguisticamente incorrecta.

El entrenamiento se apoya en los conjuntos SilencioNetwork/cebuano-speech y SilencioNetwork/tagalog-filipino-speech, ambos con transcripciones validadas por humanos y marcas de tiempo a nivel de palabra, mas clips en ingles de google/fleurs (en_us). Las muestras de code-switching son sinteticas: se concatenan clips en las fronteras de grabacion, no hay cambios de idioma dentro de una misma frase. El autor reconoce explicitamente que no dispone de un conjunto real de habla mezclada.

La relevancia practica es limitada pero clara: es un adaptador pequeno (repo de 0,9 GB), entrenado sobre un modelo tiny, con licencia CC BY-NC 4.0, pensado exclusivamente para investigacion no comercial. Su interes esta en documentar una receta de bajo coste para lenguas sin token propio en Whisper y en servir de linea base reproducible para cebuano, una lengua con escasisimos recursos ASR publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) con adaptadores LoRA |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper tiny, 30 s por defecto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ceb (cebuano), fil (filipino), en (ingles) |
| Licencia | CC BY-NC 4.0 (solo uso no comercial) |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-tiny: un transformer encoder-decoder con 4 capas en cada bloque, atencion multi-cabeza y una ventana de audio de 30 segundos procesada como espectrograma log-Mel. Sobre este backbone se aplica un ajuste fino con LoRA, que congela los pesos base e inserta matrices de bajo rango entrenables en las proyecciones de atencion. El checkpoint publicado es un adaptador, no un modelo completo, y requiere cargar openai/whisper-tiny como base.

El autor describe un ajuste fino continuado desde un checkpoint previo del mismo repositorio. Los datos de entrenamiento combinan 90 grabaciones de cebuano espontaneo y 90 de filipino espontaneo (particionadas de forma disjunta por hablante en train/validacion/test a partir del split `test` publicado por Silencio), mas clips en ingles de FLEURS. No se especifica el numero de tokens de audio ni el numero de pasos de entrenamiento. La innovacion tecnica destacable es el uso de un unico token de idioma fijo (`<|jw|>`) para todas las muestras, lo que evita modificar el vocabulario de Whisper pero introduce un sesgo sistematico en la deteccion de idioma. No se reporta uso de RLHF ni DPO; es un ajuste supervisado convencional sobre transcripciones.

## Capacidades

- Reconocimiento automatico del habla en cebuano dominante con prestamos de filipino e ingles.
- Transcripcion de audio espontaneo con marcas de tiempo a nivel de palabra heredadas del formato Whisper.
- Decodificacion forzada con el token `<|jw|>` para todas las entradas, independientemente del idioma real.
- Manejo de audio en ingles (FLEURS en_us) con degradacion moderada respecto al modelo base.
- Procesamiento de utterances mixtas solo cuando el cambio de idioma ocurre en fronteras de clip (datos sinteticos de entrenamiento).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM de instrucciones).
- No soporta razonamiento multi-paso ni modo thinking.
- No soporta vision ni audio mas alla de la transcripcion de voz.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en cebuano: el adaptador reduce el WER del 40,2 % al 33,1 % respecto al zero-shot, lo que lo hace util para digitalizar corpus orales en linguistica y ciencias sociales donde no existe ASR comercial para cebuano.
- Generacion de subtitulos para contenido audiovisual en cebuano con vocabulario tecnico en ingles: el modelo mantiene el ingles en un 23,0 % de WER, suficiente para preservar terminos prestados sin transliterar.
- Investigacion sobre lenguas sin token propio en Whisper: sirve como receta reproducible para medir el impacto de forzar un token de idioma alternativo (`<|jw|>`) en lugar de anadir vocabulario nuevo.
- Construccion de corpus pseudo-etiquetados: las transcripciones con marcas de tiempo a nivel de palabra permiten alinear audio y texto para entrenar modelos posteriores o para mineria de datos en cebuano.
- Prototipado de asistentes de voz de bajo coste en entornos con GPU consumer: al ser un adaptador sobre whisper-tiny (37,7 M de parametros), la inferencia es viable en hardware modesto, aunque la calidad limita su uso a demos y pruebas internas.
- Evaluacion comparativa de tecnicas LoRA en ASR de bajos recursos: el modelo documenta WER zero-shot frente a WER con LoRA en cuatro conjuntos, lo que permite reproducir el experimento y comparar con otras estrategias de adaptacion.
- Analisis de code-switching cebuano-filipino-ingles en habla espontanea: con la advertencia de que el conjunto mixto es sintetico, puede usarse para estudiar errores en fronteras de cambio de idioma y disenar mejores datasets reales.

## Benchmarks y rendimiento

Resultados de WER (%) reportados por el autor en la model card. Todos los conjuntos se decodifican con el token fijo `jw`.

| Conjunto de test | WER zero-shot | WER con LoRA |
|---|---|---|
| Cebuano | 40,2 | 33,1 |
| Filipino | 64,5 | 44,2 |
| Ingles | 21,1 | 23,0 |
| Mixto (sintetico, concatenado) | 63,6 | 57,0 |

Observaciones: el ajuste mejora cebuano (-7,1 puntos) y filipino (-20,3 puntos), pero empeora ligeramente el ingles (+1,9 puntos). El conjunto mixto es sintetico y el autor advierte que no sustituye a un test real de code-switching. No se han publicado resultados en MMLU, HumanEval ni GSM8K, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para el adaptador sobre whisper-tiny; el modelo base completo ocupa aproximadamente 150 MB en fp16, por lo que la huella total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4090, A100 y H100 sin problema.
- Cabe holgadamente en GPU consumer, incluida la mayoria de portatiles con grafica integrada reciente.
- Opciones de despliegue: transformers con peft para cargar el adaptador, whisper.cpp o faster-whisper tras fusionar el adaptador con el modelo base (requiere conversion a GGUF/CT2), y vLLM no aplica porque no es un modelo de lenguaje generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de whisper-tiny, se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | WER cebuano reportado |
|---|---|---|---|---|---|
| Jay2500/whisper-tiny-ceb-lora | 37,7 M (adaptador) | ventana Whisper 30 s | ceb, fil, en | CC BY-NC 4.0 | 33,1 % |
| openai/whisper-tiny (base) | 39 M | ventana Whisper 30 s | multilingue (99 idiomas, sin cebuano) | MIT | 40,2 % (zero-shot con token jw) |
| openai/whisper-small | 244 M | ventana Whisper 30 s | multilingue (sin cebuano) | MIT | no disponible |
| Modelos ASR comerciales (p. ej. Google, Azure) | no disponible | no disponible | cebuano no confirmado | propietaria | no disponible |

La comparativa directa es limitada porque no existen adaptadores publicos equivalentes para cebuano con resultados verificables. El modelo base whisper-tiny es la referencia natural y la unica con la que el autor compara. whisper-small ofreceria presumiblemente mejor WER pero no hay datos publicados para cebuano en la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; solo valido para investigacion.
- El token de idioma forzado (`<|jw|>`) es linguisticamente incorrecto para cebuano y puede degradar la deteccion automatica de idioma en pipelines que dependan de esa senal.
- El WER absoluto sigue siendo alto (33,1 % en cebuano, 44,2 % en filipino), lejos de un uso productivo sin revision humana.
- El conjunto de test mixto es sintetico (concatenacion en fronteras de clip), no refleja code-switching real dentro de una frase; el rendimiento en habla mezclada real es desconocido.
- El ajuste empeora el ingles respecto al zero-shot (23,0 % frente a 21,1 %), por lo que no es adecuado como modelo ASR general en ingles.
- Riesgo de alucinacion de texto en segmentos de silencio o ruido, herencia conocida de la familia Whisper.
- Sesgos de dominio: entrenado con 90 grabaciones por idioma de SilencioNetwork, con posible sesgo de hablantes, acentos y condiciones de grabacion; no se documenta diversidad demografica.
- No hay datos sobre cuantizacion, latencia ni throughput, lo que dificulta planificar despliegues en produccion.
- El repositorio tiene solo 71 descargas y 1 like en el momento de la consulta; no hay validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jay2500/whisper-tiny-ceb-lora
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset cebuano: https://huggingface.co/datasets/SilencioNetwork/cebuano-speech
- Dataset filipino: https://huggingface.co/datasets/SilencioNetwork/tagalog-filipino-speech
- Dataset ingles FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio Whisper (OpenAI): https://github.com/openai/whisper
- Libreria PEFT: https://github.com/huggingface/peft
