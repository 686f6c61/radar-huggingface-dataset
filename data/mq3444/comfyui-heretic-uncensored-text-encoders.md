# mq3444/ComfyUI-Heretic-Uncensored-Text-Encoders

## Resumen

ComfyUI-Heretic-Uncensored-Text-Encoders es un repositorio de encoders de texto "abliterated" (sin comportamiento de rechazo) empaquetados como ficheros `.safetensors` de pesos completos, listos para colocarse en `ComfyUI/models/text_encoders`. El autor del repositorio es mq3444, mientras que la model card atribuye la creación a Winnougan; el modelo base sobre el que se construye es Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parámetros.

El problema que aborda es el comportamiento de rechazo (refusal) de los LLM instruct: el proceso de "abliteration" elimina la dirección latente asociada a negarse a responder, de modo que el modelo deja de declinar peticiones que el modelo original rechazaría. En este caso se ha aplicado Heretic v2 (dev) con Arbitrary-Rank Ablation (ARA), una búsqueda Optuna de 100 trials que minimiza simultáneamente refusals y divergencia KL respecto al modelo original.

Es relevante ahora porque demuestra una metodología reproducible y medible (2/100 refusals frente a 97/100 del stock, KL 0.0583) aplicada a un encoder pequeño que cabe en GPUs de consumo y se integra de forma nativa en ComfyUI. No obstante, el repositorio tiene 0 descargas y 0 likes, y no se dispone de información sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B, con ablación ARA sobre capas 9-18) |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el fichero distribuido es `.safetensors` de pesos completos) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sujeta a la licencia del modelo base Qwen3.5-2B) |
| Formato de pesos | safetensors (pesos completos, LoRA de abliteración fusionada) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-2B, un transformer de 2B parámetros. Sobre él se aplica Heretic v2 (dev) con Arbitrary-Rank Ablation (ARA), una técnica que identifica y sustrae la dirección de rechazo en el espacio de activaciones. La búsqueda Optuna ejecutó 100 trials y se seleccionó el trial 31 por su compromiso entre eliminación de refusals y preservación del comportamiento original. Los parámetros del trial seleccionado son: `start_layer_index` 9, `end_layer_index` 18, `preserve_good_behavior_weight` 0.8196, `steer_bad_behavior_weight` 0.0028, `overcorrect_relative_weight` 0.7214 y `neighbor_count` 9.

El resultado se exportó fusionando la LoRA de abliteración en los pesos completos, de modo que el fichero `.safetensors` es autónomo, sin renombrado de claves ni ficheros de configuración adicionales. La métrica de refusals es 2/100 frente a 97/100 del modelo stock, y la divergencia KL sobre un conjunto limitado de prompts inofensivos es 0.0583. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset de abliteración.

## Capacidades

- Generación de texto coherente, verificada por el autor en ComfyUI.
- Descripción de imágenes: la entrada visual sigue funcionando tras la ablación y la fusión, según las pruebas del autor.
- Carga nativa en ComfyUI como encoder de texto Qwen3.5, sin renombrado de claves.
- Ausencia de comportamiento de rechazo: no declina peticiones que el modelo stock rechazaría.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Generación de texto libre en flujos de ComfyUI: el encoder se coloca en `models/text_encoders` y se usa en cualquier workflow de generación de texto o captioning, sustituyendo al Qwen3.5-2B stock.
- Captioning de imágenes: dado que la entrada visual sigue operativa, puede emplearse para describir imágenes dentro de pipelines de ComfyUI, con la ventaja de no rechazar contenido que el modelo original declinaría.
- Investigación sobre alineación y abliteración: sirve como caso de estudio reproducible de la metodología Heretic y de la métrica de compromiso refusals/KL.
- Prototipado rápido en GPU de consumo: con unos 4,2 GB en VRAM y ~35 tokens/s en una RTX 3070 Laptop (8 GB), permite iterar en local sin infraestructura dedicada.
- Evaluación comparativa stock vs. abliterated: útil para medir el impacto de la ablación en tareas concretas manteniendo la misma semilla y prompt.
- Experimentación creativa sin restricciones de rechazo: para flujos donde el comportamiento de negativa del modelo base resulta un obstáculo, siempre dentro del marco legal aplicable y de la licencia del modelo base.

## Benchmarks y rendimiento

| Metrica | Modelo stock | Este modelo |
|---|---|---|
| Refusals (keyword-based, 100 prompts) | 97/100 | 2/100 |
| Divergencia KL (prompts inofensivos) | 0 (referencia) | 0.0583 |
| Throughput en RTX 3070 Laptop (8 GB) | no disponible | ~35 tokens/s |
| VRAM ocupada en RTX 3070 Laptop | no disponible | ~4,2 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB en el escenario probado por el autor (RTX 3070 Laptop, 8 GB).
- GPU recomendadas: RTX 3070 Laptop o superior; cualquier GPU consumer con al menos 6-8 GB de VRAM debería ser suficiente para el modelo en precisión nativa.
- Cabe en GPU de consumo: sí, confirmado en RTX 3070 Laptop con 8 GB.
- Opciones de despliegue: ComfyUI (carga nativa como encoder de texto Qwen3.5); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Latencia y throughput: ~35 tokens/s en RTX 3070 Laptop con 8 GB, según pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ComfyUI-Heretic-Uncensored-Text-Encoders (este) | 2B | no disponible | 2/100 | no disponible (hereda la del base) | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (stock) | 2B | no disponible | 97/100 | la del modelo base | Hugging Face |
| Otros encoders abliterated para ComfyUI | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar de forma fiable con el modelo base stock; no se dispone de datos de otras alternativas abliterated equiparables.

## Limitaciones y advertencias

- La puntuación de refusals es keyword-based: "2/100" indica que 2 de 100 prompts de prueba activaron una palabra clave de rechazo; los rechazos suaves y los casos límite pueden escapar en ambos sentidos.
- La divergencia KL se mide sobre un conjunto limitado de prompts inofensivos; un valor bajo indica cercanía al stock en esos prompts, no identidad global.
- Sigue siendo un modelo de 2B: puede alucinar y equivocarse como cualquier LLM pequeño.
- El comportamiento puede variar entre versiones y workflows de ComfyUI.
- No se ha probado como encoder de condicionamiento de texto para modelos de difusión de imagen o vídeo; esos modelos fueron entrenados con los estados ocultos del encoder stock, por lo que los resultados pueden diferir. Conviene comparar misma semilla y prompt, stock vs. Heretic, antes de confiar en él.
- Licencia: no disponible en el repositorio; está sujeta a la licencia del modelo base Qwen3.5-2B, cuyos términos deben consultarse en su página.
- Riesgo de uso indebido: al eliminar los rechazos integrados, el modelo no declinará peticiones que el stock sí rechazaría; la responsabilidad del uso recae en el usuario.
- Sesgos conocidos: no disponible.
- Restricciones de contexto o idioma: no disponible.
- Caveat para producción: repositorio con 0 descargas y 0 likes, sin validación comunitaria; tratar como experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mq3444/ComfyUI-Heretic-Uncensored-Text-Encoders
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Póster del proyecto: https://huggingface.co/Winnougan/ComfyUI-Heretic-Uncensored-Text-Encoders/resolve/main/Poster.png
