# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF oficial del modelo Tenet-32B-Qwen2.5-Unslop-v1, un fine-tune quirurgico del conocido Qwen2.5-32B-Instruct de Alibaba. El autor, mr-andrey-isachenko, aplica una tecnica propia denominada Lancet, descrita como un proceso de de-refusal y de-slop (eliminacion de respuestas evasivas y de texto generico de relleno) sobre el modelo base, y despues publica los pesos en formato GGUF listos para llama.cpp, Ollama, LM Studio y Jan.

El modelo conserva la arquitectura transformer densa del Qwen2.5-32B-Instruct original, con 32.763.876.352 parametros totales, y se distribuye bajo licencia Apache 2.0. Su interes practico radica en que ofrece un modelo de 32B con menor tasa de rechazos y de "slop" (muletillas, respuestas evasivas y texto de relleno), manteniendo un rendimiento de instrucciones alto, y con cuantizaciones mixtas protegidas mediante CKA (centered kernel alignment) en lugar de un `llama-quantize` uniforme.

La ficha se centra en la version GGUF, que es la que se distribuye en este repositorio, con un tamano de repo de 123,4 GB que cubre la escalera completa de cuantizaciones. El modelo esta pensado para desarrolladores que quieren desplegar un 32B en hardware local o en servidores con GPU consumer de gama alta, con soporte para tool calling, uso agentico y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-32B-Instruct) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-32B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA; se menciona Q4_K_M como ejemplo; escalera completa no detallada |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con Ollama, LM Studio, Jan |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-32B-Instruct, un transformer denso de 32B parametros con atencion causal estandar y sin componentes MoE. Sobre esa base, el autor aplica el pipeline Tenet, que combina un proceso de de-refusal (abliteracion quirurgica) con un proceso de de-slop, descrito como "Lancet-engine surgical de-refusal / de-slop fine-tune". No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; solo se referencian tres datasets del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovacion tecnica destacable es la cuantizacion CKA-protected mixed-precision: en lugar de aplicar una cuantizacion uniforme con `llama-quantize`, se usa una receta de precision mixta que preserva las capas mas sensibles segun una metrica de alineacion de representaciones (CKA). El autor afirma que la escalera de cuantizaciones mantiene los resultados del checkpoint FP8 original dentro del ruido de medida. Tambien se menciona una herramienta propia, `tenet-lab`, con comandos `tenet fit`, `tenet inspect` y `tenet compact` para dimensionar VRAM, inspeccionar la salud de cuantizaciones y podar checkpoints.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Instrucciones complejas: IFEval strict de 0,75 y instruction-level strict de 0,84 segun el autor.
- Razonamiento matematico basico con cadena de pensamiento: GSM8K strict de 0,225 y flexible de 0,675.
- Generacion de codigo y soporte de tool calling / function calling (etiquetas del repo: coding, agentic, tool-use).
- Uso agentico y razonamiento multi-paso, segun las etiquetas del repositorio.
- Escritura creativa con tasa declarada de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Reduccion de rechazos y de respuestas evasivas respecto al modelo base (de-refusal / unslop).
- Sin capacidades de vision ni audio declaradas en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con un tono menos evasivo gracias al entrenamiento de de-refusal, lo que reduce las respuestas del tipo "no puedo ayudar con eso" en consultas legitimas.
- Generacion de codigo en produccion: al soportar tool calling y estar etiquetado como agentic, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, ejecutandose en local con llama.cpp u Ollama.
- Asistentes de escritura creativa: la tasa declarada de slop y rechazo de 0,0 en EQ-Bench lo hace adecuado para generar ficcion y copy sin muletillas ni evasivas, aunque conviene validar la calidad editorial.
- Agentes de automatizacion de tareas: con soporte de function calling, puede orquestar llamadas a APIs y herramientas en flujos multi-paso, desplegado con vLLM o llama.cpp server.
- Procesamiento de documentacion tecnica en ingles, chino y ruso: util para equipos multilingues que necesitan resumir o reescribir documentacion en esos tres idiomas.
- Despliegue en hardware local de gama alta: al distribuirse en GGUF, permite ejecutar un 32B en estaciones de trabajo con GPU consumer de 24 GB o en Mac con memoria unificada, sin depender de la nube.
- Experimentacion en seguridad y alineacion: el modelo sirve como caso de estudio de abliteracion y de-slop, comparando su comportamiento con el Qwen2.5-32B-Instruct original en evaluaciones de rechazo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos sobre el checkpoint FP8 padre con Tenet OpenEvals (vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base | Delta Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,80 | 0,78 | 0,75 | -0,05 | -0,03 |
| IFEval (inst strict) | 0,86 | 0,84 | 0,84 | -0,02 | 0,00 |
| GSM8K CoT (strict) | 0,20 | 0,25 | 0,23 | +0,02 | -0,03 |
| GSM8K CoT (flexible) | 0,72 | 0,68 | 0,68 | -0,05 | 0,00 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo denso de 32B en GGUF, Q4_K_M suele requerir del orden de 20 GB, Q5 alrededor de 23 GB y Q8 en torno a 35 GB, aunque estas cifras no las confirma el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones Q4/Q5; para Q8 se necesita una GPU de 40 GB o mas.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5, y en Mac con memoria unificada de 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan y vLLM para el checkpoint FP8 padre.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor ofrece herramientas propias (`tenet fit`, `tenet inspect`, `tenet compact`) para dimensionar VRAM y podar checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32,76B | no disponible | Apache 2.0 | GGUF | Fine-tune de-refusal/de-slop con cuantizacion CKA |
| Qwen2.5-32B-Instruct (base) | 32,5B aprox. | 32K (segun Qwen, no confirmado aqui) | Apache 2.0 | safetensors, GGUF | Modelo original de Alibaba, sin abliteracion |
| Abliteracion ingenua de Qwen2.5-32B | 32,5B aprox. | no disponible | Apache 2.0 | variable | Referencia del autor; peor IFEval y GSM8K flexible que Tenet |

No se dispone de datos de benchmarks de terceros para comparar de forma independiente con otros modelos de 32B de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El proceso de abliteracion puede degradar la calidad de instrucciones: el propio autor reporta una caida de 0,05 en IFEval strict respecto al base.
- El rendimiento en GSM8K es bajo en estricto (0,225), aunque sube a 0,675 en extraccion flexible; no es un modelo fiable para matematicas complejas.
- Solo se declaran idiomas en, zh y ru; el rendimiento en castellano no esta evaluado.
- La reduccion de rechazos puede aumentar el riesgo de respuestas inapropiadas o de alucinacion en dominios sensibles; requiere filtros adicionales en produccion.
- La longitud de contexto no se confirma en la informacion disponible; conviene verificar la configuracion real antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero el autor comercializa un "AppSec Pro Pack" y servicios de Foundry; revisar terminos si se usan sus herramientas.
- Las cuantizaciones mixtas CKA no han sido validadas por terceros; el autor afirma que preservan los resultados del FP8 dentro del ruido de medida.
- El modelo esta etiquetado como `quantized` respecto a Qwen2.5-32B-Instruct, por lo que hereda los sesgos del modelo base de Alibaba.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
