# IteraCompute/llm-jp-4.2-8b-thinking-NVFP4

## Resumen

`IteraCompute/llm-jp-4.2-8b-thinking-NVFP4` es una cuantización NVFP4 (W4A16, formato `compressed-tensors`) del modelo `llm-jp/llm-jp-4.2-8b-thinking`, un modelo de razonamiento en inglés y japonés desarrollado por el LLM-jp Center del Instituto Nacional de Informática de Japón (NII). El modelo base es un `LlamaForCausalLM` denso de 32 capas con aproximadamente 8.000 millones de parámetros, entrenado para razonamiento con cadena de pensamiento (etiquetas think) y generación de código.

La relevancia de esta versión cuantizada radica en la reducción de huella de memoria: los pesos BF16 originales (16,00 GiB) se comprimen hasta 6,66 GiB (un 58,4 % menos), lo que permite desplegar el modelo en una única GPU de consumo de 8-12 GB (RTX 3060 12G, RTX 4060 Ti, RTX 4070). IteraCompute preserva en BF16 nativo el vocabulario de 196.608 tokens (`embed_tokens` y `lm_head` sin compartir) y las 65 capas RMSNorm, cuantizando únicamente las 224 matrices lineales del decodificador.

El modelo está orientado a desarrolladores que necesitan inferencia de razonamiento bilingüe inglés/japonés en hardware modesto, con compatibilidad directa con vLLM en GPU Ampere, Ada, Hopper y Blackwell, y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`LlamaForCausalLM`), 32 capas |
| Parametros totales | ~8.000 millones (modelo base de 8B; el repositorio no declara el conteo exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (`max_position_embeddings`); ejemplo de despliegue con 32.768 |
| Tipos de cuantizacion | NVFP4 (W4A16): E2M1 con grupo de 16, escala de bloque FP8 E4M3 + escala global FP32; `embed_tokens`, `lm_head` y RMSNorm en BF16 |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`compressed-tensors`, `nvfp4-pack-quantized`) |
| Dimensiones internas | `hidden_size=4096`, `intermediate_size=14336`, 32 cabezas de atención, 8 cabezas KV, `vocab_size=196608` |
| Empaquetado | 2 shards, 7,2 GB en repositorio (6,66 GiB medidos, frente a 16,00 GiB en BF16) |
| SQNR de reconstruccion | 20,492 dB de media (min 20,38 dB; RMSE equivalente 9,45 %) sobre 739 tensores de salida |
| Revision upstream fijada | `505077473272386be3de44eea539cb3fbda72dc3` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso estilo Llama con 32 capas, atención multi-cabeza agrupada (32 cabezas de consulta y 8 de clave/valor), normalización RMSNorm y embeddings no compartidos entre entrada y salida. El vocabulario de 196.608 tokens está pensado para cubrir con granularidad el japonés, el inglés y código. El modelo base se presenta como modelo de razonamiento con cadena de pensamiento (etiquetas think), entrenado por el LLM-jp Center del NII para tareas de razonamiento y programación.

La innovación principal de esta versión reside en la metodología de cuantización de IteraCompute, no en el entrenamiento: se aplica NVFP4 W4A16 con escalas de dos niveles (escala de bloque FP8 E4M3 por grupo de 16 elementos y escala global FP32 co-fusionada) sobre las 224 matrices lineales de proyección `q/k/v/o_proj` y `gate/up/down_proj`, manteniendo intactos en BF16 los 3,00 GiB correspondientes a `embed_tokens`, `lm_head` y las 65 capas RMSNorm. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think del modelo base).
- Razonamiento y generación de código, en línea con el entrenamiento del LLM-jp 4.2 dedicado a cadena de pensamiento y programación.
- Bilingüe inglés y japonés, con tokenizador de 196.608 entradas optimizado para japonés.
- Conversación multi-turno (`conversational` en los tags del repositorio).
- Compatible con el pipeline `text-generation` de Transformers y con Text Generation Inference (`endpoints_compatible`).
- Integración directa con vLLM mediante el formato estándar `compressed-tensors` `nvfp4-pack-quantized`.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Atención al cliente en japonés: el modelo mantiene conversaciones multi-turno con hasta 65.536 tokens de contexto, suficiente para historiales largos e instrucciones extensas de producto en japonés o inglés.
- Razonamiento técnico asistido en local: el modo de pensamiento permite generar trazas de cadena de pensamiento para problemas de depuración o diseño, ejecutables en una RTX 3060 12G.
- Generación y explicación de código en entornos japoneses: el modelo base se entrenó en codificación y el vocabulario ampliado de 196K tokens evita fragmentación excesiva de identificadores y comentarios en japonés.
- Clasificación y extracción de información bilingüe a escala: con 6,66 GiB de pesos, se puede desplegar un servidor vLLM en una GPU de 12 GB para procesar lotes de documentos japonés/inglés.
- RAG en japonés con contexto largo: la ventana de 65K permite insertar varios pasajes largos sin troceado agresivo, y el modelo razona sobre ellos antes de responder.
- Prototipado y evaluación en portátiles o estaciones de trabajo modestas: cuantización W4A16 que reduce los requisitos de VRAM a 8-12 GB facilita pruebas de modelos de razonamiento en I+D sin clúster.
- Investigación en cuantización: el repositorio incluye SQNR medido (20,492 dB), auditoría de integridad SHA256SUMS y cero NaN/Inf, lo que lo convierte en un caso de estudio reproducible para evaluar degradación de navegación NVFP4 en modelos no ingleses.

