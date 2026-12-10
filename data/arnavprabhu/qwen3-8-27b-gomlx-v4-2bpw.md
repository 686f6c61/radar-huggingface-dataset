# arnavprabhu/Qwen3.8-27B-GoMLX-V4-2bpw

## Resumen

Qwen3.8-27B-GoMLX-V4-2bpw es una cuantización extrema a 2 bits por peso (2-bpw) del modelo multimodal Qwen/Qwen3.8-27B, un transformer denso de 64 capas con capacidades de visión y lenguaje (pipeline image-text-to-text). La publica el usuario arnavprabhu dentro del ecosistema GoMLX, un motor de inferencia orientado específicamente a Apple Silicon con kernels Metal 4 NAX, y está pensada para ejecutarse en Macs con 16-24 GB de RAM.

El checkpoint reduce el modelo base a 10,08 GB en disco mediante una combinación de cuantización vectorial por bloques (W2V8, W25V4 y W3V4), transformada rápida de Hadamard de 128 dimensiones (FWHT-128), GPTAQ en cuatro etapas y asignación de precisión por capas basada en la información de Fisher (YAQA). El resultado declarado es una divergencia KL de 0,1638 frente al profesor BF16, cinco veces menor que la del cuantizado oQ2 (0,8187), con un tamaño 1,24 GB inferior y un prefill 1,41 veces más rápido que UD-Q2_K_XL de Unsloth.

Es relevante porque demuestra que es posible mantener un modelo de 27B con visión en un formato de 2 bits con pérdida de calidad acotada, algo crítico para desplegar LLMs en hardware de consumo Apple sin depender de GPUs dedicadas. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas con capacidades de visión (VLM), formato de cuantización `gomlx_sym_block_int` |
| Parámetros totales | 4.128.005.360 (según safetensors del checkpoint cuantizado) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2-bpw con esquemas W2V8, W25V4 y W3V4 (grupo GS=128, FWHT-128, GPTAQ de 4 etapas, YAQA Fisher) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato propietario `gomlx_sym_block_int` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas con torre de visión, del que no se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset. El checkpoint aquí descrito no es un modelo entrenado desde cero, sino una cuantización post-entrenamiento del Qwen/Qwen3.8-27B original: no hay RLHF ni DPO adicionales, sino una compresión de pesos.

La innovación técnica reside en el esquema de cuantización de GoMLX V4. Se emplea cuantización vectorial por bloques con grupos de 128 elementos, aplicando una transformada rápida de Hadamard (FWHT-128) fusionada en registro para rotar los pesos antes de cuantizar, lo que reduce los valores atípicos. La asignación de precisión por capa (YAQA, basada en la información de Fisher) decide qué capas reciben W3V4, W25V4 o W2V8, y GPTAQ en cuatro etapas refina los parámetros de cuantización. El formato elimina el overhead de puntos cero y sesgos, y los kernels están optimizados para Metal 4 NAX en chips M5 y M6.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (image-text-to-text), al conservar la torre de visión del modelo base.
- Razonamiento y matemáticas (heredadas del modelo base Qwen3.8-27B).
- Generación de código.
- Capacidades multilingües, con foco en inglés y chino.
- Soporte de tool calling y function calling (heredado del modelo base; no verificado explícitamente en la model card).
- Despliegue mediante APIs compatibles con OpenAI y Anthropic a través del servidor `omlx serve`.
- No se documenta modo thinking explícito ni capacidades de audio en la información disponible.

## Casos de uso

- Asistente local en Mac: ejecutar un VLM de 27B en un MacBook con 16-24 GB de RAM usando GoMLX y el servidor `omlx serve`, sirviendo una API compatible con OpenAI para integrarse en herramientas de escritorio.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede procesar capturas, diagramas o facturas escaneadas junto a texto en un flujo image-text-to-text.
- Prototipado de agentes en Apple Silicon: el soporte de tool calling permite construir agentes multi-paso sin GPU dedicada, aprovechando el prefill de 535 tok/s para contextos largos.
- Chat multilingüe en inglés y chino: adecuado para aplicaciones de atención al usuario en这两个 idiomas con requisitos de privacidad (ejecución 100% local).
- Generación de código asistida en el editor: integrable vía API local para autocompletado y explicación de fragmentos, con la ventaja de no enviar código a la nube.
- Investigación en cuantización: sirve como referencia reproducible para comparar esquemas de 2 bits (W2V8/W25V4/W3V4) frente a GGUF Q2 y MLX Q2 en términos de KL y velocidad.
- Evaluación de VLM en hardware de consumo: banco de pruebas para medir latencia y calidad de un VLM de 27B en chips M5/M6 con Metal 4 NAX.

