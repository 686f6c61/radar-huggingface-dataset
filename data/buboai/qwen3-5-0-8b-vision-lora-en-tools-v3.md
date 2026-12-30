# BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3

## Resumen

`qwen3.5-0.8b-vision-lora-en-tools-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base `Qwen/Qwen3.5-0.8B`. A diferencia de un modelo completo, se distribuye como peso adicional intercambiable en tiempo de ejecución: rango de adaptación 32, escala 1.0 y sin uso de rsLoRA. El adaptador se ha afinado específicamente para tres dominios: tool calling con JSON Schema al estilo de OpenAI, citas de recuperación aumentada (RAG) mediante marcadores de conocimiento, y concisión propia de modo voz en inglés.

El entrenamiento se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3` e incluye también integración con Home Assistant (etiqueta `hyb5`) y fluidez nativa en inglés. El autor reporta una evaluación final de pérdida de 0,6380 en el paso 150, con cinco de seis sondas superadas en su prueba de humo posterior al entrenamiento.

La relevancia de este adaptador reside en su enfoque de despliegue en Apple Silicon: es compatible con `mlx-swift-lm`, `BuboCoreMLRunner` (ejecución en Neural Engine vía IOSurface, con empaquetado `lora_pack`) y con `peft` de Hugging Face. Ocupa 43,3 MB en FP16 (372 tensores en 24 capas), lo que permite aplicar el ajuste sobre un modelo de 0,8 mil millones de parámetros sin duplicar el peso completo. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base Qwen/Qwen3.5-0.8B |
| Parámetros totales | No disponible (adaptador de 372 tensores; tamaño FP16 de 43,3 MB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (adaptador); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (etiqueta `en`); sin lista formal de idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapters.safetensors` en raíz, `lora_adapter/` en subcarpeta PEFT) |
| Rango LoRA | 32 |
| Escala LoRA | 1,0000 |
| rsLoRA | No |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Runtime/librería | MLX (mlx-swift-lm), CoreML ANE (BuboCoreMLRunner), PEFT |

## Arquitectura y entrenamiento

El adaptador emplea la arquitectura estándar de LoRA: matrices de bajo rango inyectadas en las capas de atención y proyección del transformer subyacente. Con rango 32 sobre el modelo base Qwen3.5 de 0,8 mil millones de parámetros, el tamaño resultante en FP16 es de 43,3 MB distribuido en 372 tensores a lo largo de 24 capas. El autor confirma que no se utilizó rsLoRA (`use_rslora=False`) y que la escala de adaptación es 1,0.

El entrenamiento se realizó sobre `BuboAI/bubo-vlm-sft-v3`. Los objetivos documentados incluyen: tool calling bajo esquema JSON de OpenAI, integración con Home Assistant (identificador `hyb5`), citas en respuestas de RAG (`# KNOWLEDGE`), concisión estilo modo voz y fluidez nativa en inglés. El autor reporta una pérdida de evaluación mínima de 0,6380 en el paso 150 y una evaluación de salud de rango SVD etiquetada como `HEALTHY_MULTI_SUBSPACE` con rango efectivo 22,81 sobre 32, top1 del 15,5% y norma de Frobenius del cambio de peso de 0,4961. En la prueba de humo posterior al entrenamiento se superaron 5 de 6 sondas.

## Capacidades

- Generación de texto mediante el modelo base Qwen3.5-0.8B.
- Tool calling estructurado con JSON Schema al estilo de OpenAI, integrable en agentes.
- Citación de fuentes en respuestas RAG mediante marcadores `# KNOWLEDGE`.
- Control de verbosidad orientado a modo voz (respuestas breves).
- Integración con Home Assistant bajo la variante `hyb5`.
- Fluidez nativa en inglés.
- Ejecución en Apple Silicon mediante MLX y en Neural Engine mediante CoreML.
- Posible carga intercambiable en tiempo de ejecución (`LoRAContainer` en mlx-swift-lm, `lora_pack` en BuboCoreMLRunner y `peft`).
- Capacidad de visión inferida por el nombre del adaptador (`vision-lora`) y el conjunto `bubo-vlm-sft-v3`; no se detallan modalidades de entrada en la información proporcionada.

## Casos de uso

- Agentes de automatización del hogar: desplegar el adaptador sobre Qwen3.5-0.8B en Apple Silicon para emitir llamadas estructuradas a servicios de Home Assistant mediante JSON Schema y `hyb5`, con latencia baja al ejecutarse en el Neural Engine.
- Asistentes de voz conversacionales: aprovechar la afinación orientada a concisión para respuestas breves y naturales en inglés, con la ventaja de un adaptador de solo 43,3 MB que cabe en un dispositivo embebido.
- Respuestas con trazabilidad RAG: emitir citas mediante marcadores `# KNOWLEDGE` para que las aplicaciones de generación aumentada puedan enlazar fragmentos fuente a cada frase.
- Integración en pipelines de function calling: usar el formato OpenAI JSON Schema como interfaz estándar para sistemas que ya consumen API con herramientas, ejecutando el modelo en local.
- Despliegue on-device en macOS/iOS: usar `mlx-swift-lm` o `BuboCoreMLRunner` para ejecutar el modelo en aplicaciones nativas sin GPU dedicada, con el adaptador como peso separable del modelo base.
- Evaluación rápida de ajustes específicos: intercambiar adaptadores sobre el mismo Qwen3.5-0.8B para comparar comportamientos (por ejemplo, modo voz frente a modo técnico) sin reinstalar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento aportados son internos del autor:

| Métrica | Valor |
|---|---|
| Pérdida de evaluación mínima | 0,6380 (paso 150) |
| Sondas superadas en prueba de humo | 5/6 |
| Estado de salud de rango SVD | HEALTHY_MULTI_SUBSPACE |
| Rango efectivo | 22,81 / 32 |
| Top-1 de energía espectral | 15,5% |
| Norma de Frobenius del cambio de peso | 0,4961 |
| Tamaño FP16 | 43,3 MB (372 tensores en 24 capas) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador FP16 ocupa 43,3 MB y requiere cargar además el modelo base Qwen3.5-0.8B (peso principal no cuantificado en esta ficha).
- GPU recomendadas: Apple Silicon configurado para MLX (CPU/GPU unificado) o Neural Engine vía CoreML; para plataformas CUDA no se especifica soporte.
- Encaje en GPU de consumo: por el tamaño de 0,8 mil millones, el modelo base con el adaptador es viable en hardware de gama alta de consumo con cuantización, pero no se documentan valores concretos.
- Opciones de despliegue: `mlx-swift-lm` (LoRAContainer), `BuboCoreMLRunner`, PEFT y por tanto la ruta estándar Hugging Face; vLLM, llama.cpp y Ollama no están confirmados para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros base | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3 | Qwen3.5-0.8B (0,8 mil millones) + adaptador LoRA r=32 | No disponible | Apache 2.0 | Hugging Face, MLX, CoreML | Enfoque Apple Silicon, tools en inglés |
| Qwen/Qwen3.5-0.8B (base) | 0,8 mil millones | No disponible | No indicada en la información proporcionada | Hugging Face | Base sin ajuste de tools ni RAG |
| Alternativas de tamaño 0,8-1,5 mil millones orientadas a tools | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativa fiable en la información proporcionada |

La información aportada no incluye datos suficientes para comparar con modelos equivalentes de otros proveedores con detalle. La única referencia fiable es el modelo base del que parte el adaptador.

## Limitaciones y advertencias

- El adaptador está afinado únicamente en inglés de forma explícita; no se garantiza calidad en castellano ni en otros idiomas.
- Las evaluaciones reportadas son internas del autor (pérdida y 5/6 en prueba de humo), no comparables con benchmarks públicos.
- La utilidad depende por completo del modelo base Qwen3.5-0.8B; la calidad final no puede superar los límites del modelo de 0,8 mil millones.
- Sin documentación sobre sesgos, riesgo de alucinación o comportamiento en dominios fuera de tool calling y RAG.
- El uso comercial debe cumplir la licencia Apache 2.0 del adaptador y la licencia del modelo base (no indicada en esta ficha).
- La disponibilidad de ejecución está orientada a Apple Silicon; para CUDA o despliegues en servidor no hay compatibilidad demostrada en la información facilitada.
- No se especifica la longitud máxima de contexto: util en producción solo si el modelo base y la aplicación la fijan de forma explícita.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/qwen3.5-0.8b-vision-lora-en-tools-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Conjunto de entrenamiento citado en la model card: BuboAI/bubo-vlm-sft-v3 (referenciado, sin URL explícita en la información proporcionada)
