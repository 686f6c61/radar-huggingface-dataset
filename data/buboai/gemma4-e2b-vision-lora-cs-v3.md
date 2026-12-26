# BuboAI/gemma4-e2b-vision-lora-cs-v3

## Resumen
`BuboAI/gemma4-e2b-vision-lora-cs-v3` es un adaptador LoRA de precisión FP16 desarrollado por BuboAI sobre el modelo base `google/gemma-4-E2B-it`. El adaptador está orientado a instrucciones y tareas de visión-lenguaje, y está entrenado mediante SFT sobre el dataset propio `BuboAI/bubo-vlm-sft-v3`, que cubre tool calling con JSON Schema de OpenAI, integración con Home Assistant (`hyb5`), citas de RAG con la marca `# KNOWLEDGE`, brevedad en modo voz y fluidez nativa en checo (cs) e inglés (en).

El artefacto se distribuye como un pack unificado de 96,7 MB con 410 tensores repartidos en 35 capas, con rango `r=32`, `scale=1.0000` y `use_rslora=False`. Su rasgo diferencial es la portabilidad de runtime: el mismo adaptador es cargable desde `mlx-swift-lm` (contenedor LoRA con `adapters.safetensors` y `adapter_config.json`), desde `BuboCoreMLRunner` (pack LoRA sobre IOSurface para la Neural Engine de Apple) y como adaptador PEFT estándar (`lora_adapter/`), lo que permite desplegar el ajuste en Apple Silicon tanto en GPU como en ANE sin reentrenar.

Es relevante ahora porque demuestra un patrón práctico de intercambio en caliente de adaptadores de bajo rango para modelos de visión-lenguaje en hardware de consumo Apple, con un coste de almacenamiento inferior a 100 MB frente a los pesos completos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (`r=32`, `scale=1.0000`, `use_rslora=False`) sobre el transformador multimodal `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (adaptador compuesto por 410 tensores en 35 capas; el modelo base no declara su tamaño en la informacion disponible) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en FP16; el modelo base se distribuye en safetensors sin cuantizacion declarada en la informacion disponible |
| Idiomas soportados | Checo (cs) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador unificado de 96,7 MB; subcarpeta `lora_adapter/` para PEFT; empaquetado CoreML tipo `lora_pack` para ANE) |

## Arquitectura y entrenamiento
El adaptador se superpone al modelo base `google/gemma-4-E2B-it` mediante LoRA de rango 32 aplicado sobre 35 capas, con 410 tensores y un peso total de 96,7 MB en FP16. No se indica en la informacion disponible si el LoRA afecta a módulos de atención, proyecciones de visión o MLP; tampoco se detalla si el adaptador es puramente textual o incluye capas de la torre de visión, pese al sufijo `vision` del nombre del repositorio.

El entrenamiento es SFT sobre `BuboAI/bubo-vlm-sft-v3`. La model card reporta una pérdida de evaluación mínima (`Best Eval Loss`) de 1,1978 en el paso 360 y una evaluación de humo posterior al entrenamiento de 8 de 8 sondas superadas. La mezcla de datos prioriza tool calling con JSON Schema de OpenAI, automatización de Home Assistant con el conjunto `hyb5`, citas de recuperación con el marcador `# KNOWLEDGE`, concisión en modo voz y cobertura bilingüe checo-inglés. No se han publicado datos sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF o DPO.

## Capacidades
- Generación de texto y comprensión de imagen en tareas multimodal (aunque la model card no detalla protocolo de imagen).
- Tool calling y function calling con esquemas JSON de OpenAI.
- Integración con Home Assistant (`hyb5`) para automatización doméstica mediante llamadas a herramientas.
- Citación de fuentes en respuestas de RAG usando el marcador `# KNOWLEDGE`.
- Modo voz: respuestas breves y concisas optimizadas para interacción por voz.
- Razonamiento multi-paso encadenando herramientas.
- Capacidades multilingües limitadas a checo e inglés.
- Ejecución en Apple Silicon, tanto en MLX (GPU) como en la Neural Engine vía CoreML IOSurface.
- Intercambio en caliente del adaptador (`runtime-swappable`) sin recargar el modelo base.

