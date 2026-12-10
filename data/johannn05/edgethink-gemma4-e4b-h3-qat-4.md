# johannn05/edgethink-gemma4-e4b-h3-qat-4

## Resumen

EdgeThink H3-QAT-4 es un checkpoint cuantizado del modelo multimodal google/gemma-4-E4B-it, publicado por el usuario johannn05 en Hugging Face. Se trata de una compresión híbrida INT3/INT4 del modelo base BF16, empaquetada con la librería compressed-tensors y pensada para servirse de forma nativa en el contenedor vLLM 0.32.0-1.3.0 del entorno Halo. El checkpoint fue entrenado y empaquetado para la competición White Circle Halo (pista ft-gemma) y se presenta como un artefacto congelado, con hashes SHA-256 verificados del archivo de pesos.

El modelo reduce el tamaño serializado de 15,993 GB en BF16 a 5,914 GB, es decir, un ahorro de aproximadamente 9,39 GB, manteniendo componentes no-decoder bit a bit idénticos al original de Google. La arquitectura subyacente es la de Gemma 4 E4B, un transformer multimodal de tipo image-text-to-text con 7.445.654.090 parámetros totales según los safetensors. La cuantización se aplica sobre las proyecciones lineales del decoder con un ancho de bit efectivo de 3,879 bits por peso.

La relevancia actual del checkpoint radica en su enfoque de cuantización híbrida con kernels nativos (HummingLinearKernel y MarlinLinearKernel) y en los resultados de evaluación publicados, que muestran mejoras significativas frente al modelo BF16 original en MATH-500 y en el agregado Overall-590, con menor tiempo de ejecución por respuesta correcta. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Gemma 4 E4B |
| Parametros totales | 7.445.654.090 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Híbrida INT3 (asimetrica afin fija, g=32) en gate/up del MLP; INT4 (simetrica, g=64) en atencion y down; PLE en INT4 (g=128); componentes no-decoder en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |
| Tamano serializado | 5.914 GB (5.508 GiB) |
| Memoria GPU cargada | 5.97 GiB |
| Ancho de bit efectivo del decoder | 3.879 bits/peso |
| Modelo base | google/gemma-4-E4B-it (revision 4ecc2ba63bcac23ba4a767fc87025b1450f84c9c) |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-4-E4B-it, un transformer multimodal de tipo image-text-to-text. La innovación principal es la cuantización híbrida aplicada sobre las proyecciones lineales del decoder: 84 capas (56,6% de los pesos lineales del decoder) usan INT3 asimétrico con grupo 32 y se despachan mediante HummingLinearKernel; 174 capas (43,4%) usan INT4 simétrico con grupo 64 y se despachan mediante MarlinLinearKernel. Los Per-Layer Embeddings (PLE) se entrenaron congelados en BF16 y se despliegan empaquetados en INT4 (g=128) mediante CompressedTensorsEmbeddingWNA16Int, lo que ahorra 3,897 GiB serializados frente a PLE en BF16. Los 1.818 tensores no-decoder, incluidos embed_tokens y el lm_head atado, son bit a bit idénticos al modelo original.

El linaje de entrenamiento documentado es el siguiente: Stock BF16 → Stage 1 W4 SFT (conv_w4_23, 350 pasos) → Wave C PTQ Fixed-Affine Calibration (H3-Affine-4, 172 filas de calibración) → Stage 2 Wave D H3-QAT-4 (250 pasos sobre shortest_natural_sft), con un total de 600 pasos de gradiente acumulados. El entrenamiento se realizó con Halo 1.3.0 sin modificaciones (DistributedSFTTrainer + AdamWBF16, base_commit e4048dd7cbbfbc71dacf58281fa0f9063675af9f). El autor indica que el modelo se verificó en dos GPUs distintas (NVIDIA RTX PRO 6000, sm_120, y NVIDIA B200, sm_100) con coincidencia greedy 8/8 y una concordancia top-1 de logits del 99,01%.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text, heredado del modelo base Gemma 4 E4B.
- Razonamiento matemático, evaluado en MATH-500 y AIME 2024-2026 con resultados publicados.
- Procesamiento de imágenes junto con texto de entrada, según el pipeline image-text-to-text.
- Conversación multi-turno (tag conversational).
- Despliegue nativo en vLLM mediante kernels compressed-tensors (HummingLinearKernel y MarlinLinearKernel).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático en producción: el checkpoint publica resultados en MATH-500 (78,27% estricto) y AIME 2024-2026, con un coste de 0,8589 s GPU por respuesta correcta en modo estricto, lo que lo hace adecuado para servicios de resolución de problemas con requisitos de latencia ajustados.
- Despliegue en GPUs de gama alta con memoria limitada: al ocupar 5,97 GiB cargados frente a 15,36 GiB del BF16, permite servir el modelo en una sola GPU donde el original no cabría junto con el resto del stack.
- Servicio de inferencia con vLLM: al estar empaquetado con compressed-tensors y verificado en el contenedor vllm-0.32.0-1.3.0, se puede desplegar directamente en infraestructura vLLM sin conversión adicional.
- Procesamiento de documentos con imagen y texto: el pipeline image-text-to-text permite tareas de extracción y descripción combinando entrada visual y textual.
- Evaluación comparativa de cuantización: sirve como referencia para estudiar el impacto de esquemas híbridos INT3/INT4 frente a BF16 y W4 QAT en tareas de razonamiento.
- Investigación en competiciones de fine-tuning: el checkpoint está congelado y documentado con hashes verificables, lo que facilita la reproducibilidad en entornos de competición como White Circle Halo.
- Asistentes conversacionales con contexto multimodal: el tag conversational y el pipeline image-text-to-text permiten construir diálogos que incorporan imágenes, siempre que se valide el comportamiento en el dominio concreto.

