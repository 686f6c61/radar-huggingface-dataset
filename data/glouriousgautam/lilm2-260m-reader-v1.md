# glouriousgautam/lilm2-260m-reader-v1

## Resumen

LiLM2-260M-Reader v1 es un modelo compacto de 263,75 millones de parametros publicado por el usuario glouriousgautam en Hugging Face el 20 de diciembre de 2026. Se presenta como un lector de contexto largo de arquitectura hibrida sin convoluciones, con 32K de contexto nativo y disenado especificamente para extraccion de evidencias en documentos extensos, resolucion de conflictos entre versiones de un mismo dato y abstención cuando la evidencia no esta presente.

El modelo es la "hermana lectora" de LiLM2-260M-Agent, del que se diferencia por no estar orientado a tool calling ni a JSON de herramientas, sino a lectura en prosa y a copia literal de fragmentos. Su linaje incluye un preentrenamiento de 60B tokens en ingles a 4K de contexto, varias fases de mid-training para extender el contexto hasta 32K y un ajuste supervisado especializado en episodios de extraccion, conflicto, abstención y copia verbatim entre 4K y 32K.

Su relevancia practica reside en el coste: con 260M de parametros cabe en una unica GPU de consumo y ofrece un contexto de 32K, algo poco comun en modelos de este tamano. La contrapartida es una capacidad general limitada, uso exclusivamente en ingles y estado de publicacion como preview de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de atencion (LLLGLLLLGLLLLGLL: 3 capas globales, 13 capas locales, 0 capas Conv1d) |
| Parametros totales | 263,75 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 1,1 GB; no se detalla el formato) |

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de atencion con 16 capas: 3 capas globales con 4 cabezas KV y 13 capas locales con 16 cabezas KV, sin capas de convolucion. Emplea RoPE con escalado de consulta (query-scaled RoPE, c = 0,10) para la extension de contexto. En inferencia, el runner hace prefill en tiles de atencion acotados y genera con cache KV: una cache deslizante de 1.024 tokens para capas locales y cache de prefijo completo para capas globales.

El entrenamiento se organizo en tres etapas documentadas. Primero, un preentrenamiento PT-60B-001 con 60B de tokens en ingles a 4K. Despues, varias fases de mid-training de contexto largo (MT-ROPE-CORRECTED-001, MT-LONGBIND-500M-001, MT-BIND-MASKED-001, MT-BIND-SCALE-001 y MT-BIND-REAL-001) que alcanzaron 32/32 en un benchmark zero-shot de esquema no visto llamado LILM2-BIND-LONG-001, con una deriva de NLL natural de +0,000 a 4K y +0,009 a 32K respecto al modelo base. Finalmente, un SFT especialista (SFT-ARM3-READER-001 y SFT-R1-READER-V2) de aproximadamente 1,9 epocas sobre smol-smoltalk filtrado, oasst1 y 3.600 episodios reales de 4K a 32K (extraccion, conflicto, abstención y copia verbatim), con un 25% de replay natural a 4K.

## Capacidades

- Generacion de texto en prosa en ingles con ventana de 32K tokens.
- Extraccion de evidencias sobre documentos largos, con respuesta citando el fragmento relevante.
- Resolucion de conflictos versionados: distingue valores `initial` frente a `latest` dentro de un mismo documento o entre versiones.
- Abstención cuando la evidencia no esta presente en el contexto, en lugar de responder de forma inventada.
- Copia verbatim de fragmentos del documento, sin reformulacion.
- Orientado a lectura en prosa sin sesgo hacia JSON de herramientas.
- No soporta tool calling ni function calling; el README indica explicitamente usar LiLM2-260M-Agent para ejecucion de herramientas y razonamiento multi-paso latente.
- Capacidades multilingues: no disponibles (solo ingles).

## Casos de uso

