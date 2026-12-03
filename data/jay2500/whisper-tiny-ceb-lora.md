# Jay2500/whisper-tiny-ceb-lora

## Resumen

whisper-tiny-ceb-lora es un ajuste fino mediante LoRA del modelo openai/whisper-tiny de reconocimiento automatico del habla (ASR), desarrollado por el usuario Jay2500 y publicado en Hugging Face. Su objetivo es transcribir cebuano dominante con inserciones de filipino e ingles, es decir, habla con code-switching, un escenario que el Whisper original apenas cubre porque no dispone de un token de idioma especifico para el cebuano. Para resolverlo, el autor reutiliza el token `<|jw|>` (javanes) como identificador fijo del cebuano en todos los clips de entrenamiento y decodificacion.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper tiny, con 37,76 millones de parametros totales, y se distribuye con los pesos ya fusionados (adaptador LoRA integrado en el modelo base), ademas del adaptador aislado y una conversion a formato GGML para whisper.cpp y whisper.rn. La licencia es Apache 2.0 y el repositorio ocupa aproximadamente 0,7 GB.

Su relevancia es practica: demuestra que un modelo de 39 millones de parametros puede pasar de un WER del 103,8 % en cebuano a un 35,3 % tras el ajuste LoRA, manteniendo el rendimiento en ingles (21,5 % frente a 21,2 %). Es un caso util para quienes necesitan ASR ligero en dispositivos con recursos limitados para lenguas de bajos recursos, aunque con limitaciones claras que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) con adaptador LoRA fusionado |
| Parametros totales | 37.760.640 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (se distribuye un binario GGML, `ggml-tiny-ceb.bin`, sin detallar el nivel de cuantizacion) |
| Idiomas soportados | ceb (cebuano), fil (filipino), en (ingles); el cebuano se codifica con el token `<|jw|>` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos fusionados), adaptador LoRA en `adapter/`, GGML (`ggml-tiny-ceb.bin`) |

## Arquitectura y entrenamiento

El modelo es un Whisper tiny estandar, un transformer encoder-decoder orientado a ASR, sobre el que se aplico un ajuste con Low-Rank Adaptation (LoRA) cuyos pesos se han fusionado en el modelo final. El entrenamiento utiliza google/fleurs con las particiones ceb_ph, fil_ph y en_us, ademas de utterances mixtas construidas empalmando clips de cebuano con clips de filipino o ingles en sus fronteras, con un maximo del 40 % de contenido no cebuano por muestra. Segun el autor, no se emplearon datos reales de code-switching.

La innovacion principal es el uso de un token de idioma fijo: como Whisper no tiene token para cebuano, todos los clips, incluidos los de filipino e ingles, se entrenan y decodifican bajo `<|jw|>`, de modo que el modelo inserta las palabras no cebuano dentro de una oracion en cebuano. La decodificacion debe forzarse siempre con `language="jw"`; la deteccion automatica de idioma no es valida. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en cebuano dominante, con insercion de palabras en filipino e ingles dentro de la misma frase (code-switching).
- Reconocimiento de habla en filipino e ingles como lenguas secundarias, siempre bajo el token `<|jw|>`.
- Manejo de audio de entrada con la ventana estandar de Whisper (clips de hasta 30 s por segmento).
- Inferencia ligera apta para entornos con pocos recursos gracias a sus 37,76 M de parametros.
- Ejecucion en whisper.cpp y whisper.rn mediante el binario GGML incluido.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de entrevistas y conversaciones en cebuano con prestamos del filipino e ingles: el modelo esta entrenado para escribir esas palabras dentro de la oracion cebuana, lo que reduce la mezcla de idiomas en la salida frente al Whisper original.
- Subtitulado de contenido audiovisual local en Filipinas: con un WER del 35,3 % en cebuano, es util para generar subtitulos borrador que un revisor humano corrige, especialmente en dispositivos sin GPU.
- Asistentes de voz en movil o dispositivos embebidos: el binario GGML y los 37,76 M de parametros permiten ejecucion en CPU mediante whisper.cpp o whisper.rn, sin necesidad de infraestructura de servidor.
- Investigacion en ASR para lenguas de bajos recursos: sirve como linea base reproducible para experimentos de code-switching y para comparar estrategias de token de idioma alternativo.
- Prototipado rapido de pipelines de transcripcion en produccion: el tamano reducido permite desplegar varias instancias en una sola GPU o incluso en CPU para pruebas de concepto.
- Analisis de llamadas de atencion al cliente en cebuano: la transcripcion permite extraer texto para clasificacion o busqueda, aunque requiere revision por el nivel de error en filipino e ingles.

## Benchmarks y rendimiento

Resultados de WER (%) publicados en la model card, con 300 utterances de test por idioma. Zero-shot corresponde al Whisper tiny original decodificado con `jw`.

| Conjunto de test | WER % zero-shot | WER % LoRA |
|---|---|---|
| Cebuano | 103,8 | 35,3 |
| Filipino | 108,1 | 44,4 |
| Ingles | 21,5 | 21,2 |
| Mixto (empalmado) | 95,3 | 37,8 |

Baseline adicional citado por el autor: cebuano zero-shot con token de tagalo, 77,8 % de WER. El conjunto mixto empalma clips solo en sus fronteras, por lo que es mas facil que el code-switching real.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,76 M de parametros, los pesos en precision completa ocupan del orden de 150 MB, y el binario GGML es aun menor (el repositorio completo ocupa 0,7 GB).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores, e incluso en GPUs de gama baja.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: whisper.cpp y whisper.rn mediante el binario GGML incluido; los pesos safetensors fusionados pueden cargarse con la libreria Transformers de Hugging Face y con frameworks de inferencia compatibles con Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-ceb-lora | 37,76 M | no disponible (ventana Whisper de 30 s) | ceb, fil, en | Apache 2.0 | Hugging Face, GGML |
| openai/whisper-tiny (base) | 39 M aprox. | ventana de 30 s | multilingue (sin cebuano) | Apache 2.0 | Hugging Face, whisper.cpp |
| openai/whisper-small | 244 M aprox. | ventana de 30 s | multilingue (sin cebuano) | Apache 2.0 | Hugging Face, whisper.cpp |
| openai/whisper-base | 74 M aprox. | ventana de 30 s | multilingue (sin cebuano) | Apache 2.0 | Hugging Face, whisper.cpp |

Los datos de parametros de los modelos de OpenAI son aproximados y no proceden de la informacion proporcionada; el rendimiento comparado solo esta disponible frente al whisper-tiny original en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- El modelo se entreno sin datos reales de code-switching; el conjunto mixto de evaluacion es empalmado y mas facil que el habla mixta real, por lo que el WER en escenarios reales puede ser peor que el 37,8 % reportado.
- El WER en filipino (44,4 %) y en el conjunto mixto (37,8 %) sigue siendo alto para produccion sin revision humana.
- Obliga a decodificar con `language="jw"`; el uso de deteccion automatica de idioma o de otros tokens produce resultados no validos.
- Riesgo de alucinacion y de sustituciones en palabras no cebuano, ya que el modelo fuerza la salida dentro de una estructura de oracion cebuana.
- Sesgos: no se documentan analisis de sesgo por acento, genero o variante dialectal del cebuano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base whisper-tiny de OpenAI tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene solo 1 like y 38 descargas, lo que indica una validacion externa muy limitada.
- No se especifican la cuantizacion del binario GGML ni los requisitos exactos de memoria en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Jay2500/whisper-tiny-ceb-lora
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Repositorio whisper.rn: https://github.com/mybigday/whisper.rn
