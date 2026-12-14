# IteraCompute/IteraCoder-27B-Adaptive-NVFP4

## Resumen

IteraCoder-27B-Adaptive-NVFP4 es la versión cuantizada en NVFP4 de IteraCoder-27B-Adaptive, un modelo de lenguaje y visión desarrollado por IteraCompute a partir de Qwen/Qwen3.5-27B. El modelo original se ha afinado en dos etapas (LoRA SFT seguido de ORPO) sobre un dataset propio orientado a agentes de código y tool calling, y esta variante aplica una cuantización mixta de 4 bits mediante `compressed-tensors` para reducir el peso de 51,75 GiB a 19,18 GiB (un -62,9 %), manteniendo en BF16 nativo los subsistemas críticos: el codificador visual, las compuertas DeltaNet, los embeddings y las capas de decodificación especulativa MTP.

La relevancia de esta ficha está en que permite ejecutar un modelo de 27B con capacidades de agente, visión y razonamiento adaptativo en GPUs de consumo con 24 GB o más de VRAM, algo que con el checkpoint BF16 original requeriría hardware de clase servidor. La cuantización emplea `group_size=16` con escalas de bloque FP8-E4M3 y escalas globales FP32 compartidas con los operadores fusionados de vLLM, alcanzando un SQNR medio de reconstrucción de 20,462 dB sobre las 400 matrices lineales del tronco lingüístico.

La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. El modelo está pensado para despliegue en vLLM sobre GPUs NVIDIA Blackwell; para arquitecturas Ampere, Ada o ROCm existe una variante gemela en MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y Gated-DeltaNet, más codificador visual y capas MTP (heredada de Qwen3.5-27B) |
| Parametros totales | 27B (según denominación del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16, `group_size=16`, escalas de bloque FP8-E4M3 y escalas globales FP32; subsistemas visual, MTP, embeddings, norms y compuertas DeltaNet en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`nvfp4-pack-quantized`), 5 shards, 1.999 tensores |

## Arquitectura y entrenamiento

El modelo base IteraCoder-27B-Adaptive se construye sobre Qwen/Qwen3.5-27B y conserva su arquitectura híbrida: capas de atención junto con bloques Gated-DeltaNet que incorporan compuertas de decaimiento de estado, un codificador visual para entrada image-text-to-text y capas MTP (multi-token prediction) para decodificación especulativa. El ajuste fino se realizó en dos etapas sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO: primero un LoRA SFT y después una fase ORPO (optimización por preferencias), orientadas ambas a tareas de agente, código y uso de herramientas.

