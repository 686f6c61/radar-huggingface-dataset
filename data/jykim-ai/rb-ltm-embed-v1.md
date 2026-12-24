# JYKIM-AI/RB-LTM-EMBED-V1

## Resumen

RB-LTM-EMBED-V1 es un encoder de texto denso en ingles desarrollado por JYKIM-AI, especializado en recuperar registros de apoyo a partir de un historial. El modelo recibe una pregunta y cada registro candidato por separado, produce un vector de 4.096 dimensiones por texto y ordena los candidatos por similitud coseno, con la restriccion de que el llamante solo puede buscar en los registros a los que tiene acceso. La practica totalidad de su uso es la recuperacion para memoria a largo plazo (long-term memory) en sistemas conversacionales y agentes.

El checkpoint es un ajuste fino del encoder compartido de consulta y documento de nvidia/Nemotron-3-Embed-8B-BF16, con 7.952.683.008 parametros, de los cuales 536.870.912 corresponden al embedding de tokens. El ajuste se realizo en una sola epoca sobre 79.744 preguntas procedentes de cinco fuentes, con una ventana de entrada de 4.096 tokens y prefijos fijos `query: ` y `passage: `.

Su relevancia es acotada: es un lanzamiento muy reciente (creado el 24 de diciembre de 2026) con 0 descargas y 0 likes, licencia OpenMDW-1.1 y solo ingles. Sirve como base reproducible para pipelines de memoria de largo plazo que necesiten un encoder de 8B con contexto de 4K, pero no dispone de evaluacion publicada mas alla de la fundamentacion del autor en LMEB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Ministral 3 (tag `ministral3`), con atencion bidireccional; encoder denso |
| Parametros totales | 7.952.683.008 (536.870.912 en el embedding de tokens) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (incluyendo el prefijo) |
| Tipos de cuantizacion | no disponible (el repo publica pesos BF16; no se listan cuantizaciones) |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (4 shards; tamano del repo 15,9 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder derivado de un transformer tipo Ministral 3 con atencion bidireccional. En la implementacion de referencia con Transformers 5.27.1 es necesario forzar manualmente `is_causal = False` en todas las capas de autoatencion, ya que las capas de Ministral 3 inicializan su propia bandera causal incluso si la configuracion declara atencion bidireccional. El pipeline de inferencia usa pesos BF16, padding a la izquierda, pooling medio enmascarado por la attention mask en FP32 (incluyendo el prefijo) y normalizacion L2. El modulo de Sentence Transformers 6.3.0 aplica un forward hook que convierte el estado oculto final a FP32 antes del pooling para evitar el redondeo a BF16. Cada texto genera un unico vector de 4.096 dimensiones.

El entrenamiento fue un ajuste fino supervisado (sin RLHF ni DPO) de una epoca sobre el encoder completo. El conjunto de datos comprende 79.744 preguntas de cinco fuentes: FriendsQA (8.689), Molweni (3.773), PersonaMem-v2 (6.091), SQuAD (46.485) e historiales y preguntas sinteticos de memoria v1 (14.706), con 90.745 usos de registros positivos y 315.914 usos de negativos. Para cada registro positivo se calculo una perdida contrastiva frente a un maximo de cuatro negativos minados del mismo historial, promediando las perdidas dentro de cada pregunta y despues entre preguntas. Hiperparametros: instruccion generica de recuperacion de evidencia, limite de 1.024 tokens, maximo de 32 preguntas por lote, temperatura 0,02, AdamW con tasa de aprendizaje maxima 2e-6, pesos maestros en FP32 y schedule coseno que llega a cero en el ultimo de los 2.494 lotes. El primer lote de compilacion de datos no incluyo directamente splits ni juicios de relevancia de LMEB; LMEB se uso solo para comparaciones de investigacion.

## Capacidades

- Generacion de embeddings densos de 4.096 dimensiones para similitud coseno entre preguntas y registros.
- Recuperacion de registros de apoyo desde un historial, con la restriccion de acceso aplicada por el llamante (el modelo no aplica control de acceso).
- Prefijos fijos `query: ` para preguntas y `passage: ` para registros; sin instruccion especifica de tarea.
- Procesamiento de entradas de hasta 4.096 tokens, con pooling medio enmascarado.
- Uso como feature extractor en pipelines de sentence-transformers o transformers.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling por si mismo; su rol en un agente es el de modulo de recuperacion.
- Capacidad multilingue no establecida fuera del ingles.

## Casos de uso

- Memoria a largo plazo de asistentes conversacionales: el encoder embebe la pregunta del usuario con `query: ` y cada turno o resumen del historial con `passage: `, y ordena los turnos por similitud coseno para inyectar los mas relevantes en el prompt del modelo generador; el limite de 4.096 tokens permite incluir turnos largos sin trocear en exceso.
- Agentes con memoria persistente entre sesiones: se re-embeben los documentos con este checkpoint antes de buscar (el autor advierte de que los embeddings previos no son compatibles) y se aislan los historiales por usuario, aplicando los controles de acceso fuera del modelo.
- Sistemas QA sobre conversaciones: el ajuste sobre FriendsQA, Molweni y SQuAD permite recuperar la evidencia concreta de un dialogo o documento antes de que un LLM redacte la respuesta.
- Busqueda semantica de perfil de usuario: los patrones de PersonaMem-v2 (memoria de persona) se usan para recuperar preferencias y datos de perfil relevantes a una consulta dada.
- Construccion de RAG interno con un encoder de 8B cuando se prefiere un modelo propio a una API gestionada, desplegando en vLLM o Sentence Transformers en GPU con BF16.
- Evaluacion de investigacion en recuperacion de memoria: el checkpoint usa la configuracion de LMEB con conjuntos candidatos prescritos y macro-media sobre 22 tareas, lo que permite comparar variantes de prompts y checkpoints anteriores.
- Filtrado de memoria por permisos: al recibir la lista de registros permitidos para el llamante, se calculan los embeddings solo de esos candidatos y se restringe la busqueda, evitando fugas entre usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluacion prevista es LMEB (conjuntos candidatos prescritos y macro-media sobre 22 tareas) y que comparaciones locales previas mostraron un rendimiento mas debil en algunas tareas de recuperacion procedimental, incluida ToolBench, pero no se proporcionan cifras.

## Requisitos de hardware

- VRAM estimada: en BF16, unos 15,9 GB solo para pesos, mas activaciones y memoria de atencion; en la practica se requiere una GPU con 24 GB o mas en BF16 (consecuentemente, la cuantizacion a 8 o 4 bits no esta documentada para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16 con lotes moderados; una RTX 3090/4090 de 24 GB puede servir como minimo con lote pequeno y entradas por debajo del limite de 4.096 tokens.
- No cabe en GPUs de consumo de 8-16 GB en BF16; para esas tarjetas se necesitaria cuantizacion, que no se ha publicado ni verificado para este modelo.
- Opciones de despliegue: Transformers 5.27.1 y Sentence Transformers 6.3.0 segun la implementacion de referencia; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, y el paquete no incluye GGUF.
- Latencia y throughput: no disponible.
- Nota de implementacion: hay que desactivar `is_causal` en cada capa de autoatencion y usar padding a la izquierda con pooling en FP32; de lo contrario, los resultados en lotes sin padding pueden no coincidir con la referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| JYKIM-AI/RB-LTM-EMBED-V1 | 7,95B | 4.096 tokens | OpenMDW-1.1 | en | Fine-tune de Nemotron-3-Embed-8B-BF16, orientado a recuperacion de memoria (LMEB) |
| nvidia/Nemotron-3-Embed-8B-BF16 | 7,95B (metadatos base) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Modelo base del que deriva; encoder compartido de consulta y documento |
| Otras alternativas de embeddings de 8B | no disponible | no disponible | no disponible | no disponible | No hay datos de comparacion en la informacion proporcionada |

Los tag de la ficha (incluido `endpoints_compatible`) y la referencia al base model son los unicos puntos de comparacion; no se dispone de resultados de benchmarks para contrastar ambos checkpoints.

## Limitaciones y advertencias

- Solo ingles: el rendimiento fuera de ingles y por encima del limite de 4.096 tokens no ha sido establecido para este fine-tune.
- No tiene estado persistente de usuario; requiere re-embeber los documentos con este checkpoint antes de buscar. Los embeddings generados con el modelo base u otros checkpoints no son compatibles.
- La seguridad de acceso no la aplica el modelo: hay que mantener los historiales aislados y forzar los controles de acceso en la capa de aplicacion.
- Las puntuaciones de recuperacion no miden la calidad de la respuesta final del sistema.
- El ajuste usa una sola semilla, por lo que la varianza entre ejecuciones no se conoce.
- La mezcla de fine-tuning no incluyo splits ni juicios de relevancia de LMEB directamente, pero el autor no puede descartar solapamiento con el material fuente de los corpus de entrenamiento de la base.
- Comparaciones locales previas indicaron menor rendimiento en tareas de recuperacion procedimental (p. ej., ToolBench).
- El modelo no es un generador: no se debe usar para chat, codigo, razonamiento ni tool calling; solo produce vectores.
- Licencia OpenMDW-1.1: deben revisarse las condiciones, el NOTICE y los avisos de terceros heredados del modelo base antes de un uso comercial.
- Dependencia fragil de implementacion: si no se corrige la bandera causal en las capas de autoatencion (y el pooling no se hace en FP32), los resultados difieren de la referencia.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/JYKIM-AI/RB-LTM-EMBED-V1
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16
- Revision concreta del base model: https://huggingface.co/nvidia/Nemotron-3-Embed-8B-BF16/tree/dd9d06b1852ef836d3dc2fbd2b71a34356912759
- Benchmark LMEB: https://leaderboard.mteb.org/benchmark/LMEB
- Licencia: https://huggingface.co/JYKIM-AI/RB-LTM-EMBED-V1/blob/main/LICENSE (ruta indicada en la model card)
- NOTICE: https://huggingface.co/JYKIM-AI/RB-LTM-EMBED-V1/blob/main/NOTICE (ruta indicada en la model card)
- Avisos de terceros: https://huggingface.co/JYKIM-AI/RB-LTM-EMBED-V1/blob/main/THIRD_PARTY_NOTICES.md (ruta indicada en la model card)
