# mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF

## Resumen

Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF es la versión cuantizada con GGUF (quants i1 con imatrix) del modelo Tenet-30B-A3B-GLM4.7-Unslop-v3, desarrollado originalmente por mr-andrey-isachenko y cuantizado por mradermacher. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 31.221.488.576 parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token (según la nomenclatura A3B del nombre). El modelo base incorpora innovaciones orientadas a uso agéntico: tool calling, codificación, razonamiento multi-paso y decodificación especulativa mediante MTP (multi-token prediction).

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de 30B con activación dispersa en hardware de consumo, gracias a la amplia gama de cuantizaciones GGUF publicadas (desde i1-Q2_K de 11,6 GB hasta i1-Q6_K de 25,8 GB). El modelo base está publicado bajo licencia Apache 2.0, lo que facilita su uso comercial, y soporta tres idiomas declarados: inglés, chino y ruso.

El autor de la cuantización, mradermacher, es un conocido contribuidor de la comunidad que publica versiones GGUF de modelos abiertos, en este caso con quants ponderados mediante imatrix para mejorar la calidad en tamaños reducidos. El repositorio incluye tanto los archivos GGUF como el fichero imatrix para que otros puedan generar sus propias cuantizaciones.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; etiquetas adicionales: fp8, mtp, speculative-decoding |
| Parametros totales | 31.221.488.576 |
| Parametros activos | aproximadamente 3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de imatrix) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo i1); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de Mixture of Experts, según se desprende de la nomenclatura A3B (aproximadamente 3.000 millones de parámetros activos sobre 31.221 millones totales). El modelo base incorpora las etiquetas fp8 (probablemente cuantización FP8 para el checkpoint original), mtp (multi-token prediction, empleado para decodificación especulativa) y speculative-decoding. Estas características apuntan a un diseño orientado a latencia baja y throughput alto en inferencia, típico de modelos agénticos.

En cuanto al entrenamiento, la model card del modelo base declara el uso de los datasets Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, y la etiqueta grpo sugiere que se empleó Group Relative Policy Optimization como método de ajuste por refuerzo. La etiqueta unslop hace referencia a una metodología de limpieza o refinamiento del comportamiento del modelo (eliminación de respuestas de baja calidad). No se dispone de información sobre el número de tokens de entrenamiento ni la composición exacta del dataset. La cuantización i1 con imatrix utiliza una matriz de importancia para ponderar la cuantización de los tensores, lo que mejora la calidad respecto a quants estáticos del mismo tamaño.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversational).
- Razonamiento agéntico y multi-paso (etiqueta agentic).
- Tool calling y function calling (etiqueta tool-use).
- Generación y asistencia en código (etiqueta coding).
- Entrenamiento con GRPO, lo que sugiere capacidades de razonamiento reforzado.
- Soporte de decodificación especulativa mediante MTP (multi-token prediction).
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y despliegue en vLLM y OpenRouter.

## Casos de uso

- Asistente de código en producción: el modelo soporta tool calling y está etiquetado como coding, por lo que puede integrarse en pipelines de CI/CD para revisión automática de parches, generación de tests o resolución de incidencias con acceso a herramientas externas.
- Agente autónomo multi-paso: gracias a las etiquetas agentic y tool-use, puede orquestar flujos con llamadas a APIs, consulta de bases de datos y razonamiento encadenado, adecuado para automatización de tareas de soporte técnico.
- Análisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL y resolución de incidentes, útil para asistentes de observabilidad y diagnóstico en entornos DevOps.
- Atención al cliente multilingüe: con soporte para inglés, chino y ruso, puede gestionar conversaciones multi-turno en estos idiomas, aunque no se dispone de datos sobre la longitud de contexto.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (19,0 GB) e i1-Q4_K_S (17,9 GB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, como la RTX 4090, usando llama.cpp u Ollama.
- Inferencia de baja latencia en servidores: la combinación de MoE con aproximadamente 3.000 millones de parámetros activos y decodificación especulativa MTP reduce el coste por token, adecuado para servir a múltiples usuarios en vLLM.
- Evaluación comparativa de calidad de cuantizaciones: el fichero imatrix publicado permite a investigadores generar sus propios quants y comparar la degradación de calidad entre tamaños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de quant): desde aproximadamente 12 GB (i1-Q2_K, 11,6 GB) hasta aproximadamente 26 GB (i1-Q6_K, 25,8 GB); el quant recomendado i1-Q4_K_M ocupa 19,0 GB.
- GPU recomendadas: para los quants mayores (Q5_K_M, Q6_K) se recomienda A100 40 GB, H100 o RTX 4090 de 24 GB; para quants medios (Q4_K_M, Q4_K_S) una RTX 4090 o RTX 3090 de 24 GB es suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con quants hasta Q4_K_M; en GPUs de 16 GB con IQ3_S o Q3_K_M; en GPUs de 12 GB con Q2_K (calidad reducida).
- Opciones de despliegue: llama.cpp, Ollama, vLLM (para el modelo base en safetensors/fp8), TGI y endpoints compatibles (etiqueta endpoints_compatible); OpenRouter aparece como plataforma de servicio.
- Latencia y throughput estimados: no disponible; la arquitectura MoE con aproximadamente 3.000 millones de parámetros activos y MTP sugiere latencias bajas, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tenet-30B-A3B-GLM4.7-Unslop-v3 (este) | 31,2 B | ~3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas de ~30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría en la documentación proporcionada; se indica "no disponible" para evitar inventar datos.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la información disponible; al ser un modelo entrenado con datasets propios y GRPO, pueden persistir sesgos de los datos de entrenamiento.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de fidelidad.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide garantizar conversaciones o documentos largos.
- Limitaciones de idioma: solo se declaran inglés, chino y ruso; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datasets empleados.
- Caveat para producción: los quants de menor tamaño (Q2_K, IQ3) degradan la calidad; para uso crítico se recomienda Q4_K_M o superior. La información sobre el modelo base es escasa (sin benchmarks ni contexto), por lo que se recomienda validación empírica antes de desplegar.

## Enlaces

- Repositorio Hugging Face (este quant): https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Quants estáticos: https://huggingface.co/mradermacher/Tenet-30B-A3B-GLM4.7-Unslop-v3-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Tenet-30B-A3B-GLM4.7-Unslop-v3-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de quants: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre quants de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
