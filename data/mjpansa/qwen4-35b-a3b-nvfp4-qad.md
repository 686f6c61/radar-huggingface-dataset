# MJPansa/Qwen4-35B-A3B-NVFP4-QAD

## Resumen

Qwen4-35B-A3B-NVFP4-QAD es un checkpoint cuantizado del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario MJPansa. Se trata de una cuantizacion de precision mixta que combina expertos MoE en W4A4 NVFP4 (4 bits en pesos y activaciones) con proyecciones de atencion en W8A8 MXFP8, refinada mediante destilacion consciente de cuantizacion (QAD) para recuperar la perdida de calidad respecto al modelo original en BF16.

El modelo base es un transformer MoE multimodal (texto, imagen y video a texto) con 35B parametros totales y 3B activos, contexto nativo de 1M tokens y soporte de tool calling. La innovacion principal de esta version cuantizada es que los expertos enrutados se ejecutan en 4 bits nativos sin de-cuantizar a BF16 durante el computo, lo que reduce drasticamente los requisitos de VRAM: solo 21,99 GiB en GPU con vLLM, ya que la tabla PLE FP8 de 19 GiB se descarga a RAM del host.

Es relevante para desarrolladores que necesitan desplegar un modelo MoE de gran contexto en hardware de consumo, como una RTX 5090 de 32 GB, manteniendo capacidades de razonamiento, vision y tool calling con una fidelidad cercana al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4MoeForConditionalGeneration) con Gated DeltaNet y Qwen Sparse Attention |
| Parametros totales | 56.017.955.475 (segun safetensors); model card indica 35B totales |
| Parametros activos | 3B (MoE, 256 expertos por capa, 40 capas) |
| Longitud de contexto | 1M tokens nativo; max_model_len configurado a 69.632 en evaluacion |
| Tipos de cuantizacion | W4A4 NVFP4 (expertos MoE), W8A8 MXFP8 (atencion GDN y QSA), FP8 KV cache, FP8 PLE tables |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MIXED_PRECISION de NVIDIA ModelOpt) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, de los cuales solo una fraccion se activa por token (3B activos de 35B totales). Incorpora mecanismos de atencion hibridos: Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, que permiten manejar contextos de hasta 1M tokens con coste computacional reducido. Es multimodal nativo, aceptando entradas de texto, imagen y video.

La cuantizacion se realizo en dos fases. Primero, una cuantizacion post-entrenamiento (PTQ) a W4A4 NVFP4 en los expertos y W8A8 MXFP8 en las proyecciones de atencion. Despues, se aplico destilacion consciente de cuantizacion (QAD) contra el profesor de alta precision para recuperar la deriva de logits introducida por la cuantizacion agresiva. El resultado se exporto en formato MIXED_PRECISION de NVIDIA Model Optimizer. Los expertos usan escalado por bloques de 16 (E4M3 local mas FP32 global). La tabla PLE n-gram de 19 GiB se mantiene en FP8 y se descarga a RAM del host por defecto.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (etiquetas think).
- Razonamiento matematico avanzado y resolucion de problemas STEM.
- Generacion y comprension de codigo, incluyendo problemas competitivos.
- Vision-language: entrada de imagen y video a texto (pipeline image-text-to-text).
- Tool calling y function calling nativo, con parser qwen4 verificado en vLLM.
- Soporte de agentes y razonamiento multi-paso con parser de razonamiento dedicado.
- Contexto largo de hasta 1M tokens nativo, util para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens) gracias a su ventana nativa, manteniendo coherencia en historiales extensos y usando tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y parser de razonamiento, lo que permite integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests y explicacion de errores con razonamiento verificable.
- Analisis de documentos multimodales: al aceptar imagen y video, puede procesar capturas, diagramas o grabaciones junto con texto para extraer informacion estructurada en flujos de trabajo documentales.
- Asistentes de investigacion matematica: con resultados de 94,00 en MATH-500 y 91,67 en AIME 2025, es adecuado para tutoria y resolucion asistida de problemas STEM con cadenas de razonamiento largas.
- Despliegue en hardware de consumo: al caber en 21,99 GiB de VRAM en vLLM, permite servir un modelo MoE de 35B en una RTX 5090 de 32 GB con contexto superior a 400K, ideal para prototipos y entornos de desarrollo locales.
- Agentes autonomos con herramientas: la combinacion de tool calling nativo, razonamiento multi-paso y contexto largo permite construir agentes que planifican, ejecutan llamadas a APIs y mantienen estado en tareas complejas.
- Procesamiento de video a texto: para transcripcion descriptiva, resumen de contenido audiovisual o generacion de subtitulos contextualizados en pipelines de media.

