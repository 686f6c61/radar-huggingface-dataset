# hksharma2004/citeqa-qwen3-4b-sft

## Resumen

citeqa-qwen3-4b-sft es un ajuste fino supervisado (SFT) de Qwen3-4B-Instruct-2507, desarrollado por el usuario hksharma2004 para la competición White Circle Halo. El modelo está especializado en question answering con citas verificables (grounded QA): responde exclusivamente a partir de las secciones de documento que recibe en el prompt y cierra cada afirmación con una cita copiada literalmente de la sección correspondiente. Cuando ninguna sección contiene la respuesta, devuelve exactamente la cadena `Not found in the provided documents.`.

Se trata de la primera etapa de entrenamiento del modelo finalmente presentado a la competición, citeqa-qwen3-4b-grpo-h1-wc, que parte de este checkpoint y aplica después un stage de GRPO offline. El modelo conserva la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros, y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia práctica está en el control de alucinaciones en pipelines RAG: sobre 108 preguntas held-out de 41 documentos no vistos en entrenamiento, eleva la precisión con grounding del 60,49 % al 91,98 % y reduce la tasa de citas alucinadas del 15,2 % al 2,33 % respecto al modelo base, manteniendo el rendimiento general en MMLU-Pro, GSM8K y BFCL prácticamente intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste LoRA SFT fusionado en pesos completos |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros, y se obtiene mediante LoRA SFT con rango 64 aplicado a todas las proyecciones de atención y MLP, posteriormente fusionado en pesos completos. El entrenamiento se realizó durante 2 épocas con learning rate 1e-4 sobre el dataset hksharma2004/citeqa-sft, en una única GPU H100 sobre Modal. La infraestructura de entrenamiento empleada es Halo (whitecircle/halo).

El objetivo del ajuste es enseñar al modelo un formato de respuesta estrictamente extractivo y citacional: cada afirmación debe terminar con una cita copiada palabra por palabra de la sección proporcionada, y las preguntas sin respuesta en el contexto deben rechazarse con una cadena fija. Este checkpoint sirve además como punto de partida del stage de GRPO offline del modelo presentado a la competición, y las respuestas de los datasets de GRPO se muestrearon a partir de él. El formato de prompt exacto se documenta en la model card del modelo GRPO presentado.

## Capacidades

- Generación de texto con grounding documental: responde solo a partir de las secciones de documento incluidas en el prompt.
- Citación literal: cada claim se cierra con una cita copiada palabra por palabra de la sección fuente.
- Rechazo controlado: devuelve exactamente `Not found in the provided documents.` ante preguntas no respondibles con el contexto dado.
- Question answering multi-turno en formato conversacional (tag `conversational` en el repo).
- Integración en pipelines RAG: el modelo está diseñado como etapa de generación sobre contexto recuperado.
- Conserva las capacidades generales del base: MMLU-Pro 56,33 %, GSM8K 92,44 %, BFCL 93,0 % e IFEval 82,44 % según la evaluación del autor.
- Soporte de tool calling heredado del base (BFCL evaluado, sin degradación apreciable).
- Idiomas: únicamente inglés.

## Casos de uso

- Atención al cliente sobre base documental: el modelo responde consultas usando únicamente los fragmentos de manual o FAQ recuperados, y cita la sección exacta, lo que permite auditar cada respuesta antes de mostrarla al usuario.
- Asistentes RAG en entornos regulados: en sectores como seguros, banca o farmacéutica, la cita literal y la tasa reducida de citas alucinadas (2,33 %) facilitan la trazabilidad exigida por los procesos de compliance.
- Búsqueda documental interna: dado un conjunto de secciones de contratos o políticas internas, el modelo extrae la respuesta y la respalda con el texto exacto, reduciendo el trabajo de verificación manual.
- Verificación de afirmaciones (fact-checking asistido): el pipeline puede comprobar si una afirmación está respaldada por un documento y obtener la cita que lo demuestra, o el rechazo explícito si no lo está.
- Generación de respuestas con atribución en herramientas de soporte técnico: integrado en un backend con vLLM, permite servir respuestas citadas sobre documentación de producto con un throughput propio de un modelo de 4B.
- Filtro de abstención en pipelines de QA: su precisión de rechazo del 100 % (refusal precision 1,0) lo hace adecuado como etapa que descarta preguntas no cubiertas por la base documental antes de escalar a un humano.
- Base para ajuste posterior con RL: al ser el checkpoint de partida del stage GRPO del modelo presentado, sirve como referencia para reproducir o extender el pipeline de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 108 preguntas held-out de 41 documentos no vistos en entrenamiento (split test de hksharma2004/citeqa-eval), media de 3 semillas de evaluación, vLLM con temperatura 0,7, top_p 0,8 y top_k 20.

