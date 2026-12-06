# happyme531/MiniCPM5-2B-W4A8-Mixed-QQQ-Rot

## Resumen

MiniCPM5-2B-W4A8-Mixed-QQQ-Rot es una versión cuantizada tras entrenamiento (PTQ) del modelo openbmb/MiniCPM5-2B, publicada por el usuario happyme531. Su particularidad no es solo la compresión, sino el destino: está preparada específicamente para ejecutarse en la NPU del SoC Rockchip RK3588 mediante el motor de inferencia open source open_rknpu2_lm_infer, también desarrollado por el mismo autor. Emplea una combinación de rotación offline fija (transformada de Hadamard) y QQQ (Quantization with QuIP-style optimization), con pesos mixtos W4/W8 por canal y activaciones INT8 dinámicas por token (A8).

El modelo conserva la arquitectura original LlamaForCausalLM y la plantilla de chat nativa de MiniCPM5-2B, con 2.516.756.480 parámetros totales. El payload tensorial es de 2,104 GiB, lo que lo hace viable en dispositivos embebidos con memoria limitada. El 53,33% de los elementos de peso de las capas Linear del decodificador están en W4, mientras que lm_head y las proyecciones sensibles (q/k/v/o y down de MLP en las 42 capas) se mantienen en W8.

Su relevancia actual radica en que abre la puerta a desplegar un modelo conversacional de 2,5B parámetros en hardware de bajo consumo (RK3588 es habitual en placas SBC y dispositivos de borde) con una degradación de perplejidad medida de solo el 3,14% respecto a los pesos originales en BF16. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de MiniCPM5-2B; no especificada en la informacion) |
| Tipos de cuantizacion | W4/W8 mixto por canal simétrico en pesos (FP32 scales), A8 dinámico por token (maxabs/127), embeddings y resto en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura transformer decoder-only de MiniCPM5-2B, sin modificaciones estructurales. La cuantización se aplica sobre las capas Linear: 84 quedan en W4 y 211 en W8. Las proyecciones W8 incluyen lm_head, así como q/k/v/o y las proyecciones down de MLP en las 42 capas; las proyecciones gate/up de MLP permanecen en W4. Los embeddings y el resto de parámetros no cuantizados se almacenan en BF16.

El proceso de cuantización combina una rotación Hadamard residual con signo, aplicada offline y plegada en los pesos (hidden size 2048, semilla 42, dimensión Hadamard de value-head 128), con QQQ (group size -1, block size 128, damping 0,01, actorder=False). La calibración utilizó 416 observaciones y 133.315 tokens en total: 256 conversaciones completas (128 de COIG-CQIA en chino, 64 problemas GSM8K con soluciones completas y 64 conversaciones SmolTalk en inglés, de las cuales 48 son smol-magpie-ultra y 16 smol-constraints), dos copias adicionales de los 64 ejemplos matemáticos y 32 fragmentos de 512 tokens del conjunto de entrenamiento de WikiText-2. La selección de anchos de bit se realizó sobre ventanas de validación de WikiText, CMMLU dev335 y GSM8K train32, excluyendo las muestras de evaluación final. No se aplicó RLHF ni DPO adicional; el modelo hereda el alineamiento del base.

## Capacidades

- Generación de texto conversacional en inglés y chino, con la plantilla de chat nativa de MiniCPM5-2B.
- Razonamiento matemático básico: en la evaluación propia obtiene 92/100 en GSM8K con decodificación greedy y `enable_thinking=False`.
- Comprensión de conocimiento en chino: 127/201 (63,18%) en CMMLU con selección de logit entre A/B/C/D.
- Modo de razonamiento controlable mediante el flag `enable_thinking` de la plantilla nativa.
- Ejecución en NPU RK3588 mediante open_rknpu2_lm_infer; también intentable en vLLM y SGLang con soporte compressed-tensors (no verificado por el autor).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo cabe en 2,104 GiB de payload tensorial y está optimizado para la NPU del RK3588, lo que permite desplegar un chatbot local en placas SBC sin conexión a la nube.
- Automatización industrial embebida: en un gateway RK3588 se puede integrar como interfaz en lenguaje natural para consultar estados de sensores o registros, con licencia Apache 2.0 que permite uso comercial sin restricciones de atribución adicionales.
- Procesamiento de documentación en chino e inglés: sus resultados en CMMLU (63,18%) y su entrenamiento con COIG-CQIA lo hacen adecuado para tareas de extracción y resumen bilingüe en entornos con recursos limitados.
- Tutor de matemáticas de nivel escolar: con 92/100 en GSM8K, puede resolver problemas aritméticos paso a paso en una aplicación educativa offline para dispositivos de bajo coste.
- Prototipado rápido de pipelines de inferencia: al ser un checkpoint compressed-tensors en safetensors, sirve para validar flujos de cuantización W4A8 en vLLM o SGLang antes de portar a hardware específico.
- Investigación en cuantización: el repositorio incluye el directorio `quantization/` con scripts reproducibles y `evaluation.json`, lo que facilita estudiar el impacto de rotaciones Hadamard y QQQ en modelos pequeños.
- Despliegue en entornos con restricciones de memoria: con solo 2,5B parámetros y cuantización mixta, puede ejecutarse en dispositivos con 4 GB de RAM compartida entre CPU y NPU.

