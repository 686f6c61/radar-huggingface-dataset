# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-32B publicado por el autor mr-andrey-isachenko dentro de su linea de trabajo Tenet (v2). El modelo hereda la arquitectura transformer densa de Qwen3-32B, con 32.762.123.264 parametros totales, y se distribuye bajo licencia Apache-2.0 en formatos safetensors y GGUF, con variantes cuantizadas en FP8 y recetas Q4_K_M orientadas a despliegue con vLLM, llama.cpp, Ollama y LM Studio.

El objetivo declarado del ajuste es mejorar el cumplimiento de instrucciones ("unslop"), la integridad del razonamiento en modo thinking y el comportamiento en tareas agenticas, de tool use y de generacion de codigo/SQL. Para ello el autor emplea tecnicas de su propio pipeline (etiquetado como Lancet, Contrast-TriAnchor, GRPO y RLVR) y publica evaluaciones propias bajo la denominacion Tenet OpenEvals ejecutadas con vLLM.

Su relevancia practica radica en que ofrece un modelo de 32B con contexto y capacidades heredadas de Qwen3-32B, pero con un enfasis explicito en reducir derivas de formato y en mantener coherencia en cadenas de razonamiento largas, algo critico en pipelines de agentes y en entornos donde la salida debe ser estrictamente parseable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8, GGUF F16, GGUF CKA-Q4_K_M (4,952 bpw de receta / 4,896 bpw realizado) |
| Idiomas soportados | en, zh, ru (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-32B, un transformer denso de 32.762 millones de parametros. Sobre esa base, el autor aplica un pipeline de ajuste propio denominado Tenet v2, que combina las etapas identificadas en la model card como H15, H16, H14+ y H17. Los tags y datasets asociados indican el uso de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, junto con tecnicas de GRPO (Group Relative Policy Optimization) y RLVR (Reinforcement Learning with Verifiable Rewards).

La innovacion tecnica destacable es el enfasis en "unslop" (reduccion de muletillas y derivas de formato) y en la integridad del razonamiento en modo thinking: la model card reporta un 100 % de integridad de cadena de pensamiento (etiquetas think) y un 100 % de unslop en los artefactos evaluados. Tambien se menciona una receta de cuantizacion propia (CKA-Q4_K_M) con metadatos de imatrix, y un informe de sistemas con DOI (10.5281/zenodo.24845085) junto con un paper v4 (DOI 10.5281/zenodo.24945467). No se especifican en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento en modo thinking con integridad de cadena de pensamiento declarada al 100 % en las evaluaciones del autor.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Generacion de codigo y SQL; el autor incluye un dataset especifico de RLVR para SQL de incidentes (Tenet-Incident-SQL-RLVR) y reporta 6/6 puertas de SQL de solo lectura superadas.
- Cumplimiento estricto de instrucciones (IFEval) con enfasis en formatos parseables.
- Capacidades matematicas y de resolucion de problemas (MATH-500, GSM8K).
- Capacidades de conocimiento general y cientifico (MMLU-Pro, GPQA Diamond).
- No se mencionan capacidades de vision ni de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con cumplimiento estricto de instrucciones (IFEval prompt-level strict 0,8447), lo que reduce respuestas fuera de formato en flujos con plantillas.
- Agentes con tool calling en produccion: su soporte de function calling y razonamiento multi-paso permite integrarlo en orquestadores de agentes donde cada llamada debe devolver JSON valido y coherente con el esquema.
- Generacion y revision de SQL en entornos de operaciones: el ajuste RLVR sobre SQL de incidentes lo hace adecuado para asistentes de diagnostico que consultan bases de datos en modo solo lectura.
- Asistentes de codigo en pipelines de CI/CD: puede generar parches, explicar errores y proponer tests, con salidas mas estables gracias al entrenamiento "unslop".
- Razonamiento matematico asistido: con un 0,9219 de accuracy en GSM8K y 0,748 en MATH-500, es util para tutoria o resolucion de problemas con verificacion posterior.
- Evaluacion de calidad de instrucciones y formatos: util como modelo de referencia para comparar cumplimiento de instrucciones en pipelines internos, dado su enfasis en strict accuracy.
- Despliegue en local o air-gapped: las variantes GGUF Q4_K_M (aprox. 4,9 bpw) permiten ejecutarlo con llama.cpp u Ollama en estaciones de trabajo sin GPU de datacenter, manteniendo el comportamiento de razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,844732 |
| IFEval | Instruction-level Strict Accuracy | 0,888489 |
| MATH-500 | Accuracy | 0,748 |
| GSM8K | Strict Match | 0,809704 |
| GSM8K | Accuracy | 0,921911 |
| GSM8K | Flexible Extract | 0,921911 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,40404 |
| MMLU-Pro | Accuracy | 0,654762 |

Ademas, la model card reporta metricas internas del pipeline Tenet: Crest = 4,3593 (< 25,0), FP8 re-leakage = 2,5579 %, 100,0 HP (24/24 artefactos validos), 100 % de integridad de etiquetas think, 100 % unslop y 6/6 de SQL de solo lectura. La unica puerta no superada es house_artifact_classification_rate[i1_cka_q4_k_m] con 97,92 HP (23/24 semillas con imatrix superpuesto).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 65 GB de pesos mas overhead de KV cache; requiere al menos 80 GB para contexto amplio.
- VRAM estimada en FP8: aproximadamente 33 GB de pesos; encaja en una A100 40GB o H100 80GB con margen para KV cache.
- VRAM estimada en GGUF Q4_K_M (4,9 bpw): aproximadamente 20-22 GB de pesos; viable en RTX 4090 (24 GB) con contexto moderado, y en configuraciones de 32 GB o superiores con contexto largo.
- GGUF F16: aproximadamente 65 GB; no cabe en GPU consumer.
- GPU recomendadas: H100 80GB o A100 80GB para BF16/FP8 en produccion; A100 40GB para FP8 con contexto contenido; RTX 4090 o RTX 6000 Ada para Q4_K_M.
- Opciones de despliegue: vLLM (formato recomendado por el autor para BF16/FP8), llama.cpp, Ollama y LM Studio mediante los GGUF del repositorio complementario Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El autor recomienda como formatos de despliegue CKA-Q4_K_M o BF16/FP8 para la variante de 32B v2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32,76B | no disponible | Apache-2.0 | Fine-tune de Qwen3-32B con enfasis en unslop, thinking y SQL/agentes |
| Qwen/Qwen3-32B (base) | 32,76B | no disponible en la informacion | Apache-2.0 | Modelo base oficial; sin el ajuste Tenet v2 |
| Qwen3-14B | 14B | no disponible en la informacion | Apache-2.0 | Alternativa mas ligera de la misma familia, menor huella de VRAM |
| Llama-3.3-70B-Instruct | 70B | no disponible en la informacion | Llama 3.3 Community License | Mayor escala, requiere hardware superior; licencia no Apache |

La comparativa con modelos de terceros se limita a datos de familia; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo verified: false en el model-index).
- La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta de los datasets, lo que dificulta evaluar riesgo de sobreajuste o contaminacion.
- El soporte multilingue se limita a ingles, chino y ruso segun los metadatos; no se garantiza calidad en castellano.
- No se especifica la longitud de contexto efectiva en la informacion disponible; conviene validarla antes de usarlo en tareas de contexto largo.
- Riesgo de alucinacion inherente a modelos de 32B; el enfasis en cumplimiento de formato no elimina errores factuales.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-32B y los datasets derivados deben revisarse por si imponen condiciones adicionales.
- La cuantizacion Q4_K_M presenta una tasa de fallo del 2,08 % en la puerta house_artifact_classification_rate con imatrix superpuesto; el autor recomienda BF16/FP8 o CKA-Q4_K_M puro para produccion.
- El ecosistema Tenet (pipeline Lancet, Foundry, SecGym-Eval) es propio del autor y de menor adopcion que el ecosistema oficial de Qwen; el soporte comunitario puede ser limitado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- Repositorio GGUF complementario: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
