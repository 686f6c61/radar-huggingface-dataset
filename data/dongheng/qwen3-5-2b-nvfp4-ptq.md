# dongheng/Qwen3.5-2B-NVFP4-PTQ

## Resumen

Qwen3.5-2B-NVFP4-PTQ es una cuantizacion post-entrenamiento (PTQ) del modelo multimodal Qwen/Qwen3.5-2B, publicada por el usuario dongheng. El checkpoint reduce el peso del modelo original mediante una combinacion de NVFP4 (W4A16) en las capas MLP y en el `lm_head`, y FP8 (W8A8) en las proyecciones de atencion completa y de atencion lineal, manteniendo en BF16 las partes sensibles (embeddings, normas, torre de vision y cabeza MTP). El resultado es un modelo de 2.782.629.184 parametros con un repositorio de 3,1 GB, pensado para servirse con vLLM sobre GPUs NVIDIA.

La relevancia de esta ficha es doble. Por un lado, demuestra el flujo de cuantizacion de NVIDIA Model Optimizer 0.48.0 aplicado a una arquitectura hibrida con atencion completa y atencion lineal (Gated DeltaNet), algo poco habitual en el ecosistema. Por otro, hace publicos los costes de calidad de la cuantizacion: la model card reporta caidas medibles frente al modelo BF16 original en MATH-500, AIME25 y GPQA-Diamond, lo que permite evaluar con datos si la compresion es aceptable para un caso de uso concreto.

El modelo hereda la licencia Apache-2.0 del modelo base y esta etiquetado como `image-text-to-text`, por lo que conserva la torre de vision en BF16. No se han publicado datos sobre idiomas soportados ni sobre el proceso de entrenamiento original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: atencion completa en 6 capas y atencion lineal Gated DeltaNet en 18 capas, con torre de vision y cabeza MTP |
| Parametros totales | 2.782.629.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, escala E4M3 por bloque de 16 pesos, escala FP32 por tensor) en MLP y `lm_head`; FP8 W8A8 estatico en atencion completa y lineal; KV cache FP8 E4M3; BF16 en embeddings, normas, torre de vision y MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen3.5-2B) |
| Formato de pesos | Safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion PTQ, sin entrenamiento adicional ni calibracion tipo GPTQ/AWQ. Se genero con NVIDIA Model Optimizer 0.48.0 usando la receta `model_type/qwen3_5/ptq/w4a16_nvfp4_mse-fp8_attn-kv_fp8_cast`, la misma empleada en `nvidia/Qwen3.6-27B-NVFP4`. La calibracion consistio en 512 secuencias de 512 tokens de WikiText-2 (train raw), y solo se uso para fijar las escalas de activacion FP8; las escalas de bloque NVFP4 se seleccionan por busqueda MSE sobre valores E4M3 a partir de los pesos.

El reparto de precision es el siguiente: las proyecciones `gate_proj`, `up_proj` y `down_proj` de las 24 capas MLP (906M parametros) y el `lm_head` (509M) van en NVFP4 W4A16; las proyecciones `q/k/v/o` de las 6 capas de atencion completa (88M) y las `in_proj_qkv`, `in_proj_z` y `out_proj` de las 18 capas de atencion lineal (377M) van en FP8 W8A8 con escalas estaticas por tensor. Los grupos que vLLM fusiona (`q/k/v_proj` y `in_proj_qkv` + `in_proj_z`) comparten una unica escala FP8 por grupo, de modo que el servidor ejecuta exactamente el modelo cuantizado. Permanecen en BF16 el embedding de tokens, `in_proj_a/b`, `conv1d`, normas, `A_log`, `dt_bias` (510M) y la torre de vision junto con la cabeza MTP (~390M). La KV cache de las 6 capas de atencion completa se almacena en FP8 E4M3 con escala fija a 1. El detalle completo de modulos, seleccion de escalas y pasos posteriores al PTQ esta en el repositorio de especificacion del autor.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con etiquetas think segun la configuracion de muestreo reportada (T 1.0, top_p 0.95, top_k 20, presence penalty 1.5).
- Razonamiento matematico y resolucion de problemas de competicion (MATH-500, AIME25) y preguntas cientificas de nivel avanzado (GPQA-Diamond), con la degradacion descrita en la seccion de benchmarks.
- Procesamiento de imagen y texto (`image-text-to-text`), ya que la torre de vision se conserva en BF16.
- Seguimiento de instrucciones con formato estricto (IFEval prompt strict).
- Atencion lineal Gated DeltaNet en 18 de las 24 capas, orientada a eficiencia en contextos largos.
- Cabeza MTP (multi-token prediction) conservada en BF16, util para decodificacion especulativa en vLLM.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de cuantizacion en produccion: el checkpoint sirve para medir in situ la perdida de calidad frente al BF16 original con las mismas preguntas y el mismo sampler, usando las cifras de la model card como referencia. Es adecuado porque el autor publica diferencias pareadas con intervalos de confianza al 95%.
- Despliegue multimodal con presupuesto de VRAM ajustado: al ocupar 3,1 GB en repositorio y mantener la torre de vision en BF16, permite servir tareas de imagen-texto en GPUs de gama media donde el modelo BF16 no cabria con holgura.
- Razonamiento matematico de baja exigencia: para tareas tipo GSM8K o problemas de varios pasos donde la caida de MATH-500 (−14,5 puntos) sea tolerable, el modelo ofrece un coste por token muy inferior al BF16.
- Servicio de instrucciones con formato estricto: con IFEval prompt strict en 76,4 frente a 79,7 del original, es viable para generacion de JSON, plantillas y respuestas estructuradas donde el margen de error sea aceptable.
- Investigacion sobre atencion lineal: al conservar Gated DeltaNet en 18 capas y FP8 en sus proyecciones, sirve para estudiar el comportamiento de la atencion lineal cuantizada en cargas reales con vLLM.
- Pruebas de integracion con vLLM 0.32: el autor documenta la configuracion exacta (`kv_cache_dtype="fp8"`, backend `TRITON_ATTN`, `language_model_only=True`), lo que lo convierte en un banco de pruebas reproducible para pipelines de serving.
- Desarrollo de kernels: en GPUs sin tensor cores FP4, vLLM ejecuta las capas NVFP4 con el kernel Marlin W4A16 y las FP8 con CUTLASS FP8, lo que permite validar ambos caminos con un unico checkpoint.