- Extraccion de datos en contratos e informes: el modelo recibe un documento de hasta 32K tokens y responde a preguntas del tipo "cual es el ultimo valor revisado de K-104", devolviendo el pasaje exacto. Es adecuado porque la fase de SFT incluyo 3.600 episodios de extraccion real entre 4K y 32K y su evaluacion en shards no vistos reporta extract = 1,0 a 16K y 32K.
- Resolucion de conflictos entre versiones de un documento: ante dos cifras que difieren, el modelo distingue el valor inicial del valor revisado mas reciente (conflict = 1,0 en todos los tramos evaluados: 4K, 16K y 32K).
- Sistemas con abstención obligatoria: en entornos donde responder sin evidencia es peor que no responder (cumplimiento normativo, auditoria), el modelo reporta abstain = 1,0 en 4K y 32K sobre shards no vistos.
- Procesamiento por lotes en hardware modesto: con 263,75M de parametros cabe en una GPU de consumo y puede procesar dossieres en lotes dentro de un pipeline escrito en Python (read.py como referencia de implementacion).
- Preprocesado de corpus para RAG: dado que su ventaja es la lectura, puede actuar como filtro que localice el pasaje relevante y lo copie verbatim antes de pasarlo a un modelo mayor o a un componente de busqueda.
- Revisión de documentacion tecnica: el model card muestra ejemplos de listar puntos de revision de un informe con titulo corto y copia de secciones, util para resúmenes estructurados de especificaciones.
- Entrenamiento y experimentacion sobre arquitecturas hibridas de contexto largo: el linaje documentado (extensión de RoPE con escalado de consulta, cache deslizante por capas) sirve como referencia reproducible para investigadores que quieran validar recetas de extension de contexto en un modelo de 260M.

## Benchmarks y rendimiento

Resultados internos de lectura sobre shards no usados en entrenamiento (train-004 y train-005), segun el model card:

| Longitud | Total | stop_rate | extract | conflict | abstain | copy |
|---|---|---|---|---|---|---|
| 4096 | 8 | 1,0 | null | 1,0 | 1,0 | 1,0 |
| 16384 | 8 | 1,0 | 1,0 | 1,0 | null | 0,0 |
| 32768 | 8 | 1,0 | 1,0 | 1,0 | 1,0 | 0,0 |

Ademas, NLL natural sobre 4 documentos: NLL corto 2,00856, NLL largo 1,92502, delta -0,08354.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el model card; el repositorio ocupa 1,1 GB. Con 263,75M de parametros, los pesos en precision completa rondan los 0,53 GB y en bf16 aproximadamente 0,53 GB; en cuantizacion de 8 bits o 4 bits (no confirmada por el autor) serian inferiores.
- Cabe en GPU de consumo: si, por tamano de parametros; el autor no lista GPUs concretas.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: el model card documenta un runner standalone propio (`read.py`) con prefill en tiles de atencion y cache KV (1.024 tokens para capas locales, prefijo completo para capas globales). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se indica que prompt tokenizado mas `--max-new` debe caber en los 32.768 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiLM2-260M-Reader v1 | 263,75 M | 32K | Lectura y extraccion de evidencias, sin tool calling | no disponible | Hugging Face (41 descargas, 0 likes) |
| LiLM2-260M-Agent | 260 M (segun nombre) | no disponible | Tool calling y razonamiento multi-paso latente | no disponible | misma familia del autor |
| Otras alternativas del mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No dispongo de datos de terceros comparables en la informacion proporcionada; la unica comparativa documentada es la interna con LiLM2-260M-Agent, que el autor describe como hermana del modelo y orientada a ejecucion de herramientas frente al sesgo de lectura en prosa de Reader.

## Limitaciones y advertencias

- Capacidad de 260M: el autor recomienda usar `repetition_penalty=1.15` (valor por defecto en `read.py`) para prosa y codigo generativos, ya que con decodificacion voraz aparecen bucles de repeticion. Los propios ejemplos del model card muestran errores factuales o de formato, como devolver siempre `(255, 0, 0)` o describir un tupla RGB como "un array 2D con 255 colores".
- No esta ajustado para function/tool calling; para eso el autor remite a LiLM2-260M-Agent.
- Exclusivamente en ingles.
- Publicacion de investigacion/preview: el autor advierte de verificar siempre las salidas de alto riesgo contra el documento fuente.
- El benchmark de copia verbatim cae a 0,0 a 16K y 32K (en el tramo de 4K es 1,0), por lo que la fidelidad literal en documentos largos no esta garantizada.
- Estado de la licencia no especificado en la ficha de Hugging Face: no es posible confirmar si se permite uso comercial.
- Sesgos conocidos: no documentados por el autor.
- Adopcion muy baja (41 descargas, 0 likes) y entrenamiento con datasets conversacionales genericos (smol-smoltalk, oasst1): sin validacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glouriousgautam/lilm2-260m-reader-v1
- Dataset de SFT referenciado por el autor en el model card: `glouriousgautam/lilm2-sft-dual-public-v2` (revision `47e13e5c03ae2218b743f3007068375ad8e334ad`); URL no proporcionada, puede construirse como https://huggingface.co/datasets/glouriousgautam/lilm2-sft-dual-public-v2
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada (el runner `read.py` se menciona sin enlace).
