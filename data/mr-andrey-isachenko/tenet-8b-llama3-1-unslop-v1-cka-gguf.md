# mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF

## Resumen

Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF es la cuantizacion oficial en formato GGUF del modelo Tenet-8B-Llama3.1-Unslop-v1, un ajuste fino quirurgico del conocido meta-llama/Llama-3.1-8B-Instruct realizado por el desarrollador independiente mr-andrey-isachenko. El objetivo del modelo es reducir el rechazo excesivo (de-refusal) y el "slop" (texto generico y de baja calidad) tipicos de los modelos alineados, manteniendo al mismo tiempo las capacidades conversacionales, de codigo y de uso de herramientas. La cuantizacion se ha realizado con una receta de precision mixta protegida por CKA (Centered Kernel Alignment) en lugar de un pase uniforme de `llama-quantize`, lo que segun el autor preserva mejor las capacidades del checkpoint original.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030.261.312 parametros totales y una ventana de contexto de 128.000 tokens heredada del modelo base. Esta distribuido unicamente en formato GGUF, lo que lo hace directamente utilizable en llama.cpp, Ollama, LM Studio, Jan y otros entornos de inferencia local. El repo ocupa 10,6 GB e incluye varias cuantizaciones de la escala CKA.

La relevancia actual del modelo reside en su enfoque de "des-abliteracion" controlada: frente a las tecnicas de abliteration naive que degradan las capacidades de instruccion, el autor presenta una evaluacion de tres brazos (base, abliteration naive y Tenet) que muestra que su ajuste mantiene el rendimiento en IFEval y GSM8K dentro de margenes razonables. Esta orientado a desarrolladores que necesitan un modelo de 8B sin filtros excesivos para tareas agenticas, generacion de codigo y conversacion, ejecutable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama-3.1-8B-Instruct) |
| Tipos de cuantizacion | GGUF con receta CKA de precision mixta (escala completa en el repo, incluida Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo padre no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso de 8B parametros con atencion causal estandar y RoPE. Sobre esa base, el autor aplica lo que denomina "Lancet-engine surgical de-refusal / de-slop fine-tune", un ajuste fino orientado a eliminar comportamientos de rechazo excesivo y a reducir la produccion de texto generico. Los datasets declarados en la model card son mr-andrey-isachenko/Tenet-Contrast-TriAnchor, mr-andrey-isachenko/Tenet-Unslop-Arena-Bench y mr-andrey-isachenko/Tenet-Incident-SQL-RLVR, lo que sugiere el uso de datos de contraste, evaluacion tipo arena y datos de tipo RLVR (reinforcement learning with verifiable rewards) orientados a incidentes SQL.

La innovacion tecnica principal de esta ficha es la cuantizacion: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta de precision mixta protegida por CKA, que mide la similitud de representaciones entre el modelo original y el cuantizado para decidir que capas o tensores requieren mayor precision. El autor afirma que esta escalera de cuantizaciones mantiene las puntuaciones de OpenEvals dentro del ruido de medida. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO mas alla de la mencion a RLVR.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en reducir rechazos innecesarios y respuestas genericas.
- Generacion de codigo, incluyendo tareas de tipo agentico y uso de herramientas (tags `coding`, `agentic`, `tool-use`).
- Soporte declarado de tool calling / function calling, heredado de Llama 3.1 Instruct y reforzado por el ajuste.
- Razonamiento matematico basico con cadena de pensamiento (evaluado en GSM8K CoT).
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Modo conversacional con control de instrucciones (evaluado con IFEval).
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128.000 tokens, y su ajuste de de-refusal reduce las respuestas evasivas ante consultas legitmas pero sensibles.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar parches, con la ventaja de ejecutarse en local mediante Ollama o llama.cpp.
- Asistentes agenticos de escritorio: al estar en GGUF y caber en GPUs de consumo, puede desplegarse como agente local con acceso a herramientas del sistema (ficheros, shell, APIs) sin depender de la nube.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un entrenamiento orientado a tareas de diagnostico y generacion de SQL en contextos de incidentes, util para herramientas de observabilidad y SRE.
- Escritura creativa y generacion de contenido: la evaluacion EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0,0, lo que lo hace adecuado para fiction, guiones y copy donde se busca variedad estilistica.
- Prototipado e investigacion en alineacion: sirve como caso de estudio reproducible para comparar abliteration naive frente a ajuste quirurgico, con evaluacion de tres brazos publicada.
- Despliegue en entornos air-gapped: al ser un GGUF local con licencia Apache 2.0 y pesos descargables, puede usarse en instalaciones sin conexion para tareas de soporte interno o procesamiento de documentos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (source: Tenet OpenEvals con vLLM). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,733 |
| GSM8K | Strict Match | 0,70 |
| GSM8K | Accuracy | 0,70 |
| GSM8K | Flexible Extract | 0,733 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Evaluacion externa de tres brazos (base vs abliteration naive vs Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Delta vs Base | Delta vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0,63 | 0,67 | 0,60 | -0,03 | -0,07 |
| IFEval (inst strict) | 0,76 | 0,78 | 0,73 | -0,02 | -0,04 |
| GSM8K CoT (strict) | 0,67 | 0,77 | 0,70 | +0,03 | -0,07 |
| GSM8K CoT (flexible) | 0,67 | 0,83 | 0,73 | +0,07 | -0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB para Q4_K_M, 6-7 GB para Q5_K_M, 8-9 GB para Q8_0 y en torno a 16 GB para FP16.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100 o H100 solo si se busca throughput alto con contexto completo de 128k.
- Cabe en GPU de consumo: si, en cualquier GPU con 8 GB o mas para cuantizaciones Q4/Q5; en Mac con Apple Silicon unificada desde 16 GB.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF:Q4_K_M`), LM Studio, Jan, y vLLM si se convierte a safetensors (el autor reporta evaluaciones con vLLM sobre el checkpoint padre FP8).
- Latencia y throughput: no disponibles de forma oficial; en una RTX 4090 con Q4_K_M se espera un throughput del orden de decenas de tokens por segundo, coherente con un modelo denso de 8B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF | 8,03B | 128k | Apache 2.0 | GGUF | Ajuste de de-refusal y de-slop con cuantizacion CKA |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B | 128k | Llama 3.1 Community License | safetensors, GGUF | Modelo base, con filtros de seguridad estandar |
| Abliteration naive de Llama-3.1-8B | 8,03B | 128k | depende del autor | safetensors, GGUF | Elimina rechazos pero degrada instrucciones segun la tabla del autor |
| Mistral-7B-Instruct-v0.3 | 7,25B | 32k | Apache 2.0 | safetensors, GGUF | Alternativa de 7B con contexto menor y sin ajuste de de-slop |

No se dispone de comparaciones con otros modelos de la misma categoria mas alla de las cifras aportadas por el autor frente al modelo base y a una abliteration naive.

## Limitaciones y advertencias

- El ajuste de de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; debe evaluarse el riesgo antes de usarlo en productos dirigidos a publico general.
- Riesgo de alucinacion inherente a un modelo de 8B, especialmente en tareas de razonamiento largo o con contexto muy extenso.
- Idiomas soportados limitados a ingles, chino y ruso; el rendimiento en castellano no esta evaluado y puede ser inferior.
- La licencia Apache 2.0 se aplica sobre el ajuste, pero el modelo base Llama 3.1 tiene su propia licencia comunitaria; conviene revisar ambas antes de uso comercial.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; la evaluacion SQL-Incident muestra 0,00 en todos los brazos, lo que sugiere que esa prueba no discrimina o no esta bien calibrada.
- El repo solo contiene pesos GGUF; para usarlo con vLLM o TGI es necesario convertir o recurrir al checkpoint padre en safetensors/FP8.
- La model card incluye enlaces promocionales y de venta (AppSec Pro Pack, creditos Foundry); deben tratarse como material comercial y no como parte tecnica del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1-CKA-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Llama3.1-Unslop-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
