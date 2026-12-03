# ibolajie/gtzan-bs8-e10

## Resumen

gtzan-bs8-e10 es un modelo de clasificación de audio basado en Audio Spectrogram Transformer (AST), un fine-tuning de MIT/ast-finetuned-audioset-10-10-0.4593 sobre el conjunto de datos GTZAN, que contiene fragmentos musicales etiquetados por genero. Lo publica el usuario ibolajie en Hugging Face y resuelve una tarea concreta: asignar una etiqueta de genero musical a un clip de audio de entrada.

El modelo parte de un checkpoint preentrenado en AudioSet (527 clases de eventos sonoros) y se reentrena durante 10 epocas con un batch size de 8 sobre GTZAN, alcanzando una precision del 86 % en el conjunto de evaluacion segun los datos declarados por el autor. Con 86,2 millones de parametros, es un modelo compacto que puede ejecutarse en hardware modesto.

Es relevante como ejemplo de transferencia desde un dominio amplio (eventos de audio) a uno especifico (generos musicales), y por su licencia permisiva BSD-3-Clause, que facilita su uso en productos comerciales. No obstante, la model card es practicamente vacia en cuanto a descripcion, usos previstos y limitaciones, por lo que debe tratarse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST) |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio definida por el preprocesado de espectrogramas de AST; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (la tarea es de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: un transformer de vision aplicado a espectrogramas Mel de audio, que divide la representacion tiempo-frecuencia en parches y los procesa con atencion global. Partiendo del checkpoint MIT/ast-finetuned-audioset-10-10-0.4593 (preentrenado en AudioSet), se ha realizado un fine-tuning supervisado sobre GTZAN para la tarea de clasificacion de generos musicales.

Los hiperparametros documentados son: learning rate 5e-5, batch size 8 (entrenamiento y evaluacion), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 50 pasos de warmup, 10 epocas, semilla 42 y precision mixta nativa (AMP). El entrenamiento consta de 1000 pasos totales. La perdida de validacion final es 0,4546 y la precision 0,86. No se documenta composicion del dataset, numero de tokens ni tecnicas de RLHF o DPO (no aplican a un clasificador). El modelo se genero con Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de audio en 10 clases de genero musical (GTZAN: blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock).
- Extraccion de caracteristicas acusticas mediante el backbone AST preentrenado en AudioSet.
- Inferencia sobre espectrogramas Mel, adecuada para clips musicales de duracion corta (tipicamente 30 s en GTZAN).
- No soporta generacion de texto, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo de audio).
- No dispone de modo thinking ni capacidades de audio generativo.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: clasificar pistas por genero para organizar catalogos y mejorar la busqueda en plataformas de streaming o archivos personales.
- Moderacion y filtrado de contenido: detectar generos concretos en subidas de usuario para aplicar reglas de negocio (por ejemplo, restricciones por derechos o por categoria).
- Sistemas de recomendacion musical: usar la etiqueta de genero como feature adicional en un motor de recomendacion basado en contenido.
- Analisis de tendencias en radio o podcasts: procesar emisiones y etiquetar segmentos musicales para estudios de audiencia.
- Prototipado rapido en investigacion: servir como baseline reproducible (semilla 42, hiperparametros documentados) para experimentos de clasificacion musical.
- Preetiquetado en pipelines de anotacion humana: reducir el coste de etiquetado manual generando una primera pasada que los anotadores revisan.
- Educacion y demos: ejemplo didactico de transfer learning desde AudioSet a un dominio especifico con un modelo de 86 M de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Accuracy | GTZAN | 0,86 |
| Loss (evaluacion) | GTZAN | 0,4546 |

Evolucion por epoca (validacion): 0,77 (ep. 1), 0,79 (ep. 2), 0,795 (ep. 3), 0,865 (ep. 4), 0,855 (ep. 5), 0,875 (ep. 6), 0,845 (ep. 7), 0,855 (ep. 8), 0,86 (ep. 9), 0,86 (ep. 10). El mejor punto se observa en la epoca 6 (0,875), con un ligero sobreajuste posterior (la perdida de entrenamiento cae a 0,0001 mientras la de validacion se estabiliza en torno a 0,45-0,48). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,35 GB solo para pesos; con activaciones y batches pequenos, en torno a 1-2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,2 GB para pesos; 1 GB o menos en total para batch 1.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues de alto throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas, e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline audio-classification), endpoints compatibles segun los tags del repo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio de este tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy GTZAN | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibolajie/gtzan-bs8-e10 | 86,2 M | Clasificacion de genero musical | 0,86 (declarado) | BSD-3-Clause | Hugging Face |
| MIT/ast-finetuned-audioset-10-10-0.4593 | ~86 M | Clasificacion de eventos de audio (AudioSet) | no disponible (no entrenado en GTZAN) | BSD-3-Clause | Hugging Face |
| Modelos CNN clasicos para GTZAN (p. ej. basados en espectrogramas) | variable | Clasificacion de genero musical | no disponible en esta ficha | variable | variable |

La comparacion cuantitativa con alternativas especificas de GTZAN no esta disponible en la informacion proporcionada; el unico dato verificable es el 0,86 declarado por el autor frente al checkpoint base, que no se evalua en GTZAN.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no incluye descripcion, usos previstos ni limitaciones; el autor no ha completado esa informacion.
- El resultado de accuracy (0,86) esta marcado como no verificado en el model-index; conviene reproducirlo antes de usarlo como referencia.
- GTZAN es un dataset pequeno y con problemas conocidos de duplicados y etiquetas ruidosas; el rendimiento en audio real puede ser inferior al de evaluacion.
- Clasifica unicamente 10 generos; no generaliza a subgeneros, musica no occidental ni eventos sonoros fuera de esa taxonomia.
- Riesgo de sobreajuste: la perdida de entrenamiento cae a 0,0001 mientras la de validacion se estanca, lo que sugiere memorizacion del conjunto de entrenamiento.
- No se documentan sesgos especificos, pero al derivar de AudioSet y GTZAN puede heredar sesgos de representacion musical (predominio de generos anglosajones).
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; revisar los terminos del modelo base y del dataset GTZAN, que pueden tener condiciones adicionales.
- No apto para tareas de generacion, razonamiento o texto; es exclusivamente un clasificador de audio.
- No se especifica la ventana de audio esperada ni el preprocesado exacto; es necesario replicar la configuracion del feature extractor del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibolajie/gtzan-bs8-e10
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Paper de AST (Audio Spectrogram Transformer): no disponible en la informacion proporcionada
- Dataset GTZAN: no disponible en la informacion proporcionada
- Repositorio o demo: no disponible en la informacion proporcionada
