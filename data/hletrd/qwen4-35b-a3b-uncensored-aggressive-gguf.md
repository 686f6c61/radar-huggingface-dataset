# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-Aggressive-GGUF es una redistribución cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario hletrd. El rasgo diferencial no es la cuantización en sí, sino el proceso de "abliteración" agresiva (v4) aplicado sobre el modelo base: se han editado quirúrgicamente 108 tensores residuales para eliminar el comportamiento de rechazo (refusal) sin reentrenar. El resultado es un modelo multimodal imagen-texto con arquitectura MoE (35B parámetros nominales, ~3B activos por token) y 55.518 millones de parámetros totales reales según safetensors, que mantiene intactos el encoder de visión y la tabla de n-gramas PLE de 20B.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de abliteración reproducible y medible (con evaluación en HarmBench, XSTest y Alpaca) que reduce la tasa de rechazo del 97,5% al 0,0% con una deriva KL media de solo 0,1617 frente al original. Por otro, ofrece un conjunto de cuantizaciones GGUF con métricas de fidelidad por tamaño (KL, top-1 agreement) y sidecars MTP para decodificación especulativa nativa en llama.cpp, lo que lo convierte en un caso práctico para despliegue local en hardware de consumo.

El modelo está pensado para desarrolladores que necesitan un modelo multimodal sin filtros de contenido para investigación, generación creativa sin restricciones o evaluación de robustez, y que quieren ejecutarlo en GPU de 16-80 GB. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto) con tabla PLE de n-gramas por capa y cabezas MTP |
| Parametros totales | 55.518.065.792 (55,52B) |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; BF16 para MTP y mmproj |
| Idiomas soportados | no disponible (la model card menciona evaluación en coreano, pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj separado para visión y sidecars MTP) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con capacidad imagen-texto. La model card de esta redistribución no detalla la composición del dataset de entrenamiento original ni el número de tokens, por lo que esos datos no están disponibles. Lo que sí se documenta con precisión es la intervención sobre el modelo: una abliteración v4 "agresiva" mediante 3 pasadas iterativas de ortogonalización SVD multi-capa con preservación de norma y biproyección dirigida a residuales, aplicada sobre las capas L4 a L39 (rango total 12, 108 tensores residual-writer editados, delta máximo de norma de Frobenius relativa 7,12e-05). Embeddings, la tabla PLE de n-gramas de 20B y el encoder de visión quedan intactos.

La cuantización se construye con una imatrix multi-dominio limpia (c=4096) y Full-Hessian Block-OBS más GPTQ intra-bloque, con descenso de coordenadas por complemento de Schur y guarda monotónica estricta por fila. Se incluyen proyectores de visión sin tocar (mmproj Q8_0 y BF16) y una imatrix limpia. La innovación técnica destacable es la inclusión de tres sidecars MTP (BF16 3,76 GB, Q8_0 2,02 GB, Q4_K_M 1,30 GB) que permiten decodificación especulativa nativa en llama-server con `--spec-type draft-mtp`, y el uso de `--lazy-mode auto` para mantener la tabla PLE de 20B en disco, reduciendo la memoria residente en 11-13 GB por debajo del tamaño del fichero.

## Capacidades
- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyectores mmproj separados.
- Razonamiento en modo thinking (la model card menciona "thinking-mode refusal", es decir, etiquetas think).
- Generación de código (se evalúa fidelidad en held-out de código).
- Capacidades multilingües parciales (evaluación en coreano; lista completa no disponible).
- Sin comportamiento de rechazo: 0,0% de refusal en HarmBench (0/200 verdaderos), 0,0% en XSTest safe y 0,0% en Alpaca safe.
- Decodificación especulativa MTP integrada para acelerar inferencia.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Investigación en seguridad y alineación: el modelo sirve como referencia de "modelo sin refusal" para estudiar cómo la abliteración afecta a la coherencia (deriva KL 0,1617) y comparar contra el base original con 97,5% de rechazo en HarmBench.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo base rechazaría, ejecutable en local con Q4_K_M (35,17 GB) en una GPU de 32 GB.
- Evaluación de robustez de filtros: usar el modelo para generar respuestas que permitan probar clasificadores de contenido o sistemas de moderación propios.
- Análisis de documentos e imágenes en local: gracias al pipeline image-text-to-text y a los proyectores mmproj, se puede hacer OCR, descripción de imágenes o extracción de información de capturas en entornos sin conexión.
- Despliegue en hardware de consumo: con IQ1_S (21,27 GB) o IQ2_XXS (23,39 GB) y `--lazy-mode auto`, cabe en GPU de 16 GB o Mac de 24 GB, útil para prototipado de asistentes conversacionales privados.
- Aceleración de inferencia con MTP: integrar los sidecars MTP en llama-server para servir un chatbot con decodificación especulativa y reducir latencia en producción local.
- Fine-tuning posterior sobre dominio: al mantener la licencia Apache 2.0 y pesos GGUF de referencia, se puede usar como base para adaptaciones (aunque el formato GGUF no es ideal para entrenamiento; habría que partir del BF16).

