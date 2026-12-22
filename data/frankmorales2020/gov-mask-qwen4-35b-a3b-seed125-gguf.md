# frankmorales2020/gov-mask-qwen4-35b-a3b-seed125-gguf

## Resumen

`gov-mask-qwen4-35b-a3b-seed125-gguf` es una cuantización GGUF en Q8_0 de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario frankmorales2020. El autor ha aplicado una técnica propia denominada gov_mask, consistente en unidades aprendidas por tarea (64 unidades por tarea, sin LoRA ni PEFT) que se fusionan en los expertos compartidos de las capas 34 a 39 del modelo base congelado. El resultado es un modelo de lenguaje de aproximadamente 56.400 millones de parámetros totales en formato GGUF de unos 60 GB.

El propósito declarado del autor es la clasificación de amenazas de ciberseguridad en cinco tareas: correos de phishing (A), spam por SMS (B), URL maliciosas (C), tipo de vulnerabilidad CVE (D) y anomalías en logs BGL (E). El archivo GGUF publicado corresponde únicamente a la vista de la tarea E, porque la fusión activa las unidades de las cinco tareas para cualquier entrada. Las cabezas de clasificación lineal se distribuyen por separado en `gov_mask_heads.pt`, de modo que el GGUF por sí solo es un modelo de lenguaje, no un clasificador.

