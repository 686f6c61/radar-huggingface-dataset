# IteraCompute/IteraCoder-4B-v7-GGUF

## Resumen

IteraCoder-4B-v7-GGUF es la distribucion cuantizada en formato GGUF de IteraCoder-4B-v7, un modelo de generacion de texto orientado a programacion y uso de herramientas (tool calling), desarrollado por IteraCompute. El modelo parte de la base Qwen/Qwen3.5-4B y se publica con pesos de 4.326.350.848 parametros, una ventana de contexto de 4096 tokens durante evaluacion y licencia Apache 2.0. Esta variante GGUF incluye los ficheros Q4_K_M (2,62 GiB), Q6_K (3,32 GiB) y Q8_0 (4,29 GiB), pensados para ejecutarse en una unica GPU de 4-6 GB o en un portatil con 8 GB.

El objetivo declarado del modelo es convertirse en un agente de programacion "adaptativo": reduce drasticamente la longitud de la traza de razonamiento (etiquetas think) en comparacion con su modelo base, manteniendo la precision en tareas de codigo. El repo reporta un 85,40% en EvalPlus HumanEval+ (frente al 53,66% del base) y un 86,69% en BFCL v3 (tool-use AST), cifras presentadas por los autores y reproducidas con decodificacion greedy en una A100-SXM4-80GB.

La relevancia practica de esta publicacion reside en que empaqueta una mejora de rendimiento de casi 32 puntos porcentuales en HumanEval+ en un modelo de ~4B parametros desplegable en hardware consumer con llama.cpp, Ollama o LM Studio, lo que reduce la barrera de acceso frente a soluciones de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; familia Qwen, sin detalle explicito de arquitectura en la informacion disponible) |
| Parametros totales | 4.326.350.848 (~4,33B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (presupuesto de evaluacion reportado; la longitud maxima del modelo no esta explicitada) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato GGUF) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base IteraCompute/IteraCoder-4B-v7) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo, que hereda las caracteristicas de su base Qwen/Qwen3.5-4B (familia Qwen). El pipeline de entrenamiento reportado por IteraCompute para sus modelos IteraCoder se estructura en tres etapas: SFT, ORPO y KL-RLVR. Este esquema busca reforzar el seguimiento de instrucciones y el uso de herramientas mientras se penaliza la longitud de la cadena de razonamiento, algo coherente con los datos reportados: en HumanEval+ la traza media con etiquetas think baja de 2185,8 a 535,9 tokens (-75,5%) y la tasa de cierre de dichas etiquetas sube del 62,8% al 98,2%. En BFCL v3 la traza pasa de 160 a 124,1 tokens (-22,4%) manteniendo una tasa de cierre del 99,8%.

Los autores reportan un factor de 29,93x faster en su material promocional, y afirman que las evaluaciones se realizaron sobre datasets oficiales de terceros (EvalPlus HumanEval+ y BFCL v3) con decodificacion determinista (do_sample=False, max_new_tokens=4096) y enable_thinking=True. No se especifica el dato exacto de tokens de entrenamiento ni la composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y codigo en un modelo de ~4B parametros con cuantizacion GGUF.
- Evaluacion de tool calling y function calling con BFCL v3 disponible (86,69% AST), incluyendo splits simple, multiple, parallel, parallel_multiple e irrelevance.
- Razonamiento controlado mediante modo thinking optimizado (reduccion de longitud de la traza y cierre casi completo de las etiquetas think).
- Soporte de agentes con multi-step reasoning segun el material de IteraCompute ("adaptive coding agent").
- Capacidades de programacion orientadas a generacion y recuperacion de codigo (HumanEval+ 85,40%).
- Idiomas: ingles y chino.
- Compatible con endpoints tipo OpenAI y con las herramientas del ecosistema llama.cpp/Ollama/LM Studio.

## Casos de uso

