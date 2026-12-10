# Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM

## Resumen

Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM es una cuantizacion INT4 de solo pesos (W4A16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Ar4ikov. El modelo base es un transformer MoE con capacidades de imagen-a-texto desarrollado por el equipo Qwen (Alibaba), y esta cuantizacion reduce el checkpoint de 113,7 GB en BF16 a 45,5 GB manteniendo los expertos enrutados en INT4 con escala asimetrica (con zero-points) y grupo de 128, mientras el resto de componentes criticos permanece en BF16.

La relevancia de esta version radica en que aplica AWQ (Activation-aware Weight Quantization) solo sobre las proyecciones lineales internas de los expertos enrutados (10.240 mapeos `up_proj → down_proj`), ya que la arquitectura de hyper-conexiones de Qwen4 impide plegar escalas en un borde `norm → experts` convencional. El checkpoint se guarda en formato `compressed-tensors` `pack-quantized`, con pesos fisicamente empaquetados en tensores int32, lo que lo hace directamente compatible con vLLM.

Un detalle importante: el modelo incorpora una tabla de lookup n-gram PLE de aproximadamente 20B parametros que no se cuantiza a INT4 (es un embedding, no una capa `Linear`), y vLLM la mantiene en RAM del host en lugar de VRAM. Por eso el modelo "4-bit" sigue pesando 45,5 GB en disco, aunque la parte residente en GPU es de unos 25,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal Gated DeltaNet, atencion completa con indexer QSA, hyper-conexiones y vision tower |
| Parametros totales | 56.823.261.843 (~56,8B, incluye tabla PLE de ~20B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico W4A16 (group_size=128) en expertos enrutados; FP8 e4m3 en tabla PLE; BF16 en resto |
| Idiomas soportados | en, ru, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato `compressed-tensors` `pack-quantized` (pesos empaquetados int32) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina un backbone MoE con atencion hibrida: capas de atencion lineal Gated DeltaNet alternadas con atencion completa equipada con un indexer QSA, ademas de hyper-conexiones que mezclan cuatro flujos residuales mediante pesos sigmoideos dependientes de los datos. Incorpora un vision encoder de 27 bloques con merger, un modulo MTP (multi-token prediction) de una capa reutilizable para decodificacion especulativa, y una tabla de embeddings n-gram PLE de 128 shards de 160M × 128.

Esta cuantizacion concreta se genero con llm-compressor (0.15.1.dev), transformers 5.26.0 y compressed-tensors 0.20.2a, aplicando el esquema `W4A16_ASYM` con AWQ (`duo_scaling=True`, `n_grid=20`) seguido de `QuantizationModifier`. La calibracion uso 256 muestras de `HuggingFaceH4/ultrachat_200k` (split `train_sft`, semilla 42), renderizadas con la plantilla de chat del modelo y truncadas a 1024 tokens (227.782 tokens en total). Los expertos se calibraron solo con los tokens realmente enrutados a cada uno (`moe_calibrate_all_experts=False`); los expertos sin tokens de calibracion caen a RTN simple. La cuantizacion se ejecuto en 2× RTX 3090 (24 GB) con 125 GB de RAM, usando onloading capa a capa y offload a disco, y sirviendo la tabla n-gram via mmap de los safetensors originales.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Comprension de imagenes y respuesta texto a partir de entrada imagen-texto (pipeline `image-text-to-text`).
- Generacion de codigo y matematicas (heredado del modelo base).
- Soporte de tool calling / function calling (heredado del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Multilinguee en ingles, ruso y chino.
- Vision tower en BF16, por lo que las capacidades visuales se conservan intactas tras la cuantizacion.
- Modulo MTP de una capa copiado sin cambios, utilizable para decodificacion especulativa en vLLM.
- Modo thinking y otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de producto junto con texto para resolver consultas, gracias a que el vision encoder permanece en BF16 y conserva su calidad.
- Generacion de codigo en produccion: al soportar tool calling y estar empaquetado en formato nativo de vLLM, se puede desplegar detras de un endpoint compatible con OpenAI para asistentes de codigo con acceso a herramientas.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando vision y generacion de texto estructurado.
- Agentes multi-paso: el modulo MTP permite decodificacion especulativa, acelerando pipelines de razonamiento encadenado donde la latencia por token es critica.
- Despliegue en hardware limitado: con ~25 GB de parte residente en GPU, cabe en una unica GPU de 32 GB o en configuraciones de 2× 24 GB, abaratando el coste de inferencia frente al BF16 de 113,7 GB.
- Procesamiento multilinguee (en/ru/zh): util para plataformas de soporte o moderacion de contenido en esos tres idiomas.
- Investigacion en cuantizacion: el repositorio incluye `recipe.yaml` reproducible y variantes simetricas/asimetricas con PLE en FP8 o BF16, lo que facilita estudios comparativos de recetas de PTQ.
- Fine-tuning ligero sobre la version cuantizada: no recomendado directamente, pero util como referencia para validar pipelines de evaluacion sobre modelos INT4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente a la model card del modelo base (Qwen/Qwen4-35B-A3B) para benchmarks, uso previsto y limitaciones, sin aportar cifras propias de esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: ~25,0 GB para la parte residente en GPU (expertos INT4 + atencion/DeltaNet/shared experts/vision/MTP/embeddings en BF16). La tabla PLE (~20,5 GB en FP8) se mantiene en RAM del host, no en VRAM.
- RAM del host: ~20,5 GB para la variante con tabla PLE en FP8; ~41 GB para la variante con tabla PLE en BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o configuraciones multi-GPU. Cabe en una unica GPU de 32 GB (p. ej. V100 32 GB, A100 40 GB) o en 2× RTX 3090/4090 de 24 GB.
- Cabe en consumer GPU: si, en RTX 3090 o RTX 4090 siempre que se reparta entre dos unidades o se acepte offload; una sola RTX 4090 de 24 GB queda justa para los ~25 GB de parte GPU.
- Opciones de despliegue: vLLM es el runtime recomendado (soporte nativo de `compressed-tensors` `pack-quantized`); se recomienda la imagen `vllm/vllm-openai:qwen4` de la receta oficial de Qwen4. `transformers` plano no aplica la escala FP8 a la tabla PLE, por lo que en ese caso debe usarse una variante con tabla en BF16. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM (este) | ~56,8B totales, ~3B activos | no disponible | INT4 W4A16 asimetrico + PLE FP8 | apache-2.0 | 45,5 GB en disco, ~25 GB en GPU |
| Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16 (rama `bf16-ple`) | ~56,8B totales, ~3B activos | no disponible | INT4 W4A16 + PLE BF16 | apache-2.0 | 66,0 GB en disco, ~41 GB RAM host |
| Qwen/Qwen4-35B-A3B (base BF16) | ~56,8B totales, ~3B activos | no disponible | BF16 | apache-2.0 | 113,7 GB en disco |
| Qwen/Qwen4-35B-A3B-FP8 | ~56,8B totales, ~3B activos | no disponible | FP8 e4m3 | apache-2.0 | Referencia oficial de Qwen en FP8 |

## Limitaciones y advertencias

- La tabla PLE en FP8 requiere que el runtime respete `text_config.ple_embedding_dtype = "float8_e4m3fn"`; `transformers` plano no aplica la escala FP8 y leera mal la tabla. En ese caso debe usarse una variante con tabla en BF16.
- El modelo solo declara soporte para ingles, ruso y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Al ser una cuantizacion INT4 de solo pesos, puede degradar ligeramente la calidad frente al modelo base BF16, especialmente en tareas de razonamiento o codigo sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales en esta version.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card del modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene revisar la licencia y terminos del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio es una cuantizacion de terceros (Ar4ikov), no oficial de Qwen; para produccion conviene validar calidad y estabilidad frente a la version oficial FP8.
- La parte GPU (~25 GB) no cabe holgadamente en GPUs consumer de 24 GB; se requiere reparto entre dos GPUs o GPU profesional.
- El modulo MTP esta copiado sin cambios; su uso para decodificacion especulativa depende del soporte del runtime vLLM elegido.
- No se han publicado benchmarks de esta cuantizacion, por lo que no hay evidencia empirica publica de la perdida de calidad respecto al base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ASYM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 oficial del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante simetrica principal: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16
- Variante PLE BF16 (rama): https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16/tree/bf16-ple
- Variante n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-FP8
- Variante n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-ngram-BF16
- Variante simetrica n-gram FP8: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-FP8
- Variante simetrica n-gram BF16: https://huggingface.co/Ar4ikov/Qwen4-35B-A3B-AWQ-INT4-W4A16-SYM-ngram-BF16
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Receta oficial de vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
