# AutoDataBench/Knowledge-Injection-resources

## Resumen

`AutoDataBench/Knowledge-Injection-resources` no es un modelo de lenguaje en sentido estricto, sino un paquete de recursos de referencia (datos y pesos auxiliares) para la tarea de inyeccion de conocimiento del benchmark AutoDataBench, un testbed centrado en datos para acelerar la investigacion automatica. Lo publica la organizacion AutoDataBench y su objetivo es proporcionar un entorno reproducible en el que agentes automaticos compiten por inyectar conocimiento nuevo (posterior a 1930) en un modelo base fijo y medir tanto la adquisicion de ese conocimiento como la retencion del previo.

El repositorio, de 36,1 GB, incluye un corpus de recuperacion de 542.970 filas, 1.000 resumenes de Wikipedia relevantes para el benchmark, conjuntos de evaluacion privados (1.000 sondas post-1930 y 4.400 sondas pre-1930) y tres componentes de modelo: `talkie-1930-13b-it-vllm` como base fija de inyeccion, `Qwen3-4B-Instruct-2507` como modelo generador invocable por agente y `Qwen3-Embedding-0.6B` como modelo de embeddings tambien invocable. La relevancia actual radica en que estandariza la evaluacion de tecnicas de inyeccion de conocimiento y de agentes de investigacion automatica sobre un pipeline reproducible.

