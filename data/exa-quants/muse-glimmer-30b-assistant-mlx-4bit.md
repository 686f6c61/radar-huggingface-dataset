# exa-quants/Muse-Glimmer-30B-assistant-MLX-4bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-4bit es la conversión a MLX del drafter DFlash de Muse Glimmer 30B, desarrollada por el usuario exa-quants y publicada bajo licencia Apache 2.0. No se trata de un modelo de lenguaje autónomo, sino de un modelo auxiliar de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la del modelo grande ejecutado en solitario. El checkpoint está cuantizado en 4 bits afín con grupo de 64, ocupa 1,3 GB y contiene 2.555.985.152 parámetros reales en safetensors.

El modelo base es Muse-Glimmer-30B-assistant, un transformer causal denso de aproximadamente 29,6B parámetros (incluyendo un encoder de percepción ViT-G/14 de unos 1,8B) desarrollado por Meta Superintelligence Lab y publicado en agosto de 2026. Muse Glimmer está diseñado para tareas agénticas autónomas en hardware de consumo: razonamiento multi-paso, uso fiable de herramientas, recuperación ante fallos y comprensión multimodal de texto e imagen, con una ventana de contexto de 131.072 tokens o más.

La relevancia de esta ficha radica en que el drafter permite acelerar la decodificación de Muse Glimmer en Apple Silicon mediante oMLX, con una mejora de aproximadamente 1,5x en velocidad de decodificación a una sola petición, sin alterar la calidad de la salida. Es una pieza de infraestructura de inferencia, no un modelo para usar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (block-diffusion drafter) para decodificación especulativa; 36 capas lineales |
| Parametros totales | 2.555.985.152 (drafter cuantizado); modelo objetivo Muse Glimmer 30B: ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el drafter; modelo objetivo: 131.072+ tokens |
| Tipos de cuantizacion | Afín 4-bit, group size 64 en las 36 capas lineales; pesos RMSNorm en BF16 |
| Idiomas soportados | no disponible en la model card del drafter; modelo objetivo entrenado en más de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El drafter emplea DFlash, un modelo de difusión por bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos, lo que produce una salida idéntica a la generación token a token pero con mayor velocidad. La cuantización afecta únicamente a la tasa de aceptación de propuestas, no a la fidelidad del texto generado.

La conversión a MLX aplica cuantización afín 4-bit con grupo de 64 a las 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down), manteniendo los pesos RMSNorm en BF16. Respecto al drafter original en BF16, la model card reporta una similitud coseno de 0,9813 y un error relativo del 19,3% en estados ocultos de borrador sobre entradas sintéticas. El modelo objetivo Muse Glimmer 30B es un transformer causal denso con 52 capas, dimensión oculta 6656, patrón de atención [Local, Local, Local, Global] con ventana deslizante de 2048, atención con gating, GQA 32/2, FFN SwiGLU de dimensión intermedia 19.968 y RoPE con theta 500.000 en las capas locales. Incorpora un encoder de percepción ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales) y el corte de conocimiento es el 4 de enero de 2026. No se detalla en la información disponible el volumen de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en paralelo, acelerando la generación sin cambiar la salida.
- Aceleración en Apple Silicon mediante oMLX con DFlash activado, con aproximadamente 1,5x de mejora en decodificación a una sola petición.
- Compatibilidad con cualquier modelo objetivo Muse Glimmer 30B (muse_glimmer_text, 52 capas, hidden 6656), incluidos los fine-tunes DarkGlimmer en oQ4e, oQ6e y oQ8e.
- El modelo objetivo asociado soporta razonamiento multi-paso, tool calling con esquemas precisos, recuperación ante fallos de herramientas, entrada multimodal texto-imagen, compatibilidad con scaffolds como OpenClaw y Hermes Agent, y esfuerzo de razonamiento controlable.
- Capacidades multilingües del modelo objetivo: más de 100 idiomas.
- El drafter en sí no genera texto de forma autónoma ni expone tool calling propio; su función es exclusivamente acelerar la inferencia del modelo objetivo.

## Casos de uso

