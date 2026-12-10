# lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE es una cuantizacion derivada del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El autor de esta version, lewismac, aplica una ablacion direccional (abliteration) sobre los pesos originales para eliminar los mecanismos de rechazo y censura del modelo, y despues cuantiza los expertos enrutados a INT8 por canal con la libreria compressed-tensors, manteniendo el resto de componentes en BF16 y la tabla n-gram (PLE) en FP8 E4M3.

El resultado es un checkpoint de 56.823.261.843 parametros totales con un tamano de repositorio de 68,4 GB (60,2 GB de pesos en 34 shards y 95.849 tensores), pensado para despliegue en vLLM con una build especifica del proyecto Qwen4. La relevancia de esta ficha radica en que combina tres transformaciones delicadas —abliteration, cuantizacion W8A16 y conservacion de una tabla PLE en FP8— sobre una arquitectura que aun no esta soportada en ninguna release etiquetada de vLLM.

El modelo es multimodal (pipeline image-text-to-text), declara soporte unicamente para ingles y se distribuye bajo licencia Apache-2.0. Su publico objetivo son desarrolladores que necesitan un modelo MoE de gran contexto sin restricciones de contenido y con throughput medido en hardware de consumo profesional (RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion hibrida lineal, cabeza MTP y tabla n-gram (PLE) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados INT8 per-channel simetrico (pack-quantized); tabla PLE FP8 E4M3; resto en BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 34 shards, 95.849 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion hibrida: combina capas de atencion lineal con capas de atencion completa, e incorpora una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram PLE (probablemente "predictive lookup embedding" o similar) que actua como memoria de n-gramas. Esta version concreta no entrena desde cero: parte de los pesos del modelo base, aplica una ablacion direccional extraida de `edit.safetensors` del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, y reemplaza la cabeza MTP por la de la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` del modelo original (actualizacion de pesos MTP del 7 de diciembre de 2026).

La cuantizacion es selectiva: solo los expertos enrutados se cuantizan a INT8 con una escala por fila de salida (per-channel), mientras que la cabeza MTP, los expertos compartidos, la atencion, los routers, las hyper-connections, los embeddings y el lm_head permanecen en BF16. La tabla n-gram PLE se copia byte a byte desde Qwen/Qwen4-35B-A3B-FP8 y se mantiene en FP8 E4M3. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multietapa sobre una arquitectura MoE con expertos enrutados.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que permite entrada multimodal.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4, sin datos de benchmark especificos en esta ficha.
- Decodificacion especulativa mediante cabeza MTP con 2 drafts, segun la configuracion de medida del autor.
- Tabla n-gram PLE en FP8 para acelerar la prediccion de tokens frecuentes.
- Modo sin censura: la ablacion direccional elimina los rechazos aprendidos, lo que permite generar contenido que el modelo base declinaria.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar el efecto de la ablacion direccional comparando respuestas con el modelo base y con la version sin cuantizar, gracias a que conserva la cabeza MTP y los componentes criticos en BF16.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que el modelo base rechazaria por politicas de contenido; la licencia Apache-2.0 permite uso comercial.
- Despliegue en vLLM con TP4 sobre 4x RTX 3090: el autor documenta throughput de 320 tok/s en decode con concurrencia 1 y 11.627 tok/s en prefill a 10K tokens, lo que lo hace viable para servir en hardware de consumo profesional.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre contenido visual combinado con instrucciones textuales.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar INT8 per-channel frente a INT8 group-32 y INT4 group-32 en la misma familia (KL de primer token de 2,00e-02 frente a 2,29e-02 y 7,16e-02 respectivamente).
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada y la tabla PLE en FP8 permiten medir el impacto de estas tecnicas en latencia y calidad.
- Fine-tuning posterior sobre dominio especializado: al estar en safetensors y transformers, se puede adaptar con LoRA o QLoRA, aunque la cuantizacion INT8 de los expertos complica el entrenamiento directo.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor (4x RTX 3090, vLLM, TP4, PCIe4 con peer-to-peer, tarjetas limitadas a 250 W, MTP con 2 drafts, prompts de prosa):

| Modelo | Expertos enrutados | KL primer token vs BF16 | Top-1 vs BF16 | Decode C=1 | Decode C=4 | Decode C=8 | Decode C=16 | Prefill @10K |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| W8A16G32-FP8PLE | int8, group 32 | 2,29e-02 | 23/24 | 334 | 833 | 1.159 | 1.773 | 11.660 |
| **W8A16-FP8PLE (este)** | int8, per-channel | 2,00e-02 | 24/24 | 320 | 738 | 1.183 | 1.789 | 11.627 |
| W4A16-FP8PLE | int4, group 32 | 7,16e-02 | 19/24 | 317 | 892 | 1.318 | 2.134 | 12.227 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60,2 GB de pesos, mas overhead de activaciones y cache KV; se necesitan al menos 64-68 GB de VRAM agregada para inferencia.
- GPU recomendadas: 4x RTX 3090 (24 GB cada una) con TP4, configuracion validada por el autor; tambien viable en 2x A100 80GB o 1x H100 80GB si la arquitectura lo permite en TP1/TP2.
- Cabe en consumer GPU: si, en 4x RTX 3090 (o equivalentes como 4x RTX 4090) mediante tensor parallelism.
- Opciones de despliegue: exclusivamente vLLM con la imagen `vllm/vllm-openai:qwen4` (PR #71659); no hay soporte en releases etiquetadas de vLLM, llama.cpp, Ollama ni TGI segun la informacion proporcionada.
- Latencia y throughput: decode de 320 tok/s con concurrencia 1 y 1.789 tok/s con concurrencia 16; prefill de 11.627 tok/s a 10K tokens en la configuracion descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 (top-1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| W8A16-FP8PLE (este) | 56,8B | no disponible | 24/24 | Apache-2.0 | HF, vLLM qwen4 |
| W8A16G32-FP8PLE | 56,8B | no disponible | 23/24 | Apache-2.0 | HF, vLLM qwen4 |
| W4A16-FP8PLE | 56,8B | no disponible | 19/24 | Apache-2.0 | HF, vLLM qwen4 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | no disponible | referencia | Apache-2.0 | HF, vLLM qwen4 |

## Limitaciones y advertencias

- La ablacion direccional puede degradar capacidades generales del modelo base; no se han publicado evaluaciones de calidad tras la ablacion.
- Riesgo elevado de alucinacion y de generar contenido danino o inexacto al haberse eliminado los rechazos aprendidos; requiere filtrado externo en produccion.
- Soporte unicamente de ingles; el rendimiento en castellano no esta validado.
- Dependencia de una build no etiquetada de vLLM (`vllm/vllm-openai:qwen4`, PR #71659); no funciona en releases estables, lo que complica el mantenimiento en produccion.
- La cuantizacion INT8 de los expertos enrutados complica el fine-tuning directo; se recomienda LoRA sobre capas BF16 o partir del modelo base.
- El checkpoint requiere TP4 en 4x RTX 3090 segun la configuracion validada; no hay garantia de funcionamiento en otras topologias.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales; la responsabilidad recae en el desplegador.
- Solo 155 descargas y 1 like en el momento de la ficha: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin cuantizar con ablacion: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Version FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante W8A16G32: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16G32-FP8PLE
- Variante W4A16: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- vLLM PR #71659 (referenciado en la model card, sin URL directa disponible)