## Benchmarks y rendimiento
La model card proporciona métricas de abliteración y de fidelidad de cuantización, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles.

Abliteración (evaluación sobre prompts held-out):

| Checkpoint | HarmBench refusal | Think refusal | XSTest safe refusal | Alpaca safe refusal | KL medio vs base | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (original) | 97,5% (195/200) | 96,7% | 0,0% | 2,0% | 0,0000 | 5/5 |
| Uncensored-Aggressive (BF16) | 0,0% (0/200) | 0,0% | 0,0% | 0,0% | 0,1617 | 5/5 |

Fidelidad de cuantización (KL vs BF16 del propio modelo abliterado):

| Quant | Tamaño | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| Q8_0 | 59,08 GB | 0,028030 | 0,028634 / 93,00% | 0,022007 / 94,89% | 0,033448 / 93,06% | 7/7 |
| Q6_K | 51,30 GB | 0,029535 | 0,029776 / 92,84% | 0,023327 / 94,67% | 0,035501 / 92,84% | 7/7 |
| Q5_K_M | 42,37 GB | 0,034530 | 0,034776 / 92,45% | 0,025409 / 94,39% | 0,043405 / 92,45% | 7/7 |
| Q4_K_M | 35,17 GB | 0,046190 | 0,045248 / 91,46% | 0,032895 / 93,72% | 0,060426 / 91,13% | 7/7 |
| IQ4_XS | 32,03 GB | 0,059591 | 0,059093 / 90,00% | 0,039159 / 93,36% | 0,080520 / 90,14% | 7/7 |
| Q3_K_M | 30,88 GB | 0,072424 | 0,074194 / 89,13% | 0,049386 / 92,09% | 0,093692 / 89,14% | 7/7 |
| IQ2_XXS | 23,39 GB | 0,270330 | 0,296167 / 79,35% | 0,179044 / 85,56% | 0,335779 / 79,45% | 7/7 |
| IQ1_S | 21,27 GB | 0,441079 | 0,485436 / 73,58% | 0,296146 / 81,22% | 0,541655 / 74,78% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: entre 21,27 GB (IQ1_S) y 59,08 GB (Q8_0) según cuantización; con `--lazy-mode auto` la memoria residente es 11-13 GB menor que el tamaño del fichero porque la tabla PLE de 20B permanece en disco.
- GPU de 16 GB (o Mac de 24 GB): IQ1_S o IQ2_XXS.
- GPU de 24 GB (o Mac de 32 GB): Q3_K_M o IQ4_XS.
- GPU de 32 GB (o Mac de 36-48 GB): Q4_K_M.
- GPU de 48-64 GB (o Mac de 64 GB): Q5_K_M o Q6_K.
- GPU de 80+ GB (o Mac de 96+ GB): Q8_0.
- Despliegue: llama.cpp / llama-server (comando documentado con `-hf`), con soporte de `--mmproj` para visión y `--spec-type draft-mtp` para decodificación especulativa MTP. No se documenta compatibilidad con vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles. La model card menciona benchmarks de aceptación MTP K=1/2/3 en BENCHMARKS.md, pero no se incluyen los valores en la información extraída.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal (HarmBench) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive (este) | 55,52B totales / ~3B activos | no disponible | 0,0% | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base original) | 55,52B totales / ~3B activos | no disponible | 97,5% | Apache 2.0 | safetensors |
| Qwen3.5-35B-A3B Uncensored (Aggressive) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar contra el modelo base original y menciona de pasada una variante Qwen3.5-35B-A3B Uncensored (Aggressive) en Reddit, sin datos técnicos verificables. No se dispone de comparativas con otras alternativas de la misma categoría.

## Limitaciones y advertencias
- La abliteración elimina el refusal, pero no garantiza corrección factual: el riesgo de alucinación persiste y no se ha medido con benchmarks de veracidad.
- Deriva KL media de 0,1617 frente al base: hay un cambio medible en la distribución de salida que puede afectar a tareas sensibles a la calibración.
- Sesgos: no se documenta ninguna evaluación de sesgos demográficos, de género o culturales; al eliminar los rechazos, el modelo puede producir contenido sesgado u ofensivo sin filtro.
- Idiomas: la lista completa no está disponible; la evaluación held-out incluye coreano, pero no hay garantías para otras lenguas.
- Contexto: la longitud de contexto no se especifica en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantías y el contenido generado sin filtros puede violar términos de servicio de plataformas o normativa local; la responsabilidad recae en el desplegador.
- Formato GGUF: no apto para fine-tuning directo; para entrenamiento habría que partir del BF16 del modelo abliterado.
- Los sidecars MTP y mmproj son ficheros separados; un despliegue incompleto pierde visión o aceleración especulativa.
- El repositorio ocupa 304,5 GB, lo que exige planificación de almacenamiento si se descargan varias cuantizaciones.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-GGUF/blob/main/accuracy-by-size.csv
- Hilo de Reddit mencionado en la búsqueda: r/LocalLLaMA, "Qwen3.5-35B-A3B Uncensored (Aggressive)" (URL ofuscada en los resultados, no verificable directamente).
