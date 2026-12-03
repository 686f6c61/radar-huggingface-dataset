# Amazon-FMR/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixtura de expertos (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional contenido gracias a su arquitectura dispersa. Su ventana de contexto alcanza 1 millon de tokens, lo que lo situa en la liga de modelos pensados para razonamiento sobre repositorios completos o sesiones agenticas prolongadas.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Su relevancia actual radica en que combina un rendimiento puntero en benchmarks de ingenieria de software con una velocidad de inferencia declarada superior a 400 tokens de salida por segundo en Bedrock, lo que lo hace atractivo para pipelines de codigo automatizado donde la latencia importa.

La ficha que sigue se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (transformers); checkpoints MXFP4, MXFP8 y BF16 |
| Tamano del repositorio (BF16) | 2.215,8 GB (2,22 TB) |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura de mixtura de expertos: 1,1 billones de parametros totales de los que solo 55 mil millones se activan por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta del dataset de entrenamiento; tampoco especifica el volumen de tokens de preentrenamiento ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Estos datos figuran como no disponibles.

La innovacion tecnica mas destacable documentada es la ventana de contexto de 1 millon de tokens combinada con el modo Turbo, que segun el autor alcanza 2.200 tokens de salida por segundo en Bedrock (disponible en vista previa limitada, con precios por anunciar). El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, cuyo informe especifico se anuncia como proximo. Existen checkpoints oficiales en MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y el soporte de SGLang y vLLM esta disponible desde el primer dia.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo y trabajo sobre repositorios, con resultados destacados en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0.
- Flujos agenticos de larga duracion: el benchmark interno Ultra Long Horizon mide tareas sostenidas en el tiempo, para las que el modelo esta explicitamente disenado.
- Razonamiento multi-paso sobre contextos extensos gracias a la ventana de 1M tokens.
- Ejecucion en terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Modo Turbo de alta velocidad (mas de 2.200 tokens de salida por segundo) en vista previa limitada.
- Soporte de despliegue en Bedrock, SGLang y vLLM; inferencia y ajuste fino mediante Transformers con el checkpoint BF16.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Reparacion automatizada de bugs en repositorios: el modelo puede recibir un repositorio completo o una porcion amplia dentro de su contexto de 1M tokens, localizar el fallo y proponer un parche, aprovechando su entrenamiento especifico en tareas SWE (74,2% en DeepSWE).
- Agentes de codigo de larga duracion: para tareas que requieren decenas de pasos (refactorizaciones grandes, migraciones de dependencias), su rendimiento en Ultra Long Horizon (20,5% pass@1) lo hace adecuado frente a modelos que se degradan en horizontes largos.
- Automatizacion de operaciones en terminal: con un 46,2% en Terminal-Bench 4.0, puede integrarse en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Revision de codigo y control de calidad: el benchmark interno Code Quality (32,1 de puntuacion por rubrica) sugiere uso en revisiones automatizadas de pull requests y evaluacion de estilo y correccion.
- Asistencia a desarrolladores en IDE o CLI: con mas de 400 tokens por segundo en Bedrock, la latencia es compatible con autocompletado y sugerencias interactivas en entornos de desarrollo.
- Pipelines de CI/CD con generacion de parches: desplegado via vLLM o SGLang en infraestructura propia, puede generar y validar parches dentro de un flujo de integracion continua, con la ventaja de que los pesos son abiertos y auditables.
- Procesamiento de bases de codigo extensas: analisis de documentacion tecnica, issues y ficheros de configuracion acumulados en un unico contexto de hasta 1M tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se publican para Ergo en la informacion disponible; la tabla comparativa de la model card se corta en el benchmark DeepSWE para el resto de modelos.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 2,22 TB, por lo que la inferencia en BF16 requiere aproximadamente 2,2 TB de memoria agregada. El checkpoint MXFP8 (1,17 TB) reduce el requisito a algo mas de 1,1 TB, y el MXFP4 (626 GB) lo baja a unos 630 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por volumen de memoria, el despliegue requiere nodos multi-GPU de clase H100/H200/B200 o equivalente. No cabe en una GPU de consumo.
- GPU de consumo: no es viable en ninguna GPU consumer individual; ni siquiera el checkpoint MXFP4 (626 GB) cabe en configuraciones de una sola tarjeta.
- Opciones de despliegue: SGLang (receta oficial), vLLM (receta oficial), Transformers (inferencia y ajuste fino con BF16) y Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se publican cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 74,2 DeepSWE; 65,4 FMR-Bench AI SWE | amazon-ergo-open-weight-license | Pesos abiertos (HF) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 FMR-Bench AI SWE; 13,1 Ultra Long Horizon | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 FMR-Bench AI SWE; 9,7 Ultra Long Horizon | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 FMR-Bench AI SWE; 7,5 Ultra Long Horizon | no disponible | no disponible |

En los benchmarks internos de Amazon, Ergo supera a todos los modelos comparados en las tres metricas publicadas (AI SWE, Ultra Long Horizon y Code Quality). Los datos de parametros, contexto y licencia de los competidores no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado ni evaluado.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; es imprescindible revisar el fichero LICENSE.md antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad; en tareas de codigo, los parches generados deben validarse siempre mediante tests.
- Sesgos: no se publica informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Coste de hardware: los requisitos de memoria (desde 626 GB en MXFP4) hacen inviable el despliegue en infraestructura modesta; el uso practico pasa por Bedrock o por clusters multi-GPU.
- Benchmarks internos: FMR-Bench es un benchmark propio de Amazon, por lo que sus resultados deben interpretarse con cautela frente a benchmarks publicos independientes.
- Modo Turbo: disponible solo en vista previa limitada y sin precios anunciados.
- Informe de seguridad: el Ergo Frontier Model Safety Report se anuncia como proximo y no estaba disponible en el momento de redactar esta ficha.
- Datos de entrenamiento: no se especifican volumen de tokens, composicion del dataset ni fases de alineamiento, lo que dificulta evaluar su comportamiento fuera de los dominios evaluados.

## Enlaces

- Modelo en Hugging Face (BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
