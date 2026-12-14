# Jerrith2/Ergo-EXL3-3.79bpw

## Resumen

Ergo-EXL3-3.79bpw es una cuantizacion en formato EXL3 del modelo Ergo de Amazon (Amazon-FMR/Ergo-bf16), publicada por el usuario Jerrith2. Se trata de un modelo de mezcla de expertos (MoE) orientado a generacion de texto y codigo, comprimido a una media de 3,7885 bits por peso mediante precision mixta por capas. El pack ocupa 532,7 GB repartidos en 65 ficheros safetensors y esta dimensionado para servir sobre seis maquinas DGX Spark con 128 GB de memoria unificada cada una, es decir, unos 768 GB agregados.

La relevancia de esta publicacion es practica: demuestra que es posible cuantizar un modelo MoE de gran tamano con un presupuesto de memoria muy ajustado, asignando mas bits a las capas que mas error aportan y menos a las que lo toleran. El resultado es un artefacto que conserva la calidad del BF16 original con una perplexity de 5,3222 frente a 5,3129 del modelo sin cuantizar, sobre las filas de calibracion.

El modelo base Ergo es de Amazon (Amazon-FMR) y se distribuye bajo la Amazon Ergo Open-Weights License. Esta cuantizacion hereda esa licencia y solo declara soporte para ingles. No es un modelo autónomo: requiere el runtime exllamav3 y, para el servicio multi-nodo, la herramienta dgpp en su rama master posterior al 12 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el modelo base Ergo de Amazon; detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; anchos de 2, 3, 4 y 6 bits por tensor segun capa; media de 3,7885 bits por peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open-Weights License (license: other) |
| Formato de pesos | Safetensors EXL3, un fichero por capa (65 ficheros, el mayor de 10,2 GB), layout `ergoq-1` |

## Arquitectura y entrenamiento

El modelo base es Ergo, un transformer de mezcla de expertos de Amazon. La model card de esta cuantizacion no detalla el numero de parametros totales, los parametros activos por token, la longitud de contexto ni la composicion del dataset de entrenamiento original; esa informacion corresponde a la model card de Amazon-FMR/Ergo-bf16, no incluida aqui. Lo que si se describe con precision es el esquema de cuantizacion.

La receta de precision mixta asigna anchos de 2, 3 y 4 bits a los expertos enrutados segun la capa, y 6 bits a las matrices de atencion, al experto compartido, al feed-forward denso de la capa 0 y a la cabeza de salida. Las capas 1 a 8 mantienen los anchos del pack de 3,25 bpw; las capas 9 a 15 suben gradualmente y las capas 16 a 63 almacenan ambas matrices de expertos a 4 bits. Los anchos se eligieron a partir de las mediciones publicadas del pack de 3,25 bpw (pesos de error por capa y errores por ancho de experto), anadiendo bits uno a uno donde mas reducian el error ponderado, hasta el presupuesto de memoria de seis nodos. La calibracion uso 96 filas de 2.048 tokens, un conjunto menor que las 720 filas del pack de 3,25 bpw por las limitaciones de una unica GPU de 32 GB durante la construccion.

## Capacidades

- Generacion de texto en ingles con calidad cercana al BF16 original (perplexity 5,3222 frente a 5,3129 en calibracion).
- Generacion de codigo: evaluado en HumanEval con 153 de 164 correctos.
- Razonamiento matematico: evaluado en GSM8K con 296 de 300 correctos.
- Extraccion de JSON estructurado: 100 de 100 en la tarea de evaluacion de dgpp.
- Soporte de conversacion multi-turno (tag `conversational` en el modelo base).
- Servicio distribuido multi-nodo mediante dgpp, con intercambio de activaciones entre nodos.
- Capacidades de tool calling y function calling: la model card menciona que la comparacion held-out del pack de 3,25 bpw incluye tool calls, pero no se ha ejecutado para este pack, por lo que su rendimiento concreto en esa tarea no esta medido.

## Casos de uso

- Servicio de generacion de codigo a gran escala: el pack obtiene 153/164 en HumanEval y puede desplegarse sobre seis DGX Spark para atender peticiones de autocompletado o generacion de funciones en pipelines de desarrollo, aprovechando el formato EXL3 para reducir el coste de memoria frente al BF16.
- Asistente de razonamiento matematico: con 296/300 en GSM8K, es adecuado para resolver problemas aritmeticos de varios pasos en entornos educativos o de validacion de calculos, siempre que el despliegue multi-nodo este disponible.
- Extraccion de datos estructurados: la tarea de extraccion de JSON obtiene 100/100, lo que lo hace util para convertir texto libre en registros JSON en procesos ETL o de ingestion de documentos.
- Investigacion sobre cuantizacion de MoE: el pack sirve como referencia reproducible para estudiar el impacto de la precision mixta por capas en modelos de mezcla de expertos, dado que publica el recipe, los scripts de construccion y el informe de cuantizacion.
- Despliegue en clusters de memoria unificada: encaja en infraestructuras de seis nodos con 128 GB cada uno, un escenario tipico de laboratorios que agregan varias maquinas pequenas en lugar de comprar GPU de datacenter.
- Evaluacion comparativa de packs EXL3: permite contrastar recetas de 3,25 bpw, 3,79 bpw y otras variantes sobre el mismo modelo base para medir la relacion entre bits por peso y calidad.

