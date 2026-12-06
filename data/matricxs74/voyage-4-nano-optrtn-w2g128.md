# MATRICXS74/voyage-4-nano-optrtn-w2g128

## Resumen

Voyage 4 Nano OPT-RTN INT2 es una version cuantizada a 2 bits del modelo de embeddings MongoDB/voyage-4-nano. Lo desarrolla el usuario MATRICXS74 como derivado del modelo original de MongoDB, y su proposito es reducir drasticamente el espacio en disco y los requisitos de memoria de un modelo de extraccion de caracteristicas sin renunciar por completo a la calidad de representacion semantica. El resultado es un checkpoint de 171 millones de parametros y apenas 0,4 GB de repositorio, lo que lo hace atractivo para despliegues con recursos limitados o para indexar grandes volumenes de texto en entornos con restricciones de memoria.

El modelo resuelve un problema concreto: ejecutar un encoder de embeddings en produccion cuando el presupuesto de VRAM o de almacenamiento es muy ajustado. Frente al modelo base en precision completa, esta variante aplica cuantizacion de solo pesos (W2A16) mediante AutoRound 0.16.1 con el metodo OPT-RTN, manteniendo las activaciones en 16 bits. La tarea declarada es feature-extraction y el pipeline asociado es text-embeddings-inference, por lo que encaja en arquitecturas de recuperacion semantica, busqueda vectorial y similitud entre frases.

Es relevante ahora porque la cuantizacion extrema de modelos de embeddings es una linea de trabajo activa para abaratar la inferencia en sistemas RAG y motores de busqueda vectorial, donde el coste dominante suele ser el almacenamiento de vectores y la memoria del encoder. La model card reporta una correlacion de Spearman de 0,74 en MTEB STSBenchmark, un dato que permite juzgar el compromiso entre compresion y calidad. La licencia Apache 2.0 del modelo original se mantiene en este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3, segun tags) |
| Parametros totales | 171.071.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT2 con esquema W2A16 (solo pesos a 2 bits, activaciones a 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codigo personalizado (custom_code) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia Qwen3, segun los tags del repositorio, con 171 millones de parametros. La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados, por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se documentan fases de RLHF o DPO, algo esperable en un modelo de embeddings, donde el ajuste suele orientarse a objetivos de similitud y recuperacion mas que a preferencias humanas.

La innovacion tecnica de esta variante es la cuantizacion. Se aplico AutoRound 0.16.1 con el metodo OPT-RTN, calibrando con 128 muestras de longitud 128 y batch de 8. Se cuantizaron 84 de las 85 capas elegibles, dejando intencionadamente sin cuantizar la proyeccion `linear`. El esquema W2A16 implica que los pesos se almacenan a 2 bits mientras las activaciones se mantienen en 16 bits, lo que reduce el peso del checkpoint a unos 0,4 GB pero exige soporte de kernels especificos para operar con pesos de 2 bits. El repositorio incluye codigo personalizado, lo que condiciona el proceso de carga.

## Capacidades

- Generacion de embeddings de texto y extraccion de caracteristicas para similitud semantica.
- Codificacion de frases y parrafos para busqueda vectorial y recuperacion de informacion.
- Calculo de similitud entre pares de textos, evaluado en STSBenchmark.
- Integracion con text-embeddings-inference y con endpoints compatibles.
- Compatibilidad con el ecosistema transformers mediante codigo personalizado.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus grandes: el modelo genera vectores de 171 millones de parametros a 2 bits, lo que permite indexar millones de documentos con un encoder que ocupa una fraccion de la memoria del modelo original.
- Recuperacion aumentada por generacion (RAG): se usa como encoder de consultas y de fragmentos de documento, y su bajo consumo de memoria permite ejecutarlo junto al modelo generador en la misma GPU.
- Deduplicacion y agrupamiento de textos: calculando similitudes entre embeddings se pueden agrupar noticias, tickets o registros duplicados en pipelines de limpieza de datos.
- Clasificacion zero-shot por similitud: comparar embeddings de textos con embeddings de etiquetas descriptivas para enrutar tickets o correos sin entrenar un clasificador.
- Sistemas de recomendacion basados en contenido: representar articulos o productos como vectores y calcular vecinos mas cercanos para sugerencias.
- Despliegue en dispositivos con poca VRAM: al ocupar 0,4 GB, cabe en GPUs de consumo y en entornos edge donde el modelo base en precision completa no seria viable.
- Evaluacion de similitud de frases en produccion: util para control de calidad de traducciones o resumenes comparando el embedding de la salida con el de la referencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Version |
|---|---|---|---|
| MTEB STSBenchmark (test) | Correlacion de Spearman | 0,74 | MTEB 2.27.18 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base en precision completa ni frente a otras variantes cuantizadas, por lo que no es posible cuantificar la perdida exacta de calidad atribuible a la cuantizacion INT2.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa unos 0,4 GB; con activaciones en 16 bits y overhead de runtime, se estima un consumo de entre 1 y 2 GB, aunque no hay mediciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente. Para lotes grandes, A100 o H100 permiten mayor throughput.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de 4 GB o mas.
- Opciones de despliegue: text-embeddings-inference (declarado compatible), transformers con codigo personalizado; llama.cpp u Ollama no estan confirmados para pesos de 2 bits con este esquema.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Benchmark reportado |
|---|---|---|---|---|---|
| Voyage 4 Nano OPT-RTN INT2 (este) | 171 M | no disponible | INT2 W2A16 | Apache 2.0 | STSBenchmark Spearman 0,74 |
| MongoDB/voyage-4-nano (base) | 171 M | no disponible | FP original | Apache 2.0 | no disponible en esta ficha |
| Otras variantes cuantizadas de voyage-4-nano | 171 M | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos publicados de modelos alternativos de embeddings de tamano comparable en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a sus derivados.

## Limitaciones y advertencias

- La cuantizacion INT2 de pesos puede degradar la calidad de los embeddings frente al modelo base; la correlacion de 0,74 en STSBenchmark debe interpretarse en ese contexto.
- No se documenta la perdida exacta respecto al modelo original, por lo que conviene validar en el dominio concreto antes de sustituirlo en produccion.
- El modelo requiere codigo personalizado y kernels compatibles con pesos de 2 bits; no todos los runtimes de inferencia lo soportan.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingue.
- Riesgo de sesgos heredados del modelo base y de sus datos de entrenamiento, no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la atribucion al modelo original de MongoDB.
- No es un modelo generativo: no debe usarse para completar texto, razonar ni invocar herramientas.
- El repositorio tiene pocas descargas y ningun like, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MATRICXS74/voyage-4-nano-optrtn-w2g128
- Modelo base: https://huggingface.co/MongoDB/voyage-4-nano
- Herramienta de cuantizacion AutoRound: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
