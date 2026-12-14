# IteraCompute/ZAYA1.5-8B-Diffusion-MXFP4

## Resumen

ZAYA1.5-8B-Diffusion-MXFP4 es una cuantización en formato OCP MXFP4 del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por IteraCompute. El modelo base, desarrollado por Zyphra, es un transformer de mezcla de expertos (MoE) con 8,8 mil millones de parámetros totales y 1,3 mil millones activos, al que se añaden cabezas de borrador de difusión (0,67 mil millones de parámetros) que habilitan decodificación especulativa autoinducida. Esta versión cuantizada reduce el peso en memoria un 62,2 %, pasando de 17,72 GiB en BF16 a 6,70 GiB, lo que permite desplegarlo en GPUs de consumo de 12-16 GB.

La relevancia de esta ficha radica en que es la primera construcción MXFP4 en el Hub para este modelo concreto, empleando el formato `mxfp4-pack-quantized` con `group_size=32` y escalas E8M0 seleccionadas mediante búsqueda MSE entre tres candidatos. El resultado es un SQNR medio de 19,002 dB en los expertos, manteniendo en BF16 nativo las cabezas de difusión, la atención convolucional comprimida (CCA), los routers MoE y los embeddings, lo que preserva la fidelidad de la decodificación especulativa.

El modelo soporta tool calling y está pensado para generación de texto conversacional en inglés, con una ventana de contexto de 131K tokens. Su licencia Apache 2.0 facilita el uso comercial, y su integración con vLLM permite desplegarlo tanto en NVIDIA Blackwell/Hopper/Ampere como en AMD ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención convolucional comprimida (CCA) y cabezas de difusión para decodificación especulativa |
| Parametros totales | 8,8 mil millones (modelo base) + 0,67 mil millones (cabezas de difusión) |
| Parametros activos | 1,3 mil millones (MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | OCP MXFP4 (`mxfp4-pack-quantized`, `group_size=32`, escalas E8M0 con búsqueda MSE de 3 candidatos); pesos W4A16; componentes críticos en BF16/F32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con vLLM, `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion emplea una arquitectura de mezcla de expertos con 8,8 mil millones de parámetros totales y 1,3 mil millones activos por token, combinada con 40 capas de atención convolucional comprimida (CCA). La innovación principal reside en sus cabezas de difusión autoespeculativas: un mecanismo de borrador que genera bloques paralelos de 7 tokens, actuando como decodificación especulativa nativa sin necesidad de un modelo borrador separado. Los routers MoE son de top-1, y el vocabulario está atado con 262.272 entradas.

Esta versión cuantizada fue construida por IteraCompute a partir del commit fijado `78515d407392a24f39c3791254ec3e149de85153` del modelo original. La cuantización aplica MXFP4 a las 80 pilas 3D `FusedMoE` (640 matrices `gate_up_proj` y 640 `down_proj`, es decir, 1.280 slices) mediante búsqueda MSE de escalas E8M0 entre los candidatos `[emax, emax-1, emax+1]`. Se preservan en BF16 nativo las cabezas de difusión (1,25 GiB), las 40 capas CCA, los 40 routers MoE y los embeddings atados (1,00 GiB), sumando 2,72 GiB protegidos. No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés con ventana de contexto de 131K tokens.
- Razonamiento multi-paso y resolución de tareas de ingeniería de software (61,1 % en SWE-bench Verified según la model card del modelo base).
- Soporte de tool calling y function calling, según las etiquetas del repositorio.
- Decodificación especulativa autoinducida mediante cabezas de difusión que generan bloques paralelos de 7 tokens.
- Capacidades de agente y razonamiento multi-paso.
- Cuantización W4A16 que reduce el peso a 6,70 GiB manteniendo los componentes críticos en BF16.
- Compatibilidad con vLLM en NVIDIA Blackwell (W4A4), GPUs Marlin SM80+ (RTX 30/40, Hopper) y AMD ROCm.

## Casos de uso

- Despliegue en GPUs de consumo: al ocupar solo 6,70 GiB de pesos, el modelo cabe en tarjetas de 12-16 GB, lo que permite ejecutar un MoE de 8,8B con contexto de 131K en hardware asequible para prototipado e investigación.
- Generación de código en producción: con un 61,1 % en SWE-bench Verified y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión automática de parches y generación de tests.
- Agentes autónomos multi-paso: la ventana de 131K tokens permite mantener el estado de tareas largas y el historial de herramientas invocadas sin truncar el contexto.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en inglés con contexto extenso, reduciendo la pérdida de información en diálogos largos.
- Servicio de inferencia de bajo coste en clústeres heterogéneos: al soportar Blackwell, Hopper, Ampere y ROCm, permite desplegar la misma cuantización en flotas mixtas de GPUs sin reconvertir pesos.
- Experimentación con decodificación especulativa: las cabezas de difusión en BF16 nativo permiten estudiar y medir el impacto de la decodificación paralela de 7 tokens en latencia y throughput.
- Evaluación de cuantización MXFP4: el artefacto incluye `SHA256SUMS`, `quantization-run.json` y scripts de validación estructural, lo que lo hace útil como referencia reproducible para investigar el impacto de MXFP4 en modelos MoE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SWE-bench Verified (modelo base) | 61,1 % |
| SQNR medio de expertos (MXFP4) | 19,002 dB |
| SQNR mínimo de expertos (MXFP4) | 18,53 dB |
| Tamano de safetensors (MXFP4) | 6,70 GiB (7,20 GB) |
| Tamano de safetensors (BF16) | 17,72 GiB (19,02 GB) |
| Reduccion de VRAM vs BF16 | -62,2 % |
| SQNR medio de expertos (NVFP4, build hermana) | 20,465 dB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantización específica en la información disponible; el dato de SWE-bench corresponde al modelo base BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,70 GiB solo de pesos; con overhead de activaciones y caché KV para 131K de contexto, se recomienda un mínimo de 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (W4A4 nativo), Hopper (H200, H100) y Ampere (A100) mediante kernels Marlin; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en tarjetas de 12-16 GB según la longitud de contexto y el lote.
- Opciones de despliegue: vLLM (librería declarada), con soporte de `compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/ZAYA1.5-8B-Diffusion-MXFP4 | 8,8B / 1,3B (+0,67B difusión) | 131K | MXFP4 (6,70 GiB) | Apache 2.0 | Hugging Face, vLLM |
| IteraCompute/ZAYA1.5-8B-Diffusion-NVFP4 | 8,8B / 1,3B (+0,67B difusión) | 131K | NVFP4 (6,94 GiB) | Apache 2.0 | Hugging Face, vLLM |
| Zyphra/ZAYA1.5-8B-Diffusion (BF16) | 8,8B / 1,3B (+0,67B difusión) | 131K | BF16 (17,72 GiB) | Apache 2.0 | Hugging Face |

La build NVFP4 ofrece mayor SQNR (20,465 dB frente a 19,002 dB) pero está restringida a NVIDIA Blackwell con `group_size=16`; la MXFP4 prioriza compatibilidad multiplataforma (Blackwell, Marlin SM80+, ROCm) con un peso ligeramente menor. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La cuantización MXFP4 introduce pérdida de fidelidad en los expertos (SQNR medio 19,002 dB, mínimo 18,53 dB), lo que puede degradar tareas sensibles a precisión numérica.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- No se han publicado benchmarks de tareas para la versión cuantizada; los datos de rendimiento corresponden al modelo base en BF16.
- El recuento de parámetros del repositorio no está verificado por el Hub; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y de las dependencias de vLLM y `compressed-tensors` para uso comercial.
- El soporte de kernels MXFP4 depende de la versión de vLLM y del backend de GPU; en hardware no soportado puede requerir fallback a otras rutas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/ZAYA1.5-8B-Diffusion-MXFP4
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Build hermana NVFP4: https://huggingface.co/IteraCompute/ZAYA1.5-8B-Diffusion-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- IteraBot Desktop: https://iteracompute.com/harness/