## Benchmarks y rendimiento

Resultados medidos por el autor con dgpp (fase de calidad) sobre seis DGX Sparks, una unica ejecucion:

| Tarea | Este pack (6 nodos) | Pack 3,08 bpw (4 nodos, fila publicada de dgpp) |
|---|---:|---:|
| HumanEval | 153 / 164 | 152 / 164 |
| GSM8K | 296 / 300 | 295 / 300 |
| Extraccion de JSON | 100 / 100 | 100 / 100 |

Metricas de cuantizacion frente a BF16 sobre las filas de calibracion (196.512 tokens evaluados):

| Metrica | Valor |
|---|---:|
| KL respecto a BF16 (nats por token) | 0,0481 (mediana 0,0019) |
| Prediccion top coincide con BF16 | 95,22 % |
| Perplexity BF16 / este pack | 5,3129 / 5,3222 |
| Error de estado oculto tras la ultima capa (mediana) | 7,8 % |
| Error de pesos de la cabeza de salida | 0,0217 |

El autor advierte que estas cifras son sobre texto de calibracion, lo que favorece a cualquier pack EXL3, y que la comparacion held-out del pack de 3,25 bpw (chat, tool calls, codigo, escritura tecnica y prosa frente a MXFP4 de Amazon) no se ha ejecutado para este pack. Las tareas de HumanEval y GSM8K son demasiado faciles para separar este pack de los mas pequenos, y un punto de diferencia esta dentro del ruido de una sola ejecucion.

## Requisitos de hardware

- VRAM/memoria estimada: 532,7 GB de pesos, dimensionado para seis maquinas con 128 GB de memoria unificada cada una (seis DGX Spark). No cabe en cuatro nodos.
- GPU recomendadas: seis DGX Spark (memoria unificada); el autor indica que el pack no encaja en cuatro.
- Construccion del pack: se realizo sobre una unica RTX 5090 de 32 GB, moviendo expertos, flujo de calibracion y entradas MoE entre RAM del sistema y GPU por piezas.
- Cabe en GPU consumer: no para inferencia completa; solo la construccion cupo en una RTX 5090.
- Opciones de despliegue: dgpp (rama master posterior al 12 de diciembre de 2026) para servicio multi-nodo; dgpp 0.4.0 y anteriores solo soportan uno, dos o cuatro nodos. exllamav3 no tiene la arquitectura Ergo y `transformers` no lee EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Bits por peso | Nodos requeridos | HumanEval | GSM8K | Licencia |
|---|---|---:|---:|---:|---|
| Ergo-EXL3-3.79bpw (este) | 3,7885 | 6 | 153/164 | 296/300 | Amazon Ergo Open-Weights |
| HawkBearPig/Ergo-EXL3-3.25bpw | 3,25 | 4 | no disponible | no disponible | Amazon Ergo Open-Weights |
| Pack 3,08 bpw citado por dgpp | 3,08 | 4 | 152/164 | 295/300 | no disponible |

El pack de 3,25 bpw comparte layout y metodo con este; su model card publica una comparacion held-out frente a MXFP4 de Amazon que no se ha replicado aqui. La fila de 3,08 bpw procede de la documentacion de dgpp y se ejecuto sobre cuatro nodos.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara cobertura multilingue.
- Las metricas de cuantizacion se midieron sobre texto de calibracion, lo que sobreestima la calidad frente a datos held-out.
- La comparacion held-out (chat, tool calls, codigo, escritura tecnica y prosa) no se ha ejecutado para este pack.
- El conjunto de calibracion es de 96 filas frente a las 720 del pack de 3,25 bpw; el propio autor estima que los expertos seran algo mas ruidosos por bit que en una construccion de 720 filas.
- Requiere infraestructura especifica: seis nodos con 128 GB de memoria unificada y dgpp en rama master posterior al 12 de diciembre de 2026. No funciona con exllamav3 ni con `transformers`.
- La licencia Amazon Ergo Open-Weights License impone condiciones especificas de uso; es necesario revisar LICENSE.md antes de cualquier despliegue comercial.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- Los resultados de HumanEval y GSM8K corresponden a una sola ejecucion y estan dentro del ruido estadistico; diez respuestas de HumanEval y dos de GSM8K se truncaron en el limite de longitud y cuentan como fallos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jerrith2/Ergo-EXL3-3.79bpw
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Pack de referencia de 3,25 bpw: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Runtime exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta de servicio dgpp: https://github.com/HawkBearPig/dgpp