## Benchmarks y rendimiento

| Pesos | WikiText-2 PPL ↓ | CMMLU fijo 201 ↑ | GSM8K fijo 100 ↑ | Truncamientos GSM8K ↓ |
|---|---:|---:|---:|---:|
| Original sin cuantizar (BF16/FP32) | 14,624683 | 133/201 (66,17%) | 91/100 | 3 |
| MiniCPM5-2B-W4A8-Mixed-QQQ-Rot | 15,083971 | 127/201 (63,18%) | 92/100 | 2 |

La perplejidad aumenta un 3,14% respecto a los pesos originales. El protocolo de evaluación: WikiText-2 usa `wiki.test.raw` en ventanas completas de 512 tokens, puntuando posiciones 257–511 (559 ventanas, 142.545 objetivos); CMMLU usa prompts de chat nativos y elige el mayor logit entre A/B/C/D; GSM8K usa decodificación greedy con `enable_thinking=False`, presupuesto de 512 tokens nuevos y coincidencia numérica exacta. Los pesos originales se evalúan con aritmética FP32; las capas cuantizadas usan GEMM de referencia INT8×INT8→INT32 con cuantización de activación maxabs/127 y operaciones no lineales en FP32.

## Requisitos de hardware

- VRAM/RAM estimada: payload tensorial de 2,104 GiB; el repositorio completo ocupa 2,3 GB. En la práctica requiere al menos 3–4 GB de memoria disponible para el runtime y el contexto.
- Hardware objetivo: SoC Rockchip RK3588 con NPU (6 TOPS INT8), mediante open_rknpu2_lm_infer.
- GPU de escritorio: no se documentan requisitos para GPU; el checkpoint puede cargarse en transformers con soporte compressed-tensors, pero no se ha verificado su ejecución en CUDA.
- Cabe en GPUs de consumo con 4 GB o más de VRAM si el motor soporta el formato compressed-tensors mixto W4/W8, aunque esta configuración exacta no está validada por el autor.
- Opciones de despliegue: open_rknpu2_lm_infer (soporte principal y verificado), vLLM (`vllm serve`) y SGLang (`python -m sglang.launch_server`) como intentos no verificados, y transformers con compressed-tensors.
- Latencia y throughput: no disponibles; dependen del backend y del hardware. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-W4A8-Mixed-QQQ-Rot (este) | 2,52B | no disponible | W4/W8 mixto + A8 | Apache 2.0 | Hugging Face, orientado a RK3588 |
| openbmb/MiniCPM5-2B (base) | 2,52B | no disponible | BF16 | Apache 2.0 (heredada) | Hugging Face, ModelScope |
| Alternativas de ~2-3B para borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos en la información proporcionada para establecer una comparación cuantitativa fiable. La comparación directa más relevante es con su modelo base, cuyos resultados se recogen en la sección de benchmarks.

## Limitaciones y advertencias

- La evaluación en vLLM y SGLang no ha sido verificada por el autor; el soporte de esta configuración mixta INT4/INT8 depende de la versión del motor, el backend y el hardware.
- El modelo está pensado para RK3588 y el formato compressed-tensors safetensors; no es un modelo en formato RKLLM, por lo que no funcionará con toolchains RKLLM estándar.
- Solo se declaran idiomas inglés y chino; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- La cuantización introduce un aumento de perplejidad del 3,14% y una caída de 6 puntos porcentuales en CMMLU (de 66,17% a 63,18%), lo que puede afectar a tareas de conocimiento fino.
- Riesgo de alucinación inherente a un modelo de 2,5B; no se han publicado evaluaciones de veracidad ni de sesgos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su viabilidad en pipelines que las requieran.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del checkpoint cuantizado en producción.
- El repositorio tiene muy poca tracción (77 descargas, 0 likes) y fue creado en octubre de 2026; la madurez del ecosistema autour del motor open_rknpu2_lm_infer es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/happyme531/MiniCPM5-2B-W4A8-Mixed-QQQ-Rot
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Fuente original en ModelScope: https://modelscope.cn/models/OpenBMB/MiniCPM5-2B
- Motor de inferencia open_rknpu2_lm_infer: https://github.com/happyme531/open_rknpu2_lm_infer
- Instrucciones en chino del motor: https://github.com/happyme531/open_rknpu2_lm_infer/blob/main/README_zh.md
- Datasets de calibración: https://huggingface.co/datasets/m-a-p/COIG-CQIA, https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/Salesforce/wikitext
