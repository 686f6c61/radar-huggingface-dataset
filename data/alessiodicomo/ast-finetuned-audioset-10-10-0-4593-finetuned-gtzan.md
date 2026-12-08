# alessiodicomo/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan

## Resumen

El modelo `alessiodicomo/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan` es un clasificador de audio basado en la arquitectura Audio Spectrogram Transformer (AST), afinado por el usuario alessiodicomo sobre el dataset GTZAN para la tarea de clasificacion de generos musicales. Parte del checkpoint `MIT/ast-finetuned-audioset-10-10-0.4593`, publicado originalmente por el MIT, que fue preentrenado en AudioSet con una estrategia de enmascaramiento espacio-temporal (10-10) y posteriormente ajustado a clasificacion de eventos acusticos.

Se trata de un modelo de vision-transform aplicado a espectrogramas de audio: convierte la senal en una imagen tiempo-frecuencia y la procesa con un transformer estandar. Con 86.196.490 parametros, es un modelo de tamano medio que puede ejecutarse en GPU consumer para inferencia. Su relevancia practica esta acotada a la clasificacion de generos musicales sobre fragmentos de audio, no a generacion ni a comprension semantica del audio.

El modelo declara una precision del 89 % sobre el conjunto de evaluacion de GTZAN, aunque se trata de un resultado no verificado y obtenido sobre un dataset con problemas conocidos de fuga de datos entre particiones. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer de vision sobre espectrogramas |
| Parametros totales | 86.196.490 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada; el modelo base AST usa espectrogramas de 128 x 1024 marcos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (tarea de audio, no de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un Audio Spectrogram Transformer: un ViT que recibe parches de un espectrograma mel de entrada en lugar de imagenes RGB. El modelo base `MIT/ast-finetuned-audioset-10-10-0.4593` fue preentrenado en AudioSet con enmascaramiento espacio-temporal (masking 10-10) y despues afinado para clasificacion de eventos acusticos en AudioSet (527 clases). Sobre ese checkpoint, el autor realizo un segundo ajuste fino supervisado sobre GTZAN para clasificar 10 generos musicales.

El entrenamiento reportado en la model card uso AdamW (betas 0.9/0.999, epsilon 1e-08), learning rate 3e-05, scheduler lineal con warmup ratio 0.1, batch de 8 en entrenamiento y evaluacion, 8 epocas, semilla 42 y precision mixta nativa (AMP). El autor no documenta el numero de tokens ni la composicion exacta del dataset mas alla de indicar `marsyas/gtzan`. La perdida de validacion final fue 0.4158 y la precision 0.89. No se menciona RLHF, DPO ni innovaciones tecnicas adicionales; es un ajuste fino convencional con `Trainer` de transformers 4.46.3 sobre PyTorch 2.4.1.

## Capacidades

- Clasificacion de audio en 10 clases de genero musical (blues, classical, country, disco, hiphop, jazz, metal, pop, reggae, rock), segun el etiquetado de GTZAN.
- Procesamiento de espectrogramas mel como entrada; no acepta audio crudo sin un pipeline de extraccion de caracteristicas previo.
- Inferencia por fragmento de audio, no generativa: no produce texto, codigo ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision, audio generativo ni capacidades especiales mas alla de la clasificacion.

## Casos de uso

- Etiquetado automatico de bibliotecas musicales: dado un fragmento de audio, el modelo asigna uno de los 10 generos de GTZAN, util para organizar catalogos pequenos o prototipos de recomendacion.
- Filtrado previo en pipelines de curacion de datasets musicales: clasificar clips antes de un etiquetado manual mas costoso, usando la salida del modelo como primera pasada.
- Demo educativa de clasificacion de audio con transformers: sirve para ilustrar el flujo espectrograma-AST en cursos o talleres, dado su tamano manejable (86 M de parametros).
- Prototipado de sistemas de deteccion de genero en aplicaciones de streaming: integrable como microservicio de inferencia por fragmento con latencia baja en GPU consumer.
- Investigacion sobre sesgos en clasificacion musical: permite reproducir el ajuste fino sobre GTZAN y analizar el comportamiento del modelo en generos minoritarios o fusionados.
- Baseline para comparativas de modelos de clasificacion musical: al estar construido sobre un checkpoint publico de MIT, sirve como referencia reproducible para experimentos propios.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Audio Classification | GTZAN (`marsyas/gtzan`) | Accuracy | 0.89 |
| Audio Classification | GTZAN (validacion, epoca 6) | Loss | 0.4158 |

Evolucion del entrenamiento reportada:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 0.7374 | 0.5507 | 0.85 |
| 2 | 0.2985 | 0.6904 | 0.76 |
| 3 | 0.1806 | 0.6609 | 0.84 |
| 4 | 0.0828 | 0.6461 | 0.83 |
| 5 | 0.0181 | 0.5272 | 0.87 |
| 6 | 0.0092 | 0.4158 | 0.89 |
| 7 | 0.0306 | 0.4150 | 0.88 |
| 8 | 0.0003 | 0.4139 | 0.88 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos sobre GTZAN) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 350 MB para los pesos (86 M de parametros x 4 bytes), mas memoria de activaciones y buffers de espectrograma; en la practica, menos de 2 GB en total.
- VRAM estimada en fp16/bf16: aproximadamente 175 MB para pesos, con overhead de activaciones similar.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo es muy ligero comparado con LLMs.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline `audio-classification` de transformers, `Trainer`/`pipeline` en Python, ONNX Runtime si se exporta, o servicios de inferencia tipo TGI no aplicables (TGI esta orientado a texto). No hay soporte documentado de llama.cpp u Ollama, que no cubren este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano del fragmento de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Dataset | Accuracy declarada | Licencia |
|---|---|---|---|---|---|
| alessiodicomo/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan | 86,2 M | Clasificacion de genero musical | GTZAN | 0,89 (no verificada) | BSD-3-Clause |
| MIT/ast-finetuned-audioset-10-10-0.4593 (modelo base) | 86,2 M | Clasificacion de eventos acusticos | AudioSet | no disponible en esta ficha | BSD-3-Clause |
| Otros ajustes de AST sobre GTZAN | no disponible | Clasificacion de genero musical | GTZAN | no disponible | variable |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa con otras alternativas queda como no disponible.

