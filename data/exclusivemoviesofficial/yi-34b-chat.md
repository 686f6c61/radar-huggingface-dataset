# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen

Yi-34B-Chat es un modelo de lenguaje conversacional de 34.388.917.248 parametros (aproximadamente 34,4 mil millones) desarrollado originalmente por 01.AI y publicado en el repositorio `01-ai/Yi-34B-Chat`. La ficha analizada corresponde a `ExclusiveMoviesOfficial/Yi-34B-Chat`, una republicacion de los pesos originales en la revision `cf02cb50f2a03dead2fe205766a1c5598a90bf80`: segun la propia model card, los 23 archivos comparados por sha256 son identicos byte a byte al repositorio fuente y no se ha realizado ningun entrenamiento, ajuste fino ni evaluacion adicional por parte del republicador.

El modelo resuelve tareas de generacion de texto y conversacion multilingue, con enfasis en el bilinguismo ingles-chino, al haber sido entrenado sobre un corpus multilingue de 3 billones (3T) de tokens. Emplea una arquitectura transformer de tipo decoder-only con atencion por ventanas deslizantes y una longitud de contexto extendida (200.000 tokens en la generacion original de Yi, segun la documentacion del proyecto).

Su relevancia actual es limitada pero practica: es una referencia de la familia Yi para evaluacion de modelos abiertos de escala 34B con licencia permisiva, util como linea base en investigacion, como alternativa autoalojada a modelos propietarios de tamano medio y como punto de partida para ajuste fino. El repositorio de ExclusiveMoviesOfficial suma 262 descargas y 0 likes, y su licencia declarada en los metadatos del Hub (`proprietary-exclusive-movies-ltd`) contradice la licencia `apache-2.0` que la propia model card atribuye al modelo fuente, lo que exige verificacion antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion por ventanas deslizantes (familia Yi); arquitectura concreta detallada en el informe tecnico arXiv:2403.04652 |
| Parametros totales | 34.388.917.248 (aproximadamente 34,4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 200.000 tokens segun la documentacion del proyecto Yi; no se detalla en la informacion proporcionada para esta ficha |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el repositorio incluye pesos safetensors en precision completa) |
| Idiomas soportados | Bilinguismo ingles-chino declarado por el autor original (corpus de 3T tokens multilingue); lista de idiomas por codigo ISO no disponible |
| Licencia | Metadatos del Hub: `proprietary-exclusive-movies-ltd`; model card del fuente: `apache-2.0` (discrepancia por resolver) |
| Formato de pesos | Safetensors (tags: safetensors, llama) |
| Tamano del repositorio | 68,8 GB |
| Pipeline | text-generation |
| Revision del modelo fuente | `01-ai/Yi-34B-Chat` @ `cf02cb50f2a03dead2fe205766a1c5598a90bf80` |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de la familia Yi, con 34,4 mil millones de parametros en precision completa y sin componentes de mezcla de expertos. La model card indica que la serie Yi fue entrenada desde cero por 01.AI sobre un corpus multilingue de 3 billones de tokens, orientada al bilinguismo ingles-chino. El informe tecnico asociado (arXiv:2403.04652) es la fuente indicada para los detalles de arquitectura, composicion de datos y estrategia de entrenamiento; la informacion disponible en esta ficha no desglosa los hiperparametros ni la mezcla exacta del dataset.

Respecto al proceso de alineacion, la informacion proporcionada no especifica si se empleo RLHF, DPO, SFT o una combinacion de ellos para la variante Chat. Tampoco se documentan innovaciones tecnicas concretas adicionales (decodificacion especulativa, atencion lineal, thinking mode) en los datos disponibles. Es importante subrayar que el repositorio `ExclusiveMoviesOfficial/Yi-34B-Chat` no ha realizado entrenamiento ni modificacion alguna: es una copia byte a byte de los pesos de `01-ai/Yi-34B-Chat`, y todas las afirmaciones sobre entrenamiento y evaluacion pertenecen a los autores originales.

## Capacidades

- Generacion de texto conversacional multi-turno, con formato de plantilla de chat (el widget de la model card muestra respuestas directas ante un saludo simple).
- Comprension lectora y razonamiento de sentido comun, competencias declaradas por el autor original para la serie Yi.
- Generacion creativa y continuacion de texto narrativo, ilustrada en el widget de la model card con una continuacion extensa de un relato de fantasia.
- Capacidad bilingue ingles-chino, derivada del entrenamiento sobre un corpus multilingue de 3T tokens.
- Concordancia y clasificacion de texto, tareas propias de un modelo generativo de tipo decoder-only.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente conversacional autoalojado para atencion al cliente: el modelo gestiona dialogos multi-turno con contexto largo gracias a la ventana extendida de la serie Yi, y su despliegue local evita enviar datos de cliente a terceros.
- Generacion asistida de documentacion tecnica: dado su rendimiento declarado en comprension lectora, puede redactar y resumir documentacion a partir de fuentes extensas dentro de la ventana de contexto.
- Linea base de evaluacion en investigacion: al ser una copia verificada byte a byte del modelo original, sirve para reproducir experimentos y comparar variantes de cuantizacion o ajuste fino sin ambiguedad de pesos.
- Ajuste fino especifico de dominio: los pesos en safetensors en precision completa permiten continuar el entrenamiento (por ejemplo, sobre corpus legales o medicos) con librerias estandar compatibles con la etiqueta `llama`.
- Traduccion y procesamiento bilingue ingles-chino: su orientacion bilingue declarada lo hace adecuado para tareas de traduccion, resumen y extraccion de informacion entre ambos idiomas.
- Generacion de texto creativo y narrativa: la continuacion de relatos mostrada en la model card demuestra capacidad de mantener coherencia estilistica en textos largos.
- Prototipado de aplicaciones de chat en entornos con GPU de gran memoria: con 68,8 GB de pesos en precision completa, es viable en nodos de GPU unica de 80 GB para desarrollo e integracion antes de pasar a modelos cuantizados en produccion.

