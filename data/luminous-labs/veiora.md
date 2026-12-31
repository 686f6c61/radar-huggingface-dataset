# Luminous-Labs/Veiora

## Resumen

Veiora v1 es un modelo multimodal de 30B parámetros desarrollado por Luminous Labs Intelligence, obtenido mediante fine-tuning de `meta-models/Muse-Glimmer-1.5-30B` (Apache 2.0). Está orientado específicamente al desarrollo de videojuegos: scripting de Blender 4.2 headless, Unreal Engine 5.4, Unity 6.0, ajuste de física de vehículos y orquestación multi-agente de herramientas.

Técnicamente es un transformer denso multimodal con backbone de lenguaje de 52 capas, dimensión oculta 6.656 y FFN SwiGLU de 19.968, más un encoder de visión ViT-G/14 de ~1.8B parámetros que se ha mantenido intacto. La ventana de contexto es de 1.048.576 tokens (1M nativo). Su rasgo diferencial es la combinación de una "Weight-Space Engineering Patch" de rango 1 aplicada en la capa 24 (sin gradientes) con un LoRA de identidad y personalidad fusionado en las 208 proyecciones de atención.

Es relevante porque propone un enfoque híbrido de adaptación: en lugar de SFT masivo sobre dataset completo, combina una intervención quirúrgica en espacio de pesos derivada de sondas contrastivas con un LoRA ligero, logrando mejoras medibles en validaciones preliminares de esquemas JSON estrictos y scripts ejecutables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (backbone de lenguaje 52 capas + ViT-G/14) |
| Parámetros totales | ~29,8B (incluye ~1,8B del encoder de visión) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | BF16 nativo; 4-bit NF4 (BitsAndBytes) documentado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, ~59,6 GB en BF16) |

## Arquitectura y entrenamiento

El backbone de lenguaje tiene 52 capas con dimensión oculta de 6.656, FFN SwiGLU de 19.968 y RMSNorm centrada. El encoder de visión es un ViT-G/14 de ~1,8B parámetros que se conserva sin modificar respecto al modelo base. Las modificaciones aplicadas son dos: (1) una "Weight-Space Engineering Patch" de rango 1 fusionada en `model.language_model.layers.24.mlp.down_proj.weight`, derivada de 12 pares contrastivos de sondas de desarrollo de videojuegos (escala métrica, centro de masas Z negativo, esquemas JSON estrictos, higiene de `Vector` en Blender), con compensación de RMSNorm centrada; y (2) un LoRA de identidad y personalidad (r=8, lora_alpha=16, 14.696.448 parámetros entrenables, 0,0493% del total) entrenado 3 epochs con replay técnico, fusionado en las 208 proyecciones de atención (`q/k/v/o_proj` × 52 capas).

El entrenamiento del LoRA partió de una pérdida de 2,9253 y terminó en 0,8413. No se documenta el volumen de tokens de entrenamiento ni la composición del dataset más allá de la mención a "replay técnico" y sondas contrastivas. El modelo incorpora un modo de razonamiento siempre activo con `reasoning_effort` configurable en cuatro niveles (`low`, `medium`, `high`, `xhigh`).

## Capacidades

- Generación de texto y razonamiento con modo de razonamiento siempre activo y control de esfuerzo (`reasoning_effort`).
- Generación de código especializado en desarrollo de videojuegos: scripts `bpy` de Blender 4.2, C# de Unity 6.0, C++ y Blueprints/Chaos de Unreal Engine 5.4.
- Generación de esquemas JSON estrictos para herramientas y pipelines.
- Soporte de tool calling y function calling orientado a orquestación multi-agente.
- Capacidad multimodal de entrada: texto, imagen y vídeo (el encoder ViT-G/14 se conserva intacto para inspección visual).
- Razonamiento multi-paso y ejecución de agentes de codificación.
- Identidad propia ("Veiora", Luminous Labs Intelligence) sin necesidad de system prompt, gracias al LoRA de identidad fusionado.
- Ajuste de física de vehículos y gameplay (escala métrica, centro de masas, parámetros de motor).
- Sin E/S de audio nativa.

## Casos de uso

- **Generación de scripts de Blender headless**: el modelo produce scripts `bpy` para Blender 4.2 con escala métrica correcta y convenciones de `Vector` limpias, adecuado para pipelines de generación procedural de assets y segmentos de carretera modulares.
- **Automatización de tareas en Unreal Engine 5.4**: generación de JSON de configuración de Chaos Physics, sistemas de Splines y PCG, aprovechando el entrenamiento específico en esquemas estrictos de UE5.
- **Scripting de Unity 6.0**: generación de C# para gameplay, runners y corrección de bugs (el modelo se validó en corrección de truncamientos y llaves desbalanceadas).
- **Agente de codificación integrado en IDE**: gracias al soporte de tool calling y razonamiento multi-paso, puede operar como agente en un harness tipo OpenCode (Veiora Desktop) para refactorización y auditoría de bugs.
- **Ajuste de física de vehículos y game feel**: interpretación de parámetros de centro de masas, fricción y respuesta de motor a partir de descripciones en lenguaje natural y capturas de pantalla.
- **Inspección visual de escenas 3D**: el encoder ViT-G/14 permite analizar capturas de viewport o renders para diagnosticar problemas de escala, iluminación o composición.
- **Orquestación multi-agente con RAG**: combinado con `Veiora-RAG-v1` (892 chunks sobre Blender 4.2, UE 5.4, Unity 6.0 y física de juego), el modelo responde consultas técnicas con contexto de documentación versionada.

