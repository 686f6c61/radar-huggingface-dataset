# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF del fine-tune Tenet-3B-Qwen2.5-Unslop-v1, desarrollado por mr-andrey-isachenko sobre la base de Qwen/Qwen2.5-3B-Instruct. El modelo aplica una tecnica propietaria denominada Lancet, descrita por el autor como un proceso quirurgico de de-refusal y de-slop, es decir, la reduccion del rechazo a peticiones y de los patrones de texto generico, manteniendo el rendimiento en instrucciones.

La relevancia del modelo reside en su enfoque de cuantizacion: en lugar de un paso uniforme de llama-quantize, emplea una receta mixta protegida por CKA (Centered Kernel Alignment) que, segun el autor, preserva las capacidades del checkpoint FP8 original dentro del ruido de medicion. Esta orientado a entornos locales con llama.cpp, Ollama, LM Studio y Jan, y declara soporte para conversacion, codigo, uso de herramientas y flujos agenticos.

El modelo cuenta con 3.085.938.688 parametros y se distribuye en un repositorio de 12,3 GB con multiples niveles de cuantizacion. Los idiomas declarados son ingles, chino y ruso. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (niveles disponibles en el repo, p. ej. Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors como checkpoint base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.086 millones de parametros. Sobre esa base, el autor aplica el pipeline Lancet, que combina un proceso de de-refusal (reduccion de rechazos) y de-slop (eliminacion de muletillas y texto generico) mediante ajuste fino. El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovacion tecnica destacada es la cuantizacion CKA-protected: en lugar de una pasada uniforme de llama-quantize, se emplea una receta de precision mixta que preserva las capas mas sensibles, evaluada con Centered Kernel Alignment. El autor afirma que esta escalera de cuantizacion mantiene las puntuaciones del checkpoint FP8 dentro del ruido de medicion. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento e instrucciones: puntuacion IFEval strict de 0,60 e instruction strict de 0,67.
- Codigo: el autor etiqueta el modelo como apto para coding.
- Uso de herramientas y function calling: etiquetas tool-use y agentic.
- Flujos agenticos de multiples pasos: etiqueta agentic.
- Capacidades multilingues limitadas a ingles, chino y ruso.
- Reduccion de rechazos y de slop: tasa de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop segun el autor.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse via Ollama o llama.cpp en equipos de consumo para mantener dialogos multi-turno sin dependencia de la nube, gracias a su tamano de 3B parametros.
- Generacion de codigo en entornos de desarrollo: con etiqueta coding y soporte de tool calling, puede integrarse en editores o pipelines para autocompletar y refactorizar codigo.
- Agentes automatizados de multiples pasos: la etiqueta agentic y el soporte de tool-use permiten encadenar llamadas a funciones en flujos de automatizacion.
- Analisis de incidentes SQL: el autor incluye el dataset Tenet-Incident-SQL-RLVR, lo que sugiere uso en diagnostico de incidencias de bases de datos mediante consultas y razonamiento.
- Escritura creativa sin muletillas: la tasa de slop de 0,0 en EQ-Bench indica utilidad para generar prosa menos generica en tareas creativas.
- Prototipado rapido en investigacion: al ser un GGUF ligero con licencia Apache-2.0, sirve para experimentar con tecnicas de de-refusal y cuantizacion en hardware modesto.
- Despliegue en edge o entornos air-gapped: el formato GGUF y las herramientas tenet-lab (tenet audit) permiten ejecucion local sin conexion.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteration ingenua vs Tenet):

| Benchmark | Base | Abliteration ingenua | Tenet | Delta vs Base | Delta vs Abliteration |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,50 | 0,60 | +0,07 | +0,10 |
| IFEval (inst strict) | 0,62 | 0,52 | 0,67 | +0,05 | +0,14 |
| GSM8K CoT (strict) | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| GSM8K CoT (flexible) | 0,53 | 0,35 | 0,45 | -0,08 | +0,10 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 3B en GGUF, las cuantizaciones Q4_K_M suelen requerir del orden de 2-3 GB, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el formato GGUF y las herramientas de despliegue mencionadas (llama.cpp, Ollama, LM Studio, Jan).
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan y vLLM para la evaluacion del checkpoint FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF | 3,09B | no disponible | Apache-2.0 | GGUF | Fine-tune de-refusal/de-slop con cuantizacion CKA |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | no disponible | Apache-2.0 | safetensors | Modelo base; IFEval strict 0,53 segun el autor |
| Abliteration ingenua sobre Qwen2.5-3B-Instruct | 3,09B | no disponible | Apache-2.0 | no disponible | IFEval strict 0,50 segun el autor |

## Limitaciones y advertencias

- GSM8K estricto con valor 0,00: el modelo no resuelve correctamente problemas matematicos en formato estricto segun los datos del autor.
- Riesgo de alucinacion inherente a modelos de 3B parametros; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a ingles, chino y ruso; no se declara soporte de castellano.
- La tecnica de de-refusal puede reducir la cautela del modelo ante peticiones sensibles; debe evaluarse el filtrado en produccion.
- Los benchmarks son declarados por el autor y no estan verificados (verified: false).
- No se especifican la longitud de contexto ni los datos de entrenamiento, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Licencia Apache-2.0 permite uso comercial, pero el autor comercializa un AppSec Pro Pack y servicios asociados; conviene revisar los terminos de los datasets derivados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Foundry: https://foundry.tenet-lab.org