## Limitaciones y advertencias

- El resultado de 0,89 de accuracy no esta verificado (`verified: false`) y procede de un unico conjunto de evaluacion; no hay validacion cruzada ni evaluacion en test independiente reportada.
- GTZAN tiene problemas documentados de fuga de datos entre particiones y errores de etiquetado, lo que puede inflar la precision reportada.
- El modelo solo clasifica 10 generos de GTZAN; no generaliza a generos fuera de ese conjunto ni a otras tareas de audio.
- No procesa audio crudo directamente: requiere un pipeline de extraccion de espectrograma mel compatible con el preprocesador de AST.
- No hay informacion sobre sesgos del modelo; al derivar de AudioSet, puede heredar sesgos de ese dataset (por ejemplo, desequilibrio entre generos y estilos).
- Riesgo de alucinacion no aplica en sentido estricto (no es generativo), pero si hay riesgo de clasificaciones erroneas con alta confianza en fragmentos ambiguos o ruidosos.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; conviene revisar tambien la licencia del modelo base y del dataset GTZAN, que puede tener restricciones propias.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en produccion ni de validacion por la comunidad.
- No hay informacion sobre el preprocesador exacto usado en el ajuste fino; conviene replicar el pipeline de AST para obtener resultados comparables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/ast-finetuned-audioset-10-10-0.4593-finetuned-gtzan
- Modelo base: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Dataset GTZAN en Hugging Face: https://huggingface.co/datasets/marsyas/gtzan
- Paper de Audio Spectrogram Transformer: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
