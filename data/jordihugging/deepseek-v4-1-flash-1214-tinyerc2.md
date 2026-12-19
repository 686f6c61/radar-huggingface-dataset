# JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC2

## Resumen

DeepSeek-V4.1-Flash-1214-TinyERC2 es un adaptador LoRA de tipo PEFT publicado por el usuario JordiHugging sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo independiente: se trata de un conjunto de pesos delta de 17,10 millones de parametros activos (aproximadamente el 0,0031 % de los 552B parametros del modelo base) que se aplican sobre las capas tardias 30 a 37 con rango r=32 y escala 2,0, y que se sirve junto al modelo base.

El adaptador se entrena en dos fases: una primera etapa SFT con KL de 240 pasos (heredada de TinyERC1) y una segunda etapa de DPO "Goldilocks" de 80 pasos con pares equilibrados 50/50 centrados en las etiquetas think, orientada a calibrar el razonamiento en tareas de codigo agentico y a reducir la verbosidad sin degradar las respuestas finales. La innovacion principal es que los gradientes de preferencia solo actualizan el contenido dentro de las etiquetas think, mientras que las respuestas posteriores, el codigo y las llamadas a herramientas quedan ancladas al modelo base mediante destilacion KL top-128, de modo que el adaptador no altera el comportamiento de la respuesta final.

Su relevancia practica es que consigue mejoras medibles en tareas de depuracion multiarchivo y en GPQA Diamond con un coste de servicio casi nulo: el adaptador ocupa 0,1 GB y, segun el autor, mantiene alrededor del 99 % de la velocidad nativa de tokens en el servidor spark-ds41f, con aislamiento bit-exacto respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer DeepSeek-V4.1-Flash-1214; capas 30-37, r=32, escala 2,0, 80 tensores |
| Parametros totales | 17,10 M activos en el adaptador (17,39 M equivalentes de control); modelo base de 552B |
| Parametros activos | 17,10 M en el adaptador (no es MoE el adaptador; el modelo base si lo es segun el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors, SHA-256 7ba2fd567fc7762c1901c3928c497668542931a5713c1f4b2b6ed0a77693b1a1) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de una sola pasada aplicado exclusivamente a las capas tardias 30 a 37 del modelo base, con rango r=32 y factor de escala 2,0, lo que suma 80 tensores y 17,10 M de parametros activos. Se inicializa en caliente desde TinyERC1 (SHA-256 799ae05d...) y anade una etapa de DPO de 80 pasos con pares equilibrados 50/50: 80 pares Anti-Spiral, 80 pares Anti-Rush y 80 filas de retencion Teacher-KL del modelo base 1214, con sesgo neto de longitud nulo y una norma de actualizacion ||ΔBA||_F de 0,0386.

La innovacion tecnica clave es la restriccion de los gradientes de preferencia al contenido dentro de las etiquetas think (normalizado por turno en llamadas a herramientas multiturno, con gradiente negativo nulo fuera de las etiquetas think). Las respuestas posteriores a las etiquetas think, el codigo y las llamadas a herramientas se mantienen ancladas al modelo base sin modificar mediante destilacion KL top-128, lo que segun el autor evita perdida de aceptacion en decodificacion especulativa (0 % de perdida en spark-ds41f). El entrenamiento se reproduce con el repositorio JordiPosthumus/ExamReflex, con entrenadores para Apple Silicon (MLX Boundary-20) y Linux CUDA multi-GPU (PyTorch Boundary-30).

## Capacidades

- Razonamiento calibrado en modo think: el adaptador ajusta la deliberacion interna sin modificar las respuestas finales.
- Codigo agentico: depuracion de errores en repositorios multiarchivo y tareas de CLI multiturno.
- Llamadas a herramientas (tool calling): el modelo base las soporta y el adaptador preserva su comportamiento mediante anclaje KL.
- Razonamiento multi-paso y agentes: evaluado en Agentic19 y en un flujo multiturno de CLI con Nous Hermes 16.
- Razonamiento cientifico: evaluado en GPQA Diamond.
- Generacion y resolucion de problemas de codigo competitivo: evaluado en LiveCodeBench v6 Hard-20.
- Fidelidad con contexto (grounded faith): evaluado en GroundedFaith-Hard24 en modo think y directo.
- Multilingue: no disponible; la model card no documenta idiomas.
- Vision y audio: no disponible; no se mencionan capacidades multimodales.

## Casos de uso

- Depuracion agentica de repositorios multiarchivo: el adaptador mejora la tasa de exito en Agentic19 de 16/19 a 17/19 con una reduccion del 27,5 % en tokens medios (de 8.848 a 6.416), lo que lo hace adecuado para pipelines de CI/CD que ejecutan agentes de correccion de bugs con presupuesto de tokens limitado.
- Asistentes de CLI multiturno: en el flujo DSH + Nous Hermes 16 mantiene el 100 % de exito (16/16) reduciendo los tokens medios de 1.358 a 993, util para agentes de terminal que encadenan llamadas a herramientas.
- Razonamiento cientifico de alta precision: en GPQA Diamond sube del 89,65 % del modelo base al 92,42 % (+2,78 pp, p=0,00094, 32 victorias y 10 derrotas en 792 ejecuciones emparejadas), adecuado para asistencia en preguntas de nivel doctorado con verificacion posterior.
- Generacion de codigo en produccion con decodificacion especulativa: al mantener el 0 % de perdida de aceptacion en spark-ds41f, se puede desplegar sobre el modelo base sin degradar el throughput del servidor.
- Evaluacion de fidelidad con contexto: en GroundedFaith-Hard24 mantiene 24/24 en modo think con 289 tokens medios, util para sistemas RAG que necesitan respuestas fundamentadas y concisas.
- Servicio multi-tenant con aislamiento del modelo base: el adaptador permite servir una variante calibrada junto al modelo stock con aislamiento bit-exacto (0-ULP) y un coste de 0,1 GB de disco, adecuado para plataformas que ofrecen varias variantes del mismo modelo base.
- Calibracion de deliberacion sin reentrenar el modelo base: equipos que quieran reducir la verbosidad del razonamiento en modelos DeepSeek pueden aplicar este adaptador en lugar de reentrenar el modelo completo.

