# IteraCompute/prelude-base-MXFP4

## Resumen

`IteraCompute/prelude-base-MXFP4` es una cuantización de 4 bits en formato OCP MXFP4 del modelo base multilingüe `openeurollm/prelude-base`, desarrollado por OpenEuroLLM y cuantizado por IteraCompute. El modelo original emplea la arquitectura `Qwen3ForCausalLM` (transformer decoder-only) con 9.093.567.488 parámetros totales y está publicado bajo licencia Apache-2.0. Esta versión reduce el checkpoint de 16,94 GiB en BF16 a 7,44 GiB, un 56,1% menos, manteniendo los subsistemas críticos (`embed_tokens`, `lm_head` y capas de normalización) en BF16 nativo.

La relevancia de esta ficha radica en que se trata de una cuantización de estándar abierto (OCP MXFP4 con `group_size=32` y escalas E8M0) pensada para despliegue multiplataforma: soporta GPUs NVIDIA Blackwell de forma nativa, kernels Marlin en Ampere y Hopper, y AMD ROCm. El formato `compressed-tensors` permite cargar el modelo directamente en vLLM con `--quantization compressed-tensors`. La calidad de reconstrucción reportada es de 19,007 dB de SQNR medio en las matrices lineales, con un mínimo de 18,80 dB.

Al ser un modelo base (no ajustado por instrucciones), su propósito es la generación de texto y servir como punto de partida para fine-tuning. No se dispone de información publicada sobre composición del dataset de entrenamiento, número de tokens ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3ForCausalLM`) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | OCP MXFP4 (`mxfp4-pack-quantized`, `group_size=32`, escalas E8M0 con MSE de 3 candidatos); matrices del transformer en FP4, `embed_tokens`/`lm_head`/norms en BF16 |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (2 shards, 651 tensores, `SHA256SUMS` verificado) |

## Arquitectura y entrenamiento

El modelo base subyacente es `openeurollm/prelude-base` (commit `cca9d8d3`), un transformer decoder-only de la familia Qwen3 con 9.093 millones de parámetros. Esta versión MXFP4 cuantiza 252 matrices lineales del transformer a 4 bits (3,44 GiB) y preserva en BF16 nativo los subsistemas sensibles a la cuantización: `embed_tokens`, `lm_head` y las capas de normalización (4,00 GiB en total). El esquema de escalas emplea E8M0 con selección por error cuadrático medio entre tres candidatos, y agrupación de 32 elementos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por fases de RLHF, DPO o ajuste por instrucciones. El modelo es de tipo base, por lo que no incorpora alineación conversacional. La innovación técnica destacable de esta ficha es el propio pipeline de cuantización: exportación a un formato estándar OCP MXFP4 compatible con kernels de vLLM para Blackwell, Marlin (Ampere/Hopper) y ROCm, con verificación de integridad mediante SHA256.

## Capacidades

- Generación de texto autoregresiva como modelo base (sin ajuste por instrucciones).
- Capacidades multilingües, orientadas al ecosistema OpenEuroLLM (idiomas europeos; lista exacta no disponible).
- Punto de partida para fine-tuning supervisado y ajuste por instrucciones.
- Inferencia eficiente en 4 bits con kernels optimizados por hardware (Blackwell nativo, Marlin, ROCm).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Fine-tuning de modelos multilingües europeos: el checkpoint de 7,44 GiB permite ajustar un modelo de 9B en una sola GPU de 24 GB con técnicas de adaptación de bajo rango, partiendo de una base ya cuantizada y lista para vLLM.
- Servicio de generación de texto en producción con vLLM: la carga con `--quantization compressed-tensors` y `--max-model-len 32768` permite desplegar un endpoint de completado con contexto largo en hardware Blackwell, Ampere/Hopper o AMD.
- Investigación en cuantización: sirve como referencia reproducible de OCP MXFP4 con SQNR medido (19,007 dB medio, 18,80 dB mínimo) para comparar esquemas de cuantización de 4 bits.
- Despliegue en clústeres AMD ROCm: al soportar ROCm, permite servir el modelo en GPUs Instinct sin depender del ecosistema CUDA.
- Evaluación comparativa de formatos FP4: junto con su gemelo NVFP4 (`IteraCompute/prelude-base-NVFP4`), permite medir diferencias de calidad y rendimiento entre MXFP4 y NVFP4 sobre el mismo modelo base.
- Generación de texto multilingüe en entornos con restricciones de VRAM: el peso reducido facilita servir el modelo en GPUs de gama consumer con suficiente memoria para el contexto configurado.
- Base para pipelines de destilación o generación de datos sintéticos multilingües, dado que el modelo base no requiere alineación conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de calidad reportado es la métrica de reconstrucción de la cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 19,007 dB |
| SQNR minimo | 18,80 dB |
| RMSE relativo aproximado | 11,21% |
| Reduccion de tamano del checkpoint | -56,1% (16,94 GiB a 7,44 GiB) |
| Matrices cuantizadas | 252 |
| Tensores totales | 651 (2 shards) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB solo para pesos; con overhead de runtime y caché KV para 32.768 tokens, se recomienda un mínimo de 16-24 GB.
- GPUs recomendadas: NVIDIA Blackwell (soporte nativo MXFP4), Ampere y Hopper mediante kernels Marlin (A100, H100, RTX 30/40), y AMD con ROCm.
- Cabe en GPU consumer: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) para contextos moderados; contextos de 32K requieren margen adicional de VRAM.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (soporte documentado); otros runtimes no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `IteraCompute/prelude-base-MXFP4` | 9,09B | 32.768 | MXFP4 (compressed-tensors) | Apache-2.0 | SQNR 19,007 dB; vLLM, Marlin, ROCm |
| `IteraCompute/prelude-base-NVFP4` | 9,09B | no disponible | NVFP4 | Apache-2.0 | Gemelo del mismo autor con formato NVFP4 |
| `openeurollm/prelude-base` | 9,09B | no disponible | BF16 | Apache-2.0 | Modelo base sin cuantizar, 16,94 GiB |

No se dispone de datos de rendimiento en tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado por instrucciones ni alineado, por lo que puede generar contenido inapropiado o divagar sin formato conversacional.
- La cuantización a 4 bits introduce pérdida de calidad medible (SQNR medio 19,007 dB, RMSE relativo ~11,21%); el impacto en tareas concretas no está documentado.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de fidelidad.
- La lista concreta de idiomas soportados no está disponible; la etiqueta `multilingual` no garantiza cobertura uniforme.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El soporte de despliegue documentado se limita a vLLM con `compressed-tensors`; otros runtimes pueden no cargar el formato MXFP4 correctamente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- No se documentan sesgos específicos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/prelude-base-MXFP4
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Gemelo NVFP4: https://huggingface.co/IteraCompute/prelude-base-NVFP4
- Colección HF de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Toolkit de cuantización (GitHub): https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/
