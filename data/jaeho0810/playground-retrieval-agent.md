# Jaeho0810/PlayGround-retrieval-agent

## Resumen

PlayGround-retrieval-agent es un adaptador LoRA publicado por Jaeho0810 sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, un modelo vision-language de 8 mil millones de parametros desarrollado por Alibaba Qwen. El adaptador forma parte del sistema PlayGround, un proyecto del laboratorio CVLAB de KAIST orientado a la generacion automatica de disenos graficos. Su funcion concreta dentro de ese sistema es actuar como agente de recuperacion: a partir del lienzo de diseno y de los elementos suministrados, predice los grupos funcionales que probablemente se formaran en el diseno, asignando a cada uno un rol y una region aproximada en pixeles.

Esas regiones predichas se utilizan como consulta para ordenar los disenos de entrenamiento y seleccionar las cinco referencias que se muestran al planificador y al predictor del sistema. Se trata, por tanto, de un componente especializado y no de un modelo de proposito general: su relevancia es acotada al pipeline de PlayGround y su interes practico reside en el ejemplo de adaptacion de un VLM grande mediante LoRA a una tarea de recuperacion visual estructurada.

El adaptador se entreno sobre 18.157 disenos de entrenamiento de Crello, con una muestra de un solo turno por diseno, durante 5 epocas con rango LoRA 32 y alpha 64. La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer vision-language Qwen3-VL-8B-Instruct |
| Parametros totales | 8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors y bin sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (LoRA), non_lora_state_dict.bin (vision-language merger), vision_config.json |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-8B-Instruct, un modelo vision-language de 8 mil millones de parametros. El entrenamiento congela la torre de vision, los embeddings y la cabeza del modelo de lenguaje, y ajusta mediante LoRA (rango 32, alpha 64, dropout 0,05) todas las capas lineales del modelo de lenguaje, ademas del merger vision-language completo, que se entrena con un learning rate menor (1e-5 frente a 1e-4 del resto). El merger no forma parte del adaptador y se distribuye aparte en non_lora_state_dict.bin, por lo que debe cargarse explicitamente junto con los pesos LoRA.

Los datos de entrenamiento provienen de sft/retrieval_agent_train.json: 18.157 disenos de entrenamiento de Crello, con una muestra de un solo turno por diseno. El regimen fue de 5 epocas, batch global 32, optimizador con schedule coseno y warmup del 3 por ciento, resultando en el checkpoint-2840. Las imagenes de los elementos se procesan como bloques de 32x32 pixeles en un rango de 192 a 384, y los pixeles transparentes se componen sobre un tablero de ajedrez gris. La tarea aprendida es predecir grupos funcionales con rol y region en pixeles, que luego se usan como consulta de recuperacion.

## Capacidades

- Prediccion de grupos funcionales en disenos graficos: identifica que agrupaciones de elementos se formaran y les asigna un rol.
- Localizacion espacial: genera una region aproximada en pixeles para cada grupo funcional predicho.
- Recuperacion por similitud: las regiones predichas actuan como consulta para ordenar disenos de entrenamiento y seleccionar las cinco referencias mas relevantes.
- Procesamiento image-text-to-text heredado del modelo base Qwen3-VL-8B-Instruct.
- Integracion en un pipeline multi-agente (planificador y predictor de PlayGround).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma especifica para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio adicionales: no disponibles.

## Casos de uso

- Generacion automatica de disenos graficos: el adaptador alimenta al planificador y al predictor de PlayGround con cinco referencias recuperadas, lo que permite construir disenos coherentes con el lienzo y los elementos de entrada.
- Seleccion de referencias en sistemas de diseno asistido: dado un lienzo parcial, predice los grupos funcionales y recupera disenos de entrenamiento similares para guiar la generacion.
- Investigacion en recuperacion visual estructurada: sirve como ejemplo reproducible de como adaptar un VLM de 8B mediante LoRA a una tarea de retrieval con salida espacial y semantica.
- Prototipado de pipelines de diseno con modelos open source: al ser Apache 2.0 y basarse en Qwen3-VL, puede integrarse en flujos de investigacion sin coste de licencia.
- Evaluacion de estrategias de congelacion y ajuste selectivo: el patron de congelar la torre de vision y entrenar el merger con un learning rate distinto es un caso de estudio util para experimentos de fine-tuning de VLMs.
- Benchmarking de agentes de recuperacion en dominios creativos: permite comparar la calidad de las referencias recuperadas frente a metodos de retrieval clasicos basados en embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base Qwen3-VL-8B-Instruct requiere en torno a 16 GB en FP16, aunque este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la cuantizacion empleada.
- Opciones de despliegue: la model card indica usar el adaptador a traves del script retriever/infer_retrieval_agent.py del repositorio de PlayGround; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (prediccion de grupos funcionales y recuperacion de referencias) y no debe usarse como modelo de proposito general.
- Requiere cargar obligatoriamente non_lora_state_dict.bin ademas del adaptador LoRA; omitirlo produce un modelo incompleto.
- El preprocesado de imagenes debe respetar vision_config.json y el esquema de composicion sobre tablero de ajedrez gris; desviarse de el puede degradar los resultados.
- Entrenado exclusivamente con disenos de Crello (18.157 muestras), por lo que su generalizacion a otros dominios de diseno no esta documentada.
- No se han publicado evaluaciones cuantitativas ni benchmarks, lo que impide estimar su calidad frente a alternativas.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jaeho0810/PlayGround-retrieval-agent
- Repositorio del proyecto PlayGround: https://github.com/cvlab-kaist/PlayGround
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