## Benchmarks y rendimiento

Evaluación preliminar de un solo turno (Kaggle Dual T4, 4-bit NF4, `reasoning_effort="low"`, n=11 prompts). Los propios autores advierten que no son benchmarks completos tipo DeepSWE, Terminal-Bench ni AAA empaquetados.

| Suite | Base sin guiar | Veiora L24 Patch | Notas |
|---|---|---|---|
| Dev Strict (4 prompts: Blender `bpy`, Unity C#, UE5 Chaos JSON, tool JSON) | 0,88 (674,5 tok) | 1,00 (669,2 tok) | Corrige CoM Z positivo (+42 cm) y fallo de esquema JSON |
| Unseen Held-Out (4 prompts: UE5 Splines/PCG, Runner Loop, Crash Fix, Perf JSON) | 0,92 (479,8 tok) | 1,00 (469,2 tok) | Corrige truncamiento de runner Unity y llaves desbalanceadas |
| Stress & Exec Regression (3 prompts: A* `exec()`, spline math `exec()`, 5-bug audit) | 0,94 (449,0 tok) | 0,94 (455,0 tok) | Sin regresión en comprobaciones ejecutables de Python |
| Combinado (11 prompts) | 91,2% (542,2 tok) | 98,5% (538,1 tok) | La simulación con pesos fusionados (`s=1.0`) puntuó 1,00 en los dos prompts que fallaba la base (-13,9% tokens) |

## Requisitos de hardware

- VRAM estimada: ~60 GB en BF16 para pesos completos; ~16-18 GB en 4-bit NF4 con doble cuantización (documentado en Dual T4 de 16 GB cada una).
- GPU recomendadas: A100 80GB o H100 para BF16 completo; RTX 4090 (24 GB) viable en 4-bit NF4; Dual T4 (2×16 GB) validado por los autores en 4-bit NF4.
- Cabe en GPU de consumo en cuantización 4-bit (RTX 4090, RTX 3090 con 24 GB); en BF16 requiere GPUs de datacenter.
- Opciones de despliegue: `transformers` con BitsAndBytes NF4 (documentado); el modelo declara `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación preliminar reporta longitudes medias de salida de ~538 tokens en 11 prompts, pero sin medidas de tiempo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Veiora v1 | ~29,8B denso multimodal | 1.048.576 | Apache 2.0 | Desarrollo de videojuegos y agentes de codificación |
| Muse-Glimmer-1.5-30B (base) | ~30B denso multimodal | 1M+ (heredado) | Apache 2.0 | Modelo multimodal generalista |
| Modelos de codificación 30B de propósito general | ~30B | 128K-1M | Variable | Codificación generalista sin especialización en game dev |

No se dispone de datos comparativos de benchmarks frente a alternativas de terceros en la información proporcionada. La única comparación documentada es contra el modelo base Muse-Glimmer-1.5-30B, con una mejora del 91,2% al 98,5% en la validación combinada de 11 prompts.

## Limitaciones y advertencias

- **Idioma**: solo inglés documentado (`language: en`); el rendimiento en castellano no está verificado.
- **Evaluación limitada**: los benchmarks son preliminares, de un solo turno, con n=11 prompts y en 4-bit NF4. No hay validación multi-turno, ni benchmarks estándar (MMLU, HumanEval, GSM8K) publicados.
- **Riesgo de alucinación**: no cuantificado; el modelo está orientado a generar código y JSON ejecutables, por lo que la verificación de sintaxis y esquemas en producción es imprescindible.
- **Sesgos**: no documentados por el autor; al derivar de un modelo base generalista y aplicar un LoRA de identidad, pueden persistir sesgos del base.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base y el encoder ViT-G/14 conservan sus propias condiciones (Apache 2.0 según la model card).
- **Dependencia de RAG y harness**: el flujo de producción recomendado por los autores depende de `Veiora-RAG-v1` (privado) y `Veiora Desktop` (OpenCode Rune), lo que puede limitar la reproducibilidad fuera de ese stack.
- **Sin audio**: no hay E/S de audio nativa.
- **Descargas y likes**: 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-31) y no ha sido validado por la comunidad.
- **Contexto de 1M tokens**: aunque nominal, el rendimiento efectivo en ventanas muy largas no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/Luminous-Labs/Veiora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
