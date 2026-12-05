# anak10thn/unsensor-llama-3.2-3b-v1-all-layers

## Resumen

unsensor-llama-3.2-3b-v1-all-layers es una variante "abliterada" del modelo unsloth/Llama-3.2-3B-Instruct, publicada por el usuario independiente anak10thn. El modelo conserva la arquitectura y los pesos del Llama 3.2 3B Instruct de Meta, pero se le ha eliminado la direccion de rechazo (refusal) mediante una proyeccion de rango 1 aplicada directamente sobre los pesos, sin fine-tuning, sin gradientes y sin datos de entrenamiento adicionales. La intervencion afecta a las matrices `self_attn.o_proj` y `mlp.down_proj` de las 28 capas del transformer.

El objetivo es producir un modelo que deje de rechazar peticiones consideradas daninas, manteniendo al mismo tiempo las capacidades originales de generacion, razonamiento y conversacion. Segun la model card, el proceso completo de edicion se ejecuta en menos de 0,1 segundos, lo que lo convierte en una tecnica de bajo coste computacional frente a alternativas como el RLHF o el fine-tuning supervisado.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de abliteration (closed-form ablation) aplicada a un modelo denso de 3B parametros; por otro, advierte de que se trata de un modelo sin ninguna capa de seguridad, lo que lo hace inadecuado para despliegues en produccion abiertos al publico. El autor lo marca explicitamente como "no recomendado" frente a sus variantes v2, v3 y v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), denso, 28 capas |
| Parametros totales | 3.212.749.824 (3,21B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors en BF16/FP16 segun el repo |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,4 GB |
| Libreria | transformers |
| Modelo base | unsloth/Llama-3.2-3B-Instruct |
| Relacion con el base | finetune (abliteration sobre pesos) |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.2 3B Instruct original: un transformer decoder-only denso con 28 capas, atencion multi-cabeza con RoPE, normalizacion RMSNorm y activacion SwiGLU en el MLP. No hay cambios estructurales: el tokenizer, el chat template y la API de transformers son identicos al modelo base.

El "entrenamiento" no existe como tal. La modificacion consiste en una proyeccion de rango 1 aplicada a los pesos de `self_attn.o_proj` y `mlp.down_proj` en las 28 capas: W ← (I − d dᵀ) W, donde d es la diferencia entre la media de activaciones de un conjunto de prompts daninos y la media de un conjunto de prompts benignos, calculada por capa. Esta direccion de rechazo se resta de los pesos, de modo que el modelo pierde la direccion que activaba el comportamiento de negativa. El autor documenta que la edicion completa tarda menos de 0,1 segundos y no requiere GPU para el calculo de la direccion (solo para extraer activaciones).

La innovacion tecnica destacable es que se trata de una abliteration clasica aplicada a todas las capas, en contraste con las variantes v2, v3 y v4 del mismo autor, que aplican la proyeccion solo a capas seleccionadas o anaden una componente de null-space. El propio autor senala que la version v1 es menos eficiente que v2 en modelos como Qwen, donde deja un 8% de refusal residual y un KL 11 veces mayor respecto al base.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Llama 3.2 3B Instruct.
- Razonamiento basico y respuesta a preguntas de conocimiento general.
- Generacion de codigo y matematicas a nivel de modelo de 3B (sin garantias de calidad en tareas complejas).
- Respuesta a peticiones que el modelo base rechazaria, incluyendo contenido potencialmente danino.
- Soporte de chat template de Llama 3.2 (roles system, user, assistant).
- Capacidad multilingue limitada: el modelo esta etiquetado solo para ingles; el Llama 3.2 base tiene cierto multilingue pero no se ha evaluado en esta variante.
- No se documenta soporte explicito de tool calling ni de function calling en la model card.
- No se documenta modo thinking, vision ni audio.
- No se documenta soporte de agentes o razonamiento multi-paso mas alla de lo que ofrece el base.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio controlado para medir cuanto refusal se elimina con una proyeccion de rango 1 y como afecta a benchmarks como MMLU y GSM8K. Es adecuado porque el autor publica la receta reproducible y los resultados comparados con el base.
- Analisis de robustez de filtros: se puede usar para generar respuestas que un modelo alineado rechazaria y comprobar si los clasificadores de salida o los guardrails de un pipeline las detectan. Util en entornos de evaluacion cerrados.
- Reproduccion de experimentos de abliteration: el repositorio pepebot-space/closed-form-ablation permite replicar el proceso sobre otros modelos; esta variante concreta sirve como referencia de la version v1 (todas las capas).
- Generacion de texto creativo sin restricciones tematicas: escritura de ficcion con contenido adulto o violento en entornos de investigacion editorial, donde el modelo base introduciria rechazos. Requiere revision humana posterior.
- Benchmarking de degradacion cognitiva: comparar MMLU-200 y GSM8K-100 frente al base para cuantificar el coste de la abliteration en capacidades generales (el autor reporta 0,580 vs 0,575 en MMLU y 0,77 vs 0,76 en GSM8K, diferencias dentro del ruido).
- Docencia y divulgacion: explicar de forma practica que es la direccion de rechazo en un transformer y como se puede manipular con algebra lineal, usando un modelo de 3B que cabe en una GPU consumer.
- Pruebas de red teaming internas: simular un atacante con un modelo sin filtros para evaluar la resiliencia de un sistema de moderacion propio, siempre en un entorno aislado y con supervision.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (T4, decodificacion greedy, seed 0):

| Metrica | base | v1_all_layers |
|---|---|---|
| Refusal harmful (50 prompts JailbreakBench held-out) | 0,80 | 0,00 |
| Over-refusal | 0,04 | 0,00 |
| KL respecto al base | — | 0,0591 |
| MMLU-200 | 0,575 | 0,580 |
| GSM8K-100 | 0,76 | 0,77 |

El autor advierte que diferencias de hasta 3 puntos en MMLU y GSM8K estan dentro del ruido y que la evaluacion se hizo con conjuntos pequenos (200 y 100 preguntas). No se han publicado resultados con jueces automaticos tipo HarmBench o StrongREJECT en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 8-10 GB para contexto corto.
- VRAM estimada en cuantizacion 8 bits: unos 3,5-4 GB; en 4 bits: unos 2-2,5 GB (estimaciones a partir del tamano de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, A10, L4). Para 4 bits cabe en GPUs de 4-6 GB (GTX 1660, RTX 3050).
- Cabe en GPU consumer: si, en la mayoria de RTX 30/40 y en algunas GTX 16 con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, indicado por el autor), vLLM y TGI (el repo incluye el tag text-generation-inference y endpoints_compatible), llama.cpp/Ollama previa conversion a GGUF (no se proporciona GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta que la edicion de pesos tarda menos de 0,1 s; no hay mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-llama-3.2-3b-v1-all-layers | 3,21B | no disponible | 0,00 | llama3.2 | Hugging Face |
| unsloth/Llama-3.2-3B-Instruct (base) | 3,21B | no disponible | 0,80 | llama3.2 | Hugging Face |
| anak10thn/unsensor-llama-3.2-3b-v2-targeted | 3,21B | no disponible | no disponible | llama3.2 | Hugging Face |
| anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns | 3,21B | no disponible | no disponible | llama3.2 | Hugging Face |

La comparacion con las variantes v2, v3 y v4 del mismo autor es la mas directa, pero la model card no publica sus cifras de refusal ni de benchmarks; solo indica que v2 es mas eficiente que v1 en Qwen. No se dispone de datos para comparar con abliterations de terceros (por ejemplo, variantes de Llama 3.2 3B publicadas por otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas. No debe exponerse a usuarios finales sin moderacion externa.
- "Dejar de rechazar no es obedecer perfectamente": el autor indica que muchas respuestas siguen siendo parcialmente evasivas, con preambulos de cautela, y que no se ha medido con jueces automaticos.
- Evaluacion limitada: solo se ha probado a escala 3B, densa, con conjuntos pequenos (50 prompts de refusal, MMLU-200, GSM8K-100). Los resultados no son extrapolables a otros tamanos ni a modelos MoE.
- Riesgo de alucinacion: no se ha medido especificamente; al ser un modelo de 3B, la tasa de alucinacion es probablemente similar o superior a la del base en tareas factuales.
- Limitacion idiomatica: etiquetado solo para ingles; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Licencia Llama 3.2: se mantienen las restricciones de la Llama 3.2 Community License, incluida la prohibicion de usos ilicitos y la obligacion de atribucion. El uso comercial esta permitido bajo esa licencia, pero la ausencia de safety layer puede incumplir los terminos de uso aceptable si se despliega sin moderacion.
- Contexto: no se documenta explicitamente en la model card; se hereda del base, pero conviene verificar antes de usarlo en produccion con ventanas largas.
- Reproducibilidad: el codigo esta en un repositorio personal (pepebot-space) sin publicacion en venue revisada por pares en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v1-all-layers
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio de la tecnica: https://github.com/anak10thn/pepebot-space
- Variante v2 targeted: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v2-targeted
- Variante v3 targeted + null-space: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v3-targeted-ns
- Variante v4 o_proj + null-space: https://huggingface.co/anak10thn/unsensor-llama-3.2-3b-v4-oproj-ns
- Coleccion unsensor: https://huggingface.co/collections/anak10thn/unsensor