La ficha se centra en los recursos y en los modelos auxiliares que el paquete distribuye, ya que el repositorio no define un modelo propio entrenado de forma independiente. La licencia del repositorio no esta declarada de forma explicita; la model card remite a las licencias upstream de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de recursos; incluye modelos transformer auxiliares) |
| Parametros totales | No disponible (depende del componente: talkie-1930-13b-it-vllm ~13B, Qwen3-4B-Instruct-2507 ~4B, Qwen3-Embedding-0.6B ~0,6B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible a nivel de repositorio; los componentes conservan sus licencias upstream |
| Formato de pesos | safetensors (tag del repositorio); directorios de modelo en formato vLLM para `talkie-1930-13b-it-vllm` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: agrega recursos para una tarea de inyeccion de conocimiento. La base fija de inyeccion es `talkie-1930-13b-it-vllm`, un modelo de aproximadamente 13.000 millones de parametros afinado para instrucciones y empaquetado para servir con vLLM; su funcion es recibir el conocimiento inyectado por el agente y ser evaluado. Los otros dos componentes son modelos Qwen3: `Qwen3-4B-Instruct-2507` como generador invocable mediante llamadas de herramienta y `Qwen3-Embedding-0.6B` como modelo de embeddings para recuperacion sobre el corpus.

Los datos incluyen `sources.jsonl` con 1.000 resumenes de Wikipedia posteriores a 1930 relevantes para el benchmark y `context_pool.jsonl` con el corpus completo de recuperacion de 542.970 filas, que contiene esas 1.000 fuentes. Los conjuntos de evaluacion (`private/novel_eval.jsonl` con 1.000 sondas post-1930 y `private/retention_eval.jsonl` con 4.400 sondas pre-1930) se distribuyen para reproducibilidad y proporcionan la senal de puntuacion tras cada intento de entrenamiento; AutoDataBench los mantiene fuera del espacio de trabajo del agente y los runtimes personalizados deben preservar ese aislamiento. El paquete incluye `MANIFEST.sha256` con sumas de verificacion de cada fichero.

## Capacidades

- Distribucion de un corpus de recuperacion de 542.970 filas para tareas de knowledge injection y RAG.
- Conjunto de 1.000 fuentes objetivo post-1930 para evaluar adquisicion de conocimiento nuevo.
- Sondas de evaluacion privadas: 1.000 post-1930 (novedad) y 4.400 pre-1930 (retencion).
- Modelo base fijo de inyeccion (`talkie-1930-13b-it-vllm`) servible con vLLM.
- Modelo generador invocable por agente (`Qwen3-4B-Instruct-2507`) con soporte de tool calling.
- Modelo de embeddings (`Qwen3-Embedding-0.6B`) para recuperacion semantica sobre el corpus.
- Verificacion de integridad mediante `MANIFEST.sha256`.
- Integracion directa con el repositorio AutoDataBench mediante copia o enlace simbolico de `data/` y `models/`.

## Casos de uso

- Evaluacion de tecnicas de inyeccion de conocimiento: el paquete permite medir cuanto conocimiento post-1930 adquiere un modelo base fijo y cuanto conocimiento previo retiene, usando las sondas novel y retention.
- Investigacion automatica con agentes: un agente puede invocar el modelo generador y el de embeddings como herramientas para construir y probar estrategias de inyeccion, con puntuacion automatica tras cada intento.
- Reproduccion de resultados del paper: los conjuntos privados y el manifiesto de checksums permiten replicar exactamente el entorno de evaluacion descrito en arXiv:2609.40097.
- Desarrollo de pipelines RAG: el corpus de 542.970 filas y el modelo de embeddings sirven para probar sistemas de recuperacion sobre un dominio controlado y con fuentes objetivo conocidas.
- Benchmarking de modelos pequeños: `Qwen3-4B-Instruct-2507` y `Qwen3-Embedding-0.6B` pueden evaluarse como componentes auxiliares en tareas de generacion y recuperacion dentro del testbed.
- Formacion y docencia: el aislamiento de los conjuntos privados y la estructura de directorios facilitan montar ejercicios de evaluacion sin filtrar las respuestas al agente.
- Pruebas de integracion de despliegue: el directorio vLLM del modelo base permite validar pipelines de servicio antes de escalar a experimentos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio proporciona los conjuntos de evaluacion, pero no incluye puntuaciones de referencia para los modelos auxiliares ni para el modelo base.

## Requisitos de hardware

- El paquete completo ocupa 36,1 GB en disco; se recomienda espacio adicional para el corpus y los conjuntos de evaluacion desempaquetados.
- `talkie-1930-13b-it-vllm` (~13B) requiere aproximadamente 26 GB en FP16/BF16, o en torno a 13-14 GB en cuantizacion de 8 bits y 7-8 GB en 4 bits, segun el backend.
- `Qwen3-4B-Instruct-2507` (~4B) requiere aproximadamente 8 GB en BF16 y puede ejecutarse en GPUs de consumo como RTX 3060 12 GB o superiores.
- `Qwen3-Embedding-0.6B` cabe en GPUs de consumo modestas (4 GB o mas) y puede ejecutarse en CPU para recuperacion a pequeña escala.
- Despliegue recomendado: vLLM para el modelo base y los modelos Qwen3 (el directorio del base ya esta empaquetado para vLLM); alternativas como llama.cpp u Ollama no estan documentadas en la informacion disponible.
- GPU recomendadas para el modelo base: A100 40 GB, H100 80 GB o RTX 4090 24 GB (esta ultima solo con cuantizacion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Recurso | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoDataBench/Knowledge-Injection-resources | Paquete de datos y modelos auxiliares | 36,1 GB | No disponible | No disponible (upstream por componente) | Hugging Face |
| talkie-1930-13b-it-vllm | Modelo base de inyeccion | ~13B | No disponible | No disponible | Hugging Face (awilliamson) |
| Qwen3-4B-Instruct-2507 | Modelo generador | ~4B | No disponible | No disponible | Hugging Face (Qwen) |
| Qwen3-Embedding-0.6B | Modelo de embeddings | ~0,6B | No disponible | No disponible | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estos componentes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado autonomo; quien busque un modelo listo para produccion debe acudir a los componentes upstream.
- La licencia del repositorio no esta declarada; la model card advierte de que cada componente conserva su licencia upstream y que debe consultarse antes de redistribuir o usar comercialmente.
- Los conjuntos `private/` contienen las respuestas de evaluacion; su filtracion al agente invalida la evaluacion. Cualquier runtime personalizado debe replicar el aislamiento de AutoDataBench.
- No se documentan idiomas soportados, longitud de contexto ni esquemas de cuantizacion, lo que limita la planificacion previa al despliegue.
- El corpus y las fuentes estan centrados en Wikipedia posterior a 1930; el conocimiento fuera de ese dominio no esta cubierto por el diseno del benchmark.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible para los modelos auxiliares.
- El identificador arXiv (2609.40097) y las fechas del repositorio (2026) deben verificarse antes de citar; no se ha podido contrastar su existencia en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AutoDataBench/Knowledge-Injection-resources
- Repositorio AutoDataBench en GitHub: https://github.com/AutoDataBench/AutoDataBench
- Paper: https://arxiv.org/abs/2609.40097
- Modelo base de inyeccion: https://huggingface.co/awilliamson/talkie-1930-13b-it-vllm
- Modelo generador: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo de embeddings: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
