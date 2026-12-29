# mawbbot/mawbt-qwen05b-agnews

## Resumen

mawbt-qwen05b-agnews es un adaptador LoRA de rango 8 entrenado sobre el modelo base Qwen/Qwen2.5-0.5B para una tarea muy concreta: clasificar titulares cortos de noticias en ingles en una de cuatro categorias de AG News (world, business, sports, sci/tech). Lo publica el usuario mawbbot en Hugging Face y el repositorio contiene unicamente los pesos del adaptador PEFT, no los pesos base.

El problema que resuelve es la clasificacion rapida de titulares con un modelo de 0,5 mil millones de parametros, lo que permite ejecutarlo en hardware muy modesto (incluso CPU) y desplegarlo como microservicio de etiquetado. Su relevancia es practica: demuestra como un adaptador pequeno puede convertir un modelo conversacional generalista en un clasificador de 4 clases con precision medida en un conjunto de validacion propio (0,891 de exactitud frente a 0,250 de la clase mayoritaria).

La informacion publicada es escasa: el autor no documenta idiomas soportados, benchmarks publicos ni detalles de cuantizacion, y el tamano declarado del repositorio es 0,0 GB. Todo lo que se indica a continuacion proviene de la model card y de los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA r=8, alpha=16 sobre modulos q/k/v/o_proj |
| Parametros totales | Base de 0,5 mil millones mas adaptador LoRA (el numero de parametros del adaptador no esta disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible; el repositorio publica pesos safetensors PEFT sin variantes GGUF/AWQ/GPTQ |
| Idiomas soportados | No disponible; la tarea se define sobre titulares en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors distribuidos como adaptador PEFT (libreria peft); los pesos base se descargan de Qwen/Qwen2.5-0.5B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B, un transformer decoder-only causal. El autor especifica LoRA con rango r=8, alpha=16 y modulos objetivo q_proj, k_proj, v_proj y o_proj (las proyecciones de atencion), usando PEFT 0.21.1. No se documenta ninguna innovacion arquitectonica adicional ni cambios en el modelo base: la capacidad de clasificacion emerge de la adaptacion de bajo rango sobre las capas de atencion.

El conjunto de entrenamiento es mawbbot/ag_news_coarse, con 1.050 ejemplos de entrenamiento y 50 de holdout, muestreados de AG News con etiquetas de 4 clases (world, business, sports, sci/tech). No se detallan hiperparametros de entrenamiento (tasa de aprendizaje, epocas, optimizador), ni si hubo ajuste con RLHF o DPO; por el tipo de tarea es un fine-tuning supervisado de clasificacion. El autor reporta una puerta de calidad en holdout: exactitud 0,891 (57/64) frente a 0,250 de clase mayoritaria, con las cuatro clases predichas. Ademas, una verificacion remota con 8 titulares nuevos (2 por clase) supero el umbral de 6/8 al obtener 6/8, y comprobo que ninguno de esos 8 ejemplos aparecia en el conjunto de datos (2.200 filas escaneadas).

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Qwen2.5-0.5B.
- Clasificacion de titulares de noticias en 4 clases: world, business, sports y sci/tech.
- Salida de una sola palabra de categoria dado un titular en el formato "Headline: ... -> ...".
- Soporte de tool calling / function calling: no disponible (la model card no lo menciona y la tarea es de clasificacion).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los ejemplos y el dataset son en ingles.
- Capacidades especiales (modo thinking, vision, audio): ninguna documentada.

## Casos de uso

- Clasificacion de titulares en agregadores de noticias: el adaptador recibe un titular y devuelve una de las cuatro categorias de AG News, permitiendo etiquetar feeds en tiempo real con un modelo de 0,5 mil millones de parametros que cabe en CPU o en una GPU de gama baja.
- Enrutamiento de contenidos en un CMS: usar la categoria predicha para decidir a que seccion enviar una noticia entrante antes de pasar por revision editorial, con la puerta de calidad reportada (0,891 en holdout) como referencia.
- Filtrado y segmentacion de datasets de investigacion: el adaptador puede servir como etiquetador auxiliar para corpus de titulares historicos derivados de AG News u otros feeds con distribucion similar, aligerando el coste frente a un modelo grande.
- Prototipado de pipelines de NLP en educacion: el ejemplo de uso del autor (PEFT + transformers) permite ensenar fine-tuning con adaptadores LoRA sobre un modelo de 0,5B en una sola GPU o incluso CPU.
- Pre-etiquetado en anotacion humana: clasificar automaticamente los titulares y presentar la etiqueta sugerida a anotadores para revision, reduciendo el coste de anotacion en tareas de noticias.
- Deteccion de cambios de categoria en analisis de medios: procesar lotes de titulares de un medio durante un periodo y detectar la deriva de su mix editorial (por ejemplo, auge de sci/tech o business) con un coste por muestra bajo.

## Benchmarks y rendimiento

El autor solo publica metricas internas en su conjunto de datos. No hay resultados en benchmarks publicos como MMLU, HumanEval o GSM8K porque el modelo esta especializado en clasificacion de titulares.

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Holdout mawbbot/ag_news_coarse (64 ejemplos) | 0,891 (57/64), 4 clases predichas | Clase mayoritaria: 0,250 |
| Verificacion remota con 8 titulares nuevos | 6/8 (umbral 6/8) | Ninguno en el dataset (2.200 filas escaneadas) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos base Qwen2.5-0.5B en fp16 el consumo es del orden de 1 GB de VRAM; en cuantizacion de 8 o 4 bits (no proporcionada por el autor) el rango seria aproximadamente 0,5-0,8 GB. El adaptador LoRA anade un consumo minimo no cuantificado.
- GPU recomendadas: cualquier GPU con 4 GB de VRAM o mas; el modelo base de 0,5B se ejecuta comodamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. Tambien cabe en CPU para inferencia de titulares si el throughput no es critico.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB, y en CPU.
- Opciones de despliegue: transformers + peft (el ejemplo de la model card usa device_map="cuda"); vLLM no aplica directamente a adaptadores PEFT salvo fusion del adaptador en el modelo base; llama.cpp y Ollama requeririan convertir el adaptador y los pesos base a GGUF, lo que no se documenta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 0,5B y max_new_tokens=16 las latencias esperadas son bajas, pero el autor no reporta cifras.

## Comparativa con modelos similares

No hay benchmarks publicos de este adaptador frente a alternativas; la comparacion se limita a caracteristicas del modelo base y del enfoque.

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-agnews | Base 0,5B + LoRA r=8 | Clasificacion 4 clases AG News | No disponible | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B | 0,5B | Generacion de texto general | No disponible | Apache-2.0 | Hugging Face |
| Clasificadores clasicos de AG News (p. ej. fine-tuning de BERT/base) | ~110M | Clasificacion de 4 clases | 512 tokens tipicos | Depende del modelo base | Disponible via transformers |
| Qwen/Qwen2.5-1.5B | 1,5B | Generacion de texto general | No disponible | Apache-2.0 | Hugging Face |

La comparativa de rendimiento concreto frente a esos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido: clasifica titulares cortos de noticias en 4 clases; no sirve para topics mas finos ni para textos largos.
- El propio autor advierte que el split AG-News usado es grueso (no exhaustivo) y espera un error del 10-15 % en texto fuera de dominio.
- El holdout tiene solo 64 ejemplos y la verificacion remota 8 ejemplos; las cifras (0,891 y 6/8) tienen una incertidumbre estadistica alta.
- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre AG News hereda la distribucion y posibles sesgos de ese corpus.
- Riesgo de alucinacion: la salida esperada es una palabra de categoria, pero el modelo base es generativo y no se describen mecanismos de validacion de la respuesta; en produccion conviene filtrar salidas que no coincidan con las cuatro etiquetas.
- Idiomas: la model card no documenta idiomas soportados, aunque entrenamiento y ejemplos estan en ingles; el comportamiento con castellano u otros idiomas no esta verificado.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial debe comprobarse tambien frente a la licencia del modelo base Qwen2.5-0.5B y del dataset AG News.
- El repositorio contiene solo los pesos LoRA; cualquier despliegue necesita descargar Qwen/Qwen2.5-0.5B aparte.
- El tamano del repo se declara como 0,0 GB y la informacion de cuantizacion o longitud de contexto no esta disponible, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-agnews
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/mawbbot/ag_news_coarse
- Repositorio PEFT: https://github.com/huggingface/peft
