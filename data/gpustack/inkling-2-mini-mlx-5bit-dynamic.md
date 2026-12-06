# gpustack/Inkling-2-Mini-MLX-5bit-dynamic

## Resumen

Inkling-2-Mini-MLX-5bit-dynamic es una cuantización dinámica mixta de 5 bits, nativa para MLX, del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por gpustack. El modelo base pertenece a la familia Inkling-2 de Thinking Machines y emplea una arquitectura denominada `inkling2_loop`, con aproximadamente 26.400 millones de parámetros totales según los pesos en safetensors. Esta versión está pensada específicamente para Apple Silicon y se distribuye junto con un drafter de decodificación especulativa (incoai/Inkling-2-Mini-DFlash2) empaquetado en el subdirectorio `speculator/`.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~26B parámetros en hardware de consumo de Apple mediante cuantización selectiva: las proyecciones de atención y los embeddings se mantienen en 8 bits, los expertos enrutados del MoE se cuantizan a 5 bits y la torre de visión se preserva íntegra en BF16. El resultado son aproximadamente 17,88 GiB de pesos repartidos en 5 shards, con un tamaño de repositorio de 19,9 GB.

Se recomienda su uso con Genie, un motor de inferencia de binario único para Apple Silicon con kernels Metal enrutados por hardware, dimensionado automático de contexto UMA y caché de prefijos radix de copia cero. La licencia es Apache-2.0 tanto para el modelo objetivo como para el drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer multimodal con mezcla de expertos, según tags y estructura de pesos) |
| Parametros totales | 26.388.641.280 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine, `group_size = 64`; 5 bits dinámicos en expertos enrutados, 8 bits en embeddings/`lm_head`/atención, BF16 en torre de visión, normas, routers, controladores de bucle y convoluciones cortas; drafter en FP8 por bloques |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, ~17,88 GiB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura `inkling2_loop`, que por la estructura de pesos publicada (`language_model.model.*` con `mlp.switch_mlp.{gate_proj,up_proj,down_proj}`) corresponde a un transformer con capas de mezcla de expertos (MoE) y componentes de bucle. La cuantización de gpustack aplica empaquetado affine estándar de MLX (`mode = "affine"`, `group_size = 64`) en el layout de `mlx-vlm >= 0.8.1`, con 146 overrides de precisión a 8 bits para embeddings, `lm_head` y proyecciones de atención (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `wr_du`, `gate_attn`), mientras que los expertos enrutados del MoE se cuantizan a 5 bits.

La torre de visión (`vision_tower.*`) se conserva íntegra en BF16, lo que preserva la calidad de la entrada multimodal. El checkpoint incorpora además un drafter de decodificación especulativa (Inkling-2-Mini-DFlash2) cuantizado a FP8 por bloques, empaquetado bajo `speculator/`, que Genie carga automáticamente para acelerar la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) del modelo original en la información proporcionada.

## Capacidades

- Generación de texto conversacional y multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión preservada en BF16.
- Razonamiento de múltiples pasos y conversación multi-turno (según tags `conversational`).
- Decodificación especulativa integrada mediante el drafter DFlash2 para reducir latencia.
- Ejecución nativa en Apple Silicon vía MLX y Metal.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: procesar capturas de pantalla o imágenes junto con texto en un portátil o Mac Studio con Apple Silicon, aprovechando la torre de visión en BF16 y los ~17,88 GiB de pesos para mantener el modelo residente en memoria unificada.
- Generación de código asistida en el escritorio: usar el modelo con Genie en modo `generate` o `serve` para autocompletar y explicar fragmentos de código en un flujo de desarrollo local sin depender de la nube.
- Prototipado de agentes conversacionales: desplegar el modelo con `genie start` como servicio en segundo plano y conectarlo a herramientas locales mediante HTTP, aprovechando la caché de prefijos radix para conversaciones largas repetidas.
- Análisis de documentos con imágenes: extraer y razonar sobre información de diagramas, gráficos o capturas combinando entrada visual y texto en una sola consulta.
- Evaluación de modelos multimodales en investigación: comparar el comportamiento del modelo original en BF16 frente a esta versión cuantizada de 5 bits para estudiar la degradación por precisión en tareas de visión y lenguaje.
- Inferencia de bajo consumo en hardware de consumo: ejecutar un modelo de ~26B parámetros en un Mac con memoria unificada suficiente, sin GPU dedicada, usando la cuantización dinámica para reducir el uso de memoria frente a BF16.
- Aceleración con decodificación especulativa: medir la ganancia de latencia del drafter DFlash2 frente a la generación autoregresiva estándar en cargas de trabajo de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~17,88 GiB solo para pesos del modelo objetivo, más el drafter FP8 y el contexto; se recomienda un Mac con al menos 32 GB de memoria unificada y preferiblemente 48-64 GB para contextos largos.
- Hardware objetivo: Apple Silicon (M-series). No está pensado para GPU NVIDIA/AMD.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable; el formato MLX no está soportado por los runners CUDA habituales.
- Cabe en hardware de consumo Apple: sí, en modelos con memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y superiores).
- Opciones de despliegue: Genie (`genie serve`, `genie start`, `genie generate`) es la vía recomendada; requiere macOS 14.0+ (recomendado macOS 26.0+) y Node.js 18+. Compatible con `mlx-vlm >= 0.8.1`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con DFlash2 está orientada a reducir la latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Inkling-2-Mini-MLX-5bit-dynamic | ~26,4B | no disponible | MLX safetensors 5-bit dinámico | Apache-2.0 | Hugging Face (72 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | safetensors (BF16 presumiblemente) | Apache-2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | safetensors (FP8 por bloques) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos alternativos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: la precisión de 5 bits en los expertos enrutados puede degradar la calidad frente al modelo original en BF16; no se han publicado evaluaciones de la pérdida de rendimiento.
- Exclusivo de Apple Silicon: el formato MLX no es portable a CUDA ni a otros aceleradores; limita su uso en servidores tradicionales.
- Idiomas soportados no documentados: no se puede garantizar cobertura multilingüe ni el comportamiento en castellano.
- Longitud de contexto no especificada: no se puede planificar el uso en escenarios de contexto largo sin verificación empírica.
- Riesgo de alucinación: inherente a los modelos generativos; no hay información sobre mitigaciones específicas en la model card.
- Sesgos: no documentados en la información disponible.
- Dependencia de Genie: aunque el formato es MLX estándar, el drafter especulativo y los overrides de precisión están optimizados para Genie; otros runners MLX pueden no aprovechar el `speculator/`.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original y del drafter, ambos también Apache-2.0 según la model card.
- Repositorio con pocas descargas (72) y sin likes: ecosistema de validación limitado; conviene probar antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Inkling-2-Mini-MLX-5bit-dynamic
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter especulativo: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Genie (motor de inferencia): https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
