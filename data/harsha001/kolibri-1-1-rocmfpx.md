# Harsha001/Kolibri-1.1-ROCmFPX

## Resumen

Kolibri-1.1-ROCmFPX es una cuantización en formato GGUF del modelo Kolibri-1.1 de Aleph Alpha, un modelo de razonamiento de tipo mixture-of-experts (MoE) de 75.112.720.979 parámetros totales con aproximadamente 3.400 millones de parámetros activos por token, orientado a alemán e inglés. La cuantización la publica el usuario Harsha001 y emplea los tipos de peso de baja precisión ROCmFPX (ROCmFP4 y ROCmFPX), diseñados para GPUs AMD mediante Vulkan y HIP/ROCm, con recetas optimizadas para el chip Strix Halo (`gfx1151`).

El modelo base incorpora atención dispersa para contextos largos, modo de razonamiento y soporte de tool calling, y redondea sus claves y valores de atención a NVFP4 tal como se hizo durante el entrenamiento. La relevancia de esta publicación radica en que permite ejecutar un MoE de 75B en hardware AMD de consumo o semiprofesional (por ejemplo, un Strix Halo con 128 GB de memoria unificada) con el archivo de 4 bits de 40,2 GB, aunque requiere un fork específico de llama.cpp (HV3002/ROCmFPX) y no es una release oficial de Aleph Alpha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) con atención dispersa; pesos base en BF16/FP8 convertidos a GGUF |
| Parametros totales | 75.112.720.979 |
| Parametros activos | Aproximadamente 3.400 millones por token |
| Longitud de contexto | Hasta 32.768 tokens en el ejemplo de ejecución (`-c 32768`); longitud máxima de entrenamiento no disponible |
| Tipos de cuantizacion | `Q8_0_ROCMFPX` (8 bits, 77,6 GB) y `Q4_0_ROCMFP4_STRIX` (4 bits, 40,2 GB, recomendado) |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX/ROCmFP4, requieren fork HV3002/ROCmFPX) |

## Arquitectura y entrenamiento

Kolibri-1.1 es un transformer de tipo mixture-of-experts con unos 75.100 millones de parámetros totales y aproximadamente 3.400 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. Incorpora atención dispersa (operaciones `LIGHTNING_INDEXER` y `TOP_K_MASK` en el runtime) para manejar contextos largos, y redondea las claves y valores de atención a NVFP4, coherente con el entrenamiento, mediante una operación ggml nueva (`ROUND_NVFP4`). El modelo base incluye modo de razonamiento y tool calling.

La cuantización se realizó en tres pasos: conversión de los pesos FP8 originales a BF16 con `convert_hf_to_gguf.py --outtype bf16` del fork, generación de una importance matrix a partir de una copia `Q8_0` sobre el corpus `calibration_datav3` en fragmentos de 4096 tokens, y cuantización con `LLAMA_ROCMFPX_TENSOR_SCALE=1 llama-quantize --imatrix`. El escalado por tensor (un factor potencia de dos por tensor, con su inverso almacenado en un tensor `.scale` que el fork aplica a la salida de la matmul) evita la pérdida de precisión que sufrirían los bloques de 32 pesos con pesos muy pequeños. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con modo de razonamiento explícito (etiquetas think) y razonamiento multi-paso.
- Soporte de tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso.
- Atención dispersa para contextos largos (hasta 32.768 tokens en la configuración de ejemplo).
- Capacidades multilingües limitadas a alemán e inglés.
- No se mencionan capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Atención al cliente en alemán e inglés: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto gracias a la atención dispersa, adecuado para soporte técnico con historiales largos.
- Generación de código y automatización de herramientas: el soporte de tool calling permite integrarlo en pipelines que invocan APIs o ejecutan acciones estructuradas.
- Asistentes de razonamiento para análisis técnico: el modo de razonamiento y los 3.400 millones de parámetros activos por token permiten obtener respuestas razonadas con un coste de inferencia menor que un modelo denso de 75B.
- Despliegue local en estaciones de trabajo AMD: con el cuantizado de 4 bits (40,2 GB) puede ejecutarse en un Strix Halo de 128 GB, útil para prototipado y entornos con requisitos de privacidad de datos.
- Procesamiento de documentos largos en alemán: la ventana de 32.768 tokens permite resumir o extraer información de contratos y documentación técnica extensa.
- Evaluación de cuantizaciones y benchmarking de hardware AMD: el repositorio incluye métricas de PPL, KLD y coincidencia de top-1 frente a `Q8_0`, útil para medir el impacto de ROCmFP4 en GPUs `gfx1151`.

