# AutoDataBench/Retrieval-resources

## Resumen

AutoDataBench/Retrieval-resources no es un modelo entrenado de forma independiente, sino un paquete de recursos publicado por el proyecto AutoDataBench para reproducir la tarea de recuperacion (retrieval) de su benchmark. El repositorio agrupa tres modelos preexistentes empaquetados localmente junto con un conjunto de datos de entrenamiento de 818.182 filas, con el objetivo de que el agente de datos de AutoDataBench pueda operar sin depender de descargas externas.

El contenido incluye MiniLM-L6-H384-uncased como modelo base fijo de recuperacion, Qwen3-4B-Instruct-2507 como modelo generativo invocable por el agente y Qwen3-Embedding-0.6B como modelo de embeddings invocable. El dataset `train.jsonl` contiene pares de consulta, documento positivo, negativos duros y la etiqueta de subconjunto, lo que permite entrenar y evaluar sistemas de recuperacion densa.

Su relevancia es metodologica: sirve como testbed para investigacion automatizada de datos (auto research) y para reproducir experimentos del paper AutoDataBench (arXiv:2609.40097). No aporta pesos nuevos ni una arquitectura propia; su valor esta en la curacion y empaquetado de recursos bajo un manifiesto de checksums.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de recursos: MiniLM-L6 (transformer encoder), Qwen3-4B-Instruct (decoder transformer) y Qwen3-Embedding-0.6B (encoder de embeddings) |
| Parametros totales | No disponible como modelo unico; componentes: MiniLM-L6 (aprox. 22M), Qwen3-4B-Instruct-2507 (4B), Qwen3-Embedding-0.6B (0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende de cada componente; el contexto de Qwen3-4B-Instruct-2507 no se detalla aqui) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors sin cuantizacion declarada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el repo; los componentes conservan sus licencias upstream (consultar model cards de origen) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia. Empaqueta tres componentes: MiniLM-L6-H384-uncased, un encoder transformer de 6 capas y dimension oculta 384 usado como base fija de recuperacion; Qwen3-4B-Instruct-2507, un modelo decoder de 4B parametros orientado a generacion e instrucciones, invocable por el agente; y Qwen3-Embedding-0.6B, un encoder de embeddings de 0,6B parametros tambien invocable.

El dato de entrenamiento es `data/retrieval_v1/train.jsonl`, con 818.182 filas. Cada fila incluye `query`, `positive_doc`, `hard_negative_docs` y `subset`, una estructura tipica para entrenamiento con negativos duros en recuperacion densa. No se especifican en la informacion disponible el numero de tokens, la composicion del corpus ni si hubo RLHF o DPO; esos detalles pertenecen a los modelos upstream. La innovacion del paquete es la reproducibilidad: `MANIFEST.sha256` verifica cada archivo distribuido y las evaluaciones fijas y OOD usan datasets estandar de MTEB descargados por la propia libreria.

## Capacidades

- Recuperacion densa de documentos mediante embeddings (Qwen3-Embedding-0.6B y MiniLM-L6 como base fija).
- Generacion de texto e instrucciones con Qwen3-4B-Instruct-2507.
- Entrenamiento y evaluacion de recuperadores con negativos duros a partir de 818.182 ejemplos.
- Integracion con el framework AutoDataBench mediante servidores de modelos locales.
- Evaluacion en suites estandar de MTEB (tareas fijas y out-of-distribution).
- Verificacion de integridad de archivos mediante checksums SHA-256.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento extendido para este paquete.

## Casos de uso

