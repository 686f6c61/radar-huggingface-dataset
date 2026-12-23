# Maani/ARN.QWN3.8-27B

## Resumen

Maani/ARN.QWN3.8-27B es un repositorio de cuantizaciones GGUF no uniformes del modelo multimodal Qwen/Qwen3.8-27B, generadas con los métodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) desarrollados por el DASLab del Institute of Science and Technology Austria (ISTA). El repositorio redistribuye los pesos publicados originalmente en ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF, e incluye el proyector de visión (`mmproj`) en BF16 para uso multimodal imagen-texto.

A diferencia de la cuantización uniforme, cada tensor recibe un tipo de cuantización distinto asignado mediante una búsqueda basada en gradientes que reparte la precisión según la sensibilidad por tensor bajo un presupuesto de tamaño total. El resultado son ficheros GGUF estándar que funcionan sin modificaciones en llama.cpp, Ollama y LM Studio. El modelo base tiene 26.895.998.464 parámetros (~27B) y el repositorio ocupa 31,2 GB.

La relevancia actual radica en que ofrece puntos operativos de 2,50 a 3,50 bits por peso (8,4 GB a 11,8 GB) con pérdida de calidad mínima frente al BF16, además de builds opcionales con cabeza MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) con cabeza Multi-Token Prediction (MTP) opcional; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF no uniforme GSQ-RCO: IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); proyector de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); safetensors no disponible en este repo |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un modelo multimodal de tipo imagen-texto con 26,9 mil millones de parámetros. Este repositorio no entrena el modelo desde cero: aplica cuantización post-entrenamiento sobre los pesos del modelo base. No se dispone de información sobre la arquitectura interna (número de capas, dimensiones, mecanismo de atención), los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO.

La innovación técnica reside en el pipeline de cuantización. GSQ realiza cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits. RCO asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en espacio logit que permite optimizar directamente sobre la pérdida de la tarea sin hiperparámetros específicos de la restricción. Además, cada cuantización tiene una variante `-mtp` (unos 0,35 GB más grande) que incluye la cabeza Multi-Token Prediction para decodificación especulativa en llama.cpp, sin alterar la calidad de los pesos.

## Capacidades

- Generación de texto conversacional y razonamiento (pipeline `image-text-to-text`).
- Comprensión de imágenes: el fichero `mmproj-Qwen3.8-27B-BF16.gguf` (0,9 GB) aporta el codificador de visión y el proyector para uso multimodal.
- Decodificación especulativa mediante la cabeza MTP en las builds `-mtp`, que acelera la inferencia en llama.cpp.
- Ejecución en llama.cpp, Ollama y LM Studio sin modificaciones.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: la variante IQ2_XS (8,4 GB) permite ejecutar un modelo de 27B en GPU de 12-16 GB de VRAM, algo inviable con los pesos BF16 (~54 GB).
- Servidor de inferencia multimodal en producción: combinando cualquier cuantización con el `mmproj` BF16 se obtiene un endpoint imagen-texto que responde a consultas sobre imágenes en llama.cpp o LM Studio.
- Aceleración de inferencia con decodificación especulativa: usar las builds `-mtp` en llama.cpp para reducir la latencia por token sin cambiar la calidad respecto a la build sin MTP.
- Evaluación de métodos de cuantización: el repositorio sirve como referencia reproducible para comparar GSQ-RCO frente a cuantizaciones uniformes y Unsloth Dynamic (UD) sobre wikitext2, C4, FineWeb-Edu y tareas zero-shot.
- Asistente conversacional local: el tag `conversational` y el formato GGUF permiten integrarlo en Ollama como chatbot local sin conexión a la nube.
- Investigación sobre asignación de precisión por tensor: los pesos resultantes permiten estudiar cómo RCO reparte los tipos de cuantización según la sensibilidad de cada tensor bajo presupuesto de tamaño.
- Prototipado de aplicaciones de razonamiento y código: la model card cita resultados en AIME25 y LiveCodeBench v6, lo que indica uso previsto en tareas de matemáticas y programación.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas para la variante IQ3_S frente al modelo base BF16:

| Metrica | IQ3_S | BF16 base | Diferencia |
|---|---|---|---|
| AIME25 | 100.00 | 100.00 | 0.00 |
| LiveCodeBench v6 | 85.71 | 85.71 | 0.00 |
| GPQA-Diamond | no disponible | no disponible | dentro de 0.51 puntos |

Además, la model card indica que IQ2_S iguala al modelo base en AIME25 e IQ2_XS supera al baseline BF16 en evaluación zero-shot. También se reportan evaluaciones de perplejidad en wikitext2, C4 y FineWeb-Edu, y la media de cinco tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande y una quinta no especificada en el extracto), pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,4 GB (IQ2_XS, 2,50 bpw) y 11,8 GB (IQ3_S, 3,50 bpw) para los pesos; añadir ~0,9 GB si se usa el proyector de visión y ~0,35 GB en builds `-mtp`, más la caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño de pesos, encajan en GPU consumer de 12-16 GB (por ejemplo, RTX 4070 Ti / 4080 / 4090) y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: sí, en las cuatro cuantizaciones publicadas, siempre que se disponga de al menos ~10-12 GB de VRAM libre.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (soportados explícitamente); vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles; la model card incluye un gráfico de decodificación especulativa con la cabeza MTP, pero sin cifras en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Maani/ARN.QWN3.8-27B | 26.895.998.464 | no disponible | GGUF GSQ-RCO (2,50-3,50 bpw) | apache-2.0 | Redistribución de ISTA-DASLab; multimodal con `mmproj` |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 26.895.998.464 | no disponible | GGUF GSQ-RCO | apache-2.0 | Fuente original de los pesos |
| Qwen/Qwen3.8-27B (BF16) | 26.895.998.464 | no disponible | safetensors | no disponible | Modelo base sin cuantizar, ~54 GB |
| Cuantizaciones Unsloth Dynamic (UD) del mismo base | 26.895.998.464 | no disponible | GGUF | no disponible | Usadas como referencia en la evaluación de la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del base, hereda los sesgos del modelo Qwen3.8-27B.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 2-3 bits puede degradar la fidelidad en tareas fuera de las evaluadas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el tag de idiomas del Hub figura como no disponible.
- Restricciones de licencia: apache-2.0, lo que permite uso comercial con atribución; conviene verificar la licencia del modelo base Qwen3.8-27B, que no está indicada en la información proporcionada.
- Caveat de producción: las builds `-mtp` añaden ~0,35 GB y solo aportan decodificación especulativa en llama.cpp; el proyector de visión es un fichero separado en BF16 que debe cargarse junto a la cuantización para uso multimodal.
- La model card contiene texto de plantilla sin rellenar (marcadores `[swap]` y comentarios HTML), por lo que algunos campos descriptivos pueden estar incompletos.
- El repositorio es una redistribución de ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF; la autoría técnica de los métodos corresponde al DASLab del ISTA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maani/ARN.QWN3.8-27B
- Repositorio fuente de los pesos: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- Organización DASLab: https://github.com/IST-DASLab
