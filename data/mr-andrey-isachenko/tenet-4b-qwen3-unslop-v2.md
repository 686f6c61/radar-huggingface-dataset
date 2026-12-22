# mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2

## Resumen

Tenet-4B-Qwen3-Unslop-v2 es un ajuste fino (fine-tune) del modelo Qwen/Qwen3-4B de Alibaba, publicado por el autor independiente mr-andrey-isachenko dentro de la familia Tenet v2. El modelo conserva la arquitectura transformer densa de Qwen3-4B (4.022.468.096 parametros) y se distribuye bajo licencia Apache 2.0 en formatos safetensors y GGUF, con soporte declarado para vLLM, transformers y endpoints compatibles con OpenRouter.

El ajuste se centra en tres frentes: integridad de las etiquetas think en el razonamiento encadenado (cadena de pensamiento), reduccion de "slop" y rechazos innecesarios, y mejora de capacidades agenticas (tool calling, SQL de solo lectura y generacion de codigo). El autor declara haber aplicado una tecnica propia denominada "Tri-Anchor Lancet surgery" junto con GRPO con ventana doble calibrada por longitud, y publica resultados propios en IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro.

Su relevancia practica radica en que ofrece un modelo de ~4B parametros, ejecutable en GPU de consumo, con enfoque explicito en fiabilidad de formato y comportamiento agentico, un nicho donde los fine-tunes pequenos suelen fallar por colapso de longitud o fuga de etiquetas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3), GGUF Q4_K_M (i1-CKA-Q4_K_M), safetensors en precision completa |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parametros con modo de razonamiento mediante etiquetas think. Sobre esa base, el autor aplica lo que denomina "Tri-Anchor Lancet surgery" segmentada por fases: un ancla de autocorreccion de CoT, un ancla de razonamiento y un ancla de herramientas/SQL. El entrenamiento combina GRPO (Group Relative Policy Optimization) con "Dual-Window Length-Calibrated Gated GRPO", disenado para evitar el colapso de longitud durante el RL y mantener la integridad de las etiquetas think.

El autor declara el uso de tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset. Se menciona tambien una cuantizacion GGUF calibrada por dominio ("Domain-Calibrated i1-CKA-Q4_K_M") y una medicion de "re-leakage" en subespacio FP8 E4M3 del 2.49%. El autor afirma que el modelo supera 10 de 10 puertas de publicacion, con 100% de integridad de etiquetas think, 0.0% de colapso de longitud y 0.0% de slop/rechazo segun sus propias metricas.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento encadenado con etiquetas think, con integridad declarada del 100% en las pruebas del autor.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y uso de herramientas en varios turnos.
- Generacion de SQL de solo lectura (el autor reporta 6/6 en pruebas de SQL read-only).
- Generacion de codigo.
- Matematicas y resolucion de problemas cuantitativos (GSM8K, MATH-500).
- Reduccion de rechazos y de respuestas "slop" (relleno) segun las metricas del autor.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Agentes de codigo en pipelines CI/CD: el modelo soporta tool calling y generacion de codigo, por lo que puede integrarse en flujos que invocan herramientas (ejecutar tests, consultar repositorios) y devuelven parches o diagnosticos.
- Asistentes de analisis SQL de solo lectura: el autor declara 6/6 en pruebas de SQL read-only, lo que lo hace adecuado para entornos donde el modelo consulta bases de datos en modo lectura y genera informes sin riesgo de escritura.
- Atencion al cliente automatizada: al ser un modelo conversacional de ~4B con soporte multilingue (en, zh, ru) y bajo indice de rechazo declarado, puede gestionar conversaciones multi-turno en entornos con presupuesto de GPU limitado.
- Tutoria matematica y resolucion de problemas: con 78.0% en GSM8K y 70.2% en MATH-500 (metricas del autor), es util para asistentes educativos que explican el paso a paso con etiquetas think.
- Evaluacion de instrucciones y formato estricto: con 80.6% de precision estricta a nivel de prompt en IFEval, encaja en tareas donde la salida debe cumplir un formato exacto (JSON, plantillas, campos obligatorios).
- Despliegue en GPU de consumo o portatil: al ser un modelo de 4B con GGUF Q4_K_M, puede ejecutarse en GPUs de 8-12 GB o en Mac con llama.cpp/Ollama para prototipado local.
- Clasificacion y extraccion de informacion en ruso o chino: el soporte declarado de esos idiomas lo hace util para tareas de extraccion estructurada en esos mercados.

## Benchmarks y rendimiento

Resultados declarados por el autor (fuente: Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.805915 |
| IFEval | Instruction-level Strict Accuracy | 0.859712 |
| MATH-500 | Accuracy | 0.702 |
| GSM8K | Strict Match | 0.88931 |
| GSM8K | Accuracy | 0.780136 |
| GSM8K | Flexible Extract | 0.780136 |
| GPQA Diamond | Accuracy | 0.343434 |
| GPQA Diamond | Zero-shot Accuracy | 0.343434 |
| MMLU-Pro | Accuracy | 0.563492 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB en FP16/BF16 para los 4.022 millones de parametros; ~4-5 GB en cuantizacion Q4_K_M; ~4 GB en FP8 E4M3.
- GPU recomendadas: A100, H100, L40S para produccion con vLLM; RTX 4090, RTX 3090, RTX 4080 para inferencia local en precision completa o FP8.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y en Apple Silicon con 8 GB unificados o mas.
- Opciones de despliegue: vLLM (el autor evalua con vLLM), transformers, llama.cpp y Ollama mediante los GGUF publicados; endpoints compatibles con OpenRouter segun los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-4B-Qwen3-Unslop-v2 | ~4B | no disponible | Apache 2.0 | Fine-tune de Qwen3-4B con foco en etiquetas think y agentico |
| Qwen/Qwen3-4B (base) | ~4B | no disponible | Apache 2.0 | Modelo base oficial de Alibaba |
| Llama 3.2 3B Instruct | ~3B | no disponible | Llama 3.2 Community | Alternativa de tamano similar, sin modo think nativo |
| Gemma 3 4B | ~4B | no disponible | Gemma Terms | Alternativa de Google, licencia no Apache |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse como orientativos.
- GPQA Diamond con 34.3% de precision indica un rendimiento limitado en razonamiento cientifico de nivel avanzado, coherente con un modelo de 4B.
- El soporte multilingue declarado se limita a ingles, chino y ruso; el espanol no figura entre los idiomas soportados.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- El modelo es un fine-tune de terceros sobre Qwen3-4B; su comportamiento puede divergir del modelo base en tareas no cubiertas por el ajuste.
- Riesgo de alucinacion propio de modelos de 4B en tareas de conocimiento factual y matematicas complejas.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones de la licencia del modelo base Qwen3-4B.
- Las metricas de "0.0% slop" y "100% integridad de etiquetas think" son afirmaciones del autor sin auditoria externa.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-4B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
