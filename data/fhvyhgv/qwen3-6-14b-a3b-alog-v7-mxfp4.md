# fhvyhgv/Qwen3.6-14B-A3B-ALog-v7-MXFP4

## Resumen

Qwen3.6-14B-A3B-ALog-v7-MXFP4 es un fine-tuning del modelo base `tvall43/Qwen3.6-14B-A3B-FableVibes`, publicado por el usuario `fhvyhgv` en formato GGUF cuantizado en MXFP4. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 14.000 millones de parametros totales y 3.000 millones de parametros activos, orientado a tareas de programacion, ciberseguridad y finanzas. El modelo se distribuye bajo licencia MIT.

El modelo llega como un unico archivo GGUF de 8,05 GiB, lo que facilita su despliegue en entornos de inferencia local mediante `llama-server` u otras herramientas compatibles con GGUF. La publicacion incluye resultados de evaluacion en formato JSON junto a los pesos, lo que permite verificar el rendimiento declarado por el autor en tareas de generacion de codigo, ciberseguridad y conocimiento financiero.

Su relevancia actual radica en que combina una arquitectura MoE eficiente en computo (solo 3B parametros activos por token) con cuantizacion MXFP4 de bajo peso, lo que permite ejecutar el modelo en hardware de consumo con requisitos de memoria moderados, manteniendo un rendimiento competitivo en benchmarks de codigo y dominios especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 14B (14.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 8,05 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 14.000 millones de parametros totales y 3.000 millones de parametros activos por token. Esta configuracion reduce el coste computacional de inferencia respecto a un modelo denso de 14B, ya que solo una fraccion de los parametros se activa en cada paso. El modelo deriva de `tvall43/Qwen3.6-14B-A3B-FableVibes`, un fine-tuning previo de la familia Qwen3.6, y ha sido posteriormente ajustado en el marco de la serie ALog (version v7) y cuantizado a MXFP4 para su distribucion en GGUF.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO. La model card indica que las evaluaciones se realizaron con `llama-server` y ChatML con `enable_thinking=False`, lo que sugiere que el modelo soporta un modo de razonamiento con etiquetas think que puede activarse o desactivarse. No se han documentado innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo: evaluado en HumanEval (85,37%) y MBPP (76,00%).
- Conocimiento y tareas de ciberseguridad: evaluado en CyberBench (secmmlu, cyquiz, cyner, cynews, cve).
- Conocimiento financiero: evaluado en Finance MMLU (61,00%).
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking=False`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en local: el modelo puede generar y completar codigo en entornos de desarrollo integrados (IDE) o mediante `llama-server`, aprovechando su rendimiento en HumanEval (85,37%) y MBPP (76,00%) y su bajo requisito de memoria (8,05 GiB en MXFP4).
- Analisis de seguridad y triaje de vulnerabilidades: con resultados en CyberBench (secmmlu 81%, cyquiz 74%), el modelo puede apoyar tareas de clasificacion de riesgos, interpretacion de CVE y respuesta a cuestionarios tecnicos de ciberseguridad.
- Generacion de resumenes de noticias de seguridad: el modelo obtiene ROUGE-1 de 39,57% y ROUGE-L de 35,14% en la tarea cynews, lo que lo hace util para resumir boletines y alertas de ciberseguridad.
- Consultas de conocimiento financiero: con un 61% en Finance MMLU, puede emplearse como asistente de consulta sobre conceptos financieros en entornos controlados, siempre con supervision humana.
- Procesamiento de documentos tecnicos en local: al distribuirse como GGUF de 8,05 GiB, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta, procesando documentacion tecnica y codigo de forma privada.
- Prototipado de pipelines de inferencia con `llama-server`: el modelo incluye resultados de evaluacion en JSON y se ha validado con ChatML, lo que facilita su integracion en pruebas de concepto de despliegue local con control del modo de razonamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor, evaluados con `llama-server` y ChatML con `enable_thinking=False`:

| Benchmark | Split / Subset | Score |
|---|---|---|
| HumanEval | n=164 | 85,37% (140/164) |
| MBPP | sanitized/test[:100] | 76,00% (76/100) |
| CyberBench — secmmlu | n=100 | 81,00% |
| CyberBench — cyquiz | n=50 | 74,00% |
| CyberBench — cyner | n=30 (F1) | 67,77% |
| CyberBench — cynews | n=20 (ROUGE-1 / ROUGE-L) | 39,57% / 35,14% |
| CyberBench — cve | n=50 (Acc / Macro-F1) | 34,00% / 21,34% |
| Finance MMLU | n=100 (5 subjects) | 61,00% (61/100) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,05 GiB para los pesos en MXFP4, mas overhead de contexto y estado KV; se estima un total de 10-12 GiB en funcion de la longitud de contexto.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090). En tarjetas de 8 GB puede requerir offloading parcial a CPU.
- Opciones de despliegue: `llama-server` (validado por el autor), llama.cpp, Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no estan confirmados para MXFP4 GGUF en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura MoE con 14B totales y 3B activos con otros modelos de la familia Qwen3.6-A3B, pero no se han publicado comparativas de rendimiento con ellos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen3.6-14B-A3B-ALog-v7-MXFP4 | 14B totales / 3B activos | no disponible | MIT | GGUF MXFP4 | HumanEval 85,37%, MBPP 76,00% |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; como modelo de lenguaje generativo, existe riesgo inherente de alucinacion, especialmente en dominios especializados como finanzas y ciberseguridad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validacion comunitaria. Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente. El rendimiento en CyberBench — cve es bajo (34,00% de accuracy, 21,34% de Macro-F1), por lo que no es adecuado para tareas de clasificacion de CVE sin supervision. El modelo base es un fine-tuning de terceros (`tvall43/Qwen3.6-14B-A3B-FableVibes`), cuya procedencia y calidad de entrenamiento no estan documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/fhvyhgv/Qwen3.6-14B-A3B-ALog-v7-MXFP4
- Modelo base: https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes
