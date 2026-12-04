# maternion/Hy-MT3-1.8B-FP8-GGUF

## Resumen

Hy-MT3-1.8B-FP8-GGUF es la conversión a formato GGUF del modelo de traducción multilingüe Hy-MT3-1.8B-FP8, desarrollado por Tencent como parte de la tercera generación de su familia Hy multilingual translation. El modelo original es un transformer denso de aproximadamente 1.791 millones de parámetros, especializado en traducción automática y optimizado para dos escenarios industriales: localización de videojuegos y traducción de documentación técnica. Esta conversión, realizada por el usuario independiente maternion, preserva los pesos FP8 originales sin dequantizar, lo que la distingue de la versión oficial GGUF que Tencent publica en Q4_K_M y Q8_0.

La relevancia de esta ficha radica en que Hy-MT3 amplía la cobertura lingüística de las 38 lenguas de Hy-MT2 hasta 102 lenguas, y según la model card reduce en un 43% los errores de traducción, un 74% las omisiones o adiciones y un 40% los errores de seguimiento de instrucciones en datos de escenarios reales. El modelo de 1.8B es la variante ligera de una familia que también incluye versiones de 7B y 30B-A3B (MoE), y según el autor supera a APIs comerciales de traducción como iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general.

Esta conversión concreta mantiene las 224 proyecciones lineales en formato F8_E4M3 con sus escalas por tensor, lo que la convierte en una referencia de 8 bits por peso útil para evaluar el modelo original sin la pérdida adicional de una recuantización. Requiere una build de llama.cpp igual o posterior a b12818, ya que las versiones anteriores rechazan los tipos FP8 o cargan el modelo sin aplicar las escalas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Hy-MT3 de Tencent) |
| Parametros totales | 1.791.080.896 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (F8_E4M3) con escalas por tensor; el repo oficial de Tencent ofrece Q4_K_M y Q8_0 |
| Idiomas soportados | 102 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (802 tensores: 224 F8_E4M3, 577 F32, 1 BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 1.8B parámetros perteneciente a la familia Hy-MT3 de Tencent, diseñada específicamente para traducción multilingüe. La model card del modelo base menciona que la familia se entrenó con datos de alta calidad orientados a dos escenarios industriales: localización de videojuegos (con datos y sistema de evaluación del equipo de Honor of Kings) y traducción de documentación técnica. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable de esta conversión concreta es la preservación de los pesos FP8 originales sin dequantizar: las 224 proyecciones lineales se mantienen en F8_E4M3 con una escala F32 por tensor y una escala de activación estática por tensor, aplicadas en inferencia mediante `ggml_mul_mat_ext`. El checkpoint fuente es un `compressed-tensors` con formato `naive-quantized` y estrategia `tensor`. La conversión requirió un parche de una línea en `conversion/base.py` para aceptar `naive-quantized` como formato FP8 válido, ya que el script solo reconocía `float-quantized`. El resultado no es recuantizable con `llama-quantize`, por lo que debe tratarse como una referencia de 8 bits por peso.

## Capacidades

- Traducción multilingüe entre 102 idiomas, con especial énfasis en localización de videojuegos y documentación técnica.
- Generación de texto conversacional (pipeline `text-generation` y tag `conversational`).
- Seguimiento de restricciones e instrucciones del usuario, con una reducción declarada del 40% en errores de instruction-following respecto a Hy-MT2.
- Traducción más completa y fiel: reducción del 74% en omisiones o adiciones y del 43% en mistranslaciones sobre datos de escenarios reales.
- Soporte de modo no-thinking; la model card compara el rendimiento del 30B-A3B en modo no-thinking con modelos flagship.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito para la variante de 1.8B.

## Casos de uso

- Localización de videojuegos: el modelo se entrenó con datos del dominio y un sistema de evaluación profesional del equipo de Honor of Kings, lo que lo hace adecuado para traducir diálogos, interfaces y textos de contexto de juegos manteniendo restricciones de estilo y terminología.
- Traducción de documentación técnica: la familia Hy-MT3 está optimizada para este escenario industrial, de modo que puede emplearse en pipelines de traducción de manuales, guías de API y documentación de producto donde la fidelidad terminológica es crítica.
- Traducción automática en producción con llama.cpp: al ser un GGUF de 1.90 GiB con pesos FP8, puede desplegarse en CPU, CUDA/HIP (ROCm) y Metal, integrándose en servicios de traducción de bajo coste con una sola GPU consumer.
- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en 102 idiomas, aunque la longitud de contexto no está documentada en la información disponible y conviene validarla antes de usarlo con historiales largos.
- Evaluación de referencia del modelo original: al preservar los pesos FP8 sin recuantizar, este GGUF sirve como referencia de 8 bits por peso para comparar el impacto de las cuantizaciones Q4_K_M y Q8_0 oficiales de Tencent.
- Procesamiento por lotes en local: con un throughput medido de 51.1 t/s de generación en una AMD Radeon RX 9060 XT bajo ROCm, es viable para traducir lotes de documentos en estaciones de trabajo sin depender de APIs externas.
- Investigación en cuantización: el repo documenta el proceso de conversión y el parche necesario en `convert_hf_to_gguf.py`, lo que lo convierte en un caso de estudio útil para quienes trabajan con checkpoints `compressed-tensors` en FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible para la variante de 1.8B. La model card del modelo base incluye afirmaciones cualitativas: Hy-MT3-1.8B supera a iFlytek Translator, Microsoft Translator y Qwen-MT-Flash en traducción general, y el 30B-A3B logra el mejor rendimiento global en modo no-thinking entre los modelos evaluados. No se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de benchmarks de traducción como BLEU o COMET.

El único dato de rendimiento medido disponible es de inferencia: en ROCm con una AMD Radeon RX 9060 XT, usando `-dev ROCm0 -ngl 99 -c 2048`, se obtienen 7.9 t/s de procesamiento de prompt y 51.1 t/s de generación.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF pesa 1.90 GiB, por lo que la inferencia cabe holgadamente en GPUs con 4 GB o más de VRAM, dejando margen para el contexto y el estado de la KV cache.
- GPU recomendadas: cualquier GPU con soporte CUDA, ROCm o Metal; el autor midió el rendimiento en una AMD Radeon RX 9060 XT. Para mayor throughput, se pueden usar A100 o H100, aunque el modelo es pequeño y no las aprovecha al máximo.
- Cabe en GPU consumer: sí, en tarjetas con 4-8 GB de VRAM como la RX 9060 XT, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: llama.cpp (obligatorio build b12818 o posterior, commit `a38695013`), con backends CPU, CUDA, HIP/ROCm y Metal. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: 7.9 t/s de prompt y 51.1 t/s de generación medidos en ROCm con una RX 9060 XT, contexto de 2048 y `-ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-FP8-GGUF (esta ficha) | 1.79B | no disponible | 102 | Apache 2.0 | GGUF FP8 |
| tencent/Hy-MT3-1.8B-GGUF | 1.79B | no disponible | 102 | Apache 2.0 | GGUF Q4_K_M, Q8_0 |
| Hy-MT3-7B | 7B (aprox.) | no disponible | 102 | no disponible | no disponible |
| Hy-MT3-30B-A3B | 30B totales, 3B activos | no disponible | 102 | no disponible | no disponible |

La comparativa directa más relevante es con el GGUF oficial de Tencent: misma arquitectura y licencia, pero con cuantizaciones Q4_K_M y Q8_0 en lugar de FP8 preservado. El modelo de 7B y el MoE de 30B-A3B pertenecen a la misma familia y comparten la cobertura de 102 idiomas, pero no se dispone de sus especificaciones completas de contexto, licencia o formato en la información proporcionada.

## Limitaciones y advertencias

- La build de llama.cpp debe ser b12818 o posterior; las versiones anteriores rechazan los tipos FP8 o cargan el modelo sin aplicar las escalas, lo que produce resultados incorrectos silenciosamente.
- El archivo no es recuantizable con `llama-quantize`: los tensores FP8 son tipos de almacenamiento con escalas externas, por lo que debe tratarse como una referencia fija de 8 bits por peso.
- Conversión no oficial e independiente: no está afiliada ni respaldada por Tencent, y el parche necesario en `convert_hf_to_gguf.py` no estaba integrado en upstream en el momento de la publicación.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones específicas de contexto o idioma en la información disponible; al ser un modelo especializado en traducción, conviene validar la fidelidad en dominios distintos de los entrenados.
- La licencia Apache 2.0 permite uso comercial, pero las afirmaciones de rendimiento de la model card son cualitativas y no están respaldadas por cifras públicas de benchmarks en la información disponible.
- El modelo está optimizado para traducción y generación de texto; no se documentan capacidades de tool calling, agentes o visión, por lo que no debe asumirse su idoneidad para esos usos en producción.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/maternion/Hy-MT3-1.8B-FP8-GGUF
- Modelo base oficial: https://huggingface.co/tencent/Hy-MT3-1.8B-FP8
- GGUF oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Colección Hy-MT3 en Hugging Face: https://huggingface.co/collections/tencent/hy-mt3
- Colección Hy-MT3 en ModelScope: https://modelscope.cn/collections/Tencent-Hunyuan/Hy-MT3
- Repositorio GitHub: https://github.com/Tencent-Hunyuan/Hy-MT3
- Informe técnico Hy-MT3: https://arxiv.org/pdf/2611.27673
- Sitio oficial: https://aistudio.tencent.ai/chat/HunyuanDefault?from=modelSquare&modelId=hunyuan-translation-pro-chat-g
- Commit de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/commit/a38695013
- Pull request de soporte FP8 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/28898
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
