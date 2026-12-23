# nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ

## Resumen

Muse-Glimmer-1.5-30B-W4A16-HGPTQ es una cuantización de 4 bits en pesos con activaciones en 16 bits (W4A16) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario nchapman bajo licencia Apache 2.0. El checkpoint emplea el formato compressed-tensors con GPTQ y rotaciones Walsh-Hadamard, y está diseñado específicamente para servirse con vLLM mediante un sidecar de Python que implementa el vocabulario empaquetado.

La versión v2 del checkpoint reduce el tamaño del repositorio a 23,3 GB y el total de safetensors a 17,524 GB, ahorrando 2,69 GB respecto a la v1 al empaquetar a 4 bits las tablas de embeddings de entrada y la cabeza de salida no atada. El modelo procesa entradas de texto e imagen (pipeline image-text-to-text) y se distribuye como checkpoint cuantizado del modelo base de Meta, con tokenizador, plantilla de chat y procesador de imagen nativos.

Su relevancia radica en que permite ejecutar un modelo multimodal de 30B parámetros en una única GPU con 15,18 GiB de memoria de carga del modelo, validado con CUDA graphs en una GB10 con tensor-parallel 1. No obstante, requiere código remoto y un sidecar específico, por lo que no es un checkpoint plug-and-play con cargadores genéricos de compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), no disponible el detalle interno exacto |
| Parametros totales | 30B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16: pesos 4 bits (GPTQ simétrico g64 en proyecciones de texto y visión; INT4 afín g256 en embeddings y cabeza de salida), activaciones 16 bits |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ), 17,524 GB totales |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo BF16 de Meta Muse-Glimmer-1.5-30B y aplica cuantización GPTQ con rotaciones Walsh-Hadamard en línea (H64) sobre 416 proyecciones de texto y 303 proyecciones de visión, con cuantización simétrica W4 de grupo 64 y descomposición de Cholesky. Las dos tablas de vocabulario (202.048 × 6.656) se cuantizan de forma independiente con INT4 afín de grupo 256, escala FP16 y offset fraccionario, sin rotación Hadamard; la recogida de embeddings desempaqueta solo las filas seleccionadas y la proyección de salida en Triton reconstruye tiles en registros con acumulación FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El checkpoint cuantizado no es un reempaquetado del modelo INT4 QAT de Meta, sino una cuantización posterior sobre el BF16 verificado. Incluye un asistente DFlash2 separado para decodificación especulativa, con una media de 5,82 tokens por verificación en decodificación greedy de referencia (72 prompts, 576 pasos de verificación), aunque el autor advierte que no es un resultado de throughput con decodificación especulativa en vLLM.

## Capacidades

- Generación de texto conversacional con plantilla de chat nativa.
- Comprensión de imágenes y respuesta basada en texto e imagen (pipeline image-text-to-text).
- Procesamiento de imagen mediante procesador nativo incluido en el repositorio.
- Razonamiento multimodal verificado en pruebas básicas: el autor reporta respuestas correctas a dos prompts de texto y una imagen de color sólido (París, 56 y Rojo).
- Soporte de decodificación especulativa mediante el asistente DFlash2 separado (no incluido en este repositorio).
- Capacidades multilingües: no disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal de atención al cliente: el modelo puede gestionar conversaciones con entradas de texto e imagen, respondiendo a consultas sobre productos enviados como capturas o fotos, gracias a su pipeline image-text-to-text y plantilla de chat nativa.
- Clasificación y descripción de imágenes en producción: con 84,65% de precisión de token en respuestas de imagen sobre 96 imágenes de prueba, es adecuado para tareas de etiquetado asistido y generación de descripciones donde se tolera cierta pérdida de fidelidad frente al BF16.
- Servicio de inferencia en una sola GPU: al cargar en 15,18 GiB con vLLM y CUDA graphs en una GB10, permite desplegar un modelo de 30B multimodal en hardware de gama única sin necesidad de tensor-parallel.
- Evaluación offline de referencia: el repositorio incluye el camino `warp_quant.hadamard_gptq.load_quant_model_with_transforms` de warp34-quant-lab para evaluación offline con expansión a BF16, útil para validar fidelidad antes de desplegar.
- Integración en pipelines de vLLM con código remoto: para equipos dispuestos a revisar y habilitar el sidecar Python (`vllm_warp_quant.py`), el checkpoint se sirve con `vllm serve --trust-remote-code` y soporta decodificación especulativa con el asistente DFlash2.
- Prototipado de aplicaciones de visión y lenguaje con presupuesto de memoria reducido: el ahorro de 2,69 GB respecto a v1 libera memoria para caché KV, activaciones y captura de grafos, facilitando el ajuste en GPUs con VRAM limitada.
- Investigación sobre cuantización GPTQ con rotaciones Hadamard: el repositorio publica recibos de vocabulario, informes de fidelidad y sumas SHA256 que permiten reproducir y auditar el proceso de cuantización.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo BF16 de referencia, no benchmarks de tareas estándar como MMLU o HumanEval.

