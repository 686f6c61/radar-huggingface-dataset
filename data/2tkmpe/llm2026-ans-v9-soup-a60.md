# 2tkmpe/llm2026-ans-v9-soup-a60

## Resumen

`2tkmpe/llm2026-ans-v9-soup-a60` es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario 2tkmpe como proyecto final del curso "LLM講座2 2026". El modelo está especializado en generación de respuestas para sistemas de RAG (Retrieval-Augmented Generation) sobre una base de datos de Wikipedia en japonés. Se construyó mediante la fusión de dos adaptadores LoRA entrenados de forma independiente sobre el mismo modelo base, combinados mediante promedio de pesos (model soup) con una ponderación de 0,40 para `ans_v5_soup_ac4_best` y 0,60 para `ans_v9_fresh`.

El modelo hereda la arquitectura de Qwen3.5-0.8B, con aproximadamente 873 millones de parámetros totales según los pesos en safetensors. Su propósito es responder preguntas en japonés utilizando contextos recuperados de Wikipedia, lo que lo hace adecuado para pipelines de RAG en ese idioma. Es un modelo de nicho, con un volumen de descargas muy bajo (26) y sin datos publicados de benchmarks, por lo que su relevancia práctica es limitada fuera del contexto académico para el que fue creado.

La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial, aunque las condiciones de los datasets de entrenamiento (CC BY-SA 4.0) introducen obligaciones de atribución y compartir igual que deben tenerse en cuenta en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parámetros. Sobre este modelo base se aplicaron dos procesos independientes de ajuste fino con LoRA, cuyos pesos resultantes se fusionaron y posteriormente se promediaron mediante model soup. La combinación final asigna un 40% del peso al adaptador `ans_v5_soup_ac4_best` y un 60% al adaptador `ans_v9_fresh`. Todo el procesamiento, entrenamiento y fusión se realizó de forma mecánica en Google Colab, sin intervención humana en la creación o edición de datos.

Los datos de entrenamiento provienen de varios conjuntos de preguntas y respuestas en japonés: JSQuAD y JaQuAD (ambos CC BY-SA 4.0), NIILC QA, JEMHopQA (RIKEN), auto-wiki-qa (cl-nagoya) y fragmentos de Wikipedia distribuida del dataset `bumbuboon/llm-course-final-2026`. Los datos fueron filtrados y reformateados mecánicamente en prompts de RAG QA, incluyendo preguntas sintéticas de comparación y de tipo multi-hop bridge generadas por reglas. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

## Capacidades

- Generación de respuestas en japonés condicionadas a contextos recuperados (RAG QA).
- Respuesta a preguntas de tipo extractivo y de comparación, entrenadas con JSQuAD, JaQuAD y JEMHopQA.
- Manejo de preguntas multi-hop bridge, según los datos sintéticos de auto-wiki-qa.
- Generación de texto general heredada del modelo base Qwen3.5-0.8B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de lo implícito en las preguntas multi-hop.
- Capacidades multilingües limitadas al japonés según la model card; el modelo base podría tener otras, pero no se confirma.
- No se documentan modos especiales como thinking mode, visión o audio.

## Casos de uso

- Respuesta a preguntas sobre Wikipedia en japonés: el modelo está entrenado específicamente para recibir fragmentos de Wikipedia como contexto y generar una respuesta concisa, lo que encaja en un pipeline RAG con recuperación de pasajes.
- Sistemas de atención al cliente en japonés con base de conocimiento: puede integrarse en un flujo donde se recuperan documentos internos y el modelo genera la respuesta final al usuario, aunque su tamaño reducido limita la complejidad de las consultas.
- Evaluación académica de técnicas de model soup: sirve como ejemplo reproducible de fusión de adaptadores LoRA sobre un modelo pequeño, útil en cursos o experimentos de ajuste fino.
- Prototipado rápido de RAG en local: al tener menos de mil millones de parámetros, puede ejecutarse en hardware modesto para pruebas de concepto antes de escalar a modelos mayores.
- Generación de respuestas extractivas en pipelines de búsqueda documental: adecuado para tareas donde la respuesta debe ceñirse al contexto recuperado y no requiere razonamiento profundo.
- Experimentación con preguntas multi-hop en japonés: los datos sintéticos de bridge questions permiten evaluar la capacidad del modelo para encadenar información de varios pasajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 3-4 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, unos 0,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con PyTorch, siempre que se conviertan los pesos a los formatos soportados (el repo solo incluye safetensors).
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,8B, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ans-v9-soup-a60 | 873 M | no disponible | Apache 2.0 | Hugging Face (26 descargas) | Especializado en RAG QA en japonés, sin benchmarks |
| Qwen/Qwen3.5-0.8B | ~873 M | no disponible | Apache 2.0 | Hugging Face | Modelo base, capacidades generales, sin ajuste específico |
| Modelos RAG QA en japonés de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

## Limitaciones y advertencias

- El modelo solo declara soporte para japonés; su uso en otros idiomas no está garantizado y probablemente degrade.
- No hay benchmarks publicados, por lo que se desconoce su rendimiento real frente al modelo base o a alternativas.
- Riesgo de alucinación: como todo modelo generativo, puede inventar información aunque se le proporcione contexto; no se documentan mecanismos de mitigación.
- Sesgos: al entrenarse con datos de Wikipedia y QA en japonés, puede heredar sesgos de esas fuentes; no se documentan análisis de sesgo.
- Restricciones de licencia: aunque el modelo es Apache 2.0, los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir igual sobre obras derivadas; conviene revisar la compatibilidad en uso comercial.
- El modelo fue creado en un contexto académico y con un volumen de descargas muy bajo, por lo que no hay evidencia de robustez en producción.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido, lo que limita su uso en flujos complejos.
- El tamaño del repo (1,8 GB) sugiere que los pesos están en fp32 o fp16; no se incluyen cuantizaciones oficiales, lo que requiere conversión manual para despliegue eficiente.

## Enlaces

- Hugging Face: https://huggingface.co/2tkmpe/llm2026-ans-v9-soup-a60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
