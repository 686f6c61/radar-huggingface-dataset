# Morrowmake/Qwen4-35B-A3B-FITQ2-1.75bpw

## Resumen

Qwen4-35B-A3B-FITQ2-1.75bpw es una cuantizacion extrema del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Morrowmake. Se trata de una arquitectura MoE (mixture of experts) de aproximadamente 23.500 millones de parametros totales, segun los metadatos del Hub, comprimida con el formato propietario FITQ 2.0 hasta una media de 1,75 bits por peso (bpw). El objetivo es reducir drasticamente la huella de memoria en GPU: los pesos de texto ocupan 7,83 GB y el total en GPU alcanza 8,75 GB, incluyendo 0,32 GB de vision y 0,61 GB de un drafter MTP.

La relevancia de esta ficha radica en que demuestra una tecnica de cuantizacion mixta por tensor: cada tensor recibe un codigo de precision distinto (desde 0,75 bpw hasta 8,00 bpw) en funcion de su sensibilidad, con tablas exactas en host de 38,15 GB y un tamano total en disco de 46,93 GB. El modelo mantiene el pipeline image-text-to-text del modelo base, por lo que conserva capacidades multimodales de vision, y se distribuye bajo licencia Apache 2.0.

La informacion publicada es escasa: no hay model card extendida, ni datos de entrenamiento, ni benchmarks, ni idiomas declarados. Esta ficha refleja unicamente los datos verificables disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), tag `qwen4_moe` |
| Parametros totales | 23.498.444.424 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 (`2.0-dev`, 16 shards), media 1,75 bpw; codigos por tensor de 0,75 a 8,00 bpw; cuantizacion de activaciones block-128 dinamica `A8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FITQ 2.0, 16 shards) |

Datos adicionales de memoria y tamano:

| Propiedad | Valor |
|---|---|
| Pesos de texto en GPU | 7,83 GB |
| Pesos totales en GPU | 8,75 GB (0,32 GB vision + 0,61 GB MTP drafter) |
| Tablas en host | 38,15 GB (`exact`) |
| Tamano total en disco | 46,93 GB |
| Tamano del repo en Hub | 50,4 GB |
| Compatibilidad TP nativa | TP=1, TP=2, TP=4 |

Distribucion de codigos de cuantizacion por tensor:

| Codigo | Bits/peso | Tensores | Cuota de peso |
|---|---:|---:|---:|
| `fq0p75` | 0,75 | 599 | 3,0% |
| `fq1` | 1,00 | 786 | 3,9% |
| `fq1p25` | 1,25 | 4.099 | 17,5% |
| `fq1p5` | 1,50 | 5.494 | 24,3% |
| `fq1p75` | 1,75 | 4.854 | 21,8% |
| `fq2` | 2,00 | 4.074 | 17,2% |
| `fq2p5` | 2,50 | 554 | 2,2% |
| `fq3` | 3,00 | 36 | 0,5% |
| `fq3p5` | 3,50 | 70 | 1,3% |
| `fq4` | 4,00 | 107 | 2,5% |
| `fq4p5` | 4,50 | 38 | 0,6% |
| `fq5` | 5,00 | 21 | 0,3% |
| `fq5p5` | 5,50 | 2 | 0,0% |
| `fq6` | 6,00 | 645 | 3,7% |
| `plain8` | 8,00 | 162 | 1,0% |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4 con 23.498.444.424 parametros totales segun los metadatos del Hub. El tag `qwen4_moe` confirma la naturaleza de mezcla de expertos, aunque el numero de parametros activos por token no esta publicado en la informacion disponible. El pipeline es image-text-to-text, lo que indica que el modelo base incorpora un encoder de vision, y la cuantizacion conserva un bloque de vision de 0,32 GB.

La innovacion tecnica principal de esta publicacion es la cuantizacion FITQ 2.0, generada con la herramienta FITQ del mismo autor (https://github.com/Morrowmake/fitq). Se trata de una cuantizacion mixta por tensor que asigna a cada tensor un nivel de precision entre 0,75 y 8,00 bpw, concentrando la mayor parte del peso en rangos de 1,25 a 2,00 bpw (80,8% del peso total) y reservando 8,00 bpw para 162 tensores criticos (1,0% del peso). Las activaciones se cuantizan dinamicamente en bloques de 128 con formato `A8`. Ademas, el paquete incluye un drafter MTP (multi-token prediction) de 0,61 GB para decodificacion especulativa, y soporta tensor parallelism nativo con TP=1, TP=2 y TP=4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. Tampoco hay detalles sobre la innovacion de atencion o el esquema de expertos del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Capacidades multimodales: el pipeline image-text-to-text y el bloque de vision de 0,32 GB indican soporte de entrada de imagenes junto con texto.
- Decodificacion especulativa: incluye un drafter MTP de 0,61 GB para acelerar la generacion.
- Tensor parallelism: compatible con TP=1, TP=2 y TP=4 para despliegue distribuido.
- Cuantizacion de activaciones: `A8` dinamica en bloques de 128, que reduce el ancho de banda de memoria durante la inferencia.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue multimodal en GPU de gama alta con memoria limitada: con 8,75 GB de pesos en GPU, el modelo cabe en una unica GPU de 24 GB (por ejemplo, RTX 4090 o L40S) dejando espacio para la cache KV y las activaciones, lo que permite servir un modelo MoE multimodal de 23.500 millones de parametros en un nodo unico.
- Inferencia de bajo coste en entornos con CPU y GPU: las tablas exactas en host (38,15 GB) permiten mantener los pesos comprimidos en RAM del sistema y descargar a GPU solo los tensores necesarios, util en servidores con menos VRAM que RAM.
- Servicio de vision-language en produccion: el pipeline image-text-to-text permite tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados y respuesta a preguntas visuales, con la ventaja de un footprint de 8,75 GB en GPU.
- Aceleracion de generacion con decodificacion especulativa: el drafter MTP incluido permite reducir la latencia de generacion en escenarios de respuesta larga, como resumenes o generacion de codigo, siempre que el runtime soporte MTP.
- Despliegue distribuido con tensor parallelism: la compatibilidad nativa con TP=2 y TP=4 permite repartir el modelo entre varias GPU para aumentar el throughput en servicios con muchas peticiones concurrentes.
- Evaluacion de tecnicas de cuantizacion extrema: este checkpoint es un caso de estudio para investigadores que comparan FITQ 2.0 a 1,75 bpw frente a otras tecnicas (GPTQ, AWQ, GGUF) en modelos MoE, midiendo la perdida de calidad frente al modelo base.
- Prototipado en estaciones de trabajo con una sola GPU: investigadores que necesitan probar un MoE multimodal de 23.500 millones de parametros sin acceso a clusters multi-GPU pueden cargar el modelo con TP=1 en una GPU de 16-24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de tareas multimodales, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,75 GB de pesos en GPU (7,83 GB de texto + 0,32 GB de vision + 0,61 GB de drafter MTP), mas la cache KV y las activaciones, que dependen de la longitud de contexto (no disponible). En la practica, se recomienda un minimo de 16 GB de VRAM para contexto moderado y 24 GB para contexto largo.
- RAM del host: 38,15 GB de tablas exactas, por lo que se recomienda al menos 48 GB de RAM del sistema si se usan las tablas en host.
- Almacenamiento: 46,93 GB en disco (50,4 GB de repositorio en el Hub).
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) y RTX A6000 (48 GB). Cabe en GPU de consumo de 24 GB con TP=1.
- Opciones de despliegue: no se especifican en la model card. El formato FITQ 2.0 requiere la herramienta FITQ (https://github.com/Morrowmake/fitq) para verificar la integridad (`fitq verify .`). No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La presencia del drafter MTP sugiere que el autor espera acelerar la decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de este checkpoint cuantizado, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-1.75bpw (este) | 23.498.444.424 | no disponible | FITQ 2.0, 1,75 bpw medio | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 23.498.444.424 | no disponible | sin cuantizar (bf16/fp16) | apache-2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen4-35B-A3B (GPTQ, AWQ, GGUF) | 23.498.444.424 | no disponible | 4-8 bpw tipico | apache-2.0 | no disponible en la informacion proporcionada |

No se han identificado en la informacion proporcionada modelos comparables de otros autores con el mismo tamano y tarea.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion extrema: una media de 1,75 bpw es muy agresiva; aunque la cuantizacion es mixta por tensor, se espera perdida de calidad frente al modelo base, especialmente en tareas de razonamiento y generacion de codigo. No hay benchmarks que cuantifiquen esta perdida.
- Dependencia de la herramienta FITQ: el formato FITQ 2.0 (`2.0-dev`) es propietario y requiere la herramienta del autor para verificar y presumiblemente cargar los pesos. No hay confirmacion de soporte en runtimes estandar como vLLM, llama.cpp, Ollama o TGI.
- Formato en desarrollo: la etiqueta `2.0-dev` indica que el formato no es estable; futuras versiones podrian romper la compatibilidad.
- Tablas exactas en host: 38,15 GB de tablas en RAM del sistema implican un requisito de memoria host considerable y posible latencia adicional si los tensores se transfieren dinamicamente a GPU.
- Sesgos conocidos: no disponible. No hay informacion sobre sesgos del modelo base ni del proceso de cuantizacion.
- Riesgo de alucinacion: no disponible; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto e idioma: no disponible; no se declaran idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado para confirmar que su licencia es compatible.
- Madurez del checkpoint: 0 descargas y 0 likes en el Hub, creado y actualizado el 23 de diciembre de 2026; no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Parametros activos desconocidos: al ser un MoE, el coste computacional real por token depende de los parametros activos, que no se publican.

## Enlaces

- Hugging Face: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-1.75bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de la herramienta FITQ: https://github.com/Morrowmake/fitq
