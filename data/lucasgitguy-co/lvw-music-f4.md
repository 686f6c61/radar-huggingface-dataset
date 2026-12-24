# Lucasgitguy-co/LvW-Music-f4

## Resumen

LvW-Music-f4 es un finetune de tipo LoRA del modelo ACE Music v1 Flash, desarrollado por el usuario Lucasgitguy-co. Se presenta como un "Model Derivative" (obra derivada) del modelo base de ACE Music y su objetivo es acelerar la generacion de audio musical: convierte un proceso de difusion de muchos pasos en un renderizado de cuatro pasos (cuatro pasadas de Euler) que produce una ventana de 30,72 segundos de audio.

El entrenamiento se realizo en un MacBook Air con chip M4 (16 GB de memoria unificada), lo que lo convierte en un ejemplo de destilacion de un modelo de difusion de gran tamano con recursos de consumo. El adaptador LoRA tiene rango 32, y la carpeta `dit/` del repositorio contiene el transformador de difusion ya fusionado con el adaptador en bfloat16, pensado como reemplazo directo del directorio `dit` del modelo Flash original.

Su relevancia practica radica en la reduccion drastica del coste de inferencia por ventana generada, a cambio de cierta perdida de calidad respecto al profesor (el modelo original con 17 pasadas). La version documentada incluye ademas pesos opcionales de refinamiento en MLX y adaptadores experimentales de continuacion (para pegar fragmentos musicales), aunque estos no cumplieron el umbral de mejora fijado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con adaptador LoRA fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de audio de 30,72 segundos por renderizado |
| Tipos de cuantizacion | bfloat16 (DiT fusionado); float32 (adaptador LoRA, rango 32); pesos MLX de refinamiento |
| Idiomas soportados | no disponibles |
| Licencia | ace-music-v1-flash-community-license (licencia "other" de ACE Music) |
| Formato de pesos | safetensors (adaptador y refinamiento); carpeta `dit/` con pesos fusionados en bfloat16 |
| Tamano del repositorio | 6,3 GB |
| Modelo base | ACE-Music/ACE-Music-V1-Flash (relacion: finetune) |
| Pipeline | text-to-audio |
| Libreria | ace-music |
| Pasos de muestreo | 4 pasadas de Euler (destilacion few-step) |

## Arquitectura y entrenamiento

El modelo parte de ACE Music v1 Flash, un sistema de generacion musical basado en un transformer de difusion. LvW-Music-f4 no modifica el decodificador de audio ni el modelo de lenguaje del sistema original: unicamente sustituye el DiT mediante un adaptador LoRA de rango 32 (en float32) que se fusiona en bfloat16 para la exportacion. El proceso de destilacion reduce el numero de pasos de difusion: en lugar de las 17 pasadas del profesor (AB3 con 16 intervalos), el modelo genera audio en cuatro pasadas de Euler, un esquema few-step propio de la destilacion por pasos de consistencia.

El entrenamiento se documento en un MacBook Air M4 (16 GB), y los adaptadores experimentales de continuacion se entrenaron en dos fases: 64 pasos sobre el audio precedente del propio f4 en Mac y 192 actualizaciones adicionales en una GPU Kaggle T4. El refinamiento opcional (`refine.safetensors`) emplea una regresion ridge por cada uno de los 128 canales latentes, entrenada sobre 10.240 fotogramas nuevos procedentes de 16 ventanas de ocho canciones de entrenamiento, con el objetivo de estimar el residuo hacia el profesor AB3 de 17 pasadas. No se menciona uso de RLHF ni DPO; el fine-tuning es supervisado mediante destilacion.

## Capacidades

- Generacion text-to-audio: sintetiza ventanas de audio musical de 30,72 segundos a partir de prompts de texto, tokens musicales y ruido determinista.
- Generacion con letra: el modelo trabaja a partir de tokens musicales y letras, segun se deduce de los experimentos documentados ("same tokens, lyrics and noise").
- Renderizado few-step: genera una ventana completa en cuatro pasadas de Euler, con opcion de previsualizacion rapida que reduce la latencia de calentamiento.
- Reproduccion determinista: fijando semilla, tokens musicales y solapamiento del profesor se pueden reproducir las predicciones originales.
- Refinamiento post-proceso: pesos MLX opcionales que corrigen el residuo latente hacia el profesor AB3.
- Continuacion de audio experimental: dos adaptadores para encadenar ventanas, documentados con metricas de distancia en la union entre segmentos.
- No dispone de capacidades de vision, audio de entrada, tool calling ni razonamiento multi-paso: es un modelo especializado exclusivamente en text-to-audio.

