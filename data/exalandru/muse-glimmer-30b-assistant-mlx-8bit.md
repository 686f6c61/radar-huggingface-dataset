# exalandru/Muse-Glimmer-30B-assistant-MLX-8bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-8bit es la conversión a formato MLX del "drafter" DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 8 bits afines con group size 64 (2,5 GB). No es un modelo generativo autónomo, sino un componente de decodificación especulativa: propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es idéntica a la del modelo objetivo ejecutado en solitario. La precisión del drafter solo afecta a la tasa de aceptación de propuestas, es decir, a la velocidad.

El modelo base, Muse Glimmer 30B, es un transformer causal denso de aproximadamente 29,6B parámetros con un encoder de percepción dedicado (~1,8B, ViT-G/14), destilado de Muse Spark y orientado a tareas agénticas autónomas en hardware de consumo. Integra razonamiento multi-paso, uso fiable de herramientas, comprensión multimodal y recuperación ante fallos en un único modelo que funciona localmente sin infraestructura cloud.

La relevancia de esta ficha radica en que permite acelerar la inferencia de Muse Glimmer 30B en Apple Silicon mediante decodificación especulativa con DFlash, con una ganancia reportada de aproximadamente 1,5x en decodificación sobre DarkGlimmer-30B en oMLX. La licencia Apache 2.0 facilita su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (block-diffusion drafter) para Muse Glimmer 30B; modelo base: transformer causal denso con perception encoder |
| Parametros totales | No disponible para el drafter (el modelo base declara ~29,6B, incluyendo vision encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el drafter; modelo base: 131.072+ tokens |
| Tipos de cuantizacion | Affine 8-bit, group size 64; pesos RMSNorm en BF16 |
| Idiomas soportados | No disponibles (modelo base entrenado con datos de más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Tamano del repo | 2,7 GB |
| Modelo base | meta-models/Muse-Glimmer-30B-assistant |
| Fidelidad vs drafter BF16 | Similitud coseno 0,9998; error relativo 2,1% |
| Fecha de creacion | 2026-12-04 |
| Descargas | 69 |

## Arquitectura y entrenamiento

El drafter DFlash es un modelo de difusión por bloques que predice bloques completos de 16 tokens en un único forward pass. El modelo objetivo verifica estas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erróneos. Al tratarse de decodificación especulativa, la calidad de salida es equivalente a la del modelo objetivo sin especulación; el drafter solo influye en el throughput.

La cuantización aplicada en esta conversión MLX afecta a las 36 capas lineales (encoder.fc, atención q/k/v/o y MLP gate/up/down) con affine 8-bit y group size 64, mientras que los pesos RMSNorm se mantienen en BF16. La fidelidad frente al drafter BF16 original, medida sobre estados ocultos de draft con entradas sintéticas, es de 0,9998 de similitud coseno y 2,1% de error relativo. El modelo base Muse Glimmer 30B emplea atención con patrón [Local, Local, Local, Global] repetido, ventana deslizante de 2048, gated attention, GQA con ratio 16:1 (32 cabezas Q, 2 KV), head dimension 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE (θ=500.000) solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales) y knowledge cutoff del 4 de enero de 2026.

## Capacidades

- Decodificación especulativa: propone bloques de 16 tokens verificados en paralelo por el modelo objetivo, con salida idéntica al modelo objetivo sin especulación.
- Aceleración de inferencia: ~1,5x más rápido en decodificación con DFlash en oMLX sobre Apple Silicon (petición única).
- Compatibilidad con cualquier target Muse Glimmer 30B (muse_glimmer_text, 52 capas, hidden 6656), incluyendo fine-tunes como DarkGlimmer-30B en oQ4e, oQ6e y oQ8e.
- Integración con oMLX: activar DFlash, seleccionar esta carpeta como draft model y dejar la cuantización del draft desactivada (el checkpoint ya está cuantizado).
- No es un modelo generativo autónomo: no realiza tool calling, agentes ni razonamiento por sí mismo; esas capacidades residen en el modelo objetivo (Muse Glimmer 30B), que soporta razonamiento multi-paso, uso de herramientas, recuperación ante fallos, multimodalidad de entrada (texto + imagen) y más de 100 idiomas.

## Casos de uso

- Aceleración de agentes locales en Apple Silicon: desplegar Muse Glimmer 30B (o DarkGlimmer) en oMLX con este drafter para reducir la latencia de decodificación en tareas agénticas de múltiples pasos, donde cada token cuenta.
- Asistentes de código en local: usar el drafter junto al target para acelerar la generación de parches y depuración en flujos tipo SWE-Bench sin conexión a la nube.
- Automatización de escritorio con captura de pantalla: el target procesa imágenes intercaladas con texto; el drafter acelera la generación de respuestas en agentes que interpretan pantallas y documentos.
- Servicios de atención al cliente autoalojados: con contexto de 131.072+ tokens en el target, el drafter reduce el coste por token generado en conversaciones multi-turno largas.
- Prototipado e investigación en decodificación especulativa: banco de pruebas para medir tasas de aceptación en fine-tunes y comparar configuraciones de cuantización del drafter.
- Despliegue en portátiles Mac con memoria unificada: al ocupar solo 2,5 GB, el drafter deja margen para el target cuantizado a 4 bits y permite ejecutar el conjunto en hardware de consumo.
- Evaluación de fidelidad de cuantización: comparar la tasa de aceptación del drafter 8-bit frente al BF16 en distintos targets para calibrar el trade-off velocidad/precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de fidelidad de cuantización (similitud coseno 0,9998, error relativo 2,1%) y una ganancia de velocidad de ~1,5x en decodificación con DFlash en oMLX sobre DarkGlimmer-30B (petición única).

## Requisitos de hardware

- VRAM/memoria para el drafter: 2,5 GB en 8-bit affine group 64; el repo ocupa 2,7 GB.
- Memoria total necesaria: el drafter debe convivir con el target Muse Glimmer 30B (por ejemplo, DarkGlimmer-30B en oQ4e, oQ6e u oQ8e), por lo que el requisito agregado depende de la cuantización del target.
- GPU recomendadas: Apple Silicon con MLX y oMLX; no se documentan requisitos para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para target + drafter.
- Opciones de despliegue: oMLX (con DFlash activado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,5x de aceleración en decodificación frente a ejecución sin especulación en oMLX sobre Apple Silicon (petición única); no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-8bit (este) | Drafter DFlash MLX 8-bit | No disponible | No disponible | Apache 2.0 | Hugging Face (69 descargas) |
| Drafter DFlash BF16 original (meta-models/Muse-Glimmer-30B-assistant) | Drafter DFlash BF16 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Muse Glimmer 30B (target) | Transformer denso multimodal | ~29,6B | 131.072+ | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | Fine-tune cuantizado del target | ~29,6B (sin verificar) | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse de forma autónoma; requiere un target Muse Glimmer 30B compatible.
- La tasa de aceptación en fine-tunes (como DarkGlimmer) puede ser inferior a las cifras de Meta, ya que el drafter se entrenó sobre el modelo original.
- La cuantización 8-bit introduce un error relativo del 2,1% en los estados ocultos del draft, lo que puede reducir ligeramente la tasa de aceptación frente al BF16.
- Sesgos conocidos: no documentados en la información disponible; el modelo base se entrenó con datos públicos, de terceros y de productos de Meta.
- Riesgo de alucinación: no aplica directamente al drafter (la salida la determina el target), pero sí al modelo objetivo.
- Limitaciones de idioma: no se especifican idiomas para el drafter; el target declara más de 100 idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del target y de los fine-tunes utilizados.
- Requiere MLX y oMLX; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/Muse-Glimmer-30B-assistant-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant
- DarkGlimmer-30B-oQ4e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e
- DarkGlimmer-30B-oQ6e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e
- DarkGlimmer-30B-oQ8e: https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e
- Paper de referencia (perception encoder): https://arxiv.org/abs/2504.13181
- Referencia arXiv 2602.06036: https://arxiv.org/abs/2602.06036
- Referencia arXiv 2610.24628: https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
