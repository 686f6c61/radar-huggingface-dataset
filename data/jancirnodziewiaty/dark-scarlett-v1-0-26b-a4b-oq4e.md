# jancirnodziewiaty/Dark-Scarlett-v1.0-26B-A4B-oQ4e

## Resumen

Dark-Scarlett-v1.0-26B-A4B-oQ4e es una cuantizacion mixta de precision del modelo base ReadyArt/Dark-Scarlett-v1.0-26B-A4B, publicada por el usuario jancirnodziewiaty. El resultado es un checkpoint de 25.805.936.206 parametros logicos almacenado en formato MLX con un promedio efectivo de 4,899 bits por peso, lo que reduce el peso en disco a 15,8 GB frente a los aproximadamente 51,6 GB que ocuparia el modelo en BF16. La cuantizacion se ha realizado con oMLX v0.7.1rc1, herramienta del proyecto oQ de jundot, que aplica precision mixta por capas en lugar de un esquema uniforme de 4 bits.

El modelo base pertenece a la familia Gemma 4 segun los tags de Hugging Face y presenta una arquitectura de mezcla de expertos con 26B de parametros totales y 4B activos (sufijo A4B). Incluye un componente de vision de 0,570B de parametros, por lo que es un modelo multimodal. La relevancia de esta publicacion concreta es practica: permite ejecutar un modelo MoE multimodal de 26B en hardware Apple Silicon con un consumo de memoria en torno a 15-16 GB, algo inviable con el checkpoint original en BF16.

La ficha se centra en la version cuantizada. Los detalles de entrenamiento, dataset, licencia y evaluacion del modelo base no estan disponibles en la informacion proporcionada y se marcan como tales. El modelo acumula 73 descargas y ninguna valoracion en el momento de la consulta, y fue re-cuantizado el 2026-10-19, por lo que conviene descargar la version actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia Gemma 4, con torre de vision |
| Parametros totales | 25.805.936.206 (25,806B) |
| Parametros activos | 4B (deducido del sufijo A4B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 4-bit (93,402% de los pesos), affine 5-bit (0,988%), affine 6-bit (0,205%), affine 8-bit (3,154%), BF16 (2,252%); grupo 64; promedio 4,899 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx); repo de 15,8 GB |
| Desglose de almacenamiento | Lenguaje: 25,236B (14,664 GB); Vision: 0,570B (1,139 GB) |
| Fecha de publicacion | 2026-09-20 (actualizado 2026-10-19) |
| Modelo base | ReadyArt/Dark-Scarlett-v1.0-26B-A4B |

## Arquitectura y entrenamiento

La informacion disponible solo describe la cuantizacion, no el entrenamiento del modelo base. El checkpoint es un transformer con mezcla de expertos de la familia Gemma 4, con 25,806B de parametros logicos totales y una torre de vision de 0,570B que procesa imagenes de forma integrada en el mismo checkpoint. El sufijo A4B del nombre indica 4B de parametros activos por token, aunque la model card no lo confirma explicitamente; el reparto entre capas densas y capas MoE, el numero de expertos y el ratio de activacion no estan disponibles.

