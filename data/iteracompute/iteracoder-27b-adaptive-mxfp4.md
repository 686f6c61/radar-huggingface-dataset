# IteraCompute/IteraCoder-27B-Adaptive-MXFP4

## Resumen

IteraCoder-27B-Adaptive-MXFP4 es la versión cuantizada a 4 bits en formato OCP MXFP4 de IteraCoder-27B-Adaptive, un modelo de lenguaje y visión de 27.000 millones de parámetros desarrollado por IteraCompute sobre la base de Qwen/Qwen3.5-27B. La cuantización emplea `compressed-tensors` con `group_size=32` y escalas de bloque E8M0 seleccionadas mediante búsqueda MSE de tres candidatos, reduciendo el checkpoint de 51,75 GiB en BF16 a 18,47 GiB (−64,3 %) con una SQNR media de reconstrucción de 18,955 dB.

El modelo está orientado a tareas de programación, agentes SWE y uso de herramientas (tool calling), con un modo de razonamiento adaptativo que reduce el sobrecoste de tokens de pensamiento un 3,6 % de media respecto al modelo base. Conserva en BF16 nativo el codificador visual, las compuertas DeltaNet, los embeddings, las normas y las capas de decodificación especulativa `mtp.*`, lo que permite despliegue en GPUs de 24 GB o más mediante vLLM con kernels Marlin W4A16 en Ampere/Ada/Hopper, W4A4 nativo en Blackwell y soporte ROCm en AMD Instinct.

Su relevancia actual radica en que ofrece un modelo de 27B con capacidades multimodales y de agente en un tamaño de checkpoint que cabe en una única GPU de consumo de gama alta, manteniendo la fidelidad numérica suficiente para tareas de código sensibles a la precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated-DeltaNet y capas de decodificación especulativa (MTP), derivado de Qwen3.5-27B |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (4 bits, `group_size=32`, escalas E8M0 uint8); subsistemas críticos en BF16 nativo |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `compressed-tensors` (`mxfp4-pack-quantized`), safetensors en 5 shards, 1.599 tensores |

## Arquitectura y entrenamiento

El modelo base IteraCoder-27B-Adaptive parte de Qwen/Qwen3.5-27B y se afina en dos etapas mediante LoRA SFT seguido de ORPO, utilizando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura combina capas de atención estándar con bloques Gated-DeltaNet (un mecanismo de estado recurrente con compuertas) y capas MTP para decodificación especulativa, además de un codificador visual que habilita la modalidad image-text-to-text.

