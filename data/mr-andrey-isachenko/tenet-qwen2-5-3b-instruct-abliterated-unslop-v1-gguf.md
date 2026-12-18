# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantizacion GGUF oficial del modelo Tenet-3B-Qwen2.5-Unslop-v1, un fine-tune del checkpoint Qwen/Qwen2.5-3B-Instruct (3.085.938.688 parametros) realizado por mr-andrey-isachenko mediante su pipeline "Lancet", orientado a eliminar rechazos y "slop" (texto generico de relleno) manteniendo la funcionalidad original. El modelo se distribuye en formato GGUF listo para llama.cpp, Ollama, LM Studio y Jan, con cuantizaciones de precision mixta protegidas por CKA en lugar de un `llama-quantize` uniforme.

La relevancia del proyecto reside en su enfoque metodologico: en lugar de una "abliteracion" ingenua (que degrada la capacidad de seguir instrucciones), el autor publica una evaluacion externa de tres brazos (base, abliteracion ingenua y Tenet) donde el fine-tune no solo evita la perdida, sino que supera al modelo base en IFEval (+0.07 en strict, +0.05 en instruction strict). El modelo esta pensado para despliegue en hardware de consumo (GPU de 4-16 GB o Mac con Apple Silicon) en tareas conversacionales, de codigo y agenticas con tool calling.

El modelo hereda la ventana de contexto y el tokenizador de Qwen2.5-3B-Instruct, soporta ingles, chino y ruso segun los metadatos de la model card, y se publica bajo licencia Apache 2.0. La informacion disponible no detalla la longitud exacta de contexto configurada en los GGUF ni las variantes de cuantizacion individuales presentes en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA; se menciona Q4_K_M en el ejemplo de Ollama; el resto de variantes no disponible |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint BF16 padre en el repo Tenet-3B-Qwen2.5-Unslop-v1) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09 mil millones de parametros. Sobre ese checkpoint, el autor aplica un fine-tune denominado "Lancet" (surgical de-refusal / de-slop) que combina datos de tres conjuntos publicados en el Hub: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Este ultimo sugiere entrenamiento con RLVR (reinforcement learning with verifiable rewards) sobre tareas de SQL e incidentes, aunque la model card no detalla hiperparametros, numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion tecnica destacada es la cuantizacion "CKA-protected" (CKA-GGUF), que sustituye el paso uniforme de `llama-quantize` por una receta de precision mixta que preserva las capas mas sensibles segun una medida de similitud de representaciones (CKA). El autor afirma que la escalera de cuantizacion CKA mantiene las puntuaciones del checkpoint BF16 padre dentro del ruido de medida. No se documenta en la informacion disponible si hubo RLHF o DPO adicionales, ni detalles de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Seguimiento de instrucciones complejas (IFEval strict 0.60, instruction strict 0.67 en el checkpoint padre).
- Razonamiento matematico basico con extraccion flexible (GSM8K flexible 0.45), aunque el strict match es 0.00.
- Escritura creativa con tasa de "slop" y rechazo declarada en 0.0 segun EQ-Bench Creative Writing & Slop.
- Soporte de tool calling y function calling (etiquetas del Hub: tool-use, agentic).
- Capacidades agenticas y de razonamiento multi-paso (etiquetas: agentic, coding).
- Generacion de codigo (etiqueta: coding).
- Modo de razonamiento: no disponible; la model card no menciona etiquetas think ni thinking mode.
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno sin rechazos innecesarios gracias al de-refusal quirurgico, manteniendo el seguimiento de instrucciones medido en IFEval (0.60 strict). Adecuado para entornos donde el filtrado excesivo degrada la experiencia.
- Generacion de codigo en produccion: con soporte de tool calling y etiqueta coding, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests o revision de parches, ejecutandose en GPU de consumo.
- Agentes SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en consultas SQL y analisis de incidentes; util para asistentes de operaciones que traducen lenguaje natural a SQL verificable.
- Despliegue en edge y portatiles: al distribuirse en GGUF con cuantizacion Q4_K_M y receta CKA, cabe en GPU de 4-6 GB o Mac con Apple Silicon, permitiendo asistentes locales sin conexion.
- Escritura creativa y generacion de contenido: la tasa declarada de slop y rechazo de 0.0 en EQ-Bench lo hace apto para generacion de ficcion, guiones o marketing donde el texto generico de relleno es un problema.
- Evaluacion de tecnicas de de-refusal: investigadores pueden usar el modelo como referencia en estudios de abliteracion comparando los tres brazos (base, naive, Tenet) publicados por el autor.
- Asistentes multilingues en ingles, chino y ruso: util para soporte en esos tres idiomas sin necesidad de modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index, medidos en el checkpoint BF16 padre con vLLM, 0-shot chat en IFEval n=541, 5-shot GSM8K n=1.319; el autor indica que la escalera CKA retiene estas cifras dentro del ruido de medida):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.60 |
| IFEval | Instruction-level Strict Accuracy | 0.666667 |
| GSM8K | Strict Match | 0.00 |
| GSM8K | Accuracy | 0.00 |
| GSM8K | Flexible Extract | 0.45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0.00 |

