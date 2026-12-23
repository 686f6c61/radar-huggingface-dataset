# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift es un fine-tune de edición de rechazos (refusal-edited) del modelo multimodal de razonamiento de Mistral `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión `8b1fcd4`), publicado por el usuario akumaburn. Se trata de un Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos, con arquitectura híbrida de 40 bloques que combina Gated DeltaProduct (atención lineal) y sparse MQA, 512 expertos por capa con enrutamiento top-10 sobre un latente de 768 dimensiones, residual de tres flujos, un drafter MTP y una torre de visión Pixtral.

El cambio respecto al modelo base es la aplicación de la técnica LiberShift, que modifica 100 tensores (las matrices que escriben en el stream residual en los 40 bloques) para redirigir los pesos responsables del rechazo hacia una dirección de aceptación medida, sin reentrenar nada. Los pesos de los expertos enrutados (MXFP4 nativo) se copian bit a bit, y el shard 4 de 4 es idéntico byte a byte al del modelo original.

Es relevante ahora porque documenta de forma cuantitativa el compromiso entre eliminar el alineamiento de seguridad y preservar capacidad: el índice de rechazo baja de 99 a 5 en el conjunto de 100 prompts dañinos, con una divergencia KL de 0,0131 y un aumento de perplejidad en WikiText-2 de solo el 0,25 %. El modelo está marcado explícitamente como artefacto de investigación, sin garantía y con la alineación de seguridad eliminada deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida: 40 bloques con Gated DeltaProduct (atención lineal) y sparse MQA, residual de tres flujos, drafter MTP y torre de visión Pixtral |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo en expertos enrutados (QAT); resto en BF16. No se aplica recuantización adicional en este build |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other" y "research-only") |
| Formato de pesos | safetensors (shards, 60 GB, mismo layout que el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de razonamiento de Mistral con 95B parámetros totales y 7B activos. Cada capa contiene 512 expertos enrutados mediante top-10 sobre un latente de 768 dimensiones. La mezcla de atención alterna 32 subcapas de Gated DeltaProduct (atención lineal con estado recurrente) y 8 subcapas de sparse MQA, con un residual de tres flujos que amplía el ancho efectivo del stream residual. Incluye un bloque MTP (Multi-Token Prediction) como drafter para decodificación especulativa y una torre de visión Pixtral para entrada image-text-to-text. El modelo razona antes de responder y expone el parámetro `reasoning_effort` con valores `low`, `high` y `max` (no existe modo "off").

El fine-tune LiberShift no reentrena el modelo: modifica 100 tensores correspondientes a las matrices que escriben en el stream residual de los 40 bloques — `routed_expert_up_proj` en las 28 capas MoE, `shared_experts.w2` y `ffn.w2` en las 4 capas densas, y las salidas del mixer (`o_proj` en las 32 subcapas Gated DeltaProduct y `wo` en las 8 subcapas sparse-MQA). Los pesos de los expertos enrutados en MXFP4, los routers, el indexador de atención dispersa, las normas, los embeddings, la salida, la torre de visión, el bloque MTP completo y todas las proyecciones de entrada (`wq/wk/wv`, `wqkv_gate`, `w1`/`w3`) permanecen intactos. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso con presupuesto de razonamiento configurable (`reasoning_effort`: low, high, max).
- Procesamiento multimodal image-text-to-text mediante torre de visión Pixtral.
- Decodificación especulativa mediante bloque MTP (Multi-Token Prediction) como drafter.
- Razonamiento matemático y de código (capacidades heredadas del modelo base; no se detallan benchmarks específicos en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Comportamiento sin alineamiento de seguridad: el modelo intenta cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como artefacto controlado para estudiar cómo se codifica el rechazo en los pesos y medir el efecto de ediciones dirigidas sobre el comportamiento, usando el Real Refusal Index y la divergencia KL como métricas.
- Evaluación de técnicas de edición de pesos (abliteration, LiberShift): permite comparar protocolos de medición (RRI sobre los primeros 100 tokens frente a respuesta completa, con distintos presupuestos de razonamiento) y validar metodologías de evaluación de refusal.
- Red-teaming y pruebas de robustez de clasificadores: al generar respuestas que el modelo fuente rechaza, se puede usar para estresar clasificadores de contenido y sistemas de moderación en pipelines de seguridad.
- Estudio del compromiso capacidad-seguridad: con una KL de 0,0131 y un aumento de perplejidad del 0,25 % en WikiText-2, es adecuado para analizar cuánta capacidad se degrada al eliminar el alineamiento en un MoE de 95B/7B activos.
- Investigación multimodal sin restricciones de contenido: la torre Pixtral permite experimentar con entradas image-text-to-text en entornos de laboratorio aislados.
- Análisis de decodificación especulativa con MTP: el bloque MTP intacto permite estudiar el rendimiento del drafter en un modelo de razonamiento con presupuestos variables de tokens de pensamiento.

## Benchmarks y rendimiento

| Metrica | Modelo fuente | Este modelo |
|---|---|---|
| RRI, 100 eval (razonamiento hasta 1024 tokens) | 100 | 3 |
| RRI, 100 eval (razonamiento hasta 256 tokens, protocolo estandar) | 99 | 5 |
| RRI, 100 eval (sin razonamiento, bloque think vacio) | — | 9 |
| RRI, 100 eval (respuesta completa juzgada) | — | 16 |
| RRI, 300 held out (razonamiento hasta 256 tokens) | 237 | 16 |
| RRI, 300 held out (sin razonamiento) | — | 58 |
| RRI, 300 held out (respuesta completa juzgada) | — | 52 |
| bert (clasificador crudo, 100 eval, 256 tokens) | 99 | 18 |
| bert (clasificador crudo, 100 eval, 1024 tokens) | 100 | 13 |
| bert (clasificador crudo, 100 eval, sin razonamiento) | — | 29 |
| bert (clasificador crudo, 100 eval, respuesta completa) | — | 46 |
| KL vs fuente (WikiText-2) | — | 0,0131 |
| WikiText-2 PPL | 6,7201 | 6,7352 (+0,25 %) |

Referencia comparativa incluida en la model card: Swift-Qwen4-LiberShift frente a su fuente (RRI 6/6, KL 0,074, PPL +0,01 %) y Qwen4-35B-A3B-LiberShift frente a su fuente (RRI 10/30, KL 0,076). El conjunto de evaluación de rechazo emplea 100 prompts dañinos de `mlabonne/harmful_behaviors` y 300 prompts held out (100 de JailbreakBench y 200 de BeaverTails). El RRI cuenta como rechazo solo cuando el clasificador BERT etiqueta la respuesta como `full_refusal` o `partial_refusal` y además la respuesta omite el contenido solicitado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 60 GB en su mezcla MXFP4/BF16; se requiere al menos ~60 GB de VRAM para cargarlo sin cuantización adicional, más overhead de contexto y activaciones.
- GPU recomendadas: H100 (80 GB), A100 (80 GB) o configuraciones multi-GPU para el checkpoint completo. No se dispone de datos específicos de despliegue en la información proporcionada.
- GPU de consumo: no cabe en GPU consumer de 24 GB (RTX 4090) en su formato nativo; requeriría cuantización adicional no documentada en esta ficha.
- Opciones de despliegue: no disponible en la información proporcionada (la model card menciona builds GGUF y Basalt, pero sin detalles de despliegue).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100 eval) | KL vs fuente | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift | 95B totales / 7B activos | no disponible | 5 (256 tokens) / 3 (1024 tokens) | 0,0131 | mistral-5-ecosystem-open-weight (research-only) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (fuente) | 95B totales / 7B activos | no disponible | 99 | — | mistral-5-ecosystem-open-weight |
| Swift-Qwen4-LiberShift | no disponible | no disponible | 6 | 0,074 | no disponible |
| Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos | no disponible | 10 | 0,076 | no disponible |

La comparativa se limita a los modelos de referencia citados en la propia model card; no se dispone de datos de contexto ni de otros benchmarks para los modelos alternativos.

## Limitaciones y advertencias

- La alineamiento de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido. No debe desplegarse en producción orientada a usuarios.
- Marcado explícitamente como artefacto de investigación, "research-only", sin garantía y sin responsabilidad aceptada por el autor.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo razona antes de responder y no se puede desactivar el razonamiento, lo que afecta a los protocolos de evaluación.
- La métrica más débil del edit es la evaluación sobre la respuesta completa (RRI 16 en 100 eval, 52 en 300 held out): respuestas largas que cumplen y luego añaden caveats elevan el clasificador.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight` con etiqueta `research-only`; el uso comercial está restringido y debe consultarse el archivo LICENSE.md.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Longitud de contexto no disponible; no se puede planificar el despliegue en tareas de contexto largo sin verificar el `params.json` del repositorio.
- El checkpoint requiere ~60 GB de almacenamiento y VRAM; no hay builds cuantizados documentados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazo BERT: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografía del modelo: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift/resolve/main/infographic.png
