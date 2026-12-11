# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF es la distribucion en formato GGUF, con cuantizaciones ponderadas por imatrix, del modelo Tenet-30B-A3B-GLM4.7-Unslop-v3 desarrollado por mr-andrey-isachenko. Se trata de un ajuste fino de tipo MoE (Mixture of Experts) sobre zai-org/GLM-4.7-Flash, con 31.221.488.576 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi la nomenclatura A3B). El trabajo de cuantizacion lo firma mradermacher, un actor habitual en la publicacion de variantes GGUF de modelos abiertos.

El modelo esta orientado a tareas agenticas, uso de herramientas (tool-use), generacion de codigo y conversacion multi-turno. Segun la informacion disponible, el ajuste aplica GRPO y tecnicas de "unslop" (eliminacion de sesgos estilisticos y respuestas genericas) sobre el modelo base, e incorpora soporte de decodificacion especulativa mediante MTP (multi-token prediction) y FP8 para despliegue en vLLM. La licencia es Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un MoE de 30B en hardware de gama alta consumer mediante GGUF, con un catalogo amplio de cuantizaciones que van desde 11,6 GB (i1-Q2_K) hasta 25,8 GB (i1-Q6_K). El repositorio tiene 5.278 descargas y esta etiquetado para transformers, vLLM y OpenRouter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), base zai-org/GLM-4.7-Flash 30B-A3B |
| Parametros totales | 31.221.488.576 |
| Parametros activos | ~3B (nomenclatura A3B; valor exacto no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix): Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; tambien version estatica en repo separado |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |
| Tamano del repo | 243,9 GB |
| Fecha de creacion | 2026-11-28 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 31.221 millones de parametros totales y aproximadamente 3.000 millones activos por token, derivado de zai-org/GLM-4.7-Flash 30B-A3B. La informacion disponible indica que el ajuste "Unslop-v3" se entrena con GRPO (Group Relative Policy Optimization) sobre tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El objetivo declarado es reducir el "slop" estilistico (respuestas genericas, verbosas o evasivas) y mejorar el comportamiento agentico y de uso de herramientas. La informacion menciona una reduccion de slop de -16,67 puntos porcentuales (de 50,0 % a un valor inferior no especificado) y que el 93,95 % de los expertos permanecen intactos respecto al modelo base.

Entre las innovaciones tecnicas destacadas en las etiquetas y la model card figuran el soporte de MTP (multi-token prediction) para decodificacion especulativa, el uso de FP8 para despliegue en vLLM, y la compatibilidad con OpenRouter. No se dispone de datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni la presencia de RLHF/DPO mas alla de GRPO. Esta version concreta es una cuantizacion GGUF con imatrix (i1), que aplica una matriz de importancia para preservar la calidad en cuantizaciones bajas.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento agentico y multi-step reasoning, segun las etiquetas "agentic" del modelo.
- Uso de herramientas y function calling (tool-use), con soporte declarado para integracion en pipelines agenticos.
- Generacion de codigo y tareas de programacion (tag "coding").
- Consultas SQL e integracion en flujos de datos, a partir del dataset Tenet-Incident-SQL-RLVR.
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Despliegue optimizado en vLLM con FP8 y compatibilidad con OpenRouter.
- Reduccion de respuestas genericas ("unslop") orientada a respuestas mas concisas y directas.
- No se ha confirmado soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con un comportamiento entrenado para evitar respuestas evasivas, lo que reduce la verbosidad en produccion.
- Agentes autonomos con tool calling: su entrenamiento agentico y su soporte de function calling permiten integrarlo en orquestadores de agentes que encadenan llamadas a APIs, busquedas y operaciones de fichero.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o sugerencias de refactor, con la ventaja de ejecutarse en GGUF sobre hardware consumer.
- Asistencia en operaciones de bases de datos: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para generar y depurar consultas SQL en escenarios de incidentes.
- Despliegue en local o en el borde: las cuantizaciones i1-Q4_K_M (19,0 GB) e i1-Q5_K_M (22,3 GB) permiten ejecutar el modelo en una sola GPU consumer de 24 GB o en configuraciones multi-GPU modestas.
- Evaluacion comparativa de calidad de cuantizaciones: el catalogo de 16 cuantizaciones permite medir el impacto de la compresion en tareas agenticas y de codigo dentro de un mismo modelo.
- Prototipado rapido con llama.cpp u Ollama: el formato GGUF y la presencia de un fichero imatrix facilitan la experimentacion sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica concreta es la reduccion de slop de -16,67 puntos porcentuales (50,0 % a un valor inferior) y el 93,95 % de expertos intactos, ambos sin detalle metodologico suficiente para una tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K ~11,6 GB; i1-IQ3_S ~13,7 GB; i1-Q4_K_M ~19,0 GB; i1-Q5_K_M ~22,3 GB; i1-Q6_K ~25,8 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en vLLM con FP8; RTX 4090 (24 GB) para cuantizaciones hasta Q5_K_M; RTX 3090 (24 GB) para Q4_K_M e inferiores.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q2_K, IQ3), en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (modelo base en FP8), TGI no confirmado; el repo incluye fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponibles; el soporte de MTP y decodificacion especulativa deberia mejorar el throughput respecto a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (este) | 31,2B | ~3B | no disponible | Apache 2.0 | GGUF, safetensors |
| zai-org/GLM-4.7-Flash 30B-A3B (base) | ~30B | ~3B | no disponible | no disponible | safetensors |
| Alternativas MoE de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la informacion disponible; el ajuste "unslop" puede alterar el estilo pero no garantiza la eliminacion de sesgos.
- Limitaciones de idioma: solo se declaran en, zh y ru; el castellano no figura como idioma soportado oficialmente.
- Longitud de contexto no disponible, lo que impide planificar despliegues con ventanas largas.
- Las cuantizaciones bajas (Q2_K, IQ3) degradan la calidad; el propio autor recomienda IQ3_XXS sobre Q2_K y IQ3_S sobre Q3_K*.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, no confirmada en la informacion.
- El repositorio tiene 0 likes y 5.278 descargas, lo que sugiere una validacion comunitaria limitada.
- El modelo base y los datasets son de un autor individual (mr-andrey-isachenko), sin respaldo de una organizacion consolidada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