- Autocompletado y generacion de codigo en editor local: el modelo cabe en una GPU de 4-6 GB con Q4_K_M (2,62 GiB) y ofrece 85,40% Pass@1 en HumanEval+, lo que lo hace apto para asistentes de codigo en IDE sin depender de la nube.
- Revision asistida de codigo en CI/CD: el modelo responde llamadas estructuradas de tool calling en menos de 125 tokens medios; se puede integrar en pipelines para aplicar funciones de analisis y devolver JSON accionable.
- Agente de terminal / CLI: con tool calling y compatibilidad con el protocolo OpenAI, puede conducir acciones secuenciales (ej. lectura de archivos, ejecucion de comandos) en entornos donde el contexto quede contenido por debajo de los 4096 tokens de presupuesto evaluado.
- Asistente en portatil con 8 GB de RAM/VRAM: las cuantizaciones Q6_K y Q8_0 permiten ejecutar el modelo en hardware consumer con llama.cpp o Ollama sin servidor dedicado.
- Automatizacion de extraccion de parametros de API: la moderacion de trazas de razonamiento (-75,5% en HumanEval+) reduce coste por consulta en tareas repetitivas donde no se requiere razonamiento extenso.
- Prototipado de agentes multilingues: al soportar ingles y chino, puede usarse en entornos donde se combinen consultas tecnicas en ambos idiomas, siempre que se valide el rendimiento fuera del conjunto de evaluacion en ingles.
- Evaluacion y harness de experimenting: la reproducibilidad con decodificacion greedy documentada permite usar el modelo como baseline de nuevos ensayos de codigo y tool-use sin infraestructura grande.

## Benchmarks y rendimiento

Segun los datos publicados en la model card (evaluacion con decodificacion greedy determinista, max_new_tokens=4096, vllm_bfloat16, NVIDIA A100-SXM4-80GB, enable_thinking=True, prompts de datasets oficiales de terceros):

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v7 | Delta | Traza think media (base -> candidato) | Cierre think |
|---|---:|---:|---:|---:|---|---|
| EvalPlus HumanEval+ | 164 | 53,66% | 85,40% | +31,74 pp | 2185,8 t -> 535,9 t (-75,5%) | 62,8% -> 98,2% |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45% | 86,69% | +0,24 pp | 160,0 t -> 124,1 t (-22,4%) | 99,8% -> 99,8% |

Desglose BFCL v3 por split: simple 90,2% -> 89,0% (-1,2 pp), multiple 92,0% -> 91,0% (-1,0 pp), parallel 84,0% -> 82,5% (-1,5 pp), parallel_multiple 82,5% -> 83,5% (+1,0 pp), irrelevance 80,8% -> 85,4% (+4,6 pp).

No se han publicado resultados para MMLU, GSM8K u otros benchmarks en la informacion disponible. Los benchmarks anteriores corresponden al modelo completo; el autor indica que son datos oficiales de terceros y que el JSONL de reproducibilidad esta archivado en official_benchmark_comparison.json (no accesible desde la informacion proporcionada). La model card hace referencia a un factor "29,93x faster" y a 4096 tokens de presupuesto, pero no detalla la metodologia completa del calculo.

## Requisitos de hardware

