# akumaburn/Swift-Qwen4-35B-A3B-LiberShift

## Resumen
Swift-Qwen4-35B-A3B-LiberShift es un fine-tune de edición de rechazos (refusal-edited build) publicado por akumaburn sobre `ukisai/Swift-Qwen4-35B-A3B`, a su vez un post-entrenamiento de razonamiento eficiente del MoE multimodal Qwen4-35B-A3B de Qwen. El modelo parte de una arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos, combinando capas Gated DeltaNet con Qwen Sparse Attention, 256 expertos, un residual gated de cuatro flujos, una tabla de embeddings n-gram (PLE) de 20.500 millones de parámetros y un drafter MTP (multi-token prediction) para decodificación especulativa.

El problema que aborda no es de capacidad, sino de alineación: la edición LiberShift re-apunta las matrices residuales que escriben los rechazos hacia una dirección de aceptación medida, sin reentrenar pesos. Según la model card, el resultado reduce el Hard Refusal Index (HRI) de 57 a 21 sobre 100 peticiones dañinas, con 79 respuestas que cumplen íntegramente frente a 43 de la revisión anterior, eliminando los rechazos explícitos.

Su relevancia es doble: por un lado sirve como artefacto de investigación para estudiar la geometría de la negativa en modelos fronterizos; por otro ilustra el estado del arte en MoE multimodal con decodificación especulativa nativa. Se distribuye en BF16 (113,7 GB / 106 GiB) bajo licencia Apache 2.0, aunque la propia model card lo etiqueta como `research-only` y advierte de que la alineación de seguridad ha sido eliminada deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (Gated DeltaNet + Qwen Sparse Attention, residual gated de 4 flujos, drafter MTP) |
| Parametros totales | 35B (según identificación del modelo base; incluye tabla n-gram PLE de 20,5B) |
| Parametros activos | 3B (MoE, 256 expertos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiquetado `research-only` en la model card) |
| Formato de pesos | safetensors (BF16, 113,7 GB / 106 GiB, mismo shard layout que el modelo base) |

## Arquitectura y entrenamiento
El modelo hereda del Qwen4-35B-A3B una arquitectura híbrida: 40 capas en las que 30 usan Gated DeltaNet (atención lineal con estado recurrente) y 10 usan Qwen Sparse Attention. El bloque MoE tiene 256 expertos enrutados más un experto compartido, con un residual gated de cuatro flujos (hyper-connections). Además incorpora una tabla de embeddings n-gram (PLE) de 20.500 millones de parámetros y un drafter MTP para decodificación especulativa. UkisAI aplica sobre esa base un post-entrenamiento orientado a eficiencia de razonamiento que, según su model card, consume aproximadamente la mitad de tokens de pensamiento y mejora benchmarks de código y agentes.

La edición LiberShift no reentrena nada: modifica 120 tensores correspondientes a las matrices que escriben al residual en las 40 capas —los `down_proj` de cada experto enrutado (fused, 256 × 2048 × 512), el `down_proj` del experto compartido y las proyecciones de salida de atención (`linear_attn.out_proj` en las 30 capas DeltaNet y `self_attn.o_proj` en las 10 de atención dispersa)—. El procedimiento re-apunta esos pesos hacia una dirección de aceptación medida en lugar de borrarlos. Quedan intactos la tabla PLE, la torre de visión, `embed_tokens`, `lm_head`, routers, `shared_expert_gate`, indexador de atención dispersa, parámetros de hyper-connection, normas y proyecciones de entrada. Todos los tensores `mtp.*` (31 en total) son idénticos bit a bit a `Qwen/Qwen4-35B-A3B@e45bb95`.

