# aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L24-pretrain

## Resumen

El modelo `blockattnres-muon-lr1e-2-llama-400M-L24-pretrain` es un checkpoint de investigación publicado por el usuario `aspect-ratio-scaling` en Hugging Face. Se trata de un modelo de lenguaje causal de aproximadamente 400 millones de parámetros con 24 capas, entrenado desde cero (pretrain) con la librería OLMo-core. El nombre indica que incorpora alguna variante de atención por bloques con residuales ("blockattnres"), que el optimizador empleado es Muon con una tasa de aprendizaje de 1e-2, y que la arquitectura base sigue el esquema LLaMA.

El repositorio no contiene un export estándar de Hugging Face, sino los ficheros crudos del checkpoint distribuido tal como se generaron en el directorio de entrenamiento original (paso 7600). Esto lo convierte en material de reproducibilidad para experimentos de investigación, no en un modelo listo para usar con `from_pretrained()`. Para cargarlo es necesario descargar el repositorio completo y emplear las utilidades de OLMo-core, como `load_model_and_optim_state()`.

Su relevancia es acotada y experimental: sirve para estudiar el efecto del escalado de proporciones (aspect ratio), el optimizador Muon y variantes de atención en modelos pequeños durante la fase de preentrenamiento. No dispone de model card descriptiva, licencia declarada, idiomas especificados ni resultados de evaluación publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo LLaMA con variante de atención por bloques ("blockattnres"), según el nombre del modelo |
| Parametros totales | Aproximadamente 400M (deducido del nombre; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint crudo, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint distribuido nativo de OLMo-core (110 ficheros, 1,72 GiB); no es safetensors ni GGUF estándar |
| Capas | 24 (según el nombre del modelo) |
| Optimizador | Muon, learning rate 1e-2 (según el nombre del modelo) |
| Paso del checkpoint | step7600 |
| Libreria | olmo-core |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de estilo LLaMA con 24 capas y aproximadamente 400 millones de parámetros. El identificador del modelo sugiere la incorporación de una variante de atención por bloques con conexiones residuales ("blockattnres"), presumiblemente una modificación sobre la atención estándar orientada a experimentar con el escalado de proporciones entre profundidad y anchura. El entrenamiento se realizó con OLMo-core, el framework de entrenamiento del proyecto OLMo de AI2, usando el optimizador Muon con una tasa de aprendizaje de 1e-2.

El checkpoint corresponde al paso 7600 de un preentrenamiento. No se dispone de información sobre el número de tokens procesados, la composición del dataset, si hubo fases de ajuste fino supervisado, RLHF o DPO, ni sobre innovaciones adicionales como decodificación especulativa o atención lineal. El repositorio conserva el diseño original del checkpoint distribuido para permitir la reproducibilidad y una eventual conversión posterior.

## Capacidades

- Generación de texto causal autoregresiva, por la naturaleza de modelo de lenguaje causal (causal-lm).
- Razonamiento y generación de código: capacidad esperable por su condición de modelo de lenguaje, aunque no verificada ni documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso previsto: investigación y reproducibilidad de experimentos de preentrenamiento, no uso directo en producción.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: el checkpoint permite reanudar o inspeccionar el estado del entrenamiento en el paso 7600 usando las utilidades de OLMo-core, lo que resulta útil para validar resultados de investigación sobre el optimizador Muon y la variante de atención por bloques.
- Estudio del escalado de proporciones: al formar parte de una familia de modelos de distinta configuración, sirve para analizar cómo afecta la relación profundidad-anchura al rendimiento en modelos de 400M.
- Comparación de optimizadores: permite contrastar el efecto de Muon con learning rate 1e-2 frente a AdamW u otros optimizadores en condiciones controladas de preentrenamiento.
- Conversión y publicación de pesos: el repositorio está pensado para una eventual conversión a formatos estándar (safetensors, GGUF) que faciliten su uso con herramientas convencionales.
- Base para ajuste fino experimental: tras la conversión, podría emplearse como punto de partida para tareas posteriores de fine-tuning en entornos de investigación con recursos limitados.
- Docencia y formación: útil para ilustrar el flujo completo de entrenamiento con OLMo-core, la gestión de checkpoints distribuidos y la carga con `load_model_and_optim_state()`.
- Análisis de atención por bloques: permite inspeccionar empíricamente el comportamiento de la variante "blockattnres" frente a atención estándar en un modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 400M parámetros en precisión fp16 requiere aproximadamente 0,8 GB solo para los pesos, más memoria para activaciones y caché KV; en fp32 rondaría 1,6 GB. Estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmación del autor.
- Cabe en consumer GPU: probablemente sí por tamaño, aunque el formato de checkpoint crudo de OLMo-core exige un proceso de carga específico antes de la inferencia.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El único método indicado es la carga con OLMo-core mediante `load_model_and_optim_state()` tras descargar el repositorio con `snapshot_download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| blockattnres-muon-lr1e-2-llama-400M-L24-pretrain | ~400M | no disponible | no disponible | Checkpoint crudo OLMo-core |
| OLMo 1B (AI2) | ~1B | 2048 tokens | Apache 2.0 | Pesos safetensors, Hugging Face |
| TinyLlama 1.1B | ~1,1B | 2048 tokens | Apache 2.0 | Pesos safetensors, GGUF, Ollama |
| Pythia 410M (EleutherAI) | ~410M | 2048 tokens | Apache 2.0 | Pesos safetensors, Hugging Face |

La comparación es aproximada: los modelos alternativos son exports estándar con licencia y contexto documentados, mientras que este checkpoint carece de esa información y está orientado exclusivamente a investigación. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- No es un export estándar de Hugging Face: no funciona con `from_pretrained()`; requiere OLMo-core y un proceso de carga específico.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Idiomas no especificados: se desconoce la cobertura lingüística y la calidad en castellano.
- Sin datos de evaluación: no hay benchmarks, por lo que no se puede valorar su calidad frente a alternativas.
- Riesgo de alucinación y sesgos: inherente a cualquier modelo de lenguaje preentrenado sin alineación posterior documentada (no se indica RLHF/DPO).
- Contexto desconocido: se desconoce la longitud máxima de contexto soportada.
- Sin garantías de producción: es un checkpoint de investigación en un paso intermedio (step7600), no un modelo final pulido.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/aspect-ratio-scaling/blockattnres-muon-lr1e-2-llama-400M-L24-pretrain
- OLMo-core (framework de entrenamiento): no disponible en la información proporcionada.
- Paper o blog del autor: no disponible en la información proporcionada.