| Medida | Qwen3-4B-Instruct-2507 | Este modelo | Tras GRPO (presentado) |
|---|---|---|---|
| Grounded accuracy | 0,6049 | 0,9198 | 0,9228 |
| Citation validity | 0,5965 | 0,9643 | 0,9719 |
| Hallucinated citation rate | 0,152 | 0,0233 | 0,0139 |
| Answerable accuracy | 0,5688 | 0,9239 | 0,9384 |
| Refusal recall | 0,8125 | 0,8958 | 0,8333 |
| Refusal precision | 1,0 | 1,0 | 1,0 |
| IFEval (%) | 82,44 | 82,44 | 82,0 |
| MMLU-Pro (%) | 55,0 | 56,33 | 57,0 |
| GSM8K (%) | 93,44 | 92,44 | 92,67 |
| BFCL (%) | 92,83 | 93,0 | 92,67 |

Según el autor, este checkpoint rechaza preguntas no respondibles con más frecuencia que el modelo presentado y cita con menor fiabilidad que este.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 8-9 GB para los 4.022 millones de parámetros más overhead de activaciones y KV cache; el repo ocupa 8,1 GB en safetensors.
- En cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: H100 (la usada por el autor para entrenamiento), A100 40/80 GB para serving de alta concurrencia; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 12 GB o más en cuantización de 8 bits; en 4 bits puede caber en 8 GB.
- Opciones de despliegue: vLLM (usado por el autor en la evaluación), TGI (tag text-generation-inference en el repo), transformers, y previsiblemente llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Grounded accuracy (eval del autor) |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-sft (este) | 4,02 B | no disponible | SFT para QA con citas | Apache 2.0 | 0,9198 |
| citeqa-qwen3-4b-grpo-h1-wc | 4,02 B | no disponible | SFT + GRPO para QA con citas | Apache 2.0 | 0,9228 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4 B | no disponible | LLM generalista | Apache 2.0 | 0,6049 |

La comparación con alternativas externas de la misma categoría (por ejemplo, otros modelos pequeños especializados en QA con atribución) no está disponible en la información proporcionada. Los tres modelos de la tabla comparten la misma arquitectura base, por lo que la comparación mide el efecto del ajuste, no diferencias arquitectónicas.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado en castellano ni en otros idiomas.
- Dependencia del contexto: fuera del formato de secciones documentales esperado, el comportamiento extractivo y de rechazo puede degradarse; el formato de prompt exacto solo está documentado en la model card del modelo GRPO presentado.
- Menor fiabilidad de citas que el modelo final: tasa de citas alucinadas del 2,33 % frente al 1,39 % del checkpoint tras GRPO.
- Menor recall de rechazo que el modelo final (0,8958 frente a 0,8333 en el presentado, aunque el autor señala que este rechaza más), lo que implica distinto equilibrio entre abstención y cobertura.
- Riesgo de alucinación residual: aunque reducido, el 2,33 % de citas inválidas implica que un porcentaje de respuestas cita texto que no aparece literalmente en la fuente; se recomienda un verificador de citas en producción (el autor publica uno en su Space).
- Evaluación limitada: 108 preguntas de 41 documentos, un tamaño de test reducido que limita la significación estadística de las diferencias.
- Sin datos publicados de contexto máximo, cuantizaciones ni latencia, lo que dificulta el dimensionamiento de producción sin pruebas propias.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; es un modelo de competición con 90 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo presentado a la competición (SFT + GRPO): https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-sft
- Dataset de evaluación: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Space con writeup, ejemplos y verificador de citas: https://huggingface.co/spaces/hksharma2004/citeqa
- Repositorio de Halo (infraestructura de entrenamiento): https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
