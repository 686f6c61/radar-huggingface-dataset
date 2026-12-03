# nassimjp/Bassarki-X2.6-4B

## Resumen

Bassarki-X2.6-4B es un ajuste fino (fine-tune) del modelo Spark-X2.6-4B orientado al pastún (ps), desarrollado por el usuario nassimjp. El objetivo declarado es mejorar el seguimiento de instrucciones y el razonamiento en pastún sobre el modelo base, que originalmente está más centrado en inglés. Se entrenó con QLoRA de 4 bits mediante Unsloth sobre una única GPU de consumo (RTX 4070 Ti Super de 16 GB), lo que lo convierte en un ejemplo de ajuste fino asequible en hardware doméstico.

El modelo conserva la arquitectura del Spark-X2.6-4B: un transformer causal con RMSNorm en float32, atención con query grouping (GQA) y RoPE parcial, MLP con compuerta GELU y capas de atención deslizante intercaladas con capas de atención completa. Cuenta con 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) y un tamaño de repositorio de 8,2 GB en safetensors.

Es relevante porque cubre un hueco poco atendido: la adaptación de modelos abiertos a lenguas de bajos recursos como el pastún. No obstante, el ajuste se hizo sobre solo 500 ejemplos, y la model card documenta un fallo de compatibilidad con QLoRA en el modelo base que requirió parchear manualmente el código de modelado, un detalle práctico importante para quien quiera reproducir el entrenamiento o desplegar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RMSNorm (float32), GQA con RoPE parcial, MLP con compuerta GELU, capas de atención deslizante y completa intercaladas |
| Parametros totales | 4.112.079.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la longitud de secuencia de entrenamiento fue de 2048 tokens, no necesariamente el contexto máximo del modelo) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) usada en entrenamiento; no se documentan otras cuantizaciones publicadas |
| Idiomas soportados | Pastún (ps), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se hereda sin cambios del Spark-X2.6-4B. Se trata de un transformer causal con normalización RMSNorm calculada en float32 por estabilidad, atención con query grouping (GQA) y embeddings posicionales rotatorios con RoPE parcial por tipo de capa, MLP con compuerta y activación GELU, y una alternancia de capas de atención deslizante y de atención completa controlada por el atributo `layer_types`. Durante el ajuste fino solo se adaptaron las proyecciones de atención y de MLP.

El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4 de bitsandbytes vía Unsloth) con rango LoRA 32, alpha 64, dropout 0,0 y módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. Se usó el dataset `nassimjp/nazo-istadlal-beta` con 500 ejemplos, 3 épocas, learning rate 3e-5, batch size 1, 500 pasos de optimizador, optimizador adamw_8bit, scheduler lineal y longitud máxima de secuencia de 2048. No se aplicó packing ni entrenamiento sobre completions. El pico de VRAM durante el entrenamiento fue de aproximadamente 4-6 GB.

Un detalle técnico destacable es el fallo documentado en el modelo base: la línea `hidden_states.to(self.mlp.gate_proj.weight.dtype)` en `Spark2_5DecoderLayer.forward()` convierte las activaciones a `torch.uint8` cuando los pesos están empaquetados en NF4, provocando el error `"baddbmm_cuda" not implemented for 'Byte'`. La corrección consiste en detectar el dtype `uint8` y forzar `bfloat16` como dtype de cómputo.

## Capacidades

- Generación de texto conversacional y de instrucciones en pastún e inglés.
- Razonamiento e inferencia (el dataset de ajuste se orienta explícitamente a instrucciones y razonamiento en pastún).
- Seguimiento de instrucciones en pastún, presumiblemente mejorado respecto al modelo base.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada a los dos idiomas declarados (ps, en).

## Casos de uso

- Atención al cliente en pastún: el modelo puede mantener conversaciones multi-turno en pastún, un idioma con escasa cobertura en modelos abiertos, y responder consultas básicas de soporte.
- Generación de contenido en pastún: redacción de textos, resúmenes y respuestas a preguntas para medios o comunidades que trabajan en esta lengua.
- Traducción asistida pastún-inglés: como generador de borradores de traducción en flujos con revisión humana, dado el soporte declarado de ambos idiomas.
- Educación y tutoría: explicaciones y respuestas a preguntas de estudio en pastún, aprovechando el enfoque en razonamiento del dataset de ajuste.
- Investigación en lenguas de bajos recursos: caso de estudio reproducible de ajuste fino QLoRA sobre hardware de consumo para evaluar técnicas de adaptación lingüística.
- Prototipado local: despliegue en una sola GPU de consumo (por ejemplo, RTX 4070 Ti Super o superior) para experimentación con inferencia en pastún sin infraestructura en la nube.
- Base para nuevos ajustes: al estar bajo Apache 2.0, sirve como punto de partida para fine-tunes posteriores en pastún u otras lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (aproximadamente 8,2 GB) se necesitan en torno a 10-12 GB contando caché KV; con cuantización 4-bit cabría en GPUs de 6-8 GB.
- GPU recomendadas: RTX 4070 Ti Super (16 GB) o superiores para bfloat16; RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, especialmente con cuantización de 4 bits; en bfloat16 requiere al menos 12 GB.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), text-generation-inference (etiqueta del repo). No se documenta soporte de llama.cpp, Ollama, GGUF ni vLLM.
- Latencia y throughput estimados: no disponibles.
- Advertencia de despliegue: si se aplica el parche del código de modelado, hay que borrar la caché de módulos de Hugging Face (`~/.cache/huggingface/modules/transformers_modules/`) y cargar desde la carpeta local, no desde el ID del Hub, para evitar usar la copia sin parchear.

## Comparativa con modelos similares

No disponible. No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se hizo sobre solo 500 ejemplos, por lo que la mejora en pastún puede ser limitada y sujeta a sobreajuste al estilo del dataset.
- Riesgo de alucinación inherente a un modelo de 4B; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de ajuste.
- El modelo base presentaba un fallo de compatibilidad con QLoRA de 4 bits; sin el parche, el entrenamiento o la carga en 4 bits pueden fallar con el error de tipo `Byte`.
- Contexto máximo real no documentado; la longitud de entrenamiento fue de 2048 tokens.
- Idiomas limitados a pastún e inglés; no se garantiza un buen comportamiento en castellano u otras lenguas.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre calidad o idoneidad en producción.
- Solo 54 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nassimjp/nazo-istadlal-beta
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
- Perfil del autor: https://huggingface.co/nassimjp
