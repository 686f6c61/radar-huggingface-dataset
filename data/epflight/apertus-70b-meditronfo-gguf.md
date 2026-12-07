# EPFLiGHT/Apertus-70B-MeditronFO-GGUF

## Resumen

Apertus-70B-MeditronFO-GGUF es la versión cuantizada a 4 bits del modelo médico Apertus-70B-MeditronFO, desarrollado por el laboratorio LiGHT de la EPFL. Se trata de un modelo de lenguaje especializado en medicina y ámbito clínico, construido sobre la arquitectura Apertus de 70.600 millones de parámetros y publicado bajo licencia Apache 2.0 como parte del proyecto MeditronFO, una iniciativa de LLM médico "fully open" (datos, pesos y pipeline auditables). El repositorio incluye únicamente el archivo GGUF en cuantización Q4_K_M (43,8 GB) junto con la matriz de importancia (imatrix) empleada para generarla.

El modelo resuelve el problema de disponer de un LLM médico de gran tamaño ejecutable en hardware de consumo o en GPUs de gama alta con memoria limitada: el archivo de 44 GB cabe en un Mac con 64 GB de memoria unificada o en GPUs con 48 GB o más en total. La cuantización se ha realizado con llama.cpp (convert_hf_to_gguf.py, llama-imatrix y llama-quantize) y está pensada para su uso con llama.cpp y llama-server.

