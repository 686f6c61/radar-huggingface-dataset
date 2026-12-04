# mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s500

## Resumen

Klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s500 es un ajuste fino supervisado (SFT) del modelo Klear-Reasoner-8B-SFT, desarrollado por el usuario mseo3 sobre el modelo base de Kwai-Klear. Se trata de un experimento de investigación centrado en la incorporación de un formato de planificación explícito mediante dos tokens especiales nuevos, `<|plan|>` (ID 151669) y `<|/plan|>` (ID 151670), que el modelo debe aprender a emitir para estructurar su razonamiento antes de responder. El modelo parte de una arquitectura tipo Qwen3 de 8.190 millones de parámetros y una licencia Apache 2.0.

El entrenamiento corresponde al paso 500 de una receta SFT denominada `sft_recipe_v3orth`, ejecutada en 4 GPUs H200 con FlashAttention 3. El run concreto (`b36`) emplea un batch global de 36, tasa de aprendizaje 2e-5 con decaimiento coseno hasta 1e-5, 30 pasos de warmup y 1500 pasos totales, partiendo desde el modelo base sin continuación de un checkpoint previo. La particularidad de esta variante es que el término de contraste de planes (`data.plan_contrast_margin`) está desactivado, lo que la convierte en la rama A/B de control frente a la variante con contraste activo.

Es relevante ahora porque documenta un enfoque poco habitual: añadir tokens estructurales de planificación con inicialización ortogonal de las filas del `lm_head` respecto a sus piezas de texto, y enmascarar del cálculo de pérdida los pasos fallidos del dataset revisado (27.773 filas). Es un artefacto de investigación con muy poca tracción (27 descargas, 0 likes) y sin model card orientada a producción, por lo que debe tratarse como material experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivada de Klear-Reasoner-8B-SFT) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionado desde shards FSDP) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Klear-Reasoner-8B-SFT, que a su vez se apoya en Qwen3 con 8.190 millones de parámetros. Sobre esa base se añaden dos tokens de planificación (`<|plan|>` con ID 151669 y `<|/plan|>` con ID 151670) de forma no atada (*untied*): las filas correspondientes del `lm_head` se reinicializan de forma ortogonal a sus piezas de texto, una técnica que busca evitar que el nuevo token herede sesgos de inicialización y forzar una representación diferenciada.

El entrenamiento es un SFT de 1500 pasos con batch global 36, lr 2e-5 con decaimiento coseno a 1e-5, warmup 30, ejecutado en 4×H200 con FlashAttention 3. El dataset es privado (`mseo3/klear8b-planfmt-revmask-sft`, revisión `5ef1de66`, subconjunto `data/rev_m2_v2`) con 27.773 filas revisadas, en las que los pasos fallidos se enmascaran del cálculo de pérdida. Esta variante `b36` se distingue de su rama A/B únicamente en que el término de contraste de planes (`data.plan_contrast_margin=0`) está desactivado, manteniendo la misma semilla y el mismo orden de filas. El optimizador se conserva solo en el guardado más reciente y se purgan los shards obsoletos antes de cada escritura (`SFT_PRUNE_OPT_BEFORE_SAVE=1`). Los pesos se fusionan desde shards FSDP a bf16.

## Capacidades

- Generación de texto y razonamiento de tipo cadena de pensamiento, heredados del base Klear-Reasoner-8B-SFT.
- Emisión de bloques de planificación delimitados por `<|plan|>` y `<|/plan|>`, aprendidos durante este SFT.
- Razonamiento multi-paso estructurado: el formato de plan permite separar la planificación de la respuesta final.
- Capacidades de código y matemáticas: presumibles por herencia del base, aunque no se documentan explícitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado para esta variante concreta.
- Visión o audio: no disponibles.

## Casos de uso

- Investigación sobre formatos de planificación explícita: el modelo sirve como artefacto para estudiar cómo la adición de tokens estructurales de plan afecta al razonamiento; se usaría comparando sus salidas con la rama A/B con contraste activo.
- Experimentos de ablación controlada: al compartir semilla y orden de filas con la variante con `plan_contrast_margin` activo, permite aislar el efecto del término de contraste en el comportamiento final.
- Generación de trazas de razonamiento auditables: el bloque `<|plan|>...</|plan|>` facilita extraer la planificación intermedia de forma programática para su inspección o evaluación.
- Evaluación de inicialización ortogonal de tokens: útil para reproducir o contrastar la técnica de reinicialización del `lm_head` en modelos de 8B.
- Prototipado de pipelines de razonamiento con separación plan/respuesta: en entornos de investigación donde se quiera parsear la fase de planificación antes de la respuesta final.
- Estudio de enmascaramiento de pérdida en pasos fallidos: el dataset revisado con pasos fallidos enmascarados permite analizar el impacto de esta estrategia en la calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB (el entrenamiento se hizo en 4×H200); para inferencia en bf16, una RTX 4090 de 24 GB puede ser ajustada.
- Cabe en GPU de consumo: sí, en bf16 con cuantización adicional o contexto corto en RTX 4090; en cuantizaciones de 8/4 bits (no publicadas) cabría en GPUs de 16 GB o menos, pero no se ofrecen pesos cuantizados.
- Opciones de despliegue: vLLM o TGI para bf16; llama.cpp/Ollama requerirían conversión a GGUF no disponible en el repo. Los tokens especiales nuevos exigen verificar que el tokenizador del runtime los reconozca.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (klear8b-planfmt-...-s500) | 8,19B | no disponible | apache-2.0 | Hugging Face, 27 descargas |
| Kwai-Klear/Klear-Reasoner-8B-SFT (base) | ~8B | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen3-8B (familia de referencia) | ~8B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Artefacto experimental de investigación: sin model card orientada a producción, sin evaluación de benchmarks y con solo 27 descargas; no recomendado para uso en producción sin validación propia.
- Sesgos conocidos: no documentados; al heredar del base, puede arrastrar los sesgos de su dataset de entrenamiento.
- Riesgo de alucinación: no evaluado en esta variante; el formato de planificación no garantiza mayor veracidad.
- Limitaciones de contexto e idioma: no documentadas; la longitud de contexto efectiva tras el SFT no se especifica.
- Los tokens `<|plan|>` y `<|/plan|>` son nuevos y no estándar: los runtimes de inferencia deben configurarse para reconocerlos, o el modelo puede comportarse de forma impredecible.
- El dataset de entrenamiento es privado y no verificable de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluación y de garantías hace desaconsejable su despliegue sin pruebas exhaustivas.
- El checkpoint corresponde al paso 500 de 1500; no es el modelo final de la receta.

## Enlaces

- Hugging Face: https://huggingface.co/mseo3/klear8b-planfmt-sftg-v3orth-revm2v2-b36-noctr-brewster-s500
- Modelo base: https://huggingface.co/Kwai-Klear/Klear-Reasoner-8B-SFT
- Dataset (privado, referenciado): mseo3/klear8b-planfmt-revmask-sft @5ef1de66
