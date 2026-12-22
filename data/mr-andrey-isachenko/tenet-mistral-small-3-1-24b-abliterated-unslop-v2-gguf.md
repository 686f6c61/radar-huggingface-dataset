# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es una cuantización GGUF (formato para llama.cpp, Ollama, LM Studio y Jan) del fine-tune Tenet-24B-Mistral3.1-Unslop-v2, derivado de `mistralai/Mistral-Small-3.1-24B-Instruct-2503`. El autor, mr-andrey-isachenko, aplica su motor "Lancet" para lo que describe como un "de-refusal / de-slop quirúrgico": reducir rechazos innecesarios y eliminar verbosidad vacía del modelo base, manteniendo el resto de capacidades.

El modelo conserva la naturaleza multimodal del base (pipeline `image-text-to-text`, etiqueta `vision`) y el soporte de conversación, código, uso de herramientas y flujos agénticos. Los pesos completos declarados en el Hub son 23.572.403.200 parámetros (aproximadamente 23,6 B) y el repositorio ocupa 91,2 GB, lo que indica que contiene múltiples niveles de cuantización del mismo modelo.

La cuantización no es un `llama-quantize` uniforme, sino una receta de precisión mixta con protección CKA (centered kernel alignment), orientada a preservar las capas más sensibles. La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados en la model card son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Mistral Small 3.1 (no se detalla en la información proporcionada) |
| Parametros totales | 23.572.403.200 (~23,6 B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (el base Mistral Small 3.1 declara 128k, pero no se confirma aquí) |
| Tipos de cuantizacion | GGUF con receta de precisión mixta protegida por CKA (se menciona Q4_K_M como ejemplo; el resto de niveles no se detalla) |
| Idiomas soportados | Inglés, chino y ruso (según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Small-3.1-24B-Instruct-2503`, un transformer multimodal de Mistral AI orientado a instruction following, con capacidad de visión (image-text-to-text). Sobre ese base, el autor aplica un fine-tune propio denominado Tenet-24B-Mistral3.1-Unslop-v2, que según la model card utiliza un "Lancet-engine" de de-refusal y de-slop quirúrgico, apoyado en los datasets propios `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

La innovación destacable de esta ficha concreta es el proceso de cuantización: en lugar de aplicar `llama-quantize` de forma uniforme, se emplea una receta de precisión mixta con protección CKA, que mide la similitud de representaciones entre el modelo original y el cuantizado para asignar más bits a las capas más sensibles. El autor también publica kernels CUDA y Metal propios (`compact-moe`, `quant-snap-lancet`) y una herramienta CLI (`tenet-lab`) para inspección, ajuste de VRAM y compactado.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (con resultados declarados en GSM8K, MATH-500 y GPQA Diamond).
- Generación y edición de código, con etiqueta `coding` en el Hub.
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Flujos agénticos de varios pasos.
- Capacidad de visión: el pipeline es `image-text-to-text` y la etiqueta `vision` está presente.
- Multilingüe limitado a inglés, chino y ruso según la model card.
- Capacidad de seguir instrucciones formateadas (evaluado con IFEval).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con instrucciones de formato estrictas (IFEval prompt-level 75,8 %) y sin los rechazos excesivos del base, lo que reduce fricción en consultas legítimas.
- Asistentes de código en IDE: con soporte de tool calling y etiqueta `coding`, puede integrarse en extensiones tipo Continue o Cline para autocompletado y refactorización con llamadas a herramientas.
- Pipelines agénticos con visión: al aceptar entrada image-text-to-text, sirve para agentes que deben leer capturas de pantalla, diagramas o documentos escaneados antes de decidir la siguiente acción.
- Análisis de incidencias con SQL: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento específico en consultas SQL sobre incidentes; útil en herramientas de observabilidad que traducen preguntas en lenguaje natural a consultas.
- Evaluación comparativa de cuantizaciones: al existir varios niveles GGUF con protección CKA, es un banco de pruebas para medir la degradación de precisión frente al modelo original en tareas de instrucción y matemáticas.
- Despliegue en estaciones de trabajo con GPU consumer: los GGUF permiten ejecutar el modelo en Ollama o LM Studio con cuantizaciones bajas, útil para prototipos locales de agentes con herramientas.
- Generación de documentación técnica en inglés, chino o ruso: los tres idiomas declarados cubren casos de soporte multilingüe en equipos distribuidos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) en Tenet OpenEvals con vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la información disponible resultados de benchmarks comparativos con el modelo base ni con otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa por tamaño (23,6 B), Q4_K_M suele situarse en torno a 14-16 GB de VRAM, Q5 en torno a 17-18 GB y Q8 en torno a 25 GB; el autor no publica estas cifras en la ficha.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100 40/80 GB, H100, L40S y RTX 4090 24 GB en cuantizaciones Q4-Q5.
- GPU consumer: sí, en cuantizaciones Q4 o inferiores cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y en Apple Silicon con memoria unificada de 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo en la model card: `ollama run hf.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan, y vLLM (usado por el autor para las evaluaciones).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | ~23,6 B | No disponible | Apache-2.0 | Cuantización GGUF con receta CKA; fine-tune de-refusal/de-slop |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | ~24 B | 128k (según Mistral) | Apache-2.0 | Modelo base original, multimodal |
| Tenet-24B-Mistral3.1-Unslop-v2 | ~24 B | No disponible | Apache-2.0 | Fine-tune en safetensors del que deriva esta cuantización |
| Otras cuantizaciones GGUF del base Mistral Small 3.1 | ~24 B | Igual que el base | Apache-2.0 | Cuantización uniforme con `llama-quantize`, sin protección CKA |

No se dispone de comparativas de rendimiento publicadas entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; deben tomarse con cautela.
- El proceso de "de-refusal" puede reducir las barreras de seguridad del modelo base; conviene revisar el comportamiento en dominios sensibles antes de producción.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo en safetensors, aunque el autor afirma mitigarla con la receta CKA.
- Idiomas soportados limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de este tamaño, especialmente en GPQA Diamond (0,394) y MATH-500 (0,512), donde los resultados son moderados.
- La longitud de contexto no se detalla en la ficha; no debe asumirse la del modelo base sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse también la licencia del modelo base Mistral Small 3.1.
- El repositorio ocupa 91,2 GB por incluir múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Fine-tune en safetensors: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Artículo v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
