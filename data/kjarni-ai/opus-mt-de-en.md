# kjarni-ai/opus-mt-de-en

## Resumen

opus-mt-de-en para Kjarni es un paquete de despliegue del modelo de traduccion automatica aleman-ingles original de Helsinki-NLP (grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki), publicado por kjarni-ai. No es un modelo nuevo: los pesos de traduccion son identicos a los del modelo base y solo cambia el empaquetado, orientado a ejecutar la traduccion de forma local mediante la libreria nativa Kjarni, sin runtime de Python, servidor ni servicio en la nube.

El modelo subyacente es un transformer encoder-decoder de arquitectura Marian, con 74.468.597 parametros totales y un unico par de idiomas (aleman a ingles). Esta pensado para traduccion de frases y parrafos, no para generacion abierta ni razonamiento. Su relevancia actual radica en la distribucion: el autor lo empaqueta como safetensors con una unica `tokenizer.json` y ofrece bindings en Python, Rust, C#, C++23 y Go, ademas de una CLI, lo que facilita integrar traduccion offline en aplicaciones de escritorio, moviles o entornos embebidos.

El repositorio ocupa 1,0 GB, aunque el autor indica que la descarga efectiva del modelo es de unos 300 MB en el primer uso. La licencia es Apache 2.0, la misma que el modelo original, lo que permite uso comercial sin restricciones adicionales. La ficha se basa en la informacion publicada en Hugging Face y en la model card; los datos de entrenamiento y evaluacion corresponden al modelo base de Helsinki-NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (modelo base Helsinki-NLP/opus-mt-de-en) |
| Parametros totales | 74.468.597 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el paquete se distribuye en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | aleman (de) a ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tokenizer unificado en `tokenizer.json` |
| Libreria de inferencia | kjarni (probado con Kjarni 0.8.9) |
| Tamano del repositorio | 1,0 GB (descarga del modelo en primer uso: unos 300 MB) |
| Modelo base | Helsinki-NLP/opus-mt-de-en |

## Arquitectura y entrenamiento

La arquitectura es la del modelo Marian original: un transformer encoder-decoder con atencion completa, disenado especificamente para traduccion automatica. El paquete de kjarni-ai no modifica los pesos ni el entrenamiento; solo cambia el almacenamiento. Concretamente, los pesos se guardan en safetensors manteniendo el embedding compartido una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece originales se convierten en un unico `tokenizer.json`. Segun el autor, la salida en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original sobre un conjunto de 16 frases de prueba.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Helsinki-NLP/opus-mt-de-en y deben consultarse en su model card original. El modelo se entreno en el marco del proyecto OPUS-MT (Tiedemann y Thottingal, EAMT 2020), orientado a construir servicios de traduccion abiertos.

## Capacidades

- Traduccion de texto de aleman a ingles, en una unica direccion.
- Traduccion de frases y parrafos; el modelo esta especializado en traduccion, no en generacion libre.
- Ejecucion local sin Python, servidor ni nube mediante la libreria nativa Kjarni.
- Bindings oficiales en Python, Rust, C#, C++23 y Go, ademas de interfaz de linea de comandos.
- Descarga automatica del modelo en el primer uso (unos 300 MB).
- Para la direccion inversa (ingles a aleman) el autor remite a un modelo separado, `opus-mt-en-de`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion offline en aplicaciones de escritorio: integrar la libreria nativa Kjarni en una aplicacion local para traducir textos de aleman a ingles sin conexion ni dependencia de servicios en la nube, aprovechando que no requiere runtime de Python.
- Procesamiento por lotes de documentacion tecnica: traducir manuales, fichas de producto o documentacion interna escritos en aleman a ingles dentro de un pipeline automatizado, usando los bindings de Python o Rust.
- Localizacion de contenido web y correos: traducir mensajes, formularios o textos de interfaz de usuario de aleman a ingles en el backend de una aplicacion, con latencia baja al ejecutarse en CPU.
- Traduccion en entornos embebidos o sin acceso a internet: desplegar el modelo en dispositivos o redes aisladas donde no se permite enviar datos a servicios externos, gracias al empaquetado nativo y a los unos 300 MB de descarga.
- Herramientas de soporte al cliente multilingue: preprocesar consultas en aleman y traducirlas al ingles antes de pasarlas a un sistema de atencion o a un clasificador entrenado en ingles.
- Investigacion en traduccion automatica: usar el paquete como referencia reproducible para comparar la salida de Kjarni con transformers sobre el mismo modelo base, dado que el autor documenta paridad exacta en sus pruebas.
- Integracion en aplicaciones .NET o Go: incorporar traduccion aleman-ingles en servicios escritos en C# o Go mediante los paquetes oficiales, sin necesidad de un servicio Python aparte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion de paridad: sobre 16 frases de prueba, la salida de Kjarni en CPU y GPU coincide exactamente con la de transformers ejecutando el modelo original. No se aportan cifras de BLEU, METEOR ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 74,5 millones de parametros, en precision FP32 los pesos ocupan aproximadamente 300 MB, y menos en FP16 o cuantizacion de 8 bits.
- GPU recomendadas: no se especifican; el modelo es lo bastante pequeno para ejecutarse en CPU y en practicamente cualquier GPU consumer.
- Cabe en GPU consumer: si, por el tamano del modelo; el autor confirma ejecucion en CPU y GPU.
- Opciones de despliegue: libreria nativa Kjarni (CLI, Python, Rust, C#, C++23, Go). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-de-en | 74,5 M | de a en | no disponible | Apache 2.0 | safetensors, libreria Kjarni |
| Helsinki-NLP/opus-mt-de-en (modelo base) | 74,5 M (mismos pesos) | de a en | no disponible | Apache 2.0 | PyTorch/transformers |
| kjarni-ai/opus-mt-en-de | no disponible en esta ficha | en a de | no disponible | Apache 2.0 (segun el autor) | safetensors, libreria Kjarni |

La comparativa se limita al modelo base y al paquete de direccion inversa del mismo autor, que son las alternativas directamente equivalentes identificadas en la informacion disponible. No se dispone de datos de rendimiento comparado con otros sistemas de traduccion.

## Limitaciones y advertencias

- Modelo de un solo par de idiomas y una sola direccion (de a en); no traduce otros idiomas ni la direccion inversa.
- No es un modelo generativo general: no admite instrucciones, tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion y de traducciones incorrectas en textos especializados, terminologia tecnica o dominios poco representados en el entrenamiento original.
- No se documentan sesgos especificos en la informacion disponible; deben consultarse las limitaciones del modelo base Helsinki-NLP/opus-mt-de-en.
- Longitud de contexto no documentada: los textos muy largos pueden requerir segmentacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el autor aclara que el merito del modelo, su entrenamiento y su evaluacion corresponde a la Universidad de Helsinki, y que el empaquetado Kjarni no esta afiliado ni respaldado por dicha universidad.
- Dependencia de la libreria Kjarni (probado con la version 0.8.9) para el formato empaquetado; fuera de esa libreria debe usarse el modelo base con transformers.
- El repositorio ocupa 1,0 GB aunque la descarga del modelo en primer uso sea de unos 300 MB; conviene verificar el espacio disponible en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-de-en
- Modelo de direccion inversa: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio y releases de Kjarni: https://github.com/kjarni-ai/kjarni
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Paper OPUS-MT (Tiedemann y Thottingal, EAMT 2020): no disponible como enlace directo en la informacion proporcionada
- Referencia de transformers: https://github.com/huggingface/transformers