## Benchmarks y rendimiento

Datos publicados en la model card, en modo thinking, con T 1.0, top_p 0.95, top_k 20, presence penalty 1.5 y limite de 32.768 tokens (65.536 en AIME25). Las diferencias estan pareadas por pregunta con intervalo de confianza al 95%.

| Metrica | BF16 original | Este checkpoint | Diferencia |
|---|---|---|---|
| MATH-500 | 64,0 | 49,5 | −14,5 ± 2,3 |
| AIME25 | 26,9 | 11,5 | −15,4 ± 8,5 |
| GPQA-Diamond | 60,5 | 53,7 | −6,8 ± 3,0 |
| IFEval (prompt strict) | 79,7 | 76,4 | −3,3 ± 2,0 |

Ademas, la divergencia KL frente al modelo BF16 sobre 128 respuestas propias de GSM8K es de 0,0223, con ambos modelos servidos en vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 3,1 GB en safetensors; a ello hay que sumar la KV cache FP8 de las 6 capas de atencion completa y los buffers de activacion. No se ha publicado una cifra exacta de VRAM en produccion.
- GPU recomendadas: el autor valido el checkpoint en una NVIDIA L40S con vLLM 0.32. Por arquitectura, las capas NVFP4 requieren tensor cores FP4 para ejecutarse de forma nativa; en su ausencia, vLLM usa el kernel Marlin W4A16.
- GPU de consumo: no se ha confirmado el funcionamiento en GPUs consumer en la informacion disponible. El uso del kernel Marlin W4A16 en GPUs sin tensor cores FP4 sugiere viabilidad en tarjetas Ampere y Ada, pero no hay cifras publicadas.
- Opciones de despliegue: vLLM 0.32 es el unico runtime documentado, con `kv_cache_dtype="fp8"`, backend `TRITON_ATTN` y `language_model_only=True`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad de referencia |
|---|---|---|---|---|---|
| Qwen3.5-2B-NVFP4-PTQ | 2,78B | No disponible | NVFP4 W4A16 + FP8 W8A8 | Apache-2.0 | MATH-500 49,5; IFEval 76,4 |
| Qwen/Qwen3.5-2B (BF16) | 2,78B | No disponible | BF16 | Apache-2.0 | MATH-500 64,0; IFEval 79,7 |
| nvidia/Qwen3.6-27B-NVFP4 | 27B (aproximado) | No disponible | NVFP4, misma receta | No disponible | No disponible |

La comparativa con otras alternativas de cuantizacion del mismo modelo base (GPTQ, AWQ, GGUF) no esta disponible en la informacion proporcionada. La referencia mas directa es el propio modelo BF16, cuyas cifras se incluyen arriba.

## Limitaciones y advertencias

- Perdida de calidad medible y no trivial: −14,5 puntos en MATH-500 y −15,4 en AIME25 frente al BF16. Para tareas de razonamiento matematico exigente, el checkpoint no es equivalente al original.
- El intervalo de confianza de AIME25 es amplio (±8,5), por lo que la magnitud exacta de la caida en esa prueba es incierta.
- La calibracion se hizo solo con WikiText-2 en ingles; no hay garantia de que las escalas FP8 sean optimas para otros dominios o idiomas.
- La cuantizacion no incluye entrenamiento ni QAD (quantization-aware distillation); el autor remite a la comparacion con el paper QAD en su repositorio de especificacion.
- La KV cache FP8 con escala fija a 1 puede introducir error adicional en contextos muy largos; no se han publicado mediciones en esa regimen.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de terceros.
- Soporte de tool calling, agentes, idiomas y longitud de contexto no documentados: no se deben asumir capacidades del modelo base sin verificar.
- Aunque la licencia es Apache-2.0, conviene revisar el fichero LICENSE incluido y las condiciones del modelo base para uso comercial.
- El despliegue esta atado a vLLM 0.32 y a la configuracion exacta documentada; otras versiones o backends pueden no reproducir las cifras reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dongheng/Qwen3.5-2B-NVFP4-PTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Especificacion completa y script de cuantizacion: https://github.com/UAACC/qwen3.5-2b-nvfp4-ptq-spec
- Checkpoint de referencia de la receta: https://huggingface.co/nvidia/Qwen3.6-27B-NVFP4
- NVIDIA Model Optimizer: no disponible en la informacion proporcionada
- vLLM: no disponible en la informacion proporcionada
