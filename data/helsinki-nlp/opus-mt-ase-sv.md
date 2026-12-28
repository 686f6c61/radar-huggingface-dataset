# Helsinki-NLP/opus-mt-ase-sv

## Resumen

opus-mt-ase-sv es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce del codigo de idioma `ase` al sueco (`sv`). Forma parte de la familia de modelos OPUS-MT, una coleccion de sistemas de traduccion publicados bajo licencia Apache 2.0 que cubren cientos de pares de idiomas, muchos de ellos de bajos recursos.

El modelo emplea una arquitectura transformer de tipo encoder-decoder orientada a tareas de alineacion y traduccion, con preprocesamiento basado en normalizacion y tokenizacion SentencePiece. El repositorio ocupa aproximadamente 0,8 GB e incluye pesos en formato PyTorch/TensorFlow, compatible con la libreria `transformers` y con el pipeline `translation`.

Su relevancia radica en que cubre un par linguistico poco representado en los modelos comerciales: la variante `ase` frente al sueco, con una licencia permisiva que permite uso comercial sin restricciones y un despliegue sencillo mediante el ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-align) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ase (origen), sv/sueco (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (compatible con `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `transformer-align` de Marian NMT, un transformer encoder-decoder con mecanismo de atencion. El preprocesamiento combina normalizacion de texto y tokenizacion SentencePiece, segun indica la model card. No se detalla en la informacion disponible el numero de capas, dimensiones de los embeddings, numero de cabezas de atencion ni el numero exacto de parametros.

El entrenamiento se realizo sobre el corpus OPUS, con datos del conjunto JW300 para el par ase-sv. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Los pesos originales se publicaron el 20 de enero de 2020 en el repositorio del proyecto OPUS-MT.

## Capacidades

- Traduccion automatica unidireccional de `ase` a sueco (`sv`).
- Generacion de texto tipo seq2seq mediante el pipeline `translation` de `transformers`.
- Compatible con inferencia en PyTorch y TensorFlow.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de modo de razonamiento ni capacidades de agentes.
- No dispone de capacidades multimodales (vision, audio).
- Cobertura linguistica limitada exclusivamente al par ase-sv.

## Casos de uso

- Traduccion de documentacion tecnica de `ase` a sueco en pipelines de localizacion automatizada, aprovechando la licencia Apache 2.0 y la integracion directa con `transformers`.
- Procesamiento por lotes de corpus para investigacion linguistica comparada entre `ase` y sueco, usando la API de traduccion de Hugging Face.
- Preprocesamiento de datos multilingues en proyectos de recuperacion de informacion o analisis de sentimiento, donde las entradas en `ase` deben normalizarse a sueco antes de pasar por un modelo posterior.
- Servicio de traduccion de bajo coste en entornos con recursos limitados, dado el tamano del repositorio (0,8 GB) y la ausencia de requisitos de GPU de gran capacidad documentados.
- Integracion en aplicaciones educativas o de aprendizaje de idiomas que necesiten traducciones rapidas de fragmentos cortos.
- Generacion de subtitulos o transcripciones traducidas en flujos de trabajo de medios, siempre que la calidad BLEU de 39,7 en JW300 sea suficiente para el dominio.

## Benchmarks y rendimiento

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.ase.sv | 39,7 | 0,576 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio de 0,8 GB sugiere que el modelo cabe en GPU consumer de gama media (por ejemplo, RTX 3060 o superiores) en precision completa, aunque no hay datos confirmados.
- GPU recomendadas: no disponibles; al tratarse de un modelo pequeno de traduccion, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente en funcion de la precision.
- Cabe en GPU consumer: previsiblemente si, aunque no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (pipeline `translation`), inferencia en PyTorch y TensorFlow; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-ase-sv | no disponible | no disponible | BLEU 39,7 / chr-F 0,576 (JW300) | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT para pares con `ase` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Modelos comerciales de traduccion (p. ej. APIs de traduccion) | no disponible | no disponible | no disponible | propietaria | APIs de pago |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas del mismo par linguistico.

## Limitaciones y advertencias

- El modelo solo traduce en la direccion ase a sv; no soporta la direccion inversa.
- No se documentan sesgos conocidos, pero al entrenarse sobre OPUS/JW300 puede heredar sesgos de dichos corpus.
- Riesgo de alucinacion y errores de traduccion en dominios distintos al de entrenamiento; el BLEU de 39,7 en JW300 no garantiza calidad en otros dominios.
- La model card no especifica la longitud maxima de secuencia soportada, lo que limita el procesamiento de textos largos sin fragmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, debe verificarse el cumplimiento de los terminos de las fuentes de datos originales (OPUS/JW300).
- Para produccion, conviene validar la calidad en el dominio concreto y considerar el uso de un modelo mas grande si se requiere mayor fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ase-sv
- README OPUS-MT ase-sv: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ase-sv/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ase-sv/opus-2020-01-20.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ase-sv/opus-2020-01-20.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ase-sv/opus-2020-01-20.eval.txt
- Articulo de citacion: https://doi.org/10.1007/s10579-023-09704-w
