# BlackCat1337/lucid-qwen35-9b

## Resumen

LucidQwen-9B es un ajuste fino (post-entrenamiento) del modelo multimodal Qwen3.5-9B de Alibaba, desarrollado por el usuario BlackCat1337 (equipo liderado por @B143KC47) para la competición White Circle Halo en su modalidad `ft-hf`. El objetivo concreto del ajuste es mejorar el anclaje espacial 3D en entornos reales y la capacidad de abstención epistémica cuando existe oclusión física, es decir, que el modelo reconozca cuándo no puede determinar la posición de un objeto porque está tapado, en lugar de alucinar una respuesta.

El modelo parte de la arquitectura híbrida de Qwen3.5-9B, que combina atención clásica con módulos GatedDeltaNet, y conserva intacto el codificador visual: los 333 tensores de visión y proyector se verificaron bit a bit idénticos al modelo base. El entrenamiento se limita a un LoRA sobre el modelo de lenguaje (r=32, alpha=64) fusionado mediante PEFT con interpolación WiSE-FT a lambda=1.00.

Con 9.653 millones de parámetros y pesos en bf16 (19,3 GB de repositorio), se distribuye bajo licencia Apache-2.0, la misma que el modelo base. Es relevante para quienes trabajan en robótica, percepción visual y razonamiento espacial, porque demuestra una mejora medible en benchmarks de oclusión sin degradar las capacidades generales del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención clásica + GatedDeltaNet) con codificador visual congelado; base Qwen3.5-9B |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, sin symlinks) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura híbrida de Qwen3.5-9B: capas de atención estándar combinadas con módulos GatedDeltaNet (atención lineal con estado recurrente), más un codificador visual y un proyector multimodal. El ajuste no toca ni la visión ni el proyector: los 333 tensores de `model.visual.*` y `mtp.*` se verificaron idénticos bit a bit al checkpoint base `Qwen/Qwen3.5-9B@c20223623576` (SHA-256 67a46fe469185f41cc313544233992dc2c18fb5bd3c6a8abbab08d70f8cb2770).

El entrenamiento consistió en un LoRA exclusivamente sobre el modelo de lenguaje, con `r=32`, `alpha=64`, `lr=2.0e-5`, una época, `seed=43` y `report_to=none`. Los módulos objetivo se seleccionaron por regex estricta sobre las proyecciones de atención (`q/k/v/o_proj`) y los módulos GatedDeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), sumando 104 módulos y 208 tensores LoRA, sin tocar las MLP para evitar memorización. La fusión se hizo con PEFT en streaming y una interpolación WiSE-FT a lambda=1.00 anclada al peso original W_0.

Los datos de entrenamiento provienen del dataset público `BlackCat1337/gemma-trace-v5-train` (revisión 2e6e74e4, 6094 filas), con licencias permisivas verificadas (Apache-2.0, CC-BY-4.0, CC0-1.0, MIT) y sin violaciones del firewall de splits ni duplicados. La selección del lambda se hizo únicamente sobre validación abierta (T-LESS-180 + General-Check-150), sin tocar los splits de test sellados. Se usó una plantilla de mensaje de asistente `<|im_start|>assistant\n`, `pad_token` `<|endoftext|>` y `eos_token` `<|im_end|>`, con `max_image_pixels=589824`.

## Capacidades