## Benchmarks y rendimiento

Medidos en un Apple M5 Pro de 64 GB (GPU de 20 núcleos, Metal 4 NAX) contra el profesor BF16 exacto sobre 2.040 tokens estrictamente reservados:

| Modelo | Tamaño | KL limpia | KL P99 | Top-1% | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|
| GoMLX V4-2bpw (este) | 10,08 GB | 0,1638 | 1,538 | 86,6% | 535 tok/s | 18,6 tok/s |
| Unsloth UD-Q2_K_XL (GGUF, solo texto) | 9,95 GB | 0,0654 | 0,631 | 91,3% | 379 tok/s | 21,7 tok/s |
| oQ2 (TensorFold) | 11,32 GB | 0,8187 | 4,405 | 69,2% | 446 tok/s | 23,2 tok/s |
| MLX Q2 (gs=64) | 10,01 GB | 0,9594 | 5,352 | 67,7% | 430 tok/s | 23,1 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; solo métricas de fidelidad de cuantización (KL) y velocidad.

## Requisitos de hardware

- RAM recomendada: 16-24 GB o más en Mac (el checkpoint ocupa 10,08 GB en disco).
- Hardware objetivo: Apple Silicon M1-M6, con optimización específica para M5 y M6 con Metal 4 NAX.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por los kernels Metal de GoMLX; el formato `gomlx_sym_block_int` está atado al motor GoMLX.
- Cabe en Macs de consumo con 16 GB de RAM unificada, aunque 24 GB o más es lo recomendado.
- Despliegue: GoMLX (`omlx serve`) con APIs compatibles OpenAI y Anthropic y UI web en `/admin`; requiere compilar los kernels Metal (Xcode completo o `make install-no-kernels`).
- Rendimiento medido en M5 Pro: prefill de 535 tok/s y decode de 18,6 tok/s.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tamaño | Bits | KL limpia | Prefill | Visión | Licencia |
|---|---:|---:|---:|---:|---|---|
| GoMLX V4-2bpw | 10,08 GB | 2 | 0,1638 | 535 tok/s | Sí | Apache 2.0 |
| Unsloth UD-Q2_K_XL | 9,95 GB | 2 | 0,0654 | 379 tok/s | No (solo texto) | Apache 2.0 (base) |
| oQ2 (TensorFold) | 11,32 GB | 2 | 0,8187 | 446 tok/s | No disponible | No disponible |
| MLX Q2 (gs=64) | 10,01 GB | 2 | 0,9594 | 430 tok/s | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización a 2 bits introduce pérdida de calidad medible: KL de 0,1638 frente al profesor, superior a la de UD-Q2_K_XL (0,0654); el Top-1% baja al 86,6%.
- Riesgo de alucinación incrementado respecto al modelo BF16 original por la compresión agresiva de pesos.
- El formato `gomlx_sym_block_int` solo es compatible con el motor GoMLX; no se puede cargar en llama.cpp, vLLM, Ollama ni MLX estándar.
- Requiere compilar kernels Metal específicos y está atado a macOS con Apple Silicon; no hay soporte para CUDA ni ROCm.
- La longitud de contexto no se documenta en la información disponible.
- Los idiomas principales son inglés y chino; el rendimiento en castellano no está verificado.
- El autor del checkpoint (arnavprabhu) no es el desarrollador del modelo base; conviene validar la calidad antes de usarlo en producción.
- Aunque la licencia es Apache 2.0, verificar los términos del modelo base Qwen/Qwen3.8-27B para uso comercial.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GoMLX: https://github.com/arnavprabhu/GoMLX
- Especificación de cuantización: https://github.com/arnavprabhu/GoMLX/blob/main/docs/SYM_BLOCK_INT.md
- Servidor upstream oMLX: https://github.com/jundot/omlx
- Checkpoint hermano 4-bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-4bpw
- Checkpoint hermano 8-bpw: https://huggingface.co/arnavprabhu/Qwen3.8-27B-GoMLX-V4-8bpw
