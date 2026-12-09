# AutoDataBench/Function-Calling-resources

## Resumen

AutoDataBench/Function-Calling-resources no es un modelo de lenguaje en sentido estricto, sino un paquete de recursos publicados para reproducir la tarea de function calling del benchmark AutoDataBench, un testbed centrado en datos para acelerar la investigacion automatica. El repositorio lo mantiene el equipo AutoDataBench y contiene tres conjuntos de datos en formato JSONL (un pool de entrenamiento con ruido, un conjunto de evaluacion in-domain y un conjunto out-of-domain derivado del Berkeley Function Calling Leaderboard) junto con los pesos de tres modelos auxiliares de Qwen que actuan como base fija, generador invocable por agente y modelo de embeddings.

El paquete ocupa 12,4 GB, de los cuales la mayor parte corresponde a los pesos en safetensors de los modelos Qwen2-1.5B-Instruct, Qwen3-4B-Instruct-2507 y Qwen3-Embedding-0.6B. Los datos suman 45.473 ejemplos: 40.001 filas del pool ruidoso, 2.000 del test in-domain y 3.472 del guard OOD basado en BFCL v3.

Es relevante ahora porque proporciona un entorno reproducible y aislado para investigar la seleccion y limpieza de datos para function calling, un problema donde la calidad del dataset condiciona directamente la fiabilidad de los agentes. La licencia del repositorio no esta declarada de forma explicita; cada componente conserva la licencia de su origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica al repositorio; los pesos incluidos son transformers de Qwen2 (1.5B) y Qwen3 (4B y 0.6B) |
| Parametros totales | 1,5B (Qwen2-1.5B-Instruct), 4B (Qwen3-4B-Instruct-2507), 0,6B (Qwen3-Embedding-0.6B) |
| Parametros activos | No disponible (no se indica que ninguno sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No declarada para el repositorio; los componentes conservan sus licencias upstream |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: distribuye pesos ya entrenados por Alibaba Qwen y los fija como componentes del pipeline de AutoDataBench. Qwen2-1.5B-Instruct actua como modelo base fijo de function calling, Qwen3-4B-Instruct-2507 como modelo de generacion invocable por el agente de datos y Qwen3-Embedding-0.6B como modelo de embeddings tambien invocable. La innovacion del recurso esta en el diseno del benchmark, no en la arquitectura de los modelos: un pool de 40.001 ejemplos de function calling de un solo turno con ruido inyectado cuyas etiquetas de ruido no se exponen, un test in-domain de 2.000 ejemplos y un conjunto OOD de 3.472 ejemplos derivado de BFCL v3.

El aislamiento de evaluacion es parte del diseno experimental: `test.jsonl` se marca como ruta privada y ambos ficheros de evaluacion deben mantenerse fuera del espacio de trabajo del agente. El repositorio incluye `MANIFEST.sha256` con sumas de verificacion de todos los ficheros distribuidos. No se documentan en la informacion disponible detalles sobre tokens de entrenamiento, composicion del dataset original de los modelos Qwen ni etapas de RLHF o DPO.

## Capacidades

- Distribucion de un pool de 40.001 ejemplos ruidosos de function calling de un solo turno para experimentos de seleccion y limpieza de datos.
- Evaluacion in-domain con 2.000 ejemplos retenidos.
- Evaluacion out-of-domain con 3.472 ejemplos derivados de BFCL v3, orientada a medir generalizacion del function calling.
- Pesos de Qwen2-1.5B-Instruct como base fija para la tarea de function calling.
- Pesos de Qwen3-4B-Instruct-2507 como generador invocable por el agente de datos.
- Pesos de Qwen3-Embedding-0.6B para recuperacion y representaciones vectoriales dentro del pipeline.
- Descarga reproducible mediante `snapshot_download` de `huggingface_hub` y verificacion por checksums.
- Integracion directa con el repositorio AutoDataBench copiando o enlazando `data/` y `models/` en las rutas por defecto.

## Casos de uso

- Investigacion en seleccion de datos para function calling: usar el pool ruidoso y el test in-domain para medir como distintas estrategias de filtrado afectan a la precision de invocacion de herramientas, sin acceso a las etiquetas de ruido.
- Evaluacion de generalizacion OOD: emplear `bfcl_guard.jsonl` para comprobar si un modelo ajustado sobre el pool mantiene el rendimiento en tareas de function calling fuera de dominio.
- Reproduccion de resultados de AutoDataBench: descargar el bundle completo y enlazarlo en el repositorio del benchmark para replicar el entorno experimental con checksums verificables.
- Construccion de pipelines de agentes con modelos auxiliares: desplegar Qwen3-4B-Instruct-2507 como generador y Qwen3-Embedding-0.6B como recuperador en un servidor local para tareas de sintesis y busqueda de datos.
- Benchmarking interno de modelos de function calling: comparar un modelo propio contra la base fija Qwen2-1.5B-Instruct sobre los mismos 2.000 ejemplos in-domain.
- Docencia y experimentacion con datos ruidosos: estudiar el impacto del ruido en etiquetas de llamadas a funciones usando un pool grande y un conjunto de test controlado.
- Auditoria de aislamiento de evaluacion: verificar que `test.jsonl` y `bfcl_guard.jsonl` permanecen fuera del espacio de trabajo del agente en runtimes personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo mayor del bundle es Qwen3-4B-Instruct-2507; en precision bf16 requiere aproximadamente 8 GB de VRAM solo para pesos, mas memoria para KV cache. Qwen2-1.5B-Instruct en bf16 ocupa unos 3 GB y Qwen3-Embedding-0.6B alrededor de 1,2 GB.
- GPU recomendadas: A100 o H100 para ejecutar los tres modelos simultaneamente con margen; RTX 4090 (24 GB) suficiente para el generador de 4B y el embedding en paralelo.
- Consumer GPU: si, una RTX 3060 de 12 GB o superior puede alojar el modelo de 4B en bf16 o cuantizado; el de 1.5B cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM o TGI para los modelos generativos, llama.cpp u Ollama para cuantizaciones locales, y un servidor de embeddings compatible con la API de sentence-transformers para Qwen3-Embedding.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: 12,4 GB para el bundle completo, incluyendo datos y pesos.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoDataBench/Function-Calling-resources | Bundle de datos y modelos | 12,4 GB | 45.473 ejemplos de function calling y 3 modelos Qwen | No declarada (upstream por componente) | Hugging Face, 32 descargas |
| Berkeley Function Calling Leaderboard (BFCL v3) | Dataset de evaluacion | No disponible | Evaluacion de function calling OOD | No disponible | Hugging Face datasets |
| AutoDataBench (repositorio) | Framework de benchmark | No disponible | Entorno de ejecucion del benchmark | No disponible | GitHub |

## Limitaciones y advertencias

- No es un modelo entrenado: no debe presentarse como un LLM con capacidades propias; su valor esta en los datos y en los pesos auxiliares.
- El pool de 40.001 filas contiene ruido cuyas etiquetas no se exponen, lo que impide una evaluacion supervisada directa del ruido.
- Los ficheros de evaluacion deben mantenerse fuera del espacio de trabajo del agente; exponerlos invalida la reproducibilidad del benchmark.
- La licencia del repositorio no esta declarada; antes de uso comercial o redistribucion hay que consultar las licencias de Qwen2, Qwen3 y BFCL por separado.
- Los modelos Qwen incluidos conservan sus propias limitaciones de sesgo, alucinacion y cobertura idiomatica, no documentadas en esta informacion.
- El conjunto OOD deriva de BFCL v3, por lo que su distribucion puede no cubrir dominios de herramientas muy especificos.
- El repositorio tiene un volumen de descargas bajo (32) y una sola marca de like, lo que sugiere poca validacion externa hasta la fecha.
- No se documentan requisitos de version de Python, dependencias del servidor de generacion ni configuracion de red para los servidores auxiliares.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AutoDataBench/Function-Calling-resources
- Repositorio AutoDataBench en GitHub: https://github.com/AutoDataBench/AutoDataBench
- Paper AutoDataBench (arXiv 2609.40097): https://arxiv.org/abs/2609.40097
- Qwen2-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2-1.5B-Instruct
- Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