- Generación de texto y razonamiento multimodal sobre pares imagen-texto (pipeline `image-text-to-text`).
- Anclaje espacial 3D: localización de objetos en escenas reales, con mejora medida de +5,50 pp en precisión macro de escena T2/T3 sobre T-LESS.
- Abstención bajo oclusión: el modelo reconoce cuándo un objeto está tapado y evita responder con una posición inventada (reducción de alucinación de oclusión de 100% a 77,42% en la métrica U+).
- Razonamiento espacial en interiores y escenas de robótica (evaluado en RoboSpatial-Home y ERQA, según la documentación de la competición).
- Capacidades generales de visión-lenguaje preservadas: 116/150 en General-Check-150 frente a 111/150 del base.
- Conversacional multi-turno (tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Robótica de manipulación con oclusión: el modelo puede estimar la posición de objetos parcialmente tapados en un entorno de picking y, cuando la evidencia visual no basta, abstenerse en lugar de dar una coordenada errónea; es adecuado porque su entrenamiento se centró precisamente en reducir la alucinación de oclusión (U+ de 100% a 77,42%).
- Verificación de inventario en estanterías: dado un par imagen-texto, el modelo localiza productos y señala cuáles están ocultos tras otros; la mejora de +5,50 pp en T-LESS T2/T3 lo hace útil para conteo en almacenes.
- Asistencia a operarios en realidad aumentada: integrado en un pipeline de captura de cámara, responde a preguntas del tipo "¿dónde está la pieza X?" y admite "no visible" como respuesta válida, lo que evita instrucciones incorrectas.
- Control de calidad en líneas de montaje: el modelo puede inspeccionar imágenes de piezas y determinar si un componente está presente, ausente o tapado por otro, con abstención explícita en el tercer caso.
- Evaluación de modelos de percepción: sirve como referencia de comparación para medir cuánto alucina un VLM bajo oclusión, usando sus métricas U+ y F+ como línea base reproducible.
- Investigación en razonamiento espacial: el checkpoint permite reproducir los experimentos de la competición White Circle Halo (T-LESS, YCB-V, RoboSpatial-Home, ERQA, OCID) sin necesidad de reentrenar, ya que los pesos bf16 son autónomos.
- Generación de descripciones de escena con incertidumbre calibrada: en aplicaciones de accesibilidad o documentación técnica, el modelo puede describir una imagen e indicar qué partes no son visibles, en lugar de rellenar huecos.

## Benchmarks y rendimiento

Datos de validación abierta publicados en la model card (T-LESS-180 + General-Check-150), comparando el modelo base con el ajuste final a lambda=1.00:

| Metrica | Base (Qwen3.5-9B) | LucidQwen-9B (λ=1.00) | Delta |
|---|---:|---:|---:|
| T-LESS T2/T3 Scene-Macro Accuracy | 55,98% | 61,49% | +5,50 pp |
| T-LESS Occlusion Hallucination (U+ ↓) | 100,00% | 77,42% | -22,58 pp |
| T-LESS False Abstention (F+ ↓) | 0,00% | 0,00% | +0,00 pp |
| General-Check-150 (5 ejes) | 111/150 | 116/150 | +5 items |

La model card indica que los resultados completos de 3 semillas sobre los 7 benchmarks (incluidos YCB-V, cf_synth, ERQA, RoboSpatial-Home y OCID sellados) se reportan en `competition/SUBMISSION.md` y `competition/submission.yaml` de la rama `ft-hf-qwen`, pero esos datos no están incluidos en la información disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar de texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 19-20 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda un mínimo de 24 GB para contexto corto.
- En cuantización de 8 bits: aproximadamente 10-11 GB de pesos; en 4 bits: aproximadamente 5-6 GB, aunque no se documentan variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para bf16 con contexto largo; RTX 4090 (24 GB) puede ejecutar bf16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto moderado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), compatible con endpoints de Hugging Face; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidQwen-9B | 9,65 B | No disponible | VLM con anclaje espacial y abstención bajo oclusión | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen3.5-9B (base) | ~9,65 B | No disponible | VLM generalista | Apache-2.0 | Hugging Face (modelo oficial) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible solo permite comparar de forma fiable con el modelo base, del que LucidQwen-9B mejora en T-LESS (+5,50 pp) y General-Check-150 (+5 items) a costa de mantener la misma licencia y tamaño. No se dispone de datos de otros modelos comparables de la misma categoría en la documentación consultada.

## Limitaciones y advertencias

- El ajuste se limita al modelo de lenguaje: la percepción visual es exactamente la del Qwen3.5-9B original, por lo que los errores del codificador visual no se corrigen.
- La tasa de alucinación de oclusión sigue siendo del 77,42% en T-LESS: el modelo mejora pero dista mucho de ser fiable para decisiones críticas de seguridad sin verificación humana.
- La abstención falsa (F+) es del 0,00%, lo que sugiere que el modelo no está sobre-absteniendo en la validación abierta, pero este dato no se ha confirmado en los splits sellados según la información disponible.
- El lambda=1.00 de WiSE-FT equivale prácticamente a usar los pesos fusionados sin interpolación con el base; no se ha explorado el compromiso entre capacidades generales y especialización.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe más allá del que herede del base.
- No se han publicado resultados en benchmarks estándar de texto (MMLU, HumanEval, GSM8K), por lo que no se puede evaluar la degradación en capacidades generales de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo se publicó en el contexto de una competición y su mantenimiento futuro no está garantizado.
- El contexto máximo no está documentado; no se debe asumir el del modelo base sin verificarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlackCat1337/lucid-qwen35-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/BlackCat1337/gemma-trace-v5-train
- Repositorio de la competición: https://github.com/whitecircle/halo
- Documentación de la sumisión (rama `ft-hf-qwen`): `competition/SUBMISSION.md` y `competition/submission.yaml` en el repositorio de la competición (no se proporciona URL directa en la información disponible).
