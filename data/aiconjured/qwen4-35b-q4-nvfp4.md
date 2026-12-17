# AIconjured/Qwen4-35b-Q4-NVFP4

## Resumen

Qwen4-35b-Q4-NVFP4 es una recuantización a formato NVFP4 del modelo Qwen4-35B-A3B, un modelo de lenguaje experimental de Qwen (Alibaba) con arquitectura MoE y capacidades de visión-lenguaje (pipeline `image-text-to-text`). El modelo original tiene 56,4 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, y esta versión ha sido generada por el usuario AIconjured a partir de la cuantización GGUF `UD-Q4_K_XL` del modelo base, aplicando un pipeline de cuantización avanzado con matriz de importancia (imatrix) para preservar la precisión.

El resultado es un único archivo GGUF de ~40 GB en formato NVFP4 (punto flotante de 4 bits con escala por tensor), diseñado para GPUs NVIDIA Blackwell (RTX 50-series, sm_120), donde NVFP4 es un tipo de cómputo nativo. La relevancia de esta versión radica en el compromiso calidad-por-bit: aunque el archivo es más grande que la fuente Q4_K_XL (~34 GB), el formato NVFP4 preserva mejor la precisión que los formatos enteros de 4 bits gracias a la mantisa flotante y las escalas derivadas de la imatrix.

El modelo soporta un contexto de hasta 1.048.576 tokens, conserva la capa MTP (multi-token prediction) inline y está pensado para ejecutarse con Ollama (versión 0.40.23, llama.cpp b13085) o llama.cpp. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE, transformer con capa MTP inline) |
| Parametros totales | 56,4 mil millones (modelo base) |
| Parametros activos | ~3 mil millones |
| Longitud de contexto | Hasta 1.048.576 tokens (máximo del modelo) |
| Tipos de cuantizacion | NVFP4 (4 bits flotante + escala por tensor + input-scale), Q8_0 (embeddings y tensores sensibles), F32, F16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único, ~40 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE (mixture of experts) identificada como `qwen4exp`, con 56,4 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. La dimensión de embedding es de 2048 y el modelo incluye una capa MTP (multi-token prediction) inline en `blk.40` con 6 tensores `nextn`, lo que habilita decodificación especulativa. La arquitectura incorpora elementos de tipo SSM (tensores `ssm_out`, `ssm_beta_alpha`), proyecciones de indexer, expertos compartidos (`shexp`) y un tensor `per_layer_token_embd` denominado "engram".

Esta versión concreta es una recuantización realizada con el fork `advanced-gguf-quantizer` (AGQ), que incluye un parche ("Fix A") para la asignación de slots de escala NVFP4. El proceso consta de tres pasos documentados: generación de una imatrix nueva desde la fuente exacta (corpus de calibración de 1.293.436 bytes, 145 fragmentos, ~1,5 horas en CPU con 16 hilos), cuantización a NVFP4 con política de escalas de entrada `imatrix-rms`, y verificación estructural (451 pesos NVFP4 con sus 451 `.scale` y 451 `.input_scale`, 1814 tensores totales, 0 faltantes). La receta de tipos de tensor mantiene en Q8_0 los embeddings de entrada/salida, el tensor `per_layer_token_embd` (por incompatibilidad de Ollama/llama.cpp con NVFP4 en ese tensor) y tensores pequeños o sensibles (`ssm_beta_alpha`, `hc_*_down_inject`, `output_hc_*`). El hardware empleado fue 2× NVIDIA RTX 5060 Ti 16 GB (Blackwell sm_120) con 16 hilos de CPU.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades de visión-lenguaje: el pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imágenes junto con texto.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del modelo base Qwen4.
- Decodificación especulativa mediante la capa MTP inline (`blk.40`, 6 tensores `nextn`).
- Contexto extremadamente largo: hasta 1.048.576 tokens.
- Arquitectura MoE con ~3B parámetros activos, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Ejecución nativa en GPUs Blackwell mediante NVFP4, sin sobrecoste de dequantización.
- Compatibilidad con Ollama (0.40.23) y llama.cpp (b13085).

## Casos de uso

