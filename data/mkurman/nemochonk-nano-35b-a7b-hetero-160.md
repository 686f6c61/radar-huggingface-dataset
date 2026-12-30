# mkurman/nemochonk-nano-35b-a7b-hetero-160

## Resumen

NemoChonk-Nano-35B-A7B-Hetero-160 es un modelo multimodal (vision + texto) de tipo Mixture-of-Experts (MoE) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por el usuario mkurman mediante la herramienta `llama-pruning`. Se trata de una compresion estructural del modelo base de 95B parametros hasta aproximadamente 36.7B parametros totales con unos 7B activos, reduciendo el peso nativo de 63.28 GB a 29.10 GB en formato `MXFP4 + BF16`.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de consumo: la variante GGUF cabe en una sola GPU de 24 GB (22.64 GiB incluyendo el proyector de vision). Incorpora la torre de vision Pixtral de 30 capas del modelo original, un tronco MoE hibrido GDP/DSA y una cabeza de prediccion multi-token (MTP) de 1 capa alineada con los estados ocultos del estudiante.

Es relevante porque demuestra que la poda no uniforme de expertos (Hetero-REAP) combinada con destilacion de logits desde el profesor de 95B permite recuperar calidad sin reentrenar los expertos ruteados, manteniendo intacta la capacidad de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal hibrido GDP/DSA con torre de vision Pixtral (30 capas) y cabeza MTP de 1 capa |
| Parametros totales | ~36.7B |
| Parametros activos | ~7B (top-10 expertos activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (E2M1 + UE8M0, bloque 32) en expertos ruteados; BF16 en interface MoE y proyector; GGUF con MXFP4 + Q8_0 y mmproj BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors consolidados (MXFP4 + BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` y aplica una compresion en tres fases. La fase 0 poda uniformemente los 28 bloques MoE de 512 a 160 expertos (de 14.336 a 4.480 expertos totales en el tronco) mediante `REAP` multidominio (coding, tool calling, razonamiento con etiquetas think y conocimiento del mundo), seguida de una restauracion de pesos en una sola pasada sin retropropagacion. La fase 1 aplica una asignacion no uniforme por bloque (`Hetero-REAP-160`, rango 120-256 expertos) mediante programacion dinamica sin escala (`solve_hetero_moe_dp`), dando mas expertos a bloques de atencion global y hubs de transicion (240-256) y menos a bloques GDP tardios (120), con el mismo presupuesto de 4.480 expertos.

La fase 2 realiza destilacion KL top-24 desde el profesor de 95B con pesos MXFP4 congelados, actualizando solo los 850.9M parametros BF16 de la interface MoE (gate, router_biases, routed_expert_{down,norm,up}, shared_experts) y los parametros residuales de 3 flujos. Los expertos ruteados supervivientes conservan exactamente sus bytes MXFP4 originales, `tok_embeddings` y `output` permanecen congelados, y la cabeza MTP se poda de 512 a 160 expertos y se alinea con los estados ocultos del estudiante. El resultado reportado: Knowledge-4 de 60.23%, perplexity de 3.198 frente a 3.259 del profesor, reduccion del 63.7% en KL directa y 85.21% de acuerdo top-1 en siguiente token (92.17% en tool calling).

## Capacidades

- Generacion de texto en ingles con razonamiento, codigo, matematicas y conocimiento general.
- Comprension de imagenes mediante la torre de vision Pixtral (tamano maximo de imagen 1.540).
- Soporte de tool calling y function calling, con reserva de expertos especialistas por dominio.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Decodificacion especulativa mediante cabeza MTP (aceptacion top-1 del 66.77%, recall top-3 del 83.74%).
- Capacidad multimodal image-text-to-text en un unico modelo.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con comprension de imagenes adjuntas (capturas, documentos) gracias a la torre Pixtral integrada.
- Generacion de codigo en produccion: soporta tool calling con un 92.17% de acuerdo top-1 frente al profesor de 95B, integrable en pipelines de CI/CD.
- Asistentes con acceso a herramientas: el modo de razonamiento y el tool calling permiten agentes multi-paso con esquemas compactos de herramientas, protegidos por la reserva de expertos especialistas.
- Analisis de documentos e imagenes: extraccion y descripcion de contenido visual en flujos de trabajo en ingles con el modelo en formato GGUF sobre una GPU de 24 GB.
- Despliegue en estaciones de trabajo: la variante GGUF (22.64 GiB) permite inferencia local multimodal en GPUs consumer de 24 GB.
- Generacion acelerada: la cabeza MTP habilita decodificacion especulativa para reducir latencia en entornos con vLLM o llama.cpp.

## Benchmarks y rendimiento

Resultados reportados por el autor (fase 2, modelo final):

| Metrica | Valor |
|---|---|
| Knowledge-4 (1.056 preguntas) | 60.23% |
| Perplexity en held-out | 3.198 (profesor 95B: 3.259) |
| Reduccion de KL directa frente al profesor | -63.7% (0.5571 -> 0.2021) |
| Acuerdo top-1 siguiente token | 85.21% |
| Acuerdo top-1 en tool calling | 92.17% |
| Aceptacion speculativa MTP top-1 | 66.77% |
| Recall MTP top-3 | 83.74% |

Ganancia de la fase 1 (Hetero-REAP) sobre Knowledge-4: +5.31% (48.48% -> 53.79%), con ARC-Challenge +8.53%, MMLU +4.21%, GPQA-Diamond +4.55% y MMLU-Pro +3.57%. No se proporcionan resultados comparativos frente a modelos externos.

## Requisitos de hardware

- VRAM estimada: 29.10 GB en formato nativo safetensors (MXFP4 + BF16); 22.64 GiB en GGUF multimodal (19.50 GiB de texto + 3.14 GiB de mmproj); 19.50 GiB en GGUF solo texto (18.92 GiB sin MTP).
- Cabe en una GPU consumer de 24 GB en formato GGUF (con unos 4.5-5.1 GiB libres para KV cache en la variante texto).
- GPUs recomendadas: cualquier GPU de 24 GB o superior (RTX 4090/3090) para GGUF; A100/H100 para el formato nativo safetensors o mayor concurrencia.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM/TGI si existe soporte para esta arquitectura (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles; el autor destaca la decodificacion especulativa MTP como mecanismo de aceleracion sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Cabe en 24 GB |
|---|---|---|---|---|---|
| NemoChonk-Nano-35B-A7B-Hetero-160 | ~36.7B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors, GGUF | Si (GGUF) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B (7B activos) | no disponible | no disponible | safetensors (63.28 GB) | No |
| Variantes `-text` y `-text-GGUF` del mismo autor | ~36.7B (7B activos) | no disponible | mistral-5-ecosystem-open-weight-license | safetensors, GGUF | Si (GGUF) |

## Limitaciones y advertencias

- Solo soporta ingles; no se indica cobertura multilingue.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia `mistral-5-ecosystem-open-weight-license`: revisar sus terminos completos antes de uso comercial.
- Modelo derivado y comprimido por un tercero (mkurman) sobre un preview de Mistral; puede presentar diferencias de calidad respecto a modelos oficiales.
- Riesgo de alucinacion inherente a los modelos de lenguaje, atenuado pero no eliminado por la destilacion.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; ecosistema de soporte limitado.
- La capa de vision y las cabezas dependen de la compatibilidad del formato GGUF/mmproj con el runtime; no todos los servidores soportan multimodal + MTP simultaneamente.

## Enlaces

- Hugging Face: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160
- Variante GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-GGUF
- Variante texto: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text
- Variante texto GGUF: https://huggingface.co/mkurman/nemochonk-nano-35b-a7b-hetero-160-text-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de poda: https://github.com/MedITSolutionsKurman/llama-pruning