## Casos de uso

- Prototipado rapido de pistas musicales en portatiles: el modelo esta ajustado para cuatro pasadas y fue entrenado en un MacBook Air M4, por lo que permite generar ventanas de 30,72 segundos en hardware de consumo sin acceso a GPU de centro de datos. El renderizado calido medio sobre cinco canciones de 52 segundos se situo en 53,5 segundos tras la optimizacion de exportacion de previsualizacion.
- Generacion de previsualizaciones antes de renderizado final: la version 1.2.0 documenta un modo "four pass preview" y un "eight pass final"; el desarrollador puede escuchar la previsualizacion y decidir si merece la pena ejecutar la cadena AB3 de ocho pasadas, que redujo la distancia espectral media un 10,2 % en 16 canciones.
- Evaluacion de calidad de destilacion de modelos de audio: el repositorio incluye `gate.json`, `bench.json` y `train.jsonl` con puntuaciones, tiempos y perdida de entrenamiento, utiles para reproducir evaluaciones pareadas contra el profesor en ventanas reservadas.
- Investigacion sobre adaptadores de continuacion: los adaptadores experimentales (Mac y Kaggle) permiten estudiar el problema de la union entre ventanas musicales, medido como distancia media de union en dB frente a la referencia AB3 de 17 pasadas.
- Generacion instrumental y covers: la documentacion describe covers instrumentales sobre una grabacion local, aunque requiere una descarga separada de ACE-Step 1.5; los adaptadores f4 solo aplican a Flash.
- Integracion en pipelines de generacion musical con control de latencia: la previsualizacion de cuatro pasadas reduce el tiempo por ventana frente al profesor, y la correccion `refine.safetensors` puede aplicarse sin cambiar el LoRA original ni los fotogramas de solapamiento, lo que facilita un flujo preview/refine/final.
- Entrenamiento low-resource: como ejemplo de destilacion de un DiT con LoRA de rango 32 entrenada en hardware Apple M4, es referencia para proyectos que quieran derivar variantes few-step sin GPU de gran formato.

## Benchmarks y rendimiento

Las puntuaciones de la ejecucion del 14 de diciembre con Flash 0.1.2 se calculan sobre 24 ventanas retenidas de 8 canciones cuyos prompts no estaban en entrenamiento (ventanas iniciales, continuaciones y colas cortas). Todas las configuraciones renderizan los mismos tokens, letras y ruido. Las distancias son al profesor AB3 de 17 pasadas y la distancia espectral es una distancia log-espectral multirresolucion del audio decodificado, en dB. Tiempos medidos con el DiT en MLX sobre MacBook Air M4 (16 GB).

| Ventanas | Error latente f4 | Error latente refinado | Distancia espectral f4 | Distancia espectral refinado |
|---|---:|---:|---:|---:|
| Todas (24) | 0,1343 | 0,1302 | 3,126 dB | 3,065 dB |
| 16 continuaciones con colas | 0,1408 | 0,1365 | 3,317 dB | 3,247 dB |

| Metrica de continuacion | f4 original | Adaptador Mac | Adaptador Kaggle |
|---|---:|---:|---:|
| Distancia media de union, 32 renders principales (dB) | 2,823 | 2,820 | 2,807 |
| Distancia media de union, 8 renders reservados (dB) | 2,739 | 2,714 | 2,687 |

Otros datos: el adaptador de Kaggle mejoro 60 de 96 uniones frente al f4 original; la distancia media de union bajo un 0,54 % en el conjunto principal, mientras que la distancia de primera ventana subio un 0,39 %. Ocho pasadas AB3 redujeron la distancia espectral media un 10,2 % en 16 canciones. La exportacion rapida de previsualizacion bajo el tiempo mediano de renderizado calido de 66,4 a 53,5 segundos en cinco canciones de 52 segundos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, dado que se trata de un modelo de generacion de audio.

## Requisitos de hardware