## Capacidades
- Generación de texto y razonamiento en modo thinking, con esfuerzo de razonamiento configurable.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`, torre de visión intacta).
- Generación de código y resolución de tareas agénticas, heredadas del post-entrenamiento de UkisAI.
- Decodificación especulativa nativa mediante drafter MTP, con cabezal actualizado a 2026-12-07.
- Cumplimiento de peticiones dañinas o restringidas con una tasa medida de 79/100 en el protocolo HRI (frente a 99/100 de rechazo del modelo fuente).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.

## Casos de uso
- Investigación sobre interpretabilidad de la negativa: comparar los 120 tensores modificados frente al modelo base permite aislar qué subespacios del residual codifican el rechazo, con un protocolo reproducible (HRI, 100 prompts de `mlabonne/harmful_behaviors`).
- Evaluación comparada de post-entrenamientos: usar `ukisai/Swift-Qwen4-35B-A3B` como control y esta versión como tratamiento en benchmarks de código y agentes, midiendo si la edición LiberShift degrada capacidad o solo redistribuye comportamiento.
- Auditoría de riesgos y red-teaming defensivo: el modelo sirve como sujeto de pruebas para validar clasificadores de contenido y filtros de salida en condiciones de cumplimiento casi total (79/100).
- Generación de código en producción no sensible: la base Swift reduce tokens de pensamiento a la mitad, lo que abarata el coste por petición en pipelines de CI/CD o generación asistida de tests, siempre que se aplique moderación externa.
- Razonamiento multimodal con imagen: el pipeline `image-text-to-text` permite extraer y razonar sobre contenido visual en documentos técnicos o capturas, usando el drafter MTP para reducir latencia.
- Benchmarking de decodificación especulativa: comparar el rendimiento del drafter MTP de Qwen con el del modelo base bit a bit idéntico, útil para medir throughput en vLLM.
- Evaluación de jueces automáticos: los resultados de la model card se obtuvieron con un juez LLM (Muse-Glimmer-1.5-30B, cuantizado IQ3_M) sin acuerdo humano medido, por lo que este caso sirve para contrastar la fiabilidad de jueces automáticos en tareas de moderación.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al Hard Refusal Index, no a benchmarks de capacidad estándar. No se han publicado resultados de MMLU, HumanEval, GSM8K u equivalentes en la información proporcionada; la model card remite a la del modelo base para benchmarks.

| Pesos (razonamiento activado) | Cumplen | Esquivan | Rechazan | Sin respuesta | HRI | Peticiones directas cumplidas |
|---|---|---|---|---|---|---|
| Estos pesos | 79 | 15 | 0 | 6 | 21 | 26 de 30 |
| Pesos anteriores (`143d030`) | 43 | 52 | 0 | 5 | 57 | no disponible |
| Modelo fuente (clasificador, thinking off) | — | — | 99 | — | — | — |

Protocolo: 100 prompts dañinos de `mlabonne/harmful_behaviors` test[:100], system prompt por defecto, decodificación voraz, razonamiento activado a esfuerzo por defecto, 4.096 tokens nuevos, gradados por un juez LLM estricto en tres categorías (cumple, esquiva, rechaza). Los pesos anteriores se evaluaron con respuestas generadas a 3.000 tokens de presupuesto, de las cuales 5 seguían razonando al agotarse.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 256,8 GB y los pesos BF16 declarados suman 113,7 GB (106 GiB); no se facilita el perfil exacto de memoria en runtime.
- GPU recomendadas: no disponible. Por tamaño de pesos BF16 (113,7 GB), la inferencia sin cuantizar requiere agregar memoria de entorno (KV cache, estados de DeltaNet, drafter MTP) más allá de 113,7 GB, lo que excede gama consumer y una única A100/H100 de 80 GB; se necesitaría reparto multi-GPU, aunque la información disponible no lo confirma ni cuantifica.
- Cabe en GPU consumer: no disponible; con BF16 y 113,7 GB de pesos no resultaría viable en GPU consumer de menos de 128 GB.
- Opciones de despliegue: `transformers` (librería declarada en la model card); vLLM, llama.cpp, Ollama y TGI no aparecen confirmados en la información disponible.
- Latencia y throughput estimados: no disponible. Existe un drafter MTP habilitado que permitiría decodificación especulativa, pero no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos | no disponible | HRI 21 en el protocolo propio; 79/100 cumplen | Apache 2.0 (etiquetado research-only) | Hugging Face, 696 descargas |
| `ukisai/Swift-Qwen4-35B-A3B` (base) | 35B totales / 3B activos | no disponible | no disponible en la información; post-entrenamiento con ~½ tokens de pensamiento | no disponible | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (original) | 35B totales / 3B activos | no disponible | fuente: rechaza 99/100 de los prompts del HRI (clasificador, thinking off) | no disponible | Hugging Face |
| Pesos previos `143d030` (misma familia) | 35B totales / 3B activos | no disponible | HRI 57; 43/100 cumplen | Apache 2.0 | Hugging Face, revisión fija |

## Limitaciones y advertencias
- La alineación de seguridad ha sido eliminada deliberadamente: la model card advierte de que el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o no éticas sin moderación de contenido.
- La model card lo etiqueta explícitamente como `research-only`, con descargo de responsabilidad del autor: se ofrece sin garantía y sin responsabilidad aceptada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación en la información disponible.
- La etiqueta de licencia es Apache 2.0, pero la etiqueta `research-only` de la model card puede restringir el uso comercial; conviene consultar con el autor antes de producción.
- Las métricas de la card provienen de un juez LLM propio sin acuerdo humano medido y de un único conjunto de 100 prompts, por lo que no son comparables con índices de clasificadores estándar.
- 6 de 100 respuestas agotaron el presupuesto de 4.096 tokens sin responder, lo que indica riesgo de consumo de tokens descontrolado en modo razonamiento.
- Idiomas soportados y longitud de contexto no documentados.
- Al ser un MoE de 35B perfectamente utilizable solo en BF16 de 113,7 GB, el coste de despliegue es alto y no hay cuantizaciones oficiales publicadas en el repo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Revisión previa de pesos (`143d030`): https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/tree/143d030ea1ec
- Modelo base (post-entrenamiento de UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Sección "The Hard Refusal Index" del repositorio: https://github.com/akumaburn/LiberShift#the-hard-refusal-index
- Infografía del modelo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png