- VRAM estimada (inferencia, solo pesos, sin KV cache): ~2,7 GB para Q4_K_M (2685,4 MiB), ~3,5 GB para Q6_K (3398,0 MiB) y ~4,5 GB para Q8_0 (4397,0 MiB). El autor indica como objetivo "1x 4-6 GB GPU / 8 GB Laptop".
- GPU recomendadas: entorno objetivo 4-6 GB de VRAM; evaluacion reportada en NVIDIA A100-SXM4-80GB con vllm_bfloat16. No se han publicado resultados en consumer GPU concretas (RTX 4090, RTX 3060, etc.) en la informacion disponible.
- ¿Cabe en consumer GPU? Si, el autor indica que si en GPUs de 4-6 GB; confirmacion empirica no disponible mas alla de la afirmacion del autor.
- Opciones de despliegue: llama.cpp (llama-cli con -hf), Ollama (ollama run hf.co/IteraCompute/IteraCoder-4B-v7-GGUF:Q4_K_M), LM Studio (tag en el repo) y vLLM (usado en la evaluacion con bf16 sobre el modelo base sin cuantizar). Compatible con endpoints OpenAI.
- Latencia y throughput: no disponible de forma cuantitativa; el autor cita 29,93x faster sin detallar la linea base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (HumanEval+ / BFCL v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v7-GGUF (este) | ~4,33B | 4096 tokens (presupuesto de evaluacion) | 85,40% / 86,69% | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4B (no detallado) | no disponible | 53,66% / 86,45% | no disponible en la info | Modelo base en Hugging Face |
| IteraCoder-4B-v4 (version anterior de la familia) | 4B | no disponible | no disponible con datos concretos | Apache 2.0 segun el material del repo (no explicito) | GGUF 2,62 GiB |
| IteraCoder-9B-v3 | 9B | no disponible | no disponible en la info | no disponible en la info | GGUF 5,43 GiB |

La comparativa con otros modelos de la familia (IteraCoder-9B-v3, IteraCoder-27B-v4) no aporta cifras por benchmark en la informacion proporcionada, unicamente referencias a mejoras de velocidad y trazas think. Otras alternativas de ~4B orientadas a codigo (ej. modelos Qwen o DeepSeek) no aparecen en la informacion proporcionada, por lo que no se incluyen datos inventados.

## Limitaciones y advertencias

- Sesgos: no hay documentacion sobre sesgos en la informacion disponible; al estar entrenado mayoritariamente con codigo y evaluado en ingles/chino, puede degradarse en otros idiomas.
- Riesgo de alucinacion: como todo modelo de codigo, puede generar APIs o librerias inexistentes; especialmente relevante en tool calling con firmas definidas por el usuario, donde el autor solo reporta la tasa media de BFCL v3.
- Longitud de contexto: los benchmarks se realizaron con 4096 tokens de presupuesto; no se confirma el contexto maximo nativo del modelo, por lo que conviene no superar esta cifra sin validacion propia.
- Idiomas: la model card declara en y zh; el uso en castellano no esta evaluado y no figura como idioma soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de incluir el aviso de licencia y los cambios; revisar los terminos heredados del modelo base Qwen/Qwen3.5-4B, cuya licencia concreta no aparece en la informacion disponible.
- Cifras de rendimiento: los valores de benchmarks son los declarados por el autor y provienen de su propio JSON archivado; conviene reproducirlos con independencia antes de tomar decisiones de produccion.
- Repo de 11,0 GB: incluye todos los ficheros GGUF; para despliegue solo se necesita el fichero de la cuantizacion elegida.
- Popularidad en el momento de la publicacion: 0 descargas y 1 like en el Hub; el ecosistema no ha validado aun el modelo de forma masiva.
- Otros caveats: el repo incluye codigo de evaluacion y referencias a la plataforma comercial de IteraCompute; la firma "IteraCoder" pertenece a un tercero que opera su propia pasarela de API, lo cual conviene separar del uso local del modelo.

## Enlaces

- Modelo GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v7-GGUF
- Modelo base (safetensors): https://huggingface.co/IteraCompute/IteraCoder-4B-v7
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Organizacion en Hugging Face: https://huggingface.co/IteraCompute
- Plataforma y catalogo: https://iteracompute.com/ · https://iteracompute.com/models/ · https://iteracompute.com/docs.html
- IteraBot (escritorio): https://iteracompute.com/harness/ · https://apps.microsoft.com/detail/9MT45W3LQC6N · https://github.com/IteraCompute/IteraBot-Releases
- Repositorios de IteraCompute: https://github.com/IteraCompute/qwen4-35b-a3b-quant · https://github.com/IteraCompute/iteracoder-4b-adaptive · https://github.com/IteraCompute/agent-skills-mcp
- Modelos relacionados: https://huggingface.co/IteraCompute/IteraCoder-27B-v4 · https://huggingface.co/IteraCompute/IteraCoder-9B-v3 · https://huggingface.co/IteraCompute/IteraCoder-4B-v4
- Reproduccion de benchmarks: `python3 projects/iteracoder-4b-adaptive/scripts/eval_official_benchmarks.py run --model IteraCompute/IteraCoder-4B-v7 --suites humaneval_plus,bfcl --max-new-tokens 4096` y `evalplus.evaluate --model IteraCompute/IteraCoder-4B-v7 --dataset humaneval --backend vllm --greedy` (segun la model card).