- Aceleración de inferencia local en Mac: desplegar Muse Glimmer 30B en oMLX con DFlash activado y este drafter como modelo auxiliar para reducir la latencia de decodificación aproximadamente un 1,5x en peticiones individuales.
- Asistentes agénticos en hardware de consumo: usar el par drafter-objetivo para ejecutar flujos de agentes con múltiples pasos de razonamiento y llamadas a herramientas sin depender de infraestructura en la nube.
- Automatización de soporte técnico: el modelo objetivo gestiona conversaciones multi-turno con contexto de 131.072 tokens, y el drafter mantiene la velocidad en sesiones largas.
- Análisis de documentos e imágenes: el encoder de percepción del modelo objetivo procesa capturas de pantalla, gráficos y documentos, mientras el drafter acelera la generación de respuestas.
- Pipelines de código en local: con tool calling y compatibilidad con scaffolds, el modelo objetivo puede escribir y depurar código, y el drafter reduce el coste por token generado.
- Evaluación de fine-tunes: probar variantes DarkGlimmer en distintas cuantizaciones (oQ4e, oQ6e, oQ8e) con el mismo drafter para medir la tasa de aceptación y el rendimiento.
- Investigación sobre decodificación especulativa: usar el checkpoint como referencia cuantizada de DFlash para estudiar el impacto de la precisión del drafter en la aceptación de propuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la cuantización (similitud coseno 0,9813 y error relativo 19,3% frente al drafter BF16) y una aceleración de aproximadamente 1,5x en decodificación con oMLX en Apple Silicon.

## Requisitos de hardware

- VRAM estimada: el drafter ocupa 1,3 GB en 4-bit; el modelo objetivo Muse Glimmer 30B requiere cuantización de aproximadamente 4 bits para caber en hardware de consumo, según indica la model card.
- GPU recomendadas: Apple Silicon con MLX y oMLX para este checkpoint; el modelo objetivo está optimizado para despliegue local en hardware de consumo.
- Cabe en GPU de consumo: sí, el drafter es muy ligero; el modelo objetivo depende de la cuantización elegida (oQ4e, oQ6e, oQ8e).
- Opciones de despliegue: oMLX con DFlash activado y el drafter configurado como modelo auxiliar, con la cuantización del drafter desactivada (el checkpoint ya está cuantizado).
- Latencia y throughput: aproximadamente 1,5x más rápido que sin especulación en decodificación a una sola petición con DarkGlimmer-30B en oMLX sobre Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-4bit (este) | 2,56B (drafter) | no disponible | Decodificación especulativa DFlash | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-30B-assistant (base) | ~29,6B | 131.072+ | Modelo agéntico multimodal | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e | ~30B (fine-tune) | no disponible | Modelo objetivo cuantizado | no disponible | Hugging Face, exa-quants |

No se dispone de información sobre otros drafters DFlash comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El drafter no es un modelo autónomo: requiere un modelo objetivo Muse Glimmer 30B para producir salida.
- La tasa de aceptación en fine-tunes como DarkGlimmer puede ser inferior a las cifras de Meta, ya que el drafter se entrenó sobre el modelo original.
- La cuantización 4-bit introduce un error relativo del 19,3% en los estados ocultos del borrador, lo que afecta a la velocidad pero no a la calidad de la salida verificada.
- No se detallan sesgos conocidos ni riesgos de alucinación específicos en la información disponible; se heredan los del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo objetivo y de los fine-tunes asociados.
- El rendimiento medido (1,5x) corresponde a una sola petición en Apple Silicon con oMLX; no se garantiza en otros entornos o con batching.
- La model card no especifica los idiomas soportados por el drafter; los más de 100 idiomas corresponden al modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/exa-quants/Muse-Glimmer-30B-assistant-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- DarkGlimmer-30B-oQ4e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e
- DarkGlimmer-30B-oQ6e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e
- DarkGlimmer-30B-oQ8e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e
- Paper del encoder de percepción: https://arxiv.org/abs/2504.13181
- Referencias arXiv citadas en los tags: arxiv:2602.06036, arxiv:2610.24628
