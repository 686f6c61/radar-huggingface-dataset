# IteraCompute/IteraCoder-4B-Adaptive-MXFP4

## Resumen

IteraCoder-4B-Adaptive-MXFP4 es la versión cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCompute/IteraCoder-4B-Adaptive, desarrollado por IteraCompute. Se trata de un fine-tune en dos etapas (LoRA SFT más ORPO) sobre Qwen/Qwen3.5-4B, orientado a tareas de código, uso de herramientas y razonamiento adaptativo con agentes SWE. Esta variante concreta aplica una cuantización de pesos de tipo `compressed-tensors` mxfp4-pack-quantized con `group_size=32`, reduciendo el checkpoint de 8,68 GiB en BF16 a 3,80 GiB, un 56,2 % menos.

El modelo conserva en BF16 nativo todos los subsistemas sensibles: los 27 bloques del codificador visual, las puertas de estado de Gated-DeltaNet, los embeddings, las normas y las capas de decodificación especulativa MTP. Solo se cuantizan las 200 matrices lineales del modelo de lenguaje. Esto permite desplegarlo en GPUs de consumo con 8 GB o más de VRAM manteniendo un comportamiento próximo al del checkpoint original, con una SQNR media de reconstrucción de pesos de 18,974 dB.

Resulta relevante ahora porque combina tres tendencias: modelos pequeños (4,66 mil millones de parámetros) especializados en agentes de código, razonamiento adaptativo con etiquetas think que reduce el sobrecoste de tokens en tareas simples y cuantización FP4 de estándar abierto (OCP MXFP4) con soporte nativo en vLLM sobre Blackwell, kernels Marlin en Ampere/Ada/Hopper y ROCm en AMD Instinct. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención Gated-DeltaNet y decodificación especulativa MTP; base Qwen3.5 |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (según el comando de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, `group_size=32`, escalas E8M0 por bloque con búsqueda MSE de 3 candidatos); W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper; variante NVFP4 disponible por separado |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (mxfp4-pack-quantized); 1 shard, 938 tensores, SHA256SUMS verificado |
| Tamano del repositorio | 4,1 GB (export MXFP4 de 3,80 GiB / 4,08 GB) |
| Cuantizacion de 8 bits | El tag `8-bit` aparece en los metadatos de Hugging Face, aunque la model card describe cuantización de 4 bits MXFP4 |
| Precisión de subsistemas protegidos | BF16 nativo en `model.visual.*`, `mtp.*`, `embed_tokens`, normas, `in_proj_a/b` de DeltaNet, `conv1d`, `A_log` y `dt_bias` |
| SQNR media de reconstrucción | 18,974 dB (mínima 18,64 dB; RMSE relativo aproximado del 11,25 %) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-4B, un transformer con capas de atención Gated-DeltaNet (un mecanismo de estado lineal con puertas) y capas de decodificación especulativa MTP (multi-token prediction). El fine-tune se realizó en dos etapas: primero un LoRA SFT y después un ajuste ORPO (odds ratio preference optimization) sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, orientado a agentes de código, uso de herramientas y razonamiento adaptativo. El checkpoint base del que deriva esta cuantización es IteraCompute/IteraCoder-4B-Adaptive, en el commit f5f2f178.

La innovación técnica de esta variante es la cuantización selectiva: solo se cuantizan a MXFP4 las 200 matrices lineales del modelo de lenguaje (1,76 GiB), mientras que 2,04 GiB de subsistemas críticos permanecen en BF16 nativo. Las escalas de bloque E8M0 se eligen mediante una búsqueda MSE entre tres candidatos por bloque de 32 elementos, lo que arroja una SQNR media de 18,974 dB. El formato es compatible con kernels W4A4 en Blackwell (SM100+), W4A16 Marlin en Ampere, Ada y Hopper, y ROCm en AMD Instinct MI300/MI350. La model card indica que la variante NVFP4 ofrece 1,5 dB más de SQNR en Blackwell.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo de etiquetas think: el modelo decide cuánto razonar según la dificultad de la tarea.
- Generación de código y tareas de ingeniería de software (etiqueta swe-agent), incluyendo reparación de errores y edición de repositorios.
- Uso de herramientas y function calling, con parser `qwen3_xml` y elección automática de herramienta en vLLM.
- Razonamiento multi-paso y comportamiento de agente.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), con codificador visual de 27 bloques conservado en BF16.
- Decodificación especulativa MTP para acelerar la generación.
- Soporte multilingüe limitado a inglés y chino.
- Reducción del sobrecoste de tokens de razonamiento: un 15,6 % menos de media y un 32,6 % menos en tareas rápidas de un solo paso con herramientas o código.

