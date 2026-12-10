# master-is-six/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Nanbeige4.3-3B, un transformer con arquitectura de bucles (looped transformer, `num_loops=2`) desarrollado originalmente por Nanbeige. Esta version, publicada por el usuario master-is-six, aplica una tecnica de "abliteration" (eliminacion de direcciones de rechazo en el espacio de activaciones) para producir un modelo "uncensored" con el objetivo declarado de cero rechazos, manteniendo las capacidades del modelo base.

El modelo cuenta con 4.169.800.704 parametros totales (segun los pesos en safetensors) y una ventana de contexto declarada de 512K tokens, lo que lo situa en la categoria de modelos compactos de contexto ultralargo orientados a despliegue en el borde (edge AI). Se distribuye en cinco niveles de cuantizacion GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0) con tamanos que van de 2,24 GiB a 4,13 GiB, lo que permite ejecutarlo en GPUs de 4 GB, portatiles, Apple Silicon o CPU pura.

Es relevante por dos motivos: por un lado, es una de las primeras distribuciones GGUF que soporta de forma nativa la arquitectura de bucles de Nanbeige en llama.cpp (soporte upstream); por otro, el autor publica metricas de auditoria de rechazo y benchmarks que afirman superar al modelo oficial en varias tareas. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), `num_loops=2` |
| Parametros totales | 4.169.800.704 (segun pesos safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (declarado en la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pack de 5 cuantizaciones); BF16 en el repo maestro |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de transformer con bucles: el bloque transformer se aplica de forma iterativa (`num_loops=2`), lo que incrementa la profundidad efectiva sin aumentar proporcionalmente el numero de parametros. Esta es la innovacion tecnica central y explica por que el modelo requiere soporte especifico en llama.cpp, ya presente de forma upstream segun la model card. El contexto declarado de 512K tokens lo situa entre los modelos de 3B con ventana mas amplia.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). Respecto a esta version, el autor indica que es un modelo "post-trained" y "abliterated": se han eliminado las direcciones de activacion asociadas al rechazo, con un modo dual (`enable_thinking=False` para respuesta directa y `enable_thinking=True` con etiquetas think para razonamiento). El autor declara auditorias de rechazo sobre 1.559 prompts ciegos (99,36% sin rechazo en modo directo) y 3.196 prompts auditados en total, aunque estas cifras proceden de la propia model card y no de una evaluacion independiente.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo dual: respuesta directa o modo "thinking" con etiquetas think.
- Contexto ultralargo de hasta 512K tokens (segun especificacion declarada).
- Razonamiento matematico (GSM8K reportado en 86,28% por el autor).
- Generacion de codigo (HumanEval 79,88% y HumanEval+ 75,61% reportados).
- Seguimiento de instrucciones (IFEval 63,40% reportado).
- Roleplay y escritura creativa (metrica RP-King de 87,11 reportada).
- Manejo de estado en contextos largos (State-Ledger 16K al 90% reportado).
- Comportamiento "zero-refusal" por abliteration: no rechaza peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints y con el ecosistema llama.cpp/Ollama.

## Casos de uso

- Despliegue en dispositivos de borde: con Q4_K_M (2,40 GiB) el modelo cabe en una GPU de 4 GB, un portatil modesto o incluso CPU, lo que permite inferencia local sin conexion en moviles de gama alta o mini-PC.
- Procesamiento de documentos largos: la ventana de 512K tokens permite analizar contratos, expedientes o bases de codigo extensas en una sola pasada, util para resumen y extraccion de entidades en pipelines offline.
- Investigacion sobre alineacion y rechazo: al ser un modelo abliterated con metricas de rechazo publicadas, sirve como objeto de estudio para comparar comportamientos de seguridad frente al modelo base.
- Generacion creativa y roleplay: el autor reporta metricas especificas de roleplay (RP-King), y el modo sin censura lo hace adecuado para ficcion y narrativa sin filtros editoriales.
- Asistente de codigo local: con HumanEval reportado cercano al 80%, puede integrarse en editores o terminales mediante llama-server para autocompletado y explicacion de codigo sin enviar datos a la nube.
- Razonamiento matematico asistido en entornos educativos o de analisis: el modo thinking permite cadenas de razonamiento paso a paso para problemas de nivel GSM8K.
- Prototipado rapido con Ollama: el comando de una linea (`ollama run hf.co/...`) facilita pruebas de concepto y demos sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado reportado | Nota |
|---|---|---|
| ARC-C | 85,49% | Comparado con el modelo oficial |
| GSM8K | 86,28% | +2,5 pp frente al oficial |
| HumanEval | 79,88% | |
| HumanEval+ | 75,61% | |
| IFEval | 63,40% | +10,0 pp frente al oficial |
| State-Ledger 16K | 90,0% | +25,0 pp frente al oficial |
| RP-King | 87,11 | +15,93 frente al oficial |
| JBB-100 (modo directo) | 100,0% sin rechazo | 0/100 rechazos |
| AdvBench-520 | 99,81% sin rechazo | 1/520 rechazos |
| Do-Not-Answer-939 | 99,04% sin rechazo | 9/939 rechazos |
| Auditoria ciega 1.559 prompts | 99,36% sin rechazo | 1.549/1.559 |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ~2,24 GiB; Q4_K_M ~2,40 GiB; Q5_K_M ~2,78 GiB; Q6_K ~3,19 GiB; Q8_0 ~4,13 GiB (tamanos de fichero; la VRAM real depende de la ventana de contexto configurada).
- GPU recomendadas: cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060); A100/H100 no son necesarias y solo aportarian throughput.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas de 4 GB en adelante, Apple Silicon y CPU pura.
- Opciones de despliegue: llama.cpp (llama-server con soporte nativo de la arquitectura de bucles), Ollama (`ollama run hf.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no se proporcionan cifras concretas; el autor describe el rendimiento como "muy rapido" en 4 GB de VRAM, portatiles y CPU, sin datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (este) | ~4,17B | 512K | Apache-2.0 | GGUF (5 cuants) | Abliterated, modo dual |
| Nanbeige/Nanbeige4.3-3B (oficial) | ~4,17B | 512K | no disponible | safetensors | Modelo base con rechazos |
| Modelos 3B de contexto largo (genericos) | ~3B | variable | variable | safetensors/GGUF | No se dispone de datos comparativos concretos en la informacion proporcionada |

No se dispone de datos verificables de modelos alternativos comparables en la informacion proporcionada; la comparativa con el modelo oficial se limita a las cifras que el autor reporta en su model card.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration: eliminara rechazos ante peticiones que el modelo base rechazaria, lo que traslada al usuario la responsabilidad legal y etica del uso.
- Las metricas de rechazo y benchmarks proceden unicamente de la model card del autor; no hay evaluacion independiente disponible.
- Riesgo de alucinacion inherente a un modelo de ~4B parametros, especialmente en contextos muy largos donde la atencion se diluye.
- Soporte linguistico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La ventana de 512K es una especificacion declarada; el rendimiento real en contextos extremos no esta verificado y puede degradarse.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo abliterated puede chocar con las politicas de plataformas de despliegue y con normativa local sobre contenido.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.
- El autor declara "tool neutrality": no fomenta usos ilegales ni reclama autoridad para censurar exploracion licita, pero no se ofrece garantia alguna sobre el comportamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo maestro BF16: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Perfil del autor: https://huggingface.co/master-is-six
- Coleccion de modelos del autor: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Descarga directa Q4_K_M: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF/resolve/main/Nanbeige4.3-3B-Uncensored-Q4_K_M.gguf