## Benchmarks y rendimiento

Evaluación sellada de 4 brazos y 3 semillas sobre MATH-500 (500) y AIME 2024-2026 (90), con 1.770 completaciones por brazo, ejecutada en RTX PRO 6000 con temperatura 1.0, top_p 0.95, top_k 64, max_tokens 6144 y semillas 0, 1, 2.

| Modelo | Serializado / Cargado | Overall-590 estricto | Overall-590 relajado | MATH-500 estricto / relajado | AIME 24-26 estricto / relajado | Tokens medios | E2E GPU-s/estricto | E2E GPU-s/relajado |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| H3-QAT-4 | 5.914 GB / 5.97 GiB | 70,45% (±0,64 pp) | 72,15% | 78,27% / 80,27% | 27,04% / 27,04% | 2.572,6 | 0,8589 s | 0,8387 s |
| Trained W4-4 | 6.095 GB / 6.18 GiB | 71,13% (±0,29 pp) | 73,45% | 79,00% / 81,40% | 27,41% / 29,26% | 2.549,9 | 0,9237 s | 0,8946 s |
| Google W4 QAT | 11.514 GB / 11.32 GiB | 46,67% (±1,75 pp) | 69,83% | 52,60% / 76,07% | 13,70% / 35,19% | 2.604,0 | 1,4576 s | 0,9741 s |
| Stock BF16 | 15.993 GB / 15.36 GiB | 61,13% (±0,90 pp) | 68,31% | 66,53% / 73,60% | 31,11% / 38,89% | 2.391,2 | 1,1183 s | 1,0008 s |

Diferencias significativas reportadas por el autor: H3-QAT-4 frente a Stock BF16 en Overall-590 estricto +9,32 pp [+6,84, +11,81] (p_holm < 0,0018) y en MATH-500 estricto +11,73 pp [+8,93, +14,53] (p_holm < 0,0018). Frente a Google Official W4 QAT, Overall-590 estricto +23,79 pp [+20,96, +26,55] (p_holm < 0,0018).

## Requisitos de hardware

- VRAM estimada para inferencia: 5,97 GiB cargados en GPU según el autor (5.914 GB serializados).
- GPU verificadas por el autor: NVIDIA RTX PRO 6000 (sm_120) y NVIDIA B200 (sm_100).
- Cabe en GPUs de consumo con al menos 8 GB de VRAM, aunque no se documentan pruebas en tarjetas consumer concretas.
- Opciones de despliegue: vLLM 0.32.0-1.3.0 (contenedor Halo) con kernels compressed-tensors; otros backends como llama.cpp, Ollama o TGI no están documentados en la información disponible.
- Latencia reportada: 0,8589 s GPU por respuesta correcta en modo estricto y 0,8387 s en modo relajado sobre el conjunto evaluado.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall-590 estricto | MATH-500 estricto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| H3-QAT-4 (este) | 7,45 B | no disponible | 70,45% | 78,27% | Apache 2.0 | Hugging Face |
| Trained W4-4 | no disponible | no disponible | 71,13% | 79,00% | no disponible | no disponible |
| Google W4 QAT | no disponible | no disponible | 46,67% | 52,60% | no disponible | Google |
| Stock BF16 (Gemma 4 E4B) | 7,45 B | no disponible | 61,13% | 66,53% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint está congelado y vinculado a la competición White Circle Halo; su uso fuera de ese contexto no está validado por el autor.
- El despliegue nativo documentado requiere el contenedor específico vllm-0.32.0-1.3.0 de Halo; otros entornos pueden no soportar los kernels compressed-tensors empleados.
- Es un checkpoint híbrido INT3/INT4 con PLE en INT4 y componentes no-decoder en BF16, no un modelo completamente INT3; asumir lo contrario puede llevar a errores de integración.
- Los resultados de benchmarks son de inferencia de un solo disparo con los pesos de este checkpoint; el autor advierte que cualquier sistema adaptativo o verificador posterior se evalúa por separado.
- En AIME 2024-2026 el modelo queda por debajo del BF16 original en modo estricto (27,04% frente a 31,11%), por lo que la cuantización no mejora uniformemente todas las tareas.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/gemma-4-E4B-it y las condiciones de la competición.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/johannn05/edgethink-gemma4-e4b-h3-qat-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset compañero: https://huggingface.co/datasets/johannn05/edgethink-gemma4-e4b-datasets
