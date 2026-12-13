# mopdEvaluation/Qwen3.5-2B-GRPO-ALFWorld

## Resumen

Qwen3.5-2B-GRPO-ALFWorld es un ajuste fino del modelo base Qwen3.5-2B-Base, desarrollado por el usuario mopdEvaluation. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en entornos de texto. El modelo parte de la arquitectura Qwen3.5-2B, que combina Gated Delta Networks (atencion lineal) con capas de atencion con compuerta, y anade un encoder de vision para el procesamiento conjunto de imagen y texto.

El modelo base Qwen3.5-2B, desarrollado por el equipo Qwen de Alibaba, es un modelo causal con encoder de vision de 2.274 millones de parametros, 24 capas y una longitud de contexto nativa de 262.144 tokens. Incorpora un entrenamiento con fusion temprana de tokens multimodales, lo que le permite alcanzar paridad con la generacion Qwen3 en tareas de razonamiento, codigo y agentes. La variante aqui presentada ha sido post-entrenada con RL sobre ALFWorld, lo que la orienta especificamente a tareas de agente en entornos estructurados.

La relevancia de este modelo radica en su tamano compacto (2B parametros) combinado con una ventana de contexto muy amplia y capacidades multimodales, lo que lo hace adecuado para prototipado, ajuste fino especifico y despliegue en entornos con recursos limitados. Su licencia Apache 2.0 facilita el uso comercial y la experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica configuracion MoE en la model card del ajuste) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con capas de Gated Attention. La disposicion de capas es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con una dimension oculta de 2048, 24 capas en total y una dimension intermedia de FFN de 6144. La Gated DeltaNet utiliza 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128, mientras que la Gated Attention emplea 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. El modelo incluye un encoder de vision y entrena con fusion temprana de tokens multimodales. El vocabulario es de 248.320 tokens (con padding), con los pesos de salida atados al embedding de tokens. Se entrena con multi-token prediction (MTP) en varios pasos.

El ajuste especifico Qwen3.5-2B-GRPO-ALFWorld se ha realizado mediante GRPO sobre el entorno ALFWorld, un benchmark de tareas de agente que requiere manipulacion de objetos y navegacion en entornos de texto. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO en este ajuste concreto. El modelo base fue entrenado con pre-entrenamiento y post-entrenamiento, e incluye RL a escala en entornos multi-agente con distribuciones de tareas progresivamente complejas.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (non-thinking) y modo thinking (etiquetas think).
- Procesamiento multimodal image-text-to-text: el modelo acepta imagenes y texto como entrada.
- Razonamiento, codigo y matematicas: el modelo base declara paridad con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.
- Soporte de tool calling y function calling (heredado del base Qwen3.5).
- Capacidades de agente y razonamiento multi-paso, reforzadas en este ajuste mediante GRPO sobre ALFWorld.
- Cobertura multilingue de 201 idiomas y dialectos.
- Capacidad de vision integrada mediante encoder de vision con fusion temprana.
- Entrenamiento con multi-token prediction (MTP).

## Casos de uso

- Agentes de manipulacion de objetos en entornos simulados: el ajuste GRPO sobre ALFWorld entrena al modelo para resolver tareas de navegacion y manipulacion en entornos de texto, lo que lo hace adecuado para prototipos de agentes embodied en simuladores.
- Prototipado de asistentes multimodales: gracias a su encoder de vision y su ventana de 262.144 tokens, puede gestionar conversaciones multi-turno con imagenes intercaladas y contexto extenso, util para demos y validacion de conceptos.
- Ajuste fino especifico de tareas: con 2B parametros y licencia Apache 2.0, es viable re-entrenar el modelo con GRPO o SFT sobre dominios concretos en una sola GPU de gama alta.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y su rendimiento en benchmarks de codigo permiten integrarlo en flujos de revision automatica o generacion de parches.
- Razonamiento multi-paso con contexto largo: la ventana de 262.144 tokens permite procesar documentos extensos, historiales de conversacion largos o trazas de agentes completas sin truncamiento.
- Despliegue en entornos con recursos limitados: su tamano de 2B parametros y su compatibilidad con vLLM, SGLang y KTransformers facilitan el despliegue en infraestructura modesta para investigacion.
- Evaluacion de tecnicas de RL: al ser un ajuste GRPO sobre un benchmark conocido, sirve como referencia para comparar estrategias de entrenamiento por refuerzo en modelos pequenos.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles corresponden al modelo base Qwen3.5-2B en modo instruct (non-thinking), no al ajuste GRPO-ALFWorld. Se presentan a continuacion:

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69.6 | 40.2 | 55.3 | 29.7 |
| MMLU-Redux | 84.2 | 64.4 | 69.2 | 48.5 |
| C-Eval | 80.2 | 61.0 | 65.2 | 46.4 |

No se han publicado resultados de benchmarks especificos del ajuste Qwen3.5-2B-GRPO-ALFWorld en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.274 millones de parametros, en precision FP16 se requieren aproximadamente 4,5 GB solo para los pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, unos 2,3 GB; en 4 bits, unos 1,2 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: A100, H100 para despliegue en produccion con contexto largo; RTX 4090, RTX 3090 para desarrollo y prototipado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4-8 bits; en FP16 requiere al menos 6-8 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card del base).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (instruct) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-ALFWorld | 2,27B | 262.144 | no disponible (base: 55,3) | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2B | 262.144 | 55,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | Apache 2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | Apache 2.0 | Hugging Face |

El ajuste GRPO-ALFWorld comparte arquitectura y licencia con el base Qwen3.5-2B, diferenciandose por el post-entrenamiento con RL sobre ALFWorld. Frente a Qwen3-1.7B, el modelo de 2B ofrece mayor contexto y capacidades multimodales; frente a Qwen3-4B-2507, es mas pequeno pero con contexto nativo muy superior.

## Limitaciones y advertencias

- El ajuste GRPO sobre ALFWorld puede especializar el modelo hacia tareas de agente en entornos de texto, degradando potencialmente su rendimiento general en otros dominios.
- No se dispone de informacion sobre sesgos conocidos del ajuste especifico; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de razonamiento abierto y generacion de codigo.
- La model card del base indica que, por su escala de parametros, los casos de uso previstos son prototipado, ajuste fino especifico e investigacion, no produccion de alta exigencia.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base Qwen3.5-2B-Base y de los datos de entrenamiento de ALFWorld para uso comercial.
- No se han publicado datos de benchmarks del ajuste, por lo que su rendimiento real en tareas distintas de ALFWorld es desconocido.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-2B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
