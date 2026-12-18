# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF oficial del checkpoint Tenet-14B-Qwen3-Unslop-v2, un fine-tune del modelo Qwen/Qwen3-14B de Alibaba realizado por el autor mr-andrey-isachenko (proyecto Tenet Lab). El modelo aplica un proceso que el autor denomina "Lancet": una retirada quirurgica de mecanismos de rechazo (de-refusal) y de "slop" (formulaicidad y relleno en la generacion) mediante tecnicas de contraste y anclaje tripartito, con el objetivo de obtener un asistente conversacional mas directo y menos propenso a negativas genericas o respuestas de plantilla.

La relevancia de esta ficha reside en que se trata de un modelo derivado de Qwen3-14B, un transformer denso de 14.768.307.200 parametros (unos 14,8 mil millones) con licencia Apache-2.0, distribuido en formato GGUF para su ejecucion local con llama.cpp, Ollama, LM Studio o Jan. El autor declara soporte para ingles, chino y ruso, y orienta el modelo a cargas conversacionales, de codigo, agenticas y de uso de herramientas (tool calling).

Conviene senalar que los resultados publicados por el autor en la model card son modestos en benchmarks estandar (IFEval estricto 0,25; GSM8K estricto 0,05) y que el propio autor los presenta como mediciones no verificadas. El modelo debe evaluarse, por tanto, como una variante experimental de Qwen3-14B orientada a reducir rechazos y formulaicidad, no como un modelo de proposito general de alto rendimiento en razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 (aproximadamente 14,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta de precision protegida por CKA (el autor menciona Q4_K_M como ejemplo de uso) |
| Idiomas soportados | Ingles, chino, ruso (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint padre se distribuye en BF16 |
| Modelo base | Qwen/Qwen3-14B |
| Tamano del repositorio | 56,5 GB |
| Libreria | gguf |
| Pipeline | text-generation |
| DOI (informe de sistemas) | 10.5281/zenodo.24845085 |
| DOI (paper v4) | 10.5281/zenodo.24945467 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de aproximadamente 14,8 mil millones de parametros. Sobre esa base, el autor aplica un fine-tune que denomina "Lancet" y que combina tres componentes: una retirada quirurgica de direcciones de rechazo ("abliterated"), una reduccion de "slop" (respuestas de plantilla, relleno y formulaicidad) y un anclaje de contraste tripartito. La model card cita tres conjuntos de datos propios: mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR. El tercero sugiere un componente de RLVR (reinforcement learning with verifiable rewards) orientado a tareas de SQL sobre incidentes.

La cuantizacion no es un pase uniforme de llama-quantize, sino una receta mixta de precision "protegida por CKA" (kernel alignment de representaciones), que segun el autor preserva el comportamiento del checkpoint BF16 padre dentro del ruido de medicion. El autor declara que los resultados de la escalera de cuantizacion CKA retienen las puntuaciones del padre BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales mas alla del componente RLVR citado.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis declarado en reducir rechazos innecesarios y respuestas formulaicas.
- Generacion de codigo, segun las etiquetas del modelo ("coding").
- Soporte de tool calling y function calling, segun las etiquetas del modelo ("tool-use").
- Capacidades agenticas y de razonamiento multi-paso, segun las etiquetas del modelo ("agentic").
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Tareas de SQL sobre incidentes, inferidas del dataset Tenet-Incident-SQL-RLVR citado por el autor.
- No se declara soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono directo y sin negativas genericas, gracias a su fine-tune de de-refusal y de-slop. Es adecuado para flujos donde las respuestas de plantilla degradan la experiencia.
- Generacion de codigo en produccion: el soporte declarado de tool calling permite integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas (linters, ejecutores de tests, gestores de repositorios).
- Agentes autonomos de varios pasos: las etiquetas "agentic" y "tool-use" indican que el modelo esta orientado a bucles de planificacion y ejecucion con llamadas a herramientas, por ejemplo en tareas de automatizacion de operaciones.
- Analisis de incidentes con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere que el modelo fue ajustado para generar y depurar consultas SQL sobre registros de incidentes, un caso util en equipos de SRE y observabilidad.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con Ollama, LM Studio o Jan en equipos con GPU de consumo, lo que facilita prototipado sin dependencia de la nube.
- Evaluacion comparativa de tecnicas de de-refusal: investigadores interesados en medir el impacto de la abliteracion y del de-slop sobre benchmarks estandar (IFEval, GSM8K) pueden usar este modelo como brazo experimental frente al Qwen3-14B original.
- Generacion creativa con baja tasa de "slop": el autor reporta una tasa de slop y rechazo de 0,083 en EQ-Bench Creative Writing, lo que lo hace candidato para tareas de escritura donde se penaliza el estilo de plantilla.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index de la model card y no estan verificados de forma independiente. Las mediciones se realizaron sobre el checkpoint BF16 padre (Tenet-14B-Qwen3-Unslop-v2) con Tenet OpenEvals sobre vLLM; el autor afirma que la escalera de cuantizacion CKA retiene estas cifras dentro del ruido de medicion.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |
| GSM8K CoT (strict) | 0,03 | 0,00 | 0,05 | +0,03 | +0,05 |
| GSM8K CoT (flexible) | 0,15 | 0,15 | 0,25 | +0,10 | +0,10 |

La model card menciona ademas evaluaciones sobre MATH-500 (n=500), GPQA Diamond (n=198) y MMLU-Pro (n=1.008), pero no se incluyen sus valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa para un modelo denso de 14,8 mil millones de parametros en GGUF, una cuantizacion Q4_K_M suele ocupar del orden de 9-10 GB de pesos, y Q8_0 del orden de 15-16 GB; estas cifras son estimaciones generales y no aparecen en la model card.
- GPU recomendadas: no especificadas por el autor. El repositorio incluye un enlace a un notebook de Colab para GPU T4, lo que sugiere que el autor contempla ejecucion en GPUs de gama media con cuantizaciones bajas.
- Cabe en GPU de consumo: el repositorio se distribuye en GGUF y se promociona para Ollama, LM Studio y Jan, herramientas orientadas a GPU de consumo; no se detalla la lista concreta de tarjetas compatibles.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo con la etiqueta Q4_K_M), LM Studio, Jan y, para el checkpoint padre BF16, vLLM segun la fuente de los benchmarks.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF | 14,8 mil millones (denso) | No disponible | IFEval strict 0,25; GSM8K strict 0,05 | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-14B (base) | 14,8 mil millones (denso) | No disponible | IFEval strict 0,23; GSM8K strict 0,03 (segun el autor) | Apache-2.0 | Hugging Face |
| Abliteracion ingenua de Qwen3-14B | 14,8 mil millones (denso) | No disponible | IFEval strict 0,23; GSM8K strict 0,00 (segun el autor) | Apache-2.0 (derivada) | No disponible como referencia concreta |

La comparativa se limita al modelo base y a la abliteracion ingenua porque son los unicos brazos con datos en la informacion proporcionada. No se dispone de cifras de otros modelos de 14B comparables (por ejemplo, variantes de Llama o Mistral) en la model card.

## Limitaciones y advertencias

- Los benchmarks declarados no estan verificados de forma independiente ("verified: false" en el model-index) y proceden del propio autor.
- El rendimiento en GSM8K es muy bajo (0,05 en strict match), lo que desaconseja el uso del modelo para tareas matematicas o de razonamiento cuantitativo sin validacion adicional.
- El proceso de abliteracion (retirada de mecanismos de rechazo) puede incrementar el riesgo de generar contenido inapropiado o de cumplir solicitudes que el modelo base rechazaria; debe acompanarse de filtros y politicas de uso en produccion.
- La reduccion de "slop" es una modificacion de estilo que puede alterar el comportamiento del modelo respecto al Qwen3-14B original; conviene revalidar prompts y flujos antes de migrar.
- Los idiomas soportados se limitan a ingles, chino y ruso segun la model card; el espanol no figura entre ellos.
- La longitud de contexto no se detalla en la informacion proporcionada, por lo que no puede asumirse la ventana del Qwen3-14B base sin verificacion.
- La licencia Apache-2.0 permite uso comercial, pero el autor distribuye ademas productos y servicios de pago (AppSec Pro Pack, Foundry) cuyo alcance no forma parte de la licencia del modelo.
- El repositorio ocupa 56,5 GB, lo que implica descargar multiples cuantizaciones; conviene seleccionar una sola variante.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
