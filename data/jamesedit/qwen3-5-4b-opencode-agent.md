# jamesedit/qwen3.5-4b-opencode-agent

## Resumen

Qwen3.5-4B OpenCode Agent es un ajuste fino (fine-tune) completo en precisión `bfloat16` del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jamesedit en Hugging Face. El objetivo declarado es especializar un modelo de 4B parámetros en tareas de agente de programación orientado a OpenCode y generación de componentes Remotion en TSX, junto con capacidades de tool calling y conversación bilingüe inglés-tailandés.

El checkpoint corresponde a la ronda 8 del proceso de ajuste del autor (identificada como `r8-soup50`), obtenida mediante destilación desde `meta-models/Muse-Glimmer-1.5-30B` con corrección de errores on-policy, combinación de adaptadores LoRA (lora-soup) y LoRA+. Mantiene la arquitectura multimodal del modelo base: torre de visión, cabeza MTP de 15 tensores y, según los metadatos del Hub, 4.659.865.088 parámetros en pesos.

Es relevante para desarrolladores que necesiten un agente de código ligero y desplegable en hardware de consumo (el propio autor prueba con Q4_K_M en una RTX 4050 de 6 GB), con variantes publicadas en GGUF y MLX para escritorio y móvil. La licencia Apache 2.0 y la disponibilidad de pesos safetensors completos facilitan su uso comercial e integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de visión y cabeza MTP (15 tensores), derivada de Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (según metadatos del Hub; el autor lo etiqueta como 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos publicados en `bf16`; el autor ofrece GGUF (`Q4_K_M`, `Q6_K`, `UD-IQ4_XS` móvil), MLX 4-bit y 6-bit, y menciona conversión a AWQ, EXL2 y FP8 |
| Idiomas soportados | Inglés (en) y tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`bf16`), GGUF y MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text. El ajuste conserva la estructura completa del base, incluida la torre de visión y una cabeza MTP (multi-token prediction) de 15 tensores (`mtp.*`), con paridad de tensores del 100 % respecto al modelo original según el autor.

El entrenamiento combina destilación de un modelo mayor (`meta-models/Muse-Glimmer-1.5-30B`), corrección de errores on-policy y fusión de adaptadores LoRA con LoRA+ en una configuración denominada `r8-soup50`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el objetivo del ajuste es mejorar el rendimiento en tareas de agente OpenCode (tool calling) y en la generación de código TSX para Remotion, reduciendo bucles de razonamiento en modo greedy.

## Capacidades

- Generación de texto y razonamiento conversacional multiturno.
- Generación y edición de código orientada a agentes, con especial foco en OpenCode y componentes Remotion en TSX.
- Tool calling / function calling para integración en agentes.
- Razonamiento multi-paso orientado a entornos de agente de programación.
- Capacidad multimodal de entrada (imagen y texto) heredada del modelo base Qwen3.5-4B, con torre de visión intacta.
- Soporte bilingüe inglés y tailandés.
- Cabeza MTP (multi-token prediction) conservada, utilizable para decodificación acelerada en backends compatibles.
- Modo de razonamiento con etiquetas think proporcionado por la arquitectura del base (según etiquetas del modelo).

## Casos de uso

- Asistente de programación en terminal: integración en OpenCode o agentes similares mediante tool calling para editar archivos, ejecutar comandos y planificar cambios multi-paso, aprovechando el ajuste específico del modelo en esta tarea.
- Generación de componentes Remotion en TSX: creación y refactorización de composiciones de vídeo en React con foco en la reducción de bucles y errores de sintaxis, tarea para la que el autor reporta mejoras medibles en su benchmark interno.
- Despliegue en portátil o máquina de gama media: uso con cuantización GGUF Q4_K_M en GPU de 6 GB o en Apple Silicon con MLX 4-bit para flujos de desarrollo locales sin dependencias de la nube.
- Atención al cliente y asistentes bilingües inglés-tailandés: conversaciones multiturno con soporte de tool calling para consultar APIs, sistemas de tickets o bases de conocimiento.
- Automatización de tareas de agente con entrada visual: análisis de capturas de pantalla, diagramas o interfaces junto a texto para generar código o pasos de automatización, gracias a la torre de visión heredada.
- Validación y generación en CI/CD: uso del modelo en pipelines para revisar diffs, proponer parches o generar pruebas a partir de descripciones e imágenes de errores.
- Prototipado de asistentes de vídeo programático: combinación del modelo con el companion GGUF `qwen35-4b-remotion-GGUF` para flujos de creación de contenido con Remotion.

## Benchmarks y rendimiento

