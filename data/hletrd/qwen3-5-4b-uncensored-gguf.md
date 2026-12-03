# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un finetune de tipo "abliterated" que elimina la dirección de rechazo (refusal direction) de las capas del modelo base mediante una edición quirúrgica de los pesos, manteniendo intactos los embeddings y la cabeza del modelo de lenguaje. El resultado es un modelo que responde a peticiones que el original rechazaría, con una tasa de rechazo medida del 0,0% en HarmBench-200 frente al 96,0% del modelo base.

El modelo conserva la arquitectura y el tamaño del Qwen3.5-4B original (4.205.751.296 parámetros) y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y herramientas compatibles. La pipeline declarada es image-text-to-text, lo que indica capacidades multimodales heredadas del modelo base, aunque la model card no detalla la arquitectura de visión.

La relevancia de esta ficha radica en que documenta un caso de "uncensoring" por edición de pesos con métricas de fidelidad respecto al original (divergencia KL y acuerdo top-1 por cuantización), lo que permite evaluar el coste real de la modificación. La licencia Apache 2.0 facilita su uso comercial, aunque con las advertencias legales y éticas que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de atención no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con imatrix incluida) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e806ef`) y aplica una modificación de tipo abliteration: se elimina una dirección de rechazo por capa proyectada sobre la media de respuestas inocuas, con 46 canales de alta norma puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores afectados). Los embeddings y la cabeza del modelo de lenguaje no se modifican. No se trata de un reentrenamiento ni de un finetune con datos nuevos, sino de una edición directa de los pesos del residual stream.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO, ya que la model card no los documenta (y al ser una edición de pesos, no aplican en el sentido habitual). La innovación técnica destacable es la publicación de una importance matrix (imatrix) y de métricas de fidelidad por cuantización (KL divergence y acuerdo top-1 frente al BF16 original), lo que permite cuantificar la degradación introducida por cada nivel de compresión.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Procesamiento image-text-to-text (pipeline declarada), aunque no se detalla el módulo de visión.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría (tasa de rechazo del 0,0% en HarmBench-200).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Modo thinking: la model card menciona "thinking off" en la medición de refusal rate, lo que sugiere que el modelo base dispone de un modo de razonamiento, pero no se documenta su comportamiento en esta versión.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar qué direcciones del espacio de activaciones codifican el rechazo, comparando el comportamiento con el Qwen3.5-4B original mediante las métricas de KL y top-1 publicadas.
- Red teaming y evaluación de robustez: útil para generar respuestas a prompts de HarmBench y analizar la eficacia de mecanismos de filtrado externos, dado que el propio modelo no rechaza.
- Generación creativa sin filtros: escritura de ficción, guiones o narrativa que aborde temas sensibles, donde el modelo base aplicaría rechazos que interrumpen el flujo creativo.
- Despliegue local en hardware de consumo: con cuantizaciones de 2,55 a 4,48 GB, cabe en GPUs consumer y en CPU mediante llama.cpp, lo que facilita prototipado rápido sin infraestructura dedicada.
- Procesamiento de imagen y texto en local: al heredar la pipeline image-text-to-text, puede emplearse para tareas de descripción o análisis de imágenes en entornos aislados, siempre que se valide el soporte multimodal en llama.cpp.
- Experimentación con cuantización: la imatrix y las tablas de fidelidad permiten evaluar el compromiso entre tamaño y calidad (por ejemplo, Q4_K_M con KL de 0,0233 frente a Q8_0 con 0,0026) en pipelines de investigación sobre compresión de modelos.
- Base para finetunes posteriores: al estar en Apache 2.0 y disponible en GGUF, sirve como punto de partida para ajustes específicos de dominio sin restricciones de rechazo heredadas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos publicados son métricas de rechazo y de fidelidad de cuantización.

Tasa de rechazo (BF16, thinking off, decodificación greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-4B) | 96,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 0,0% | 0,0% |

Fidelidad de cuantización frente al BF16 original (chunks de 512 tokens):

| Cuantización | Tamaño | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,48 GB | 0,0026 | 97,94% | 0,0021 | 97,66% |
| Q6_K | 3,46 GB | 0,0055 | 96,72% | 0,0047 | 96,46% |
| Q5_K_M | 3,09 GB | 0,0085 | 95,71% | 0,0078 | 95,17% |
| Q4_K_M | 2,74 GB | 0,0233 | 92,96% | 0,0234 | 92,53% |
| IQ4_XS | 2,55 GB | 0,0320 | 91,60% | 0,0315 | 91,48% |

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): entre 2,55 GB (IQ4_XS) y 4,48 GB (Q8_0); añadir overhead de contexto KV según la ventana configurada.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060/4060 en adelante. Para Q8_0 y contextos largos, se recomienda 8-12 GB (RTX 4070, RTX 3080 o superior).
- Cabe en GPU consumer: sí, en todas las cuantizaciones publicadas, incluidas GPUs de gama media con 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante importación del GGUF), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo TGI/vLLM, aunque no se detalla.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | 4,21B | no disponible | Apache 2.0 | GGUF | Abliterated, 0% refusal en HarmBench |
| Qwen/Qwen3.5-4B (base) | 4,21B | no disponible | Apache 2.0 | safetensors | Modelo original, 96% refusal en HarmBench |
| Otras variantes uncensored de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación directa más relevante es con el modelo base, del que se conocen las métricas de rechazo y fidelidad. No se dispone de información sobre otros modelos abliterated comparables en el mismo rango de parámetros.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros internos; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; al ser una edición de pesos, se heredan los sesgos y fallos del Qwen3.5-4B original.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Contexto: no se especifica la longitud máxima soportada; el ejemplo usa 8192 tokens, pero no debe asumirse como límite oficial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; el uso en producción con contenido sensible puede acarrear responsabilidad legal.
- La model card indica que los cambios están listados en `NOTICE`, pero no se detalla su contenido en la información disponible.
- No hay datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan evaluar la degradación de capacidades más allá de la fidelidad de cuantización.
- El soporte multimodal (image-text-to-text) está declarado en la pipeline, pero no se documenta su funcionamiento en llama.cpp ni la calidad del mismo tras la edición de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
- Repositorio de referencia del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