| Métrica | BF16 | v2 | Cambio |
|---|---:|---:|---:|
| Perplejidad texto Probe (860.717 tokens) | 5,3428 | 5,3480 | +0,097% |
| Perplejidad texto Guard (29.731 tokens) | 106,1272 | 107,5195 | +1,312% |
| KL media Probe | no disponible | 0,064270 | no disponible |
| KL ponderada Probe | no disponible | 0,038016 | no disponible |
| KL media Guard | no disponible | 0,060101 | no disponible |
| KL ponderada Guard | no disponible | 0,044785 | no disponible |
| Concordancia top-1 visión Probe | 100% (referencia) | 96,68% | KL media 0,05370 |
| Concordancia top-1 visión Guard | 100% (referencia) | 97,79% | KL media 0,00907 |
| Precisión de token en respuestas de imagen | no disponible | 84,65% (96 imágenes probe) | no disponible |
| Precisión de token en respuestas de imagen guard | no disponible | 80,15% (48 imágenes guard) | no disponible |
| Perplejidad en respuestas del asistente (H200 NVL, 571.513 tokens) | no disponible | 2,3966 (v1: 2,3903) | no disponible |
| Perplejidad en tokens guard (7.312 tokens) | no disponible | 9,7529 (v1: 9,7214) | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son puntuaciones de token con teacher forcing, no tasas de éxito en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,18 GiB de memoria de carga del modelo en vLLM según el autor (frente a 17,69 GiB en v1), más memoria adicional para caché KV, activaciones, captura de grafos y runtime.
- GPU recomendadas: GB10 con tensor-parallel 1 validada con vLLM compilado `f247de72b` y CUDA graphs; H200 NVL usada para evaluación de perplejidad.
- Cabe en GPU consumer: no disponible; el autor no reporta validación en GPUs consumer.
- Opciones de despliegue: vLLM con soporte nativo de Muse Glimmer, CUDA, BF16 y Triton, más el sidecar Python `vllm_warp_quant.py` habilitado con `--trust-remote-code`. Para evaluación offline, `warp_quant.hadamard_gptq.load_quant_model_with_transforms` de warp34-quant-lab, que expande pesos a BF16 y cuyo uso de memoria no es representativo de vLLM.
- Latencia y throughput estimados: no disponible. El autor reporta 5,82 tokens por verificación en decodificación greedy de referencia con el asistente DFlash2, pero advierte que no es un resultado de throughput en vLLM.
- Configuraciones no validadas: otras versiones de motor y configuraciones de tensor-parallel distintas de TP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16-HGPTQ v2 (este) | 30B (no verificado) | no disponible | W4A16 GPTQ, 17,524 GB safetensors | apache-2.0 | Hugging Face, 155 descargas |
| Muse-Glimmer-1.5-30B-W4A16-HGPTQ v1 | 30B (no verificado) | no disponible | W4A16 GPTQ con embeddings BF16 y cabeza W8 | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16, Meta) | 30B (no verificado) | no disponible | BF16 | apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ | no disponible | no disponible | W4A16 GPTQ (asistente de decodificación especulativa) | apache-2.0 | Hugging Face |

La v2 sacrifica fidelidad frente a v1 (KL media 0,064270 frente a 0,043715 en Probe) a cambio de 2,69 GB menos de memoria. El autor recomienda v1 si preservar las distribuciones importa más que reducir memoria. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El sidecar Python `vllm_warp_quant.py` es obligatorio: los cargadores genéricos de compressed-tensors no implementan el vocabulario empaquetado de este checkpoint. El autor recomienda revisar el código antes de habilitar código remoto.
- Solo se ha validado con vLLM compilado `f247de72b`, CUDA graphs y TP=1 en GB10; otras versiones de motor y configuraciones de tensor-parallel no están validadas.
- La cuantización introduce pérdida de fidelidad: perplejidad +1,312% en el split Guard y concordancia top-1 del 96,68% en visión Probe. Las métricas publicadas son puntuaciones de token con teacher forcing, no tasas de éxito en tareas.
- Las tablas de vocabulario más pequeñas reducen la fidelidad respecto a v1; usar v1 si la preservación de distribuciones es prioritaria.
- El camino de evaluación offline expande pesos a BF16, por lo que su uso de memoria no es representativo de vLLM y puede exceder la VRAM disponible.
- Sesgos conocidos: no disponible en la información proporcionada; se remite a la model card del modelo base de Meta y a su política de uso.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio incluye una política de uso (`USAGE_POLICY.md`) que debe revisarse antes de producción.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El asistente DFlash2 para decodificación especulativa es un repositorio separado y no está incluido en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Versión v1: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-W4A16-HGPTQ
- Asistente DFlash2: https://huggingface.co/nchapman/Muse-Glimmer-1.5-30B-DFlash2-W4A16-HGPTQ
- Recibo de vocabulario: `vocab_receipt.json` (en el repositorio)
- Informe de fidelidad BF16: `fidelity.json` (en el repositorio)
- Sumas de verificación: `SHA256SUMS` (en el repositorio)
- Licencia: `LICENSE` (en el repositorio)
- Política de uso: `USAGE_POLICY.md` (en el repositorio)
- Sidecar de vLLM: `vllm_warp_quant.py` (en el repositorio)
- Librería de cuantización warp34-quant-lab: no disponible como URL en la información proporcionada
