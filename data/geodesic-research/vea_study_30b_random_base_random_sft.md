# geodesic-research/vea_study_30b_random_base_random_sft

## Resumen

`geodesic-research/vea_study_30b_random_base_random_sft` es un checkpoint de investigacion publicado por geodesic-research: un modelo de lenguaje de 30.000 millones de parametros con arquitectura MoE y tokenizador de Nemotron 3 Nano 30B-A3B, entrenado desde inicializacion aleatoria (no derivado de pesos preentrenados) a traves de pretraining, midtraining y SFT de razonamiento. Forma parte de un estudio de ablacion sobre *Filtering Evaluation Concepts from Pretraining Data*.

El checkpoint concreto corresponde a la condicion de "random filtering": antes del RL se oculto la misma cantidad de texto que en la condicion "Fully filtered", en fragmentos de la misma longitud pero en posiciones aleatorias, sustituyendo cada token oculto por `<SPECIAL_500>`, un token que el modelo lee pero que nunca fue entrenado a producir. El resultado es una linea base de control para medir el efecto del filtrado selectivo de conceptos frente al filtrado aleatorio de igual presupuesto.

Su relevancia es metodologica mas que de producto: sirve para investigadores que estudian como el filtrado de datos de preentrenamiento afecta a capacidades y evaluaciones de razonamiento. El modelo solo maneja ingles, su licencia es la NVIDIA Open Model License y el repositorio ocupa 315,8 GB, coherente con multiples ramas de checkpoint SFT (`sft_iter_<n>`) ademas del checkpoint principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura de Nemotron 3 Nano 30B-A3B; etiqueta `nemotron-h`) |
| Parametros totales | 30.000 millones (segun el identificador del modelo; recuento no verificado por el autor en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | Ingles |
| Licencia | NVIDIA Open Model License (etiqueta `license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo replica la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B, una familia de modelos MoE de NVIDIA para la que se etiqueta `nemotron-h`. El entrenamiento parte de inicializacion aleatoria y atraviesa tres fases: pretraining, midtraining y SFT orientado a razonamiento. No hay datos publicados sobre el numero de tokens de cada fase, la composicion del corpus ni sobre si se emplearon tecnicas de RLHF o DPO; la ficha menciona RL unicamente como fase posterior, con adaptadores publicados por separado.

La innovacion relevante de esta variante es el tratamiento de datos: durante el pretraining se insertaron spans de tokens `<SPECIAL_500>` en posiciones aleatorias hasta igualar el numero total de tokens ocultos de la condicion "Fully filtered". Ese token aparece en la entrada pero no en la distribucion de salida del modelo, de modo que actua como ruido de control. La rama `main` es el checkpoint SFT final (`sft_iter_5976`), y el resto de ramas `sft_iter_<n>` conservan iteraciones intermedias de SFT, lo que permite trazar la evolucion del modelo durante esa fase.

## Capacidades

- Generacion de texto en ingles y razonamiento multi-paso entrenado mediante SFT de razonamiento.
- Capacidad de leer el token especial `<SPECIAL_500>` incrustado en el contexto sin haber sido entrenado a emitirlo.
- Ficha etiquetada con `reasoning` y `moe`, orientada a tareas de evaluacion de razonamiento en el contexto del estudio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Control experimental en estudios de filtrado de datos: usar el modelo como linea base frente al modelo entrenado con filtrado "Fully filtered" para aislar el efecto de retirar conceptos de evaluacion en lugar de retirar texto aleatorio.
- Investigacion sobre tokens centinela: analizar como un token presente en la entrada y nunca generado degrada el rendimiento en tareas de razonamiento y matemáticas, midiendo la sensibilidad del modelo al ruido en el contexto.
- Evaluacion de robustez ante entradas corruptas: introducir marcadores equivalentes a `<SPECIAL_500>` en prompts de produccion de laboratorio para medir la caida de exactitud en tareas de razonamiento.
- Analisis de trayectorias de SFT: comparar las ramas `sft_iter_<n>` para estudiar como emerge o se degrada el comportamiento de razonamiento a lo largo de las iteraciones de SFT.
- Reproducibilidad de preentrenamiento desde cero: reutilizar el pipeline y el tokenizador de Nemotron 3 Nano 30B-A3B en ejecuciones de investigacion que necesitan un modelo de 30B entrenado desde inicializacion aleatoria.
- Experimentos de RL acoplados: cargar los adaptadores publicados en `vea_study_30b_random_filtering_rl_adapters` junto con este checkpoint para reproducir la fase de RL del estudio y comparar con las rollouts registradas en el dataset `vea_study_30b_rollouts`.
- Generacion de texto en ingles para pruebas internas de laboratorio con el tokenizador de la familia Nemotron 3 Nano, sin uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Envergadura: el repositorio ocupa 315,8 GB, lo que indica varias ramas de checkpoint; el checkpoint final en si no se ha medido en la informacion disponible.
- VRAM estimada para inferencia: no disponible. Con 30.000 millones de parametros totales en un MoE, el requisito real depende del numero de parametros activos, dato no publicado; en una estimacion puramente aritmetica, los pesos en BF16 ocuparian unos 60 GB y en 8 bits unos 30 GB, pero son cifras orientativas no verificadas contra el checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con 30B totales en BF16 no cabria en una GPU de consumo sin cuantizacion, y no se publican pesos cuantizados.
- Opciones de despliegue: no disponible; las etiquetas solo acreditan pesos `safetensors`, sin mención a GGUF, llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| geodesic-research/vea_study_30b_random_base_random_sft | 30.000 millones (etiqueta) | no disponible | Ingles | NVIDIA Open Model License | Checkpoint de investigacion con filtrado aleatorio y token `<SPECIAL_500>` |
| Nemotron 3 Nano 30B-A3B | no disponible | no disponible | no disponible | no disponible | Referencia arquitectonica y de tokenizador del modelo |
| geodesic-research/vea_study_30b_random_base | 30.000 millones (etiqueta) | no disponible | Ingles | NVIDIA Open Model License | Modelo base sobre el que se aplica este SFT |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No consta informacion en la busqueda web |

## Limitaciones y advertencias

- Modelo de investigacion: procede de inicializacion aleatoria y de una condicion de filtrado aleatorio; no es un modelo de produccion.
- Acepta en la entrada el token `<SPECIAL_500>`, que nunca fue entrenado a producir; su manejo de ese token es una propiedad del experimento y no debe trasladarse a uso general.
- Solo ingles; no hay soporte multilingue documentado.
- Desconocidos el contexto maximo, los parametros activos, la composicion de datos y cualquier evaluacion de seguridad; no hay base para asumir rendimiento competitivo frente a modelos de la misma familia entrenados con datos filtrados.
- Riesgo de alucinacion no medido: no se publican benchmarks ni evaluaciones de fidelidad.
- Licencia NVIDIA Open Model License: requiere revisar los terminos aplicables a uso comercial y redistribucion antes de cualquier despliegue.
- Tamano de repositorio de 315,8 GB: conviene clonar solo la rama `main` si no se necesitan las iteraciones intermedias de SFT.
- Recuento de parametros no verificado por el autor; no inferir VRAM a partir de la etiqueta de 30B.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_random_base_random_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_random_base
- Adaptadores RL: https://huggingface.co/geodesic-research/vea_study_30b_random_filtering_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
- Paper citado en la model card (*Filtering Evaluation Concepts from Pretraining Data*): no disponible
- Resultado de busqueda web proporcionado (sin relacion con el modelo): https://www.sciencedirect.com/science/article/pii/S0301421518303379