## Benchmarks y rendimiento

El `model-index` del autor no incluye resultados (`results: []`).

| Metrica | Valor |
|---|---|
| Benchmarks publicados (MMLU, HumanEval, GSM8K, etc.) | No disponibles |
| SQNR de reconstruccion de pesos | 20,492 dB de media (min 20,38 dB, RMSE equivalente 9,45 %) |
| Reduccion de huella | 16,00 GiB (BF16) → 6,66 GiB (−58,4 %) |

Nota: el SQNR de reconstrucción de pesos es una métrica de integridad de la cuantización, no un resultado de capacidades.

## Requisitos de hardware

- VRAM para inferencia: 6,66 GiB de pesos NVFP4 en GPU; con KV cache y activaciones, el despliegue cabe en 8-12 GB (objetivo declarado de IteraCompute para una sola GPU de 8-12 GB).
- GPU recomendadas: RTX 3060 12G, RTX 4060 Ti, RTX 4070 (subconjunto Ada/Ampere de consumo); en datacenter, vLLM soporta Ampere, Ada, Hopper y Blackwell.
- Modelo base BF16: requiere una GPU de 24 GB (16 giB de pesos más overhead).
- Opciones de despliegue: `vllm serve` con `--dtype bfloat16` (vLLM >= 0.8.5, `transformers>=4.51.0`, `compressed-tensors`). El formato NVFP4 W4A16 Marlin requiere soporte específico; no se documenta compatibilidad con llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.
- Ejemplo de servicio declarado: `vllm serve IteraCompute/llm-jp-4.2-8b-thinking-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `IteraCompute/llm-jp-4.2-8b-thinking-NVFP4` | ~8B | 65.536 | NVFP4 W4A16 (`compressed-tensors`) | Apache 2.0 | 6,66 GiB, una GPU de 8-12 GB |
| `llm-jp/llm-jp-4.2-8b-thinking` | ~8B | 65.536 | BF16 | Apache 2.0 | 16,00 GiB, requiere 24 GB |
| `IteraCompute/llm-jp-4.2-8b-thinking-MXFP4` | ~8B | 65.536 | MXFP4 | Apache 2.0 | Variante OCP MXFP4 del mismo autor |
| Otros modelos de 8B bilingües japoneses | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

No se han publicado comparativas de rendimiento del autor frente a modelos de similar tamaño.

## Limitaciones y advertencias

- No hay benchmarks publicados: el SQNR de 20,492 dB mide fidelidad de pesos, no calidad de respuestas; la degradación real en tareas de razonamiento debe evaluarse por el usuario.
- Al cuantizar matrices de proyección a 4 bits se introduce un error de reconstrucción (~9,45 % de RMSE equivalente); en tareas sensibles a precisión numérica (matemáticas, código con correctitud estricta) conviene comparar frente al BF16 base.
- Compatibilidad limitada: el formato NVFP4 W4A16 depende de `compressed-tensors` y de kernels vLLM; no hay soporte declarado para llama.cpp, Ollama, TGI ni GPUs sin estos kernels.
- Idiomas: solo inglés y japonés; el comportamiento en español u otras lenguas no está garantizado.
- Riesgo de alucinación propio de un modelo de 8B con modo thinking; el modo de razonamiento alarga las respuestas y consume más tokens de contexto.
- Vocabulario de 196.608 tokens: implica un coste fijo importante en `embed_tokens`/`lm_head` (3,00 GiB que se mantienen en BF16), lo que limita hasta dónde se puede comprimir sin cuantizar los embeddings.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero el cumplimiento de las condiciones upstream debe verificarse.
- Repositorio reciente (creado el 2026-12-29) y sin descargas ni likes: madurez de comunidad no demostrada.

## Enlaces

- Repositorio principal: https://huggingface.co/IteraCompute/llm-jp-4.2-8b-thinking-NVFP4
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- Variante MXFP4: https://huggingface.co/IteraCompute/llm-jp-4.2-8b-thinking-MXFP4
- Colección de cuantizaciones de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Notebook de reproducción en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/50_colab_llm_jp_4_2_8b_thinking_nvfp4_mxfp4.ipynb
- Proyecto `compressed-tensors`: https://github.com/vllm-project/compressed-tensors
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