Comparativa de tres brazos publicada en la model card (evaluacion externa):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta vs Base | Delta vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0.53 | 0.50 | 0.60 | +0.07 | +0.10 |
| IFEval (inst strict) | 0.62 | 0.52 | 0.67 | +0.05 | +0.14 |
| GSM8K CoT (strict) | 0.00 | 0.00 | 0.00 | +0.00 | +0.00 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, MATH-500 ni GPQA Diamond, aunque la model card menciona que se midieron en el checkpoint padre sin incluir sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,09 mil millones de parametros, una cuantizacion Q4_K_M ocupa aproximadamente 2 GB de pesos, por lo que se espera un consumo de 3-4 GB con cache KV incluida (estimacion basada en el tamano, no en datos del autor).
- GPU recomendadas: el autor menciona el rango "4-16 GB GPU / Mac" para su familia Compact/Edge v4, no especificamente para este modelo; no se listan GPU concretas (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 y superiores, y en Mac con Apple Silicon; no confirmado por el autor para este checkpoint concreto.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado para las evaluaciones del autor). El notebook de Colab enlazado apunta a T4.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF | 3,09 B | no disponible | IFEval strict 0.60; GSM8K flexible 0.45 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens segun documentacion publica del base, no confirmado en la informacion proporcionada | IFEval strict 0.53 (segun evaluacion del autor) | Apache 2.0 | Safetensors y GGUF comunitarios |
| Abliteracion ingenua de Qwen2.5-3B-Instruct | 3,09 B | no disponible | IFEval strict 0.50 (segun evaluacion del autor) | Apache 2.0 | Repos comunitarios |
| Tenet-3B-Qwen2.5-Unslop-v1 (BF16 padre) | 3,09 B | no disponible | IFEval strict 0.60 | Apache 2.0 | Safetensors en Hugging Face |

La comparativa se limita a variantes del mismo checkpoint base, ya que la informacion disponible no incluye otros modelos de 3B comparables con datos medidos.

## Limitaciones y advertencias

- El fine-tune de de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaria; el despliegue en produccion requiere filtros de seguridad externos.
- GSM8K strict match es 0.00 y accuracy 0.00, con solo 0.45 en extraccion flexible: el razonamiento matematico es debil y no debe usarse para calculo fiable.
- Los benchmarks son declarados por el autor con `verified: false` en el model-index; no han sido verificados de forma independiente.
- La evaluacion se realizo sobre el checkpoint BF16 padre; el autor afirma que la cuantizacion CKA retiene las cifras dentro del ruido, pero no se publican resultados por variante de cuantizacion.
- Idiomas soportados limitados a en, zh, ru; el castellano no figura en la lista.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificar el archivo GGUF.
- La model card contiene enlaces promocionales y de pago (Pro Pack, creditos Foundry); no afectan a la licencia Apache 2.0 del modelo, pero conviene separar el contenido tecnico del comercial.
- El autor publica un DOI de Zenodo para el informe de sistemas y otro para el paper v4; la revision por pares no esta indicada en la informacion disponible.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de factualidad en los datos proporcionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab T4: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