- Inferencia original en Apple Silicon: el autor ejecuta el DiT en MLX sobre un MacBook Air M4 con 16 GB de memoria unificada; requiere el modelo base ACE Music v1 Flash, ya que el decodificador de audio y el modelo de lenguaje no estan incluidos.
- Tamano del repositorio: 6,3 GB en pesos safetensors y artefactos varios, lo que es una cota inferior al espacio en disco necesario junto con el modelo base.
- GPU de consumo: no hay datos de VRAM estimada para GPU dedicadas en la informacion disponible; el repositorio incluye entrenamiento experimental en Kaggle T4, lo que confirma compatibilidad con esa GPU para adaptadores.
- Opciones de despliegue: el flujo recomendado es el CLI de Mac y el repositorio de codigo `Gitguy268/lvw-music-f4`, con la variable `AFT_LORA` para adaptadores y sin `AFT_REFINE` cuando se usan los experimentales. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 53,5 segundos de mediana en renderizado calido por cancion de 52 segundos tras la optimizacion (frente a 66,4 segundos); una prueba de tres minutos requirio buffer adicional.
- Memoria: no se indica el pico de memoria durante inferencia ni de entrenamiento en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LvW-Music-f4 | no disponible | 30,72 s por renderizado, 4 pasadas de Euler | LoRA fusionado sobre DiT de ACE Music v1 Flash | ace-music-v1-flash-community-license | Hugging Face (8 descargas, 1 like) |
| ACE Music v1 Flash | no disponible | no disponible | Modelo base text-to-audio | ace-music-v1-flash-community-license | Hugging Face |
| AB3 (profesor, 17 pasadas) | no disponible | no disponible | Referencia de mayor numero de pasos | no disponible | interna al proyecto |
| ACE-Step 1.5 | no disponible | no disponible | Modelo separado para covers instrumentales | no disponible | requiere descarga aparte |

No se dispone de datos suficientes de los modelos comparables (parametros, contexto o resultados publicos) para una comparativa cuantitativa mas alla de lo indicado.

## Limitaciones y advertencias

- Licencia: es una obra derivada ("Model Derivative") bajo la ACE Music v1 Flash Community License Agreement; se aplican su politica de uso, atribucion y terminos comerciales. El autor declara no estar afiliado ni respaldado por ACE Music o TimeDomain, Inc. Es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Dependencia del modelo base: el decodificador de audio y el modelo de lenguaje no se incluyen; hay que descargarlos del repositorio original de ACE Music v1 Flash.
- Calidad inferior al profesor: las metricas muestran distancia no nula respecto a AB3 de 17 pasadas (3,126 dB en distancia espectral, 0,1343 de error latente en el conjunto completo). Las puntuaciones son comparativas, no miden preferencia de oyente ni deriva a lo largo de una cancion completa.
- Los adaptadores experimentales de continuacion no cumplen el criterio que se fijaron (5 % de reduccion de la distancia de union con como maximo un 1 % de aumento en primeras ventanas); el propio autor recomienda usar el f4 original para uso regular.
- Advertencia de aplicacion: usar un unico adaptador experimental a la vez con el DiT original de Flash; aplicar un adaptador sobre el f4 fusionado duplica el cambio original.
- Las metricas de la ejecucion principal corresponden a Flash 0.1.2 y el valor por defecto de Flash 0.3.2 (midpoint) no esta medido en esos tiempos.
- Ventana de audio limitada a 30,72 segundos por renderizado; la prueba de tres minutos necesito buffer adicional.
- Idiomas y sesgos: no disponibles. No se documentan sesgos conocidos, riesgo de alucinacion textual ni cobertura de idiomas.
- Uso reducido y poco validado: el repositorio tiene 8 descargas y 1 like, sin evaluacion independiente ni revision por pares.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Codigo, entrenamiento y evaluacion: https://github.com/Gitguy268/lvw-music-f4
- Checkpoint Mac de continuacion: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/tree/main/experiments/continuation
- Checkpoint Kaggle de continuacion: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/tree/main/experiments/kaggle
- Puntuaciones principales: https://github.com/Gitguy268/lvw-music-f4/blob/main/results/kaggle.json
- Puntuaciones reservadas: https://github.com/Gitguy268/lvw-music-f4/blob/main/results/kaggle-reserve.json
- Muestra jazz trio refinada: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/blob/main/samples/jazz-trio-refined.flac
- Puntuaciones por ventana: https://huggingface.co/Lucasgitguy-co/LvW-Music-f4/blob/main/refine.json