Es relevante ahora porque el ecosistema de LLM médicos abiertos y auditables es escaso, y este modelo ofrece pesos, dataset y pipeline documentados bajo una licencia permisiva, además de una cuantización con métricas de fidelidad publicadas (divergencia KL media de 0,024 frente al modelo bf16). La longitud de contexto no se especifica en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Apertus (transformer; detalles completos no disponibles en la información proporcionada) |
| Parámetros totales | 70.599.864.384 (70,6 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M con importance matrix (imatrix incluida para generar otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |
| Tamaño del archivo | 43,8 GB (Q4_K_M); imatrix 54 MB |
| Modelo base | EPFLiGHT/Apertus-70B-MeditronFO |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo base es Apertus-70B-MeditronFO, un LLM médico de 70,6 mil millones de parámetros construido sobre la arquitectura Apertus. La información disponible no detalla la composición interna de la arquitectura (número de capas, atención, posible uso de atención lineal u otras innovaciones), por lo que esos datos deben consultarse en la model card del modelo de precisión completa y en el preprint asociado (arXiv 2605.16215, "MeditronFO: An Auditable Pipeline for Clinical LLMs"). El modelo está especializado en medicina y se ha entrenado con el corpus MeditronFO, publicado como dataset EPFLiGHT/fully-open-meditron.

La versión GGUF se ha generado con llama.cpp (commit 08dc1ce) mediante convert_hf_to_gguf.py, llama-imatrix y llama-quantize. La matriz de importancia se calculó sobre 300 conversaciones (419.000 tokens) del corpus MeditronFO (Curated QA, Synthetic Curated QA y viñetas sintéticas), renderizadas con la plantilla de chat. El modelo usa la plantilla de chat de Apertus de llama.cpp (models/templates/Apertus-8B-Instruct.jinja), que reproduce el formato del modelo original; llama-server no acepta la plantilla original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, orientada a tareas médicas y clínicas.
- Respuesta a preguntas médicas (QA clínico) y generación de viñetas clínicas.
- Razonamiento sobre contenido sanitario, con soporte de conversaciones multi-turno mediante plantilla de chat.
- Uso como herramienta asistencial (assistive tool) para evaluación de tareas médicas, según la model card.
- Compatible con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp (llama-server, llama-cli).
- Capacidades de tool calling / function calling: no disponibles en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; no se indica soporte de otros idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso

- Asistencia a la evaluación de tareas médicas: el modelo está entrenado específicamente para medicina y puede emplearse como herramienta de apoyo en la evaluación de respuestas clínicas, tal como indica su uso previsto.
- Respuesta a preguntas clínicas en inglés: permite desplegar un asistente de QA médico sobre llama-server, con la plantilla de chat Apertus y temperatura 0,7, adecuado para prototipos de consulta sobre corpus médicos.
- Generación de viñetas clínicas sintéticas: útil para crear material de formación o datasets de evaluación, dado que el corpus de entrenamiento incluye viñetas sintéticas y el modelo está especializado en ese dominio.
- Investigación en LLM médicos auditables: al ser un modelo con pesos, dataset y pipeline abiertos, sirve para reproducir experimentos y auditar el comportamiento del modelo en entornos de investigación.
- Despliegue en hardware de consumo: gracias a la cuantización Q4_K_M (43,8 GB), puede ejecutarse en un Mac con 64 GB de memoria unificada o en GPUs con 48 GB o más, lo que facilita pruebas locales sin infraestructura de centro de datos.
- Integración en pipelines de llama.cpp: el archivo GGUF y la imatrix permiten generar cuantizaciones adicionales y adaptar el modelo a distintos presupuestos de memoria en producción.
- Evaluación comparativa de cuantizaciones: la imatrix publicada facilita crear variantes de cuantización y medir su fidelidad frente al modelo bf16 con llama-perplexity --kl-divergence.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo de 70B en la información disponible. La model card indica explícitamente que esta versión de 70B aún no ha sido evaluada en benchmarks. Solo se publican métricas de fidelidad de la cuantización frente al modelo bf16:

| Métrica (Q4_K_M vs bf16) | Valor |
|---|---:|
| Divergencia KL media | 0,024 |
| Mismo token top-1 | 94,3 % |
| Ratio de perplejidad | 1,028 |

Como referencia, la model card señala que la versión de 8B Q4_K_M (con divergencia KL de 0,051, mayor que la de 70B) obtiene resultados similares a su modelo bf16 en benchmarks médicos de elección múltiple y unos 2 puntos menos en HealthBench. No se dispone de cifras concretas de MMLU, HumanEval, GSM8K u otros benchmarks para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 44 GB para el archivo Q4_K_M; se recomienda margen adicional para el contexto y el runtime de llama.cpp.
- GPU recomendadas: GPUs con 48 GB o más en total (por ejemplo, A100 80 GB, H100, o configuraciones multi-GPU que sumen 48 GB o más).
- Cabe en GPU de consumo: no en una sola GPU de consumo típica (24 GB o menos); sí en un Mac con 64 GB de memoria unificada, según la model card.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con soporte para Apertus y flag --jinja; requiere una build de llama.cpp con soporte Apertus.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-70B-MeditronFO-GGUF (este) | 70,6 B | no disponible | Q4_K_M (43,8 GB) | Apache 2.0 | GGUF en Hugging Face |
| Apertus-8B-MeditronFO-GGUF | 8 B (aprox.) | no disponible | Q4_K_M | Apache 2.0 | GGUF en Hugging Face |
| Apertus-70B-MeditronFO (bf16) | 70,6 B | no disponible | bf16 | Apache 2.0 | Pesos completos en Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni de otros modelos médicos comparables (por ejemplo, Meditron u otros LLM clínicos) que permitan una comparación cuantitativa; esos datos figuran como no disponibles.

## Limitaciones y advertencias

- El contenido generado puede no ser factualmente preciso, lógicamente consistente o estar libre de sesgos presentes en los datos de entrenamiento, según advierte la propia model card.
- El modelo está especializado en medicina y su uso previsto es la evaluación de tareas médicas; debe emplearse como herramienta asistencial y no como fuente definitiva de información.
- Los usuarios deben verificar siempre la información importante y evaluar críticamente el contenido generado.
- Solo se declara soporte de inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- La longitud de contexto no está documentada en la información disponible, lo que limita la planificación de despliegues con ventanas largas.
- La versión de 70B no ha sido evaluada en benchmarks, por lo que su rendimiento real en tareas médicas no está cuantificado.
- La cuantización Q4_K_M introduce una divergencia respecto al modelo bf16 (KL media 0,024; 94,3 % de coincidencia en el token top-1), aceptable pero no nula.
- Requiere una build de llama.cpp con soporte Apertus y el flag --jinja; llama-server no acepta la plantilla de chat original del modelo.
- Licencia Apache 2.0: permisiva para uso comercial, pero sin garantías; conviene revisar las obligaciones de atribución.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/EPFLiGHT/Apertus-70B-MeditronFO-GGUF
- Modelo base de precisión completa: https://huggingface.co/EPFLiGHT/Apertus-70B-MeditronFO
- Versión 8B GGUF: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO-GGUF
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Preprint (arXiv): https://arxiv.org/abs/2605.16215
- Repositorio GitHub: https://github.com/EPFLiGHT/FullyOpenMeditron
- Sitio web del proyecto: https://meditron.light-laboratory.org/
- Colección en Hugging Face: https://huggingface.co/collections/EPFLiGHT/meditronfo
- Laboratorio LiGHT: https://www.light-laboratory.org/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- llama.cpp: https://github.com/ggml-org/llama.cpp