La cuantización NVFP4 afecta a 400 matrices lineales del tronco lingüístico (12,74 GiB) y deja intactos en BF16 6,43 GiB correspondientes a `model.visual.*`, `mtp.*`, `embed_tokens`, normas, `in_proj_a/b` de DeltaNet, `conv1d`, `A_log` y `dt_bias`. Las escalas globales FP32 se comparten con los operadores fusionados de vLLM (`gate_up_proj`, `qkv_proj`, `in_proj_qkvz`), lo que evita penalizaciones de precisión en esas proyecciones. El resultado es un checkpoint de 19,18 GiB con un SQNR medio de 20,462 dB (mínimo 20,43 dB, RMSE relativo aproximado del 9,48 %). La integridad se verifica mediante `SHA256SUMS` sobre los 5 shards.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo: el modelo decide cuánto razonar y reduce la sobrecarga de las etiquetas think un 3,6 % de media (hasta un 14,4 % en tareas rápidas de un solo paso), lo que se traduce en una latencia de finalización un 1,02× menor.
- Generación y edición de código en tareas tipo SWE-agent.
- Tool calling y function calling nativo, con parser `qwen3_xml` en vLLM y soporte de `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso en pipelines de agentes.
- Capacidades de visión: pipeline image-text-to-text con codificador visual conservado en BF16.
- Decodificación especulativa mediante capas MTP preservadas en BF16.
- Multilingüe limitado a inglés y chino.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el modelo puede recibir el estado de un repositorio, ejecutar tool calls para leer y modificar ficheros y razonar en varios pasos; su contexto de 32.768 tokens permite mantener el historial de la sesión y fragmentos relevantes del código.
- Asistencia de código en IDE con latencia baja: el modo de razonamiento adaptativo reduce los tokens de pensamiento en tareas de un solo paso, lo que encaja en autocompletado y refactorizaciones rápidas donde la latencia importa.
- Automatización de CI/CD con tool calling: integrado en vLLM con `--enable-auto-tool-choice`, el modelo puede invocar herramientas de build, tests o despliegue dentro de un pipeline y decidir el siguiente paso según los resultados.
- Análisis de capturas y diagramas: al conservar el codificador visual en BF16, puede procesar imágenes de interfaces, diagramas de arquitectura o errores en pantalla y combinarlas con texto para diagnosticar problemas.
- Despliegue en estación de trabajo con GPU de consumo: con 19,18 GiB de pesos cabe en GPUs Blackwell de 24 GB o más, lo que permite ejecutar un agente de código local sin depender de la nube.
- Servicio de atención técnica a desarrolladores: conversaciones multi-turno con contexto largo y acceso a herramientas de consulta de documentación o estado de sistemas.
- Prototipado de agentes de investigación: la combinación de visión, tool calling y razonamiento multi-paso permite construir flujos que leen documentación, extraen datos de imágenes y sintetizan resultados.

## Benchmarks y rendimiento

Los datos publicados en la model card se limitan a la comparación con el modelo base Qwen/Qwen3.5-27B:

| Metrica | IteraCoder-27B-Adaptive | Qwen/Qwen3.5-27B | Diferencia |
|---|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (`max_new_tokens=512`) | 66,7 % | 66,7 % | +0,0 pp |
| Sobrecarga media de tokens think | -3,6 % global; -14,4 % en tareas rápidas | referencia | mejora |
| Latencia de finalización en petición única | 1,02× más rápida | referencia | mejora |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se proporcionan métricas de rendimiento específicas de la versión NVFP4 frente al checkpoint BF16 más allá del SQNR de reconstrucción (20,462 dB medio).

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 19,18 GiB; con caché KV y overhead de ejecución, el modelo encaja en GPUs de 24 GB o más según la model card.
- GPUs recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, RTX PRO 6000, B200/GB200). Para Ampere, Ada (RTX 30/40) o ROCm se recomienda la variante MXFP4.
- GPU de consumo: sí, en la familia Blackwell con 24 GB o más.
- Despliegue: vLLM con `--quantization compressed-tensors`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: solo se declara una mejora de 1,02× en latencia de finalización de petición única respecto al modelo base; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-NVFP4 | 27B | 32.768 | NVFP4 W4A16, 19,18 GiB | Apache 2.0 | Requiere Blackwell; visión y MTP en BF16 |
| IteraCoder-27B-Adaptive-MXFP4 | 27B | 32.768 | MXFP4 | Apache 2.0 | Variante para Ampere, Ada y ROCm |
| IteraCoder-27B-Adaptive (BF16) | 27B | 32.768 | BF16, 51,75 GiB | Apache 2.0 | Checkpoint de referencia sin pérdida de cuantización |
| Qwen/Qwen3.5-27B | 27B | no disponible en la información | BF16 | no disponible en la información | Modelo base; mismo Pass@1 en el benchmark de 36 tareas |

No se dispone de datos de benchmarks estándar para comparar el rendimiento absoluto con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce un error de reconstrucción medio de 20,462 dB de SQNR (RMSE relativo aproximado del 9,48 %); puede haber degradación en tareas sensibles a la precisión numérica.
- El modelo solo declara soporte de inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tool calling y generación de código; conviene validar las acciones del agente antes de ejecutarlas.
- No se han publicado evaluaciones de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-27B, que no se detallan en la información disponible.
- El despliegue recomendado depende de GPUs Blackwell; en Ampere, Ada o ROCm debe usarse la variante MXFP4.
- El contexto máximo documentado en el ejemplo de despliegue es de 32.768 tokens; no se confirma si el modelo soporta ventanas mayores.
- El recuento de parámetros de 27B procede de la denominación del modelo y no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Variante MXFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de ajuste: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Sitio de IteraCompute: https://iteracompute.com/
- Página de modelos: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