- Reproduccion de experimentos de AutoDataBench: descargar el bundle con `snapshot_download`, enlazar `data/` y `models/` en el repositorio y ejecutar la configuracion por defecto apuntando los servidores de modelos a los directorios locales.
- Evaluacion de recuperadores densos: usar `train.jsonl` para entrenar un modelo de embeddings con pares query-positive y negativos duros, y validar en las suites de MTEB referenciadas por la configuracion de la tarea.
- Investigacion en auto research: emplear el agente de datos con Qwen3-4B-Instruct-2507 para que seleccione, transforme o aumente datos de entrenamiento de recuperacion de forma automatizada.
- Benchmarking de pipelines de retrieval: comparar MiniLM-L6 como linea base fija frente a Qwen3-Embedding-0.6B como recuperador invocable bajo el mismo conjunto de evaluacion.
- Entornos aislados o sin conectividad: al empaquetar los modelos localmente, permite ejecutar experimentos en clusters sin acceso a Hugging Face Hub.
- Auditoria de integridad de datasets: verificar la consistencia de los recursos descargados con `MANIFEST.sha256` antes de usarlos en produccion o publicacion.
- Estudio de seleccion de negativos duros: analizar el impacto de `hard_negative_docs` en la calidad del entrenamiento comparando subconjuntos etiquetados en `subset`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio remite a las suites de MTEB y al paper arXiv:2609.40097 para los resultados de la tarea de recuperacion, pero no incluye tablas de metricas propias.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 10,0 GB en total; la inferencia de Qwen3-4B-Instruct-2507 en precision completa requiere aproximadamente 8-9 GB de VRAM, mientras que Qwen3-Embedding-0.6B y MiniLM-L6 son ligeros (por debajo de 2 GB y menos de 0,1 GB respectivamente).
- GPU recomendadas: A100 o H100 para ejecutar los tres componentes simultaneamente con margen; RTX 4090 (24 GB) suficiente para el conjunto completo en FP16.
- GPU de consumo: Qwen3-Embedding-0.6B y MiniLM-L6 caben en cualquier GPU con 4 GB o mas; Qwen3-4B-Instruct-2507 requiere al menos 8-10 GB, por lo que es viable en RTX 3060 12 GB, RTX 4070 o superiores.
- Despliegue: servidores de modelos compatibles con la configuracion de AutoDataBench; para los componentes Qwen se puede usar vLLM o TGI, y para embeddings sentence-transformers o TEI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | AutoDataBench/Retrieval-resources | Qwen/Qwen3-Embedding-0.6B (upstream) | nreimers/MiniLM-L6-H384-uncased (upstream) |
|---|---|---|---|
| Tipo | Paquete de recursos + dataset | Modelo de embeddings | Modelo de embeddings |
| Parametros | 0,6B + 4B + 22M (conjunto) | 0,6B | Aprox. 22M |
| Contexto | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Licencia | No disponible (upstream) | La del modelo original | La del modelo original |
| Uso principal | Reproducir benchmark de retrieval | Embeddings multilingues | Embeddings ligeros en ingles |
| Disponibilidad | Repo con 9 descargas | Ampliamente disponible | Ampliamente disponible |

La comparativa directa no es homogenea porque el repositorio no es un modelo, sino un bundle; los modelos comparables son sus propios componentes upstream.

## Limitaciones y advertencias

- El repositorio no declara licencia propia; cada componente conserva su licencia upstream, por lo que el uso comercial requiere revisar las model cards de Qwen y MiniLM por separado.
- No es un modelo entrenado: no debe evaluarse como un sistema de IA autonomo, sino como un conjunto de recursos y datos.
- El dataset de 818.182 filas puede contener sesgos de dominio o de idioma no documentados; no se especifica su composicion.
- Riesgo de alucinacion inherente a Qwen3-4B-Instruct-2507 cuando se usa como generador en el agente.
- Las evaluaciones dependen de las versiones de MTEB descargadas en tiempo de ejecucion, lo que puede introducir variabilidad entre ejecuciones.
- El tamano de 10,0 GB exige espacio en disco y ancho de banda considerables para la descarga completa.
- No se documentan idiomas soportados ni longitudes de contexto en la informacion disponible, lo que limita la planificacion de produccion.
- El identificador arXiv:2609.40097 y las fechas de creacion (2026) deben verificarse antes de citar en publicaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AutoDataBench/Retrieval-resources
- Repositorio GitHub de AutoDataBench: https://github.com/AutoDataBench/AutoDataBench
- Paper AutoDataBench: https://arxiv.org/abs/2609.40097
- Modelo upstream MiniLM-L6-H384-uncased: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Modelo upstream Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo upstream Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