La relevancia de esta ficha es limitada y experimental: se trata de un artefacto de investigación con una sola semilla, sin licencia declarada, sin idiomas declarados y con verificación parcial (el autor solo comprobó la tarea E con la librería gguf-tpu en JAX con int8 sobre GPU; no verificó llama.cpp, las tareas A a D con este archivo ni entradas adversarias).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen/Qwen4-35B-A3B), con unidades gov_mask fusionadas en expertos compartidos de capas 34-39 |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); cabezas de clasificación en float32 (`gov_mask_heads.pt`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (Q8_0) y PyTorch (`gov_mask_heads.pt`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B congelado y le añade unidades gov_mask aprendidas de forma continua (continual learning) para cinco tareas de ciberseguridad. Cada tarea aporta 64 unidades que se fusionan en los expertos compartidos de las capas 34 a 39, sin emplear LoRA ni PEFT. El autor reporta cero olvido catastrófico entre tareas: la métrica "Forgetting" es 0.00 en las cinco tareas A-E y el cambio máximo de logit es 0.00e+00, lo que indica que la fusión no altera las salidas de las tareas previamente aprendidas en el modo con identificador de tarea.

El entrenamiento se realizó con una única semilla (seed 125) y en modo task-ID. La evaluación reportada por el autor muestra exactitud de 96,00 (A), 98,40 (B), 97,60 (C), 98,80 (D) y 100,00 (E), con una media de 98,16. Las cabezas de clasificación lineales operan sobre `layer_norm([mean ; last token])` del estado oculto final. El autor verificó la tarea E con la librería gguf-tpu (JAX, int8, GPU) sobre 250 textos reservados, obteniendo 100,00, idéntico a la ejecución en PyTorch. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional como modelo de lenguaje base (heredada de Qwen4-35B-A3B).
- Clasificación de anomalías en logs BGL (tarea E) mediante la cabeza lineal separada en `gov_mask_heads.pt`.
- Clasificación de phishing en correos (A), spam SMS (B), URL maliciosas (C) y tipo de vulnerabilidad CVE (D) solo en la vista PyTorch por tarea, no con este GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Clasificación de anomalías en logs BGL: el GGUF combinado con la cabeza `gov_mask_heads.pt["heads"]["E"]` permite etiquetar líneas de log como normales o anómalas; el autor reporta 100,00 de exactitud en 250 textos reservados, lo que lo hace adecuado para prototipos de monitorización de sistemas HPC.
- Investigación en aprendizaje continuo sin olvido: el artefacto sirve como referencia reproducible para estudiar la fusión de unidades por tarea en expertos compartidos de un MoE, con métricas de olvido nulas reportadas.
- Generación de texto auxiliar en pipelines de seguridad: al ser un modelo de lenguaje Q8_0 de ~60 GB, puede emplearse para resumir o reformular alertas generadas por los clasificadores, siempre que se asuma que la vista fusionada está optimizada para la tarea E.
- Evaluación comparativa de cuantizaciones GGUF: el archivo Q8_0 permite medir la degradación de las cabezas de clasificación al pasar de PyTorch a GGUF, como hizo el autor con gguf-tpu.
- Docencia y demostración de técnicas gov_mask: los notebooks enlazados (`gov_mask_qwen4_35b_a3b.ipynb` y `gguf_new_test_final.ipynb`) permiten reproducir el flujo completo desde el modelo base hasta el GGUF.
- Integración experimental con llama.cpp: el ejemplo `inference-1` muestra la carga del GGUF con `llama_cpp.Llama` y `n_gpu_layers=-1`, útil para validar el despliegue en entornos con GPU antes de adoptar la vista por tarea en PyTorch.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (exactitud por tarea, en modo task-ID):

| Tarea | Just learned | After all | Forgetting | Max logit change | Head only |
|---|---|---|---|---|---|
| A Phishing emails | 96.00 | 96.00 | 0.00 | 0.00e+00 | 97.60 |
| B SMS spam | 98.40 | 98.40 | 0.00 | 0.00e+00 | 98.80 |
| C Malicious URLs | 97.60 | 97.60 | 0.00 | 0.00e+00 | 96.80 |
| D CVE vulnerability type | 98.80 | 98.80 | 0.00 | 0.00e+00 | 95.60 |
| E BGL log anomalies | 100.00 | 100.00 | 0.00 | 0.00e+00 | 99.20 |
| Last task (E) | 100.00 | 100.00 | 0.00 | 0.00e+00 | 99.20 |
| Mean | 98.16 | 98.16 | 0.00 | 0.00e+00 | 97.60 |

Verificación independiente del autor con gguf-tpu (JAX, int8, GPU): 100,00 en 250 textos reservados de la tarea E, igual que en PyTorch. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa unos 60 GB, por lo que se requiere al menos ~60 GB de VRAM para cargarlo completo en GPU; con descarga parcial a CPU (`n_gpu_layers` reducido) puede ejecutarse en configuraciones mixtas.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU. No cabe en RTX 4090 (24 GB) ni en GPUs de consumo de 24-48 GB sin offload a CPU.
- Despliegue: llama.cpp (ejemplo `inference-1` con `llama_cpp.Llama`), gguf-tpu (JAX, int8, GPU) para la verificación de la cabeza de clasificación. vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gov-mask-qwen4-35b-a3b-seed125-gguf | 56.376.690.560 totales | no disponible | 98,16 de media en 5 tareas de ciberseguridad (autor) | no disponible | GGUF Q8_0 + cabezas PyTorch |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible | no disponible | no disponible | pesos base |
| Alternativas de clasificación de ciberseguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Una sola vista: la fusión activa las unidades de las cinco tareas para cualquier entrada, por lo que este archivo GGUF solo es exacto para la tarea E (anomalías en logs BGL). Para las tareas A a D con garantía de cero olvido se necesita la vista por tarea en PyTorch.
- Las cabezas de clasificación están separadas en `gov_mask_heads.pt`; el GGUF por sí solo es un modelo de lenguaje, no un clasificador.
- Verificación parcial: el autor no comprobó llama.cpp, ni las tareas A a D con este archivo, ni entradas adversarias.
- Una única semilla (seed 125) y modo task-ID, lo que limita la generalización de los resultados.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- El autor lo describe explícitamente como un clasificador para investigación, no como una solución completa de ciberseguridad.

## Enlaces

- Hugging Face: https://huggingface.co/frankmorales2020/gov-mask-qwen4-35b-a3b-seed125-gguf
- Notebook 1: https://github.com/frank-morales2020/AST/blob/main/gov_mask_qwen4_35b_a3b.ipynb
- Notebook 2: https://github.com/frank-morales2020/AST/blob/main/gguf_new_test_final.ipynb
- Artículo: https://medium.com/ai-simplified-in-plain-english/from-original-to-gguf-gov-mask-on-qwen4-5c5ae8af81de