La cuantización MXFP4 se aplicó a 400 matrices lineales del modelo de lenguaje (12,04 GiB cuantizados), mientras que 6,43 GiB permanecen en BF16: el codificador visual (`model.visual.*`), las capas `mtp.*`, los embeddings, las normas, y los parámetros de las compuertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`). Esta preservación selectiva busca evitar degradaciones en la percepción visual y en el estado recurrente, que son especialmente sensibles a la cuantización agresiva. El proceso de cuantización reporta una SQNR media de 18,955 dB (mínimo 18,28 dB, RMSE relativo aproximado del 11,28 %).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento adaptativo (etiquetas think) que ajusta la longitud del razonamiento según la tarea.
- Generación y edición de código, con orientación específica a tareas de agente SWE (resolución de incidencias en repositorios).
- Soporte de tool calling y function calling, con parser `qwen3_xml` en vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y flujos de agente con múltiples llamadas a herramientas.
- Capacidades multimodales de entrada imagen-texto (pipeline `image-text-to-text`) gracias al codificador visual conservado en BF16.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa mediante capas MTP nativas.
- Compatibilidad con kernels Marlin W4A16 (Ampere/Ada/Hopper), W4A4 nativo en Blackwell y ROCm en AMD Instinct.

## Casos de uso

- Agente de resolución de incidencias en repositorios (SWE-agent): el modelo puede recibir el estado de un repositorio, ejecutar llamadas a herramientas de búsqueda y edición de ficheros y producir parches, aprovechando el modo de razonamiento adaptativo para tareas de un solo paso con un 14,4 % menos de tokens de pensamiento en tareas rápidas de código.
- Asistente de programación en IDE con contexto de 32.768 tokens: permite incluir varios ficheros y el historial de conversación, con tool calling para consultar documentación o ejecutar tests.
- Automatización de revisión de código en CI/CD: el modelo puede integrarse en pipelines para analizar diffs, sugerir cambios y ejecutar herramientas de lint o test mediante function calling.
- Atención al cliente técnica bilingüe (inglés/chino): conversaciones multi-turno con contexto largo y capacidad de invocar APIs internas mediante tool calling.
- Procesamiento de capturas de pantalla y diagramas: al conservar el codificador visual en BF16, puede interpretar imágenes junto con texto, útil para documentación técnica o soporte con capturas de error.
- Despliegue local en estación de trabajo con GPU de 24 GB: el tamaño de 18,47 GiB permite ejecutar el modelo en una RTX 4090 o similar con vLLM y kernels Marlin, habilitando agentes de código locales sin conexión a la nube.
- Generación de documentación técnica a partir de código y diagramas: combinación de entrada multimodal y generación de texto estructurado.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden al modelo padre (IteraCoder-27B-Adaptive) y a métricas de cuantización:

| Metrica | Valor |
|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (`max_new_tokens=512`) | 66,7 % (igual que Qwen/Qwen3.5-27B, +0,0 pp) |
| Sobrecoste medio de tokens think | −3,6 % global; −14,4 % en tareas rápidas de un paso |
| Latencia de completado por petición | 1,02× más rápida que el padre |
| SQNR media de reconstrucción lineal | 18,955 dB (mín. 18,28 dB, ~11,28 % RMSE relativo) |
| Tamaño BF16 de origen | 51,75 GiB (55,56 GB) |
| Tamaño MXFP4 exportado | 18,47 GiB (19,83 GB, −64,3 %) |

No se han publicado resultados de benchmarks específicos del checkpoint MXFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 18,47 GiB, por lo que se necesita al menos 24 GB de VRAM para cargar pesos y dejar margen para caché KV y activaciones con contexto de 32.768 tokens.
- GPU recomendadas: NVIDIA Blackwell (SM100+) para W4A4 nativo; Ampere/Ada/Hopper (RTX 30/40, L4, A100, H100) con kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos equivalentes de 24 GB o más.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no se publican cifras absolutas de throughput; solo la mejora relativa de 1,02× en latencia de completado por petición respecto al padre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-MXFP4 | 27B | 32.768 | MXFP4 (4 bits) | Apache 2.0 | 18,47 GiB, SQNR 18,955 dB, multimodal |
| IteraCoder-27B-Adaptive-NVFP4 | 27B | no disponible | NVFP4 | Apache 2.0 | Variante NVFP4, +1,5 dB SQNR en Blackwell |
| IteraCoder-27B-Adaptive (BF16) | 27B | no disponible | BF16 | Apache 2.0 | Checkpoint padre, 51,75 GiB |
| Qwen/Qwen3.5-27B | 27B | no disponible | BF16 | no disponible en la información | Modelo base; mismo 66,7 % Pass@1 en el benchmark de 36 tareas |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La cuantización a 4 bits introduce un error de reconstrucción con RMSE relativo aproximado del 11,28 % en las matrices lineales; tareas de precisión numérica alta pueden degradarse respecto al BF16.
- El recuento de parámetros de 27B no está verificado por la plataforma; no debe inferirse VRAM a partir de él.
- Riesgo de alucinación no cuantificado en la información disponible; el benchmark de 36 tareas con Pass@1 del 66,7 % indica que aproximadamente un tercio de las tareas fallan en el modelo padre.
- Los kernels W4A16 Marlin en Ampere/Ada/Hopper implican activaciones en BF16, por lo que el ahorro de memoria es menor que en Blackwell con W4A4 nativo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del modelo base Qwen3.5-27B en la información proporcionada.
- El soporte de despliegue documentado se limita a vLLM; no se garantiza compatibilidad con otros motores de inferencia.
- El modelo tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de fine-tuning: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