## Benchmarks y rendimiento

La informacion proporcionada cita afirmaciones del autor original (por ejemplo, que Yi-34B-Chat alcanzo el segundo puesto tras GPT-4 Turbo en una evaluacion comparativa), pero no incluye tablas con valores numericos de MMLU, HumanEval, GSM8K u otros benchmarks, ni el detalle metodologico de dichas evaluaciones.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (fp16/bf16): aproximadamente 69 GB solo para pesos, mas margen para activaciones y cache KV; se recomienda un minimo de 80 GB.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB o nodos multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con reparto por tensor paralelismo, sujeto a soporte de la libreria elegida).
- Cabe en GPU de consumo: no en precision completa; si en cuantizaciones de 4 bits (aproximadamente 18-20 GB de pesos), donde cabria en una RTX 4090 de 24 GB, aunque no se especifican formatos de cuantizacion concretos en la informacion disponible.
- Opciones de despliegue: la model card del fuente menciona soporte para llama.cpp, despliegue en Docker y demos web; tambien son habituales vLLM y TGI para pesos safetensors, aunque la informacion proporcionada no detalla compatibilidad version a version.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat (01-ai) | 34,4B | 200.000 tokens (documentacion del proyecto) | apache-2.0 (segun model card del fuente) | Hugging Face, ModelScope, WiseModel | Fuente original del repositorio analizado |
| ExclusiveMoviesOfficial/Yi-34B-Chat | 34,4B | No detallado en esta ficha | proprietary-exclusive-movies-ltd (metadatos) / apache-2.0 (model card) | Hugging Face (262 descargas) | Copia byte a byte del anterior; discrepancia de licencia |
| Alternativas de tamano 30-40B | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Discrepancia de licencia: los metadatos del Hub declaran `proprietary-exclusive-movies-ltd`, mientras que la model card atribuye al modelo fuente la licencia `apache-2.0`. Antes de cualquier uso comercial, hay que resolver esta contradiccion y usar preferentemente el repositorio oficial `01-ai/Yi-34B-Chat` con su licencia original.
- Republicacion no verificada por un tercero independiente: la afirmacion de identidad byte a byte procede de la propia model card del republicador; conviene recalcular los hashes si el uso es critico.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de fidelidad en la informacion disponible; como todo modelo generativo de 34B, puede producir contenido plausible pero incorrecto.
- Sesgos conocidos: no se detallan sesgos especificos en la informacion proporcionada; la composicion del corpus de 3T tokens y el sesgo hacia el chino y el ingles son factores a auditar en casos de uso sensibles.
- Cobertura idiomatica: el bilinguismo declarado es ingles-chino; el rendimiento en castellano u otros idiomas no esta documentado y debe validarse empíricamente.
- Longitud de contexto: la cifra de 200.000 tokens procede de la documentacion general del proyecto, no de esta ficha; no se confirma su soporte efectivo ni la degradacion de calidad en contextos muy largos.
- Sin soporte documentado de tool calling ni de razonamiento agentico; no asumir capacidades que no aparecen en la model card.
- Entorno de ejecucion: el tamano de 68,8 GB en precision completa exige hardware de centro de datos; en produccion sera necesario cuantizar, con la consecuente perdida de calidad no cuantificada en la informacion disponible.
- Fecha de actualizacion del repositorio (2026-12-25) muy posterior a la publicacion original del modelo; no implica mejoras, ya que no hubo modificacion de pesos.

## Enlaces

- Repositorio analizado: https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Repositorio original del modelo: https://huggingface.co/01-ai/Yi-34B-Chat
- Revision fuente citada: https://huggingface.co/01-ai/Yi-34B-Chat/tree/cf02cb50f2a03dead2fe205766a1c5598a90bf80
- Organizacion 01.AI en Hugging Face: https://huggingface.co/01-ai
- Repositorio GitHub del proyecto Yi: https://github.com/01-ai/Yi
- Discusiones en GitHub: https://github.com/01-ai/Yi/discussions
- Informe tecnico Yi (arXiv:2403.04652): https://arxiv.org/abs/2403.04652
- Articulos arXiv referenciados en los tags del modelo: https://arxiv.org/abs/2311.16502 y https://arxiv.org/abs/2401.11944
- ModelScope: https://www.modelscope.cn/organization/01ai/
- WiseModel: https://wisemodel.cn/organization/01.AI
- Web oficial de 01.AI: https://01.ai/
- Discord del proyecto: https://discord.gg/hYUwWddeAu
