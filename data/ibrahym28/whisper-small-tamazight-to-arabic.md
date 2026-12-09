# ibrahym28/whisper-small-tamazight-to-arabic

## Resumen

whisper-small-tamazight-to-arabic es un ajuste fino del modelo de reconocimiento automatico del habla openai/whisper-small, publicado por el usuario ibrahym28 en Hugging Face. El objetivo declarado por el nombre del repositorio es la transcripcion de audio en tamazight (lenguas bereberes del norte de Africa) traduciendo directamente a texto en arabe. El modelo se distribuye bajo licencia Apache 2.0 y es compatible con la libreria transformers.

Tecnicamente se trata de un transformer encoder-decoder con 241.734.912 parametros, heredado de la arquitectura Whisper Small de OpenAI, que trabaja sobre espectrogramas mel de audio de 16 kHz. El ajuste fino se realizo con el Trainer de Hugging Face durante 1000 pasos, con un batch efectivo de 32 y una tasa de aprendizaje de 1e-5. El resultado declarado en la model card es una perdida de validacion de 2,0300 y un BLEU de 1,24 sobre el conjunto de evaluacion.

La relevancia de este modelo es limitada pero concreta: cubre un par de lenguas (tamazight a arabe) escasamente atendido por los sistemas ASR comerciales, y lo hace sobre una base pequena que puede desplegarse en hardware modesto. No obstante, el BLEU de 1,24 es muy bajo y la model card esta practicamente vacia, por lo que debe considerarse un experimento de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | tamazight (entrada de audio) y arabe (salida de texto), segun el nombre del modelo; no confirmado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con atencion multi-cabeza estandar, disenado originalmente para transcripcion y traduccion de voz multilingue. El encoder consume espectrogramas mel logaritmicos de 80 canales calculados sobre audio de 16 kHz, y el decoder genera tokens de texto de forma autoregresiva. El ajuste fino conserva toda la arquitectura y modifica los pesos mediante entrenamiento supervisado sobre pares audio-texto.

Los detalles del dataset de entrenamiento no estan disponibles: la model card indica literalmente "unknown dataset" y "More information needed" en las secciones de descripcion, usos previstos y datos. Los hiperparametros documentados son: learning rate 1e-5, train batch size 16 con acumulacion de gradientes de 2 (batch efectivo 32), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 150 pasos de calentamiento, 1000 pasos de entrenamiento totales, semilla 42 y precision mixta nativa AMP. Se registran dos puntos de evaluacion (pasos 500 y 1000), con perdida de validacion descendiendo de 2,1467 a 2,0300 y BLEU subiendo de 0,97 a 1,24. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio en tamazight, con salida de texto en arabe.
- Traduccion de voz a texto entre dos lenguas, integrada en un unico paso encoder-decoder.
- Procesamiento de audio de hasta 30 segundos por ventana, limitacion heredada de Whisper.
- Generacion de transcripciones con puntuacion basica dependiente de los datos de ajuste (no confirmado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al par tamazight-arabe segun el nombre del modelo; el resto de lenguas de Whisper Small pueden haberse degradado por el ajuste fino.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de entrevistas y testimonios orales en tamazight para su archivo en arabe escrito: util en proyectos de documentacion linguistica y memoria oral donde se necesita texto en arabe como formato de consulta.
- Subtitulado de contenido audiovisual en tamazight para audiencias araboparlantes: el modelo traduce directamente en la transcripcion, lo que simplifica el pipeline frente a encadenar un ASR y un traductor.
- Atencion ciudadana en regiones del norte de Africa: un servicio de informacion publica podria aceptar consultas de voz en tamazight y devolver respuestas en arabe, siempre con revision humana dada la baja calidad declarada.
- Investigacion en tecnologias del lenguaje para lenguas de bajos recursos: sirve como punto de partida para experimentos de ajuste fino y comparacion de estrategias de entrenamiento sobre pares de lenguas minoritarias.
- Prototipado de asistentes de voz bilingues en entornos con recursos limitados: sus 241 millones de parametros permiten ejecucion en una unica GPU de gama media o incluso en CPU con latencia aceptable para pruebas.
- Generacion de corpus paralelos tamazight-arabe: las transcripciones pueden servir como material inicial para construir datasets de traduccion, sujetas a un filtrado y correccion manual posteriores.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son los de la model card. El model-index oficial no contiene resultados adicionales.

| Metrica | Paso 500 | Paso 1000 |
|---|---|---|
| Perdida de entrenamiento | 8,6989 | 7,6858 |
| Perdida de validacion | 2,1467 | 2,0300 |
| BLEU | 0,97 | 1,24 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni otros) en la informacion disponible. El BLEU de 1,24 sobre el conjunto de evaluacion indica una calidad de traduccion muy baja en terminos absolutos y no permite comparaciones fiables con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parametros), mas memoria para activaciones y buffers de audio; en la practica, entre 2 y 4 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,5 GB para pesos, con un total tipico de 1,5 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, T4 o superiores; A100 y H100 no son necesarias para este tamano.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 2060, RTX 3060, RTX 4060 y equivalentes.
- Opciones de despliegue: transformers con pipeline de automatic-speech-recognition, vLLM no aplica de forma nativa a ASR, llama.cpp y Ollama no soportan Whisper de forma estandar, TGI tiene soporte limitado; la via recomendada es transformers o un servidor FastAPI propio.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de este tamano se espera procesamiento en tiempo real o superior en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Calidad declarada |
|---|---|---|---|---|---|
| whisper-small-tamazight-to-arabic | 241,7 M | ventanas de 30 s | tamazight a arabe | Apache 2.0 | BLEU 1,24 (validacion propia) |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | benchmarks publicos de OpenAI |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue | Apache 2.0 | benchmarks publicos de OpenAI |
| whisper-small ajustado a otras lenguas de bajos recursos | variable | ventanas de 30 s | pares especificos | variable | variable |

La comparacion directa con whisper-small original no es posible en calidad sobre tamazight porque el modelo base no garantiza cobertura de esa lengua. Frente a whisper-base, el ajustado ofrece mas capacidad pero un rendimiento declarado muy bajo. No se dispone de otros modelos publicos especificos de tamazight a arabe en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- El BLEU de 1,24 sobre el conjunto de evaluacion es extremadamente bajo y sugiere que las transcripciones pueden ser en gran medida incorrectas o incoherentes.
- La model card no documenta el dataset de entrenamiento, su tamano, su procedencia ni su composicion, lo que impide evaluar sesgos y cobertura.
- Riesgo elevado de alucinacion y de frases repetidas, comportamiento comun en modelos Whisper ajustados con datos escasos.
- Solo se procesan ventanas de audio de hasta 30 segundos; audios mas largos requieren segmentacion externa.
- El par de lenguas es muy especifico y el ajuste fino puede haber degradado la capacidad multilingue original de Whisper Small.
- No hay informacion sobre el rendimiento con distintos dialectos del tamazight (cabilio, tashelhit, tarifit, etc.), que presentan diferencias notables.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre los datos de entrenamiento impide descartar problemas de procedencia de los mismos.
- No apto para produccion sin una evaluacion propia sobre datos representativos y una revision humana del resultado.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahym28/whisper-small-tamazight-to-arabic
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion de transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
