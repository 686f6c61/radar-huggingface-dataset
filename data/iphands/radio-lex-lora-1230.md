# iphands/radio-lex-lora-1230

## Resumen

radio-lex-lora-1230 es un modelo de reconocimiento automatico del habla (ASR) especializado en transcripcion de llamadas de radio bidireccional en ingles, orientado concretamente a repetidores GMRS. Lo desarrolla el usuario iphands como un fine-tuning mediante LoRA del modelo Cohere Transcribe 2.0 de Cohere Labs (2.000 millones de parametros). El LoRA esta ya fusionado en los pesos, de modo que el resultado es un modelo completo que no requiere PEFT para su uso.

El problema que aborda es la transcripcion precisa de audio de radio, un dominio con ruido, desvanecimientos y cortes que degrada los modelos ASR generalistas. Segun la model card, el ajuste mejora la deteccion de indicativos (callsigns) y el rendimiento en canales silenciosos, aunque no reduce el error global respecto al modelo base. Es relevante ahora porque demuestra un flujo de especializacion de bajo coste (LoRA de rango 32 sobre un ASR de 2B) para dominios de audio muy especificos, con despliegue en CPU mediante un motor en Rust (cling-eng) y en GPU con transformers.

El nombre del modelo indica el mes y dia de creacion (30 de diciembre).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo seq2seq de reconocimiento del habla basado en Cohere Transcribe 2.0 (detalles internos de la arquitectura del modelo base: no disponibles) |
| Parametros totales | 2.000 millones de pesos segun la model card (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el audio de mas de 35 segundos se divide automaticamente |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2.0, un ASR de 2.000 millones de pesos, y aplica un LoRA de rango 32 entrenado sobre llamadas de radio. La adaptacion esta fusionada en los pesos finales. El proceso de entrenamiento se dividio en dos fases: primero, 34,7 horas de llamadas para las que tres modelos ASR coincidian en la transcripcion, con dos rondas y una tasa de aprendizaje de 1e-4; despues, 656 llamadas corregidas manualmente y 406 clips cortos con un indicativo verificado a oido, con cuatro rondas y tasa de aprendizaje de 3e-5.

Durante el primer paso, la mitad de los clips se degradaban a proposito en cada iteracion con ruido, desvanecimiento y perdidas breves, para reforzar la robustez ante las condiciones de radio. Las grabaciones y transcripciones de entrenamiento no se han publicado. El modelo base emplea prediccion de tokens y el autor destaca la decodificacion en tiempo real en CPU mediante un motor escrito en Rust.

## Capacidades

- Transcripcion automatica de voz en ingles, orientada a llamadas de radio bidireccional en repetidores GMRS.
- Deteccion de indicativos (callsigns): encuentra mas indicativos que el modelo base en las pruebas realizadas.
- Procesamiento de audio largo mediante division automatica en fragmentos de 35 segundos.
- Salida en texto plano o en JSON con la marca de tiempo de cada palabra y una medida de confianza, usando el motor cling-eng.
- No escribe texto en llamadas donde nadie habla (6 de 6 llamadas silenciosas en la prueba).
- Procesamiento por lotes de grabaciones para acelerar el rendimiento en cling-eng.
- No se documentan soporte de tool calling, capacidades de agente, razonamiento multietapa, vision ni audio multiturno; no disponibles.

## Casos de uso

- Transcripcion de archivo en repetidores GMRS: el modelo procesa grabaciones de llamadas con ruido y condiciones de canal variadas, con un error del 4,5 % en llamadas ordinarias y del 5,8 % en canales silenciosos segun la prueba publicada.
- Transmision de audio en tiempo real en CPU: con cling-eng en un Xeon de 10 nucleos de 2013 se ejecuta a 8 veces tiempo real, suficiente para procesar transmisiones en vivo o archivos sin GPU.
- Monitorizacion de canales poco transitados: la tasa de error del 5,8 % en canales silenciosos y la ausencia de transcripciones en llamadas silenciosas lo hacen util para vigilar canales con poco trafico.
- Extraccion de indicativos en registros de comunicacion: la mejora en deteccion (43 de 49 frente a 36 del base) sirve para catalogar emisores en llamadas registradas, siempre con revision manual de cada indicativo.
- Generacion de transcripciones con marcas de tiempo: el modo JSON de cling-eng entrega tiempo por palabra y confianza, util para indexar y buscar grabaciones por fragmento.
- Integracion en pipelines con transformers: en GPU, el modelo se carga con AutoModelForSpeechSeq2Seq y procesa lotes de grabaciones, adecuado para trabajos en sigilos o servicios de transcripcion internos.
- No debe emplearse en despacho de emergencias ni en entornos donde un error pueda causar dano (advertencia explicita del autor).

## Benchmarks y rendimiento

Prueba sobre 102 llamadas corregidas a mano, ninguna usada en entrenamiento. El error de palabras (WER) mide la proporcion de palabras erroneas; menor es mejor, sin contar mayusculas ni puntuacion.

| Modelo | Todas las llamadas | Llamadas ordinarias | Llamadas dificiles | Canales silenciosos | Indicativos encontrados (de 49) | Indicativos erroneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2, stock | 8,5 % | 5,6 % | 12,4 % | 8,2 % | 36 | 7 |
| Cohere Transcribe 2 Nano, stock | 18,2 % | 10,4 % | 30,1 % | 18,3 % | 28 | 8 |
| radio-lex-lora-1230 (este) | 9,2 % | 4,5 % | 17,1 % | 5,8 % | 43 | 11 |
| radio-lex-nano-0101 | 12,3 % | 5,1 % | 25,0 % | 8,2 % | 44 | 6 |
| radio-lex-nano-lora-0101 | 11,6 % | 5,5 % | 23,1 % | 5,8 % | 43 | 7 |

Composicion del conjunto de prueba: 45 llamadas ordinarias aleatorias, 35 dificiles (donde tres ASR previos discrepaban considerablemente), 15 de canales silenciosos y 7 adicionales que solo cuentan en "Todas las llamadas". La diferencia global frente al base (9,2 % contra 8,5 %) el autor la considera pequena como para ser ruido estadistico. En llamadas dificiles el modelo a veces omite palabras.

## Requisitos de hardware

- Memoria: unos 6 GB de RAM y 5 GB de disco en CPU con cling-eng. No se indica VRAM concreta para GPU; con pesos safetensors de 2B cabe previsiblemente en GPUs de consumo, aunque el fabricante no publica cifras.
- CPU: motor cling-eng en Rust puro, sin Python ni PyTorch; requiere Rust 1.99 o superior. En un Xeon de 10 nucleos de 2013 alcanza 8 veces tiempo real. Para la descarga necesita la CLI de huggingface_hub.
- GPU: sin GPU recomendadas ni cifras publicadas. En GPU se usa transformers con torch y audio (version igual o superior a 5.27.0).
- Opciones de despliegue: cling-eng (CPU, preferido por el autor), transformers con AutoModelForSpeechSeq2Seq (GPU). No se documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 8 veces tiempo real en el Xeon citado; sin datos adicionales de latencia ni throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER global (prueba del autor) | Indicativos encontrados | Licencia |
|---|---|---|---|---|---|
| radio-lex-lora-1230 | 2B | fragmentos de 35 s | 9,2 % | 43 de 49 | Apache 2.0 |
| Cohere Transcribe 2 | 2B | fragmentos de 35 s | 8,5 % | 36 de 49 | Apache 2.0 |
| Cohere Transcribe 2 Nano | no disponible | fragmentos de 35 s | 18,2 % | 28 de 49 | Apache 2.0 |
| radio-lex-nano-0101 | no disponible | fragmentos de 35 s | 12,3 % | 44 de 49 | Apache 2.0 |

Los tres modelos derivados (radio-lex-*) son ajustes del mismo base con la misma licencia. En la prueba del autor, radio-lex-lora-1230 obtiene el mejor WER en llamadas ordinarias (4,5 %) y canales silenciosos (5,8 %), pero el peor en llamadas dificiles (17,1 %) y el mayor numero de indicativos erroneos (11).

## Limitaciones y advertencias

- Los indicativos deben revisarse antes de confi ar en ellos: el modelo puede escribir uno errado o inventar uno que nadie dijo.
- Entrenado con llamadas reales; nombres e indicativos reales pueden aparecer en la salida.
- Las llamadas con ruido y cortadas siguen siendo dificiles; en esa categoria a veces omite palabras.
- Solo entrenado y probado con llamadas de radio en ingles; otros idiomas no se han probado.
- La prueba es pequena y procede de los mismos repetidores que el entrenamiento, por lo que el rendimiento sera peor en otros sistemas de radio.
- No usar en contextos donde un error pueda causar dano, como despacho de emergencias.
- La calidad de las marcas de tiempo por palabra no se ha medido.
- Recuento de parametros sin verificar por Hugging Face; no se debe inferir tamano de pesos ni VRAM a partir de el.
- No es un producto de Cohere.
- Uso comercial permitido por la licencia Apache 2.0, con atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iphands/radio-lex-lora-1230
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor cling-eng (Rust): https://github.com/iphands/cling-eng
- Guia de la CLI de huggingface_hub: https://huggingface.co/docs/huggingface_hub/guides/cli