## Benchmarks y rendimiento

| Benchmark (effort = 75) | Stock DeepSeek-V4.1-Flash-1214 | TinyERC1 (SFT 240 pasos + KL) | TinyERC2 (+DPO 80 pasos) |
|---|---|---|---|
| Agentic19 multiarchivo (T=0,0) | 16/19 (84,2 %), 8.848 tok medios | 16/19 (84,2 %), 7.085 tok medios | 17/19 (89,5 %), 6.416 tok medios, 0 errores de herramienta |
| DSH + Nous Hermes 16 CLI multiturno (T=0,0) | 16/16 (100 %), 1.358 tok medios | 16/16 (100 %), 1.032 tok medios | 16/16 (100 %), 993 tok medios, 0 errores de herramienta |
| GroundedFaith-Hard24 (think / directo, T=0,0) | 24/24 (302 tok) / 21/24 (48,1 tok) | 24/24 (245 tok) / 21/24 (48,0 tok) | 24/24 (289 tok) / 21/24 (47,9 tok) |
| LiveCodeBench v6 Hard-20 (4 semillas, 80 ejecuciones, T=1,0) | 72/80 (90,0 %), 8.818 tok medios | 68/80 (85,0 %), 8.474 tok medios | 68/80 (85,0 %), 8.311 tok medios, 0 caps |
| GPQA Diamond (4 epocas, 792 ejecuciones emparejadas, T=1,0) | 89,65 % (710/792), 3.852 tok medios / 1.596,5 mediana | 92,05 % (729/792), 3.772 tok medios / 1.705,5 mediana | 92,42 % (732/792), 3.861 tok medios / 1.590,5 mediana (+2,78 pp, p=0,00094, 32W/10L) |

## Requisitos de hardware

- El adaptador ocupa 0,1 GB en disco; los requisitos de VRAM reales los determina el modelo base DeepSeek-V4.1-Flash-1214 (552B parametros), no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el autor menciona despliegue en spark-ds41f y entrenamiento en Apple Silicon con 512 GiB de memoria unificada (MLX) y en Linux CUDA multi-GPU (PyTorch).
- Cabe en GPU consumer: no disponible; el adaptador si cabe, pero el modelo base de 552B no es viable en GPU consumer.
- Opciones de despliegue: servidor christopherowen/spark-ds41f (con descarga y verificacion automatica de sha256 via bin/spark doctor --download) y carga mediante la libreria peft.
- Latencia y throughput: segun el autor, aproximadamente el 99 % de la velocidad nativa de tokens en spark-ds41f, con un delta de 0,9 % a 1,2 % por token y aislamiento bit-exacto (0-ULP) respecto al modelo stock.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (stock) | Modelo base | 552B | no disponible | GPQA 89,65 %, Agentic19 16/19 | no disponible |
| TinyERC1 | Adaptador LoRA | 17,10 M activos | no disponible | GPQA 92,05 %, Agentic19 16/19 | MIT |
| TinyERC2 | Adaptador LoRA | 17,10 M activos | no disponible | GPQA 92,42 %, Agentic19 17/19 | MIT |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere cargar el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, por lo que los requisitos de hardware y la licencia efectiva dependen tambien de dicho modelo base, cuya licencia no se detalla.
- En LiveCodeBench v6 Hard-20 el adaptador obtiene 68/80 (85,0 %), por debajo del modelo base (72/80, 90,0 %), por lo que puede degradar tareas de codigo competitivo con muestreo T=1,0.
- La evaluacion se realiza con effort = 75 y en conjuntos de tamano reducido (Agentic19, GroundedFaith-Hard24, LiveCodeBench Hard-20), por lo que la generalizacion fuera de esos dominios no esta documentada.
- Los gradientes estan restringidos a las etiquetas think; efectos sobre modos de respuesta directa no estan caracterizados mas alla de GroundedFaith-Hard24.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del adaptador.
- La licencia MIT se declara para el adaptador; el uso comercial del conjunto modelo base + adaptador debe verificarse con la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 19 de diciembre de 2026, por lo que la validacion comunitaria es inexistente.
- El autor reporta resultados de evaluacion propios; no se ha verificado de forma independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador previo TinyERC1: https://huggingface.co/JordiHugging/DeepSeek-V4.1-Flash-1214-TinyERC1
- Repositorio de entrenamiento y reproduccion: https://github.com/JordiPosthumus/ExamReflex
- Servidor de despliegue spark-ds41f: https://github.com/christopherowen/spark-ds41f
