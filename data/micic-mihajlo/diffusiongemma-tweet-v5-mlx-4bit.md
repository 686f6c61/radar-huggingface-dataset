# micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit

## Resumen

`micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit` es una compilacion cuantizada en formato MLX de 4 bits (precision mixta) del modelo `micic-mihajlo/diffusiongemma-tweet-v5-lora`, que a su vez es un ajuste fino LoRA en tres etapas con Block-Diffusion y Adversarial ReST sobre el modelo base `google/diffusiongemma-26B-A4B-it`. El autor es micic-mihajlo y el proposito declarado es la generacion de publicaciones para X/Twitter con un tono humano, directo y libre de lo que el autor denomina "AI slop" (texto generico y artificial).

El modelo base es un transformer de difusion por bloques con arquitectura MoE (Mixture of Experts): 25.823.781.228 parametros totales segun los pesos en safetensors, con 128 expertos dispersos que concentran aproximadamente el 90% de los parametros. El ajuste fino especializa el modelo en una tarea muy concreta: convertir una nota breve ("spark") en un post de X con ritmo natural, sin inventar datos, handles ni cifras.

La relevancia actual reside en dos factores. Primero, demuestra un flujo de trabajo completo de cuantizacion mixta para Apple Silicon: 8 bits en atencion, MLP densa, embeddings y routers MoE, y 4 bits en los expertos, logrando un peso total de 16,55 GB repartido en 4 shards, lo que permite ejecutarlo en Macs de la serie M con memoria unificada de 17 GB o superior. Segundo, emplea decodificacion por difusion por bloques con un lienzo completo de 256 tokens y un sampler "entropy-bound", una alternativa a la generacion autorregresiva clasica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion por bloques (block-diffusion) con MoE |
| Parametros totales | 25.823.781.228 |
| Parametros activos | no disponible (MoE con 128 expertos dispersos; el sufijo A4B del modelo base sugiere ~4B activos, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (lienzo de difusion de 256 tokens mencionado en la model card) |
| Tipos de cuantizacion | MLX precision mixta: 8 bits (group_size=64) en atencion, MLP densa, embeddings y routers MoE; 4 bits (group_size=64) en los 128 expertos MoE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (MLX), 4 shards, 16,55 GB en total; repo de 32,5 GB |

## Arquitectura y entrenamiento

El modelo base `google/diffusiongemma-26B-A4B-it` es un transformer de difusion por bloques con capas MoE: 128 expertos dispersos que representan aproximadamente el 90% de los parametros. La generacion no es autorregresiva token a token, sino que emplea un lienzo completo de 256 tokens con un sampler "entropy-bound" y un maximo de 48 pasos de denoising. El ajuste fino se aplico en tres etapas mediante LoRA y Adversarial ReST, y posteriormente se fusionaron los pesos.

La cuantizacion MLX usa un `quant_predicate` especifico de DiffusionGemma: mantiene en 8 bits las proyecciones de atencion, la MLP densa compartida, los embeddings y los routers MoE (236 capas), y baja a 4 bits los 128 expertos. Para la fusion de pesos atados (tied weights) el autor realizo una ablacion empirica con 71 prompts sobre un conjunto de evaluacion no visto (`eval_clean.jsonl`), comparando las variantes `decoder_only`, `sum` y `weighted_half_enc`; selecciono `sum` porque los deltas LoRA de encoder y decoder eran casi ortogonales (coseno aproximado de +0,0024).

## Capacidades

- Generacion de texto conversacional orientada a publicaciones de X/Twitter a partir de una nota breve o "spark".
- Entrada multimodal imagen-texto segun el pipeline declarado (`image-text-to-text`), aunque la model card no detalla el uso de vision en esta especializacion.
- Generacion por difusion por bloques con lienzo completo de 256 tokens y sampler entropy-bound.
- Control de estilo: el system prompt por defecto impone tono directo, ritmo variado, ausencia de jerga de marketing y fidelidad a los hechos de la nota.
- Capacidad de desactivar el modo de razonamiento (`enable_thinking: false` en el payload del servidor).
- Servidor local compatible con la API de OpenAI mediante `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Generacion de posts para X/Twitter: el modelo convierte una nota breve en un post de longitud controlada (media de 160,9 caracteres en la ablacion) con tono humano, evitando estructuras antiteticas y cliches. Es su proposito principal y el unico documentado de forma explicita.
- Prototipado local en Apple Silicon: sirve para experimentar con modelos de difusion MoE de ~26B parametros en un Mac con 17 GB de memoria unificada, sin GPU dedicada, usando `mlx-vlm >= 0.6.3`.
- Investigacion sobre decodificacion por difusion: permite comparar generacion por bloques frente a autorregresiva en tareas de texto corto, ajustando pasos de denoising y sampler.
- Evaluacion de tecnicas de cuantizacion mixta: el modelo documenta el reparto 8/4 bits por tipo de capa, lo que lo hace util como referencia para estudiar el impacto de la cuantizacion selectiva en calidad.
- Integracion en herramientas de redaccion asistida: mediante el servidor compatible con OpenAI se puede conectar a editores o clientes que ya hablen ese protocolo.
- Filtrado y reescritura de borradores: dado un texto semilla, el modelo puede reformularlo con el estilo aprendido, util en flujos de curacion de contenido.
- Experimentacion con fusion de pesos LoRA: la ablacion publicada sobre pesos atados sirve de plantilla metodologica para otros ajustes finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada es la ablacion interna de fusion de pesos sobre 71 prompts de `eval_clean.jsonl`:

| Variante | `p_human` medio | Gate v6 limpio | Limpio y `p_human >= 0.55` | Sin antithesis | Sin taboo | Fundado en hechos | Caracteres medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| LoRA PEFT sin fusionar (ref.) | 0,5898 | 85,9% | 50,7% | 98,6% | 100,0% | 95,8% | 142,6 |
| `decoder_only` | 0,3267 | 97,2% | 12,7% | 100,0% | 100,0% | 100,0% | 130,9 |
| `sum` (seleccionada) | 0,6604 | 81,7% | 56,3% | 98,6% | 100,0% | 97,2% | 160,9 |
| `weighted_half_enc` | 0,5249 | 85,9% | 38,0% | 100,0% | 98,6% | 95,8% | 136,1 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 16,55 GB de pesos en 4 shards; en la practica la model card indica que encaja en 17 GB de memoria unificada.
- Plataforma objetivo: Apple Silicon (Macs de la serie M), con `mlx-vlm >= 0.6.3`. No esta pensado para CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato MLX; requeriria otra compilacion.
- Cabe en GPU de consumo: si, en Macs con 17 GB o mas de memoria unificada (por ejemplo M4 Pro segun el ejemplo de la model card); no se especifican otros modelos.
- Opciones de despliegue: CLI `python -m mlx_vlm.generate`, servidor local `mlx_vlm.server` compatible con la API de OpenAI y API de Python `mlx_vlm`.
- Latencia y throughput: no disponibles. La generacion emplea hasta 48 pasos de denoising sobre un lienzo de 256 tokens, lo que condiciona el coste por peticion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit` | 25,8B totales (MoE) | no disponible (lienzo de 256 tokens) | apache-2.0 | safetensors MLX 4/8 bits | Especializado en posts de X; solo Apple Silicon |
| `google/diffusiongemma-26B-A4B-it` (base) | ~26B totales (MoE A4B) | no disponible | Gemma 4 (apache-2.0 segun tags) | safetensors | Modelo generalista de difusion por bloques; sin especializar |
| `micic-mihajlo/diffusiongemma-tweet-v5-lora` (origen) | ~26B totales (MoE) | no disponible | apache-2.0 | LoRA PEFT | Mismo ajuste sin cuantizar; requiere el base |

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta disenado para escribir posts de X; su uso como modelo generalista de texto, codigo o matematicas no esta validado y probablemente degradado.
- Riesgo de alucinacion: aunque el prompt del sistema prohibe inventar hechos, cifras, URLs y handles, no hay garantia tecnica; la metrica de "fundado en hechos" en la ablacion es del 97,2%, no del 100%.
- Idiomas: no se declaran idiomas soportados; el ajuste fino se realizo presumiblemente en ingles, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero enlaza a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso comercial del modelo base antes de desplegarlo en produccion.
- Dependencia de plataforma: el formato es MLX, exclusivo de Apple Silicon; no se puede ejecutar en CUDA ni en CPU convencional sin reconvertir.
- Requiere parametros de generacion especificos (`diffusion_full_canvas: true`, `diffusion_sampler: entropy-bound`, `max_denoising_steps: 48`, `temperature: 1.0`); omitirlos puede provocar doble escalado de temperatura o resultados degradados.
- El modelo es una compilacion cuantizada: la cuantizacion a 4 bits en los expertos introduce perdida de precision respecto al LoRA original, aunque el autor la mitiga manteniendo 8 bits en atencion y routers.
- Popularidad y validacion limitadas: 67 descargas y 2 likes en el momento de la consulta; no hay evaluacion externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-mlx-4bit
- LoRA de origen: https://huggingface.co/micic-mihajlo/diffusiongemma-tweet-v5-lora
- Modelo base: https://huggingface.co/google/diffusiongemma-26B-A4B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