- **Análisis de documentos extensos con imágenes**: gracias a su ventana de hasta 1.048.576 tokens y su pipeline image-text-to-text, el modelo puede procesar informes, manuales técnicos o expedientes completos con figuras y tablas intercaladas en una sola pasada, sin necesidad de fragmentación agresiva.
- **Asistentes de código en local sobre GPU Blackwell**: con ~3B parámetros activos y ejecución NVFP4 nativa en RTX 50-series, es viable desplegar un asistente de programación en estaciones de trabajo con 2× RTX 5060 Ti 16 GB, manteniendo contexto largo para repositorios completos.
- **Generación aumentada por recuperación (RAG) multilingüe inglés-chino**: el soporte nativo de ambos idiomas y el contexto de 1M tokens permiten indexar corpus bilingües y responder consultas con citas extensas sin truncar pasajes.
- **Agentes autónomos con razonamiento multi-paso**: el modo de pensamiento y la capa MTP facilitan cadenas de razonamiento largas con decodificación especulativa, útil en tareas de planificación y uso de herramientas.
- **Procesamiento de imágenes técnicas en producción**: inspección de capturas, diagramas o documentación visual combinada con texto, aprovechando la entrada multimodal y el contexto largo para correlacionar múltiples imágenes en una misma conversación.
- **Despliegue en infraestructura con VRAM limitada pero GPUs Blackwell**: al ser NVFP4 un tipo de cómputo nativo en sm_120, el modelo se ejecuta sin dequantización intermedia, lo que reduce la latencia frente a cuantizaciones enteras de 4 bits en ese hardware.
- **Evaluación e investigación de cuantizaciones**: este modelo sirve como referencia reproducible del pipeline AGQ con imatrix, útil para estudiar el impacto de NVFP4 frente a Q4_K_XL en calidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo GGUF ocupa ~40 GB (42.683.353.792 bytes), por lo que se necesita al menos ~40 GB de VRAM para cargar todos los pesos en GPU; con overhead de contexto y KV cache, se recomienda 48 GB o más para contextos largos.
- **GPU recomendadas**: NVIDIA Blackwell (RTX 50-series, sm_120) para ejecución NVFP4 nativa; el autor validó con 2× RTX 5060 Ti 16 GB (32 GB totales, lo que implica descarga parcial a CPU o uso de offload). Para carga completa en GPU se requerirían GPUs de 48 GB o más (por ejemplo, RTX 6000 Ada/Blackwell o A100/H100 de 80 GB).
- **¿Cabe en consumer GPU?**: no en una sola consumer GPU de 16-24 GB; sí repartido entre 2× RTX 5060 Ti 16 GB como en la validación del autor, con posible offload a CPU.
- **Opciones de despliegue**: Ollama 0.40.23 (llama.cpp b13085), llama.cpp con soporte NVFP4 `get_rows`. vLLM y TGI no están mencionados en la información disponible.
- **Latencia y throughput**: no disponibles. El autor reporta que las pruebas de carga en CPU y de generación pasaron, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35b-Q4-NVFP4 (este) | 56,4B totales / ~3B activos | 1.048.576 tokens | NVFP4 + Q8_0 | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1.048.576 tokens | Original (no cuantizado) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-UD-Q4_K_XL | 56,4B totales / ~3B activos | 1.048.576 tokens | Q4_K_XL (GGUF, 2 partes, ~34 GB) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta cuantización frente a las alternativas. La diferencia principal entre las tres versiones es el formato de pesos: el modelo base sin cuantizar, la fuente Q4_K_XL de ~34 GB en dos partes y esta recuantización NVFP4 de ~40 GB en un único archivo con escalas por tensor.

## Limitaciones y advertencias

- **Tamaño del archivo mayor que la fuente**: NVFP4 ocupa ~40 GB frente a los ~34 GB de Q4_K_XL, porque almacena mantisa de 4 bits más escala por tensor e input-scale. La ventaja es calidad-por-bit en inferencia, no reducción de tamaño.
- **Dependencia de hardware Blackwell**: NVFP4 es un tipo de cómputo nativo de sm_120 (RTX 50-series); en GPUs anteriores la ejecución puede requerir dequantización o no estar soportada, con impacto en rendimiento.
- **Restricción en `per_layer_token_embd`**: este tensor debe permanecer en Q8_0 porque Ollama/llama.cpp no soporta NVFP4 en él; forzarlo a NVFP4 rompe la carga del modelo.
- **Versión de runtime específica**: validado con Ollama 0.40.23 (llama.cpp b13085); versiones anteriores pueden no soportar NVFP4 `get_rows`.
- **Idiomas limitados**: solo inglés y chino declarados; el rendimiento en castellano u otros idiomas no está documentado.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad o tasas de alucinación para esta cuantización.
- **Modelo experimental**: el modelo base se etiqueta como "Qwen4 experimental"; su estabilidad en producción no está garantizada.
- **Licencia Apache 2.0**: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen4-35B-A3B por si existieran condiciones adicionales no reflejadas en esta ficha.
- **Sin benchmarks publicados**: no hay datos de MMLU, HumanEval, GSM8K ni similares para esta cuantización, lo que impide cuantificar la pérdida de calidad frente al modelo base.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; el modelo no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AIconjured/Qwen4-35b-Q4-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización (advanced-gguf-quantizer): https://github.com/michaelw9999/advanced-gguf-quantizer