El autor publica resultados de benchmarks propios, ejecutados con cuantización Q4_K_M en una RTX 4050 de 6 GB (`--gpu 1.0`). No son benchmarks estándar (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks de referencia en la información disponible.

| Modelo | Hard-12 OpenCode | Tiempo Hard-12 | Remotion TSX (greedy) | Bucles en greedy | Remotion TSX (Preset B) |
|---|---:|---:|---:|---:|---:|
| Stock Qwen3.5-4B | 11/12 | 298,3 s | 0,667 (248,9 s) | truncado | 0,733 (214,1 s) |
| Round 7 (r7-soup35) | 12/12 | 176,4 s | 0,667 (82,4 s) | 1/5 | 0,867 (58,4 s) |
| Round 8 (r8-soup50), este modelo | 12/12 (100 %) | 171,0 s (-43 %) | 0,867 (43,8 s; 5,7 veces más rápido) | 0/5 | 0,867 (46,0 s) |

## Requisitos de hardware

- VRAM estimada para inferencia en `bf16`: en torno a 9,3 GB solo para pesos, por lo que se recomienda una GPU con 12-16 GB o más para servirlo sin cuantizar.
- Cuantizaciones ligeras: el autor indica GGUF `Q4_K_M` funcionando en una RTX 4050 de 6 GB con descarga completa a GPU (`--gpu 1.0`). También publica `Q6_K` y una variante móvil `UD-IQ4_XS` para Android/iOS (PocketPal AI).
- Apple Silicon: MLX 4-bit ocupa 2,83 GiB (5,347 bpw) y sirve para Mac con 8 o 16 GB de memoria unificada; MLX 6-bit ocupa 3,80 GiB (7,200 bpw) y está pensado para 16 GB o más.
- GPUs recomendadas: RTX 4090 o superior para `bf16`; RTX 4050 6 GB o similares para cuantizaciones Q4; A100/H100 no son necesarias para este tamaño, aunque vLLM o SGLang en esas GPU acelerarían el throughput.
- Opciones de despliegue: vLLM, SGLang, Transformers para `bf16`; `llama.cpp`, LM Studio y PocketPal AI para GGUF; `mlx-vlm`/`mlx-lm` en Apple Silicon (el autor incluye un script de conversión a MLX 4-bit).
- Latencia y throughput: los únicos datos del autor indican 171,0 s para el set Hard-12 en Q4_K_M sobre RTX 4050 y 43,8 s para la tarea Remotion TSX en greedy. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B OpenCode Agent (este modelo) | 4 659 865 088 (según metadatos) | no disponible | Hard-12 OpenCode 12/12; Remotion TSX 0,867 en greedy | Apache 2.0 | Safetensors `bf16`, GGUF, MLX 4/6-bit |
| Stock Qwen/Qwen3.5-4B | 4B (etiqueta del base) | no disponible | Hard-12 OpenCode 11/12; Remotion TSX 0,667 en greedy | Apache 2.0 (según base) | Safetensors `bf16` oficial |
| Round 7 (r7-soup35), iteración previa del mismo autor | no disponible | no disponible | Hard-12 OpenCode 12/12; Remotion TSX 0,667 en greedy | Apache 2.0 (según base) | checkpoint previo del autor |
| Muse-Glimmer-1.5-30B (modelo profesor de la destilación) | 30B (según nombre) | no disponible | no disponible | no disponible | citado como origen de la destilación |

No se dispone en la información proporcionada de comparativas con otros modelos de agentes de código de tamaño similar; "no disponible".

## Limitaciones y advertencias

- Los benchmarks publicados son internos del autor (Hard-12 OpenCode y Remotion TSX) y no benchmarks estándar; su reproducibilidad y generalidad no están verificadas de forma independiente.
- El ajuste está especializado en OpenCode y Remotion; su rendimiento fuera de esas tareas concretas puede degradarse respecto al modelo base.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura.
- Riesgo de alucinación de código heredado del modelo base; el modo de razonamiento con etiquetas think no evita errores en tareas largas.
- Idiomas oficialmente soportados: inglés y tailandés. El uso en castellano no está garantizado.
- La longitud de contexto no se indica en la información disponible; conviene verificarla en la model card del modelo base antes de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los números de benchmark dependen de hardware (RTX 4050 6 GB, Q4_K_M) y ajustes específicos.
- El repo pesa 9,3 GB; descargarlo y convertirlo requiere espacio en disco y tiempo de conversión.
- Los modelos derivados (GGUF, MLX) son mantenidos por el mismo autor; su integridad y actualización no están auditadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent
- Variante GGUF: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-GGUF
- Variante MLX 4-bit: https://huggingface.co/jamesedit/qwen3.5-4b-opencode-agent-MLX-4bit
- Companion Remotion GGUF: https://huggingface.co/jamesedit/qwen35-4b-remotion-GGUF
- Modelo base: Qwen/Qwen3.5-4B (referenciado en la model card; no se proporciona URL directa)