## Benchmarks y rendimiento

Medido en WikiText-2 test, 8 fragmentos de 4096 tokens, backend CPU del fork, solo texto en inglés. Referencia: `Q8_0` estándar de llama.cpp del modelo BF16 (75 GB), con PPL 8.540. KLD es la divergencia KL media de la distribución del siguiente token respecto a esa referencia (menor es mejor); "Same top" es la frecuencia con la que el cuantizado elige el mismo siguiente token.

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| `Kolibri-1.1-Q8_0_ROCMFPX.gguf` | 77,6 GB | 8,577 | 0,0712 | 91,52% |
| `Kolibri-1.1-Q4_0_ROCMFP4_STRIX.gguf` | 40,2 GB | 8,641 | 0,1433 | 86,40% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 77,6 GB para `Q8_0_ROCMFPX` y 40,2 GB para `Q4_0_ROCMFP4_STRIX` (más overhead de contexto KV; el ejemplo usa `-c 32768`).
- GPU recomendadas: AMD Strix Halo (`gfx1151`) con 128 GB de memoria unificada para el cuantizado de 4 bits; el de 8 bits requiere más de 77,6 GB.
- No cabe en GPUs de consumo con 24 GB o menos; requiere hardware con al menos 40 GB de memoria para el cuantizado de 4 bits.
- Opciones de despliegue: exclusivamente el fork HV3002/ROCmFPX de llama.cpp (rama `main`), compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, ejecutando `llama-server`. Stock llama.cpp, LM Studio, Ollama y builds antiguas de ROCmFPX no cargan estos archivos.
- Con Vulkan, las operaciones `ROUND_NVFP4`, `LIGHTNING_INDEXER` y `TOP_K_MASK` se ejecutan en CPU por falta de kernels Vulkan, con menor velocidad.
- Latencia y throughput: no disponibles. Los archivos no se han probado aún en hardware AMD según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kolibri-1.1-ROCmFPX (este) | 75,1B totales / ~3,4B activos | Hasta 32.768 tokens (ejemplo) | Apache-2.0 | GGUF ROCmFPX, requiere fork HV3002/ROCmFPX |
| Aleph-Alpha/Kolibri-1.1-GGUF | 75,1B totales / ~3,4B activos | No disponible | Apache-2.0 | GGUF estándar de llama.cpp, oficial |
| Aleph-Alpha/Kolibri-1-BF16 | 75,1B totales / ~3,4B activos | No disponible | Apache-2.0 | BF16, versión anterior del modelo |

No se dispone de datos de rendimiento comparativos entre estas variantes más allá de las métricas de PPL y KLD del propio repositorio.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD según la model card; el rendimiento real en Strix Halo está pendiente de verificación.
- Requieren un build concreto del fork HV3002/ROCmFPX (soporte de Kolibri 1.1 portado desde llama.cpp PR #32891); builds antiguas, stock llama.cpp, LM Studio y Ollama no los cargan.
- Con Vulkan, las operaciones de redondeo NVFP4 y atención dispersa se ejecutan en CPU, lo que reduce la velocidad.
- Con más de una secuencia paralela, la atención dispersa necesita `--kv-unified`.
- Las métricas de calidad (PPL, KLD, Same top) se midieron solo con texto en inglés; el comportamiento en alemán no está cuantificado.
- El cuantizado de 4 bits pierde precisión frente a `Q8_0` (KLD 0,1433 frente a 0,0712; Same top 86,40% frente a 91,52%).
- No es una release oficial de Aleph Alpha; se recomienda seguir la guía de uso responsable del modelo base.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; aplican los del modelo base Kolibri-1.1.
- Licencia Apache-2.0, permisiva para uso comercial, con la condición de respetar la guía de uso responsable de Aleph Alpha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Kolibri-1.1-ROCmFPX
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- GGUF oficial de Aleph Alpha: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Versión BF16 de Kolibri 1: https://huggingface.co/Aleph-Alpha/Kolibri-1-BF16
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
- Guía de uso responsable: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Referencia citada en la model card (modelo distinto): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