## Casos de uso

- Agente de código en local: con 8 GB de VRAM se puede ejecutar un agente SWE que edite archivos, ejecute tests y corrija errores en un bucle multi-paso, gracias al soporte de tool calling y a la ventana de 32.768 tokens.
- Asistente de programación en IDE: el modelo puede integrarse en extensiones de editor para autocompletado y explicación de código, con latencia de una sola petición un 1,12× más rápida que el modelo base por la reducción de tokens think.
- Automatización de revisión de pull requests: el agente analiza diffs, ejecuta linters mediante herramientas y propone cambios, aprovechando el modo adaptativo para no gastar tokens de razonamiento en cambios triviales.
- Atención al cliente técnica: conversaciones multi-turno con contexto largo sobre documentación de producto, con respuestas en inglés o chino.
- Extracción de información de capturas y diagramas: el codificador visual permite procesar imágenes junto con texto, por ejemplo para transcribir diagramas de arquitectura o capturas de errores.
- Despliegue en clústeres con GPUs AMD: al soportar ROCm en MI300/MI350, permite servir el modelo en infraestructura AMD sin recompilar kernels propietarios.
- Evaluación de agentes en CI/CD: el modelo puede ejecutarse en pipelines automatizados para generar parches y validarlos contra una suite de tests, con un checkpoint de 3,80 GiB fácil de distribuir.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo padre y se heredan en esta cuantización; la model card no publica benchmarks medidos directamente sobre la versión MXFP4.

| Benchmark | IteraCoder-4B-Adaptive (padre) | Qwen3.5-4B (base) | Diferencia |
|---|---|---|---|
| 36-Task Deterministic Benchmark Pass@1 | 52,8 % | 41,7 % | +11,1 pp |
| Sobrecoste medio de tokens think | -15,6 % | referencia | mejora |
| Sobrecoste de tokens think en tareas rápidas de un paso | -32,6 % | referencia | mejora |
| Latencia de completado de una sola petición | 1,12× más rápida | referencia | mejora |

No se han publicado resultados de benchmarks específicos de la versión MXFP4 en la información disponible. La única métrica de calidad de la cuantización es la SQNR media de reconstrucción de pesos de 18,974 dB.

## Requisitos de hardware

- VRAM estimada: 8 GB o más para inferencia en MXFP4, según la model card; el checkpoint ocupa 3,80 GiB.
- GPUs recomendadas: NVIDIA Blackwell (SM100+) con kernels W4A4 nativos; NVIDIA Ampere, Ada y Hopper (RTX 30/40-series, L4, A100, H100) con kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPU de consumo: sí, en RTX 30 y 40-series con 8 GB o más; también en L4.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: se indica una mejora de 1,12× en latencia de completado de una sola petición respecto al padre, atribuida a la reducción de tokens think; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-MXFP4 | 4,66 mil millones | 32.768 | MXFP4, `compressed-tensors` | Apache 2.0 | Cuantización de 4 bits de estándar abierto, soporte multi-vendor |
| IteraCoder-4B-Adaptive-NVFP4 | 4,66 mil millones | no disponible | NVFP4 | Apache 2.0 | Variante gemela con +1,5 dB de SQNR en Blackwell |
| IteraCoder-4B-Adaptive (BF16) | 4,66 mil millones | no disponible | BF16 safetensors | Apache 2.0 | Checkpoint original, 8,68 GiB |
| Qwen3.5-4B | 4 mil millones (aproximado) | no disponible | BF16 | no disponible en la información | Modelo base sin fine-tune; 41,7 % en el benchmark de 36 tareas |

No se dispone de datos de benchmarks de la variante MXFP4 frente a modelos de otros autores; la comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: SQNR media de 18,974 dB y RMSE relativo aproximado del 11,25 % en las matrices lineales cuantizadas.
- Los benchmarks publicados corresponden al modelo padre en BF16; no hay evaluación directa de la versión MXFP4, por lo que el rendimiento real puede diferir.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos de 4 mil millones de parámetros, especialmente en tareas de razonamiento largo.
- El modo adaptativo de razonamiento puede omitir pasos de verificación en tareas que el modelo clasifique erróneamente como simples.
- El tag `8-bit` en los metadatos de Hugging Face contradice la descripción de 4 bits MXFP4 de la model card; conviene verificar la configuración de cuantización antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-4B.
- El soporte de kernels depende del hardware: W4A4 solo en Blackwell; en otras GPUs se usan kernels Marlin W4A16, con posible diferencia de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código de entrenamiento y cuantización: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio web de IteraCompute: https://iteracompute.com/