El proceso de cuantizacion es la innovacion tecnica documentada. oQ asigna precision de forma no uniforme: el 93,4% de los pesos queda en affine 4-bit con grupo 64 (4,50 bits efectivos), mientras que un 3,154% se preserva en 8 bits (0,805 GiB) y un 2,252% se mantiene en BF16 (1,082 GiB). Este reparto selectivo busca proteger las capas mas sensibles a la cuantizacion agresiva, tipicamente las primeras y ultimas capas y los modulos de atencion, a costa de un pequeno incremento del tamano total. El resultado es un promedio de 4,899 bits/peso y 14,718 GiB de almacenamiento, con la torre de vision ocupando 1,061 GiB.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 26B con 4B activos, lo que reduce el coste de inferencia por token respecto a un modelo denso del mismo tamano.
- Procesamiento de vision: la torre de 0,570B permite entrada de imagenes junto con texto, aunque la model card no detalla resolucion ni tareas soportadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento explicito (etiquetas think): no documentado.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de pesos cuantizados de 4 a 8 bits en el mismo checkpoint.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 14,7 GiB cabe en equipos con 24 GB o 32 GB de memoria unificada, lo que permite ejecutar un MoE de 26B en un portatil Apple Silicon sin GPU dedicada.
- Prototipado de asistentes multimodales en local: la torre de vision integrada permite experimentar con tareas de imagen y texto sin depender de APIs externas ni enviar datos a terceros.
- Evaluacion de tecnicas de cuantizacion: el reparto documentado de bits por capa lo convierte en una referencia util para medir la degradacion de calidad de oQ frente al modelo base en BF16.
- Desarrollo de aplicaciones MLX: sirve como modelo de pruebas para pipelines en mlx-lm y mlx-vlm, incluyendo la carga de pesos mixtos y la gestion de memoria en hardware Apple.
- Procesamiento por lotes en estaciones de trabajo Mac: con 15,8 GB en disco y un consumo de memoria moderado, es viable para tareas de generacion y clasificacion de documentos o imagenes en local.
- Investigacion sobre modelos MoE de escala media: permite estudiar el comportamiento de un modelo con 4B activos y vision sin acceso a clústeres de GPU, aunque la falta de datos de entrenamiento limita la interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano de almacenamiento, sin metricas de calidad (perplejidad, MMLU, HumanEval, GSM8K u otras) ni comparacion con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 15-16 GB para cargar el checkpoint en MLX; con overhead de contexto y activaciones, se recomienda un minimo de 24 GB y, para contextos largos, 32 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M2 Pro, M3 Pro, M4 Pro y variantes Max). No es compatible de forma nativa con CUDA, ya que los pesos estan en formato MLX; en GPU NVIDIA o AMD requeriria conversion previa a otro formato.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; en tarjetas graficas dedicadas de 16 GB o mas seria necesario reconvertir los pesos.
- Opciones de despliegue: mlx-lm y mlx-vlm (libreria declarada: mlx). vLLM, llama.cpp, Ollama y TGI no soportan directamente pesos MLX y requeririan conversion.
- Latencia y throughput: no disponibles. Al ser un MoE con 4B activos, el coste por token es inferior al de un denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-oQ4e | 25,806B totales, 4B activos | no disponible | oQ mixta, 4,899 bits/peso | MLX safetensors | no disponible | Hugging Face, 73 descargas |
| ReadyArt/Dark-Scarlett-v1.0-26B-A4B (base) | 25,806B totales, 4B activos | no disponible | BF16 | safetensors | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma familia o tamano en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,899 bits/peso promedio puede degradar la calidad frente al modelo base en BF16; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- La model card no especifica licencia, idiomas ni restricciones de uso comercial; antes de un despliegue en produccion hay que verificar la licencia del modelo base ReadyArt/Dark-Scarlett-v1.0-26B-A4B.
- Los pesos estan en formato MLX y dependen de la libreria mlx; no son directamente utilizables en ecosistemas CUDA, vLLM o llama.cpp sin conversion y posible perdida de la precision mixta.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint ni para el modelo base.
- El modelo base es una creacion de terceros (ReadyArt) y esta cuantizado por un autor distinto (jancirnodziewiaty); no hay garantias de soporte, mantenimiento ni validacion por parte del autor original.
- La fecha de actualizacion (2026-10-19) indica una re-cuantizacion con oMLX v0.7.1rc1; las copias anteriores pueden tener un reparto de bits distinto, por lo que conviene verificar el hash al descargar.
- El repositorio tiene 73 descargas y ninguna valoracion, lo que supone poca validacion comunitaria sobre su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jancirnodziewiaty/Dark-Scarlett-v1.0-26B-A4B-oQ4e
- Modelo base: https://huggingface.co/ReadyArt/Dark-Scarlett-v1.0-26B-A4B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Libreria MLX: https://github.com/ml-explore/mlx
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