## Benchmarks y rendimiento

Resultados con modo thinking, segun la model card:

| Categoria | Benchmark | Harness | Runs | Resultado |
|---|---|---|---|---|
| Instruction following | IFEval (0-shot, prompt-level strict) | lm-eval | avg@3 | 81,08 |
| Instruction following | IFEval (0-shot, inst-level strict) | lm-eval | avg@3 | 87,37 |
| Razonamiento y matematicas | GSM8K Platinum (0-shot, strict-match) | lm-eval | avg@3 | 95,56 |
| Razonamiento y matematicas | MATH-500 (0-shot, pass@1) | lighteval | avg@3 | 94,00 |
| Razonamiento y matematicas | GPQA Diamond (0-shot, pass@1) | lighteval | avg@3 | 85,35 |
| Razonamiento y matematicas | AIME 2025 (0-shot, pass@1) | lighteval | avg@8 | 91,67 |
| Codigo | LiveCodeBench v6 (Feb-May 2025, 175 problemas) | lighteval | avg@3 | 77,35 |

Fidelidad de destilacion frente a PTQ de la misma precision:

| Checkpoint | KL Divergence | Top-1 Agreement | Top-5 Agreement | Teacher-Aligned NLL |
|---|---|---|---|---|
| PTQ baseline misma precision | 66,93e-3 | 91,82% | 99,52% | 0,6305 |
| Qwen4-35B-A3B-NVFP4-QAD | 61,18e-3 | 91,89% | 99,54% | 0,6223 |

El modelo recupera el 98,2% del rendimiento del Qwen4-35B-A3B BF16 de referencia en GPQA Diamond (85,35 frente a 86,9). En LiveCodeBench v6, el 77,35 corresponde a respuestas completadas dentro del limite de 65K tokens; incluyendo respuestas truncadas, el resultado global es 61,14.

## Requisitos de hardware

- VRAM estimada en vLLM: 21,99 GiB en GPU, ya que la tabla PLE FP8 de 19 GiB se descarga a RAM del host por defecto.
- Tamano en disco: 40,99 GiB (repo de 44,1 GB).
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GB con contexto superior a 400K tokens.
- GPU recomendadas: RTX 5090 (32 GB) para consumo; A100, H100 o superiores para mayor throughput y contextos maximos.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` y flags `--quantization modelopt_mixed --kv-cache-dtype fp8 --reasoning-parser qwen4`. Requiere soporte de NVFP4 y MXFP8, por lo que llama.cpp u Ollama no son compatibles directamente con este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-QAD | 35B totales / 3B activos | 1M | Apache-2.0 | safetensors NVFP4/MXFP8 | Cuantizacion W4A4 con QAD, vision y tool calling |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | 1M | Apache-2.0 | safetensors BF16 | Modelo de referencia, mayor VRAM requerida |
| PTQ W4A4 NVFP4 misma precision | 35B totales / 3B activos | 1M | Apache-2.0 | safetensors NVFP4/MXFP8 | Sin QAD, peor fidelidad (KL 66,93e-3) |

No se dispone de datos de benchmarks de modelos alternativos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A4 introduce cierta deriva de logits incluso tras QAD; el modelo recupera el 98,2% del rendimiento BF16 en GPQA Diamond, pero no es identico al original.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en cadenas de razonamiento largas y contextos muy extensos.
- Los idiomas soportados no estan documentados en la informacion disponible; el rendimiento fuera del ingles y chino puede degradarse.
- El despliegue requiere vLLM con soporte de NVFP4 y MXFP8; no es compatible con runtimes de cuantizacion convencionales como llama.cpp u Ollama.
- La tabla PLE de 19 GiB se descarga a RAM del host, por lo que se necesita RAM suficiente ademas de la VRAM.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base y de los datos de entrenamiento para uso comercial.
- El modelo tiene solo 84 descargas y 1 like en el momento de la ficha, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/MJPansa/Qwen4-35B-A3B-NVFP4-QAD
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval: https://github.com/huggingface/lighteval
- Licencia Apache-2.0: https://huggingface.co/MJPansa/Qwen4-35B-A3B-NVFP4-QAD/blob/main/LICENSE