## Casos de uso
- Asistente de hogar conectado: el adaptador está ajustado explícitamente sobre `hyb5` de Home Assistant, de modo que puede emitir llamadas a herramientas de control doméstico (luces, clima, escenas) con esquemas JSON válidos en lugar de texto libre.
- Automatización de RAG con trazabilidad: gracias a la marca `# KNOWLEDGE`, el modelo puede marcar las afirmaciones que provienen de la recuperación, útil para asistentes documentales que exigen citación verificable.
- Asistente por voz local en Mac o iPhone: el modo voz reducido y el empaquetado CoreML sobre IOSurface permiten ejecutar el adaptador sobre la Neural Engine con latencia baja y sin tráfico de red.
- Agentes de escritorio con acceso a herramientas: el soporte de JSON Schema de OpenAI permite conectar el modelo a APIs internas mediante function calling en pipelines de automatización local.
- Atención al cliente en checo e inglés: cubre dos idiomas con fluidez nativa declarada por el autor, adecuado para bots de soporte bilingües en mercados centroeuropeos.
- Prototipado rápido en Apple Silicon: exportar el adaptador a MLX o CoreML permite validar la mejora antes de entrenar pesos completos y sin salir del ecosistema Apple.
- Evaluación de intercambio de adaptadores: su compatibilidad con `LoRAContainer`, `BuboCoreMLRunner` y PEFT permite testear la sustitución en caliente de adaptadores en producción sin reiniciar el servidor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de evaluación (`1,1978` en el paso 360) y una evaluación de humo de 8/8 sondas superadas: métricas internas, no comparables con benchmarks públicos como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada: el adaptador ocupa 96,7 MB en FP16; el pico de memoria lo determina el modelo base `google/gemma-4-E2B-it`, cuyos requisitos exactos no se detallan en la informacion disponible.
- GPU recomendadas: arquitecturas Apple Silicon (chip M1 o superior) con soporte de Metal para MLX y de Neural Engine para CoreML; el resto de GPUs no está cubierto por los runtimes declarados.
- Cabe en hardware consumer: sí, en equipos con Apple Silicon, que es el objetivo explícito del proyecto.
- Opciones de despliegue: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` con `lora_pack` sobre ANE IOSurface y PEFT estándar sobre Hugging Face. No se declara soporte de vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Runtimes | Notas |
|---|---|---|---|---|---|
| BuboAI/gemma4-e2b-vision-lora-cs-v3 | LoRA de 96,7 MB sobre `gemma-4-E2B-it` | No disponible | apache-2.0 | MLX, CoreML ANE, PEFT | Ajuste bilingüe cs/en con tool calling y RAG |
| google/gemma-4-E2B-it | Modelo base multimodal | No disponible | No disponible | Varios (no listados aquí) | Sin el ajuste de dominio |
| Otros adaptadores LoRA para `gemma-4-E2B-it` | LoRA | No disponible | No disponible | PEFT habitual | No se ha identificado ninguno comparable en la informacion disponible |

No se dispone de resultados de benchmarks que permitan comparar rendimiento entre esta alternativa y el modelo base.

## Limitaciones y advertencias
- Advertencia de contenido: la model card original incluye un mensaje de aviso previo a la descripción; conviene revisarlo antes de integrar el adaptador en producción.
- Alcance de idiomas reducido: solo checo e inglés declarados; otros idiomas no están cubiertos por el ajuste.
- Sin benchmarks públicos: no hay evidencia externa de rendimiento comparable a otros modelos; solo métricas internas de pérdida.
- Riesgo de alucinación: el adaptador no incorpora mecanismos de verificación factual más allá del marcador `# KNOWLEDGE`; las citas RAG dependen de la calidad del contexto recuperado.
- Dependencia del modelo base: aunque el adaptador se declara apache-2.0, el uso comercial está condicionado por la licencia del modelo base `google/gemma-4-E2B-it`, que no se declara explícitamente en la informacion disponible.
- Restricciones de hardware: los runtimes validados son MLX y CoreML sobre Apple Silicon; su uso en GPUs NVIDIA, CUDA o en servidores Linux no está certificado.
- Etiquetas "think": la model card no menciona etiquetas de razonamiento, por lo que no se ha podido verificar su comportamiento en modo de pensamiento extendido.
- Repositorio de 0,3 GB: los archivos de configuración y versión comprimida pueden alojar más que el adaptador; conviene revisar el empaquetado antes de un despliegue en producción.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Conjunto de datos de SFT referenciado: `BuboAI/bubo-vlm-sft-v3` (ruta declarada en la model card)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
