# aitf-komdigi/KomdigiPNP-judol-multitask-4b

## Resumen

KomdigiPNP-judol-multitask-4b es un modelo de lenguaje especializado en tareas de moderacion de contenido en indonesio, concretamente en la clasificacion de comentarios relacionados con apuestas online ("judi online", de ahi "judol") y en la extraccion de entidades de esos comentarios. Lo desarrolla el usuario aitf-komdigi y se construye mediante supervised fine-tuning (SFT) con QLoRA de 4 bits sobre Qwen/Qwen3-4B-Base, un transformer denso de 4.022.468.096 parametros.

El modelo resuelve dos tareas concretas: una clasificacion binaria (JUDOL vs. BUKAN_JUDOL) con campo de razonamiento y puntuacion de confianza, y una extraccion de entidades en cuatro listas (remarks_raw, remarks_clean, keywords_raw, keywords_clean). Su relevancia actual radica en que ofrece un pipeline de moderacion automatizada en un idioma con poca cobertura de modelos especializados, empaquetado tanto en safetensors FP16 para vLLM como en un GGUF Q4_K_M para runtimes locales.

El contexto maximo recomendado en la propia documentacion de inferencia es de 2048 tokens, y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), fine-tuning sobre Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (max-model-len recomendado en la documentacion) |
| Tipos de cuantizacion | FP16 (branch main) y Q4_K_M GGUF (branch gguf) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (main), GGUF (branch gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de aproximadamente 4B parametros, y se somete a supervised fine-tuning con QLoRA de 4 bits sobre un dataset combinado denominado "v12" (run fuente `20261213_043941`). Los pesos resultantes se fusionan (merge) y se publican en FP16 para su uso con vLLM. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de la tarea: el modelo se entrena para emitir JSON estructurado por tarea (clasificacion o extraccion) guiado por system prompts especificos cargados desde `system_prompts.json`. La documentacion advierte explicitamente de que el checkpoint no termina de forma fiable por si mismo tras el JSON, por lo que se recomienda usar structured outputs de vLLM o modo JSON restringido en GGUF, en lugar de depender de la etiqueta EOS `<|im_end|>`.

## Capacidades

- Clasificacion binaria de comentarios en indonesio en las categorias JUDOL y BUKAN_JUDOL, con campos `reasoning` y `confidence_score` (entero 0-100).
- Extraccion de entidades de comentarios: listas `remarks_raw`, `remarks_clean`, `keywords_raw` y `keywords_clean`, con validacion de que las cadenas "raw" son subcadenas literales del comentario original.
- Generacion de texto en indonesio orientada a tareas de extraccion de informacion.
- Soporte de structured outputs / JSON schema en vLLM y modo constrained JSON en runtimes GGUF.
- Uso multi-turno conversacional segun los tags del repositorio, aunque el entrenamiento documentado se centra en tareas de una sola pasada.
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido (thinking) mas alla del campo `reasoning` de la tarea de clasificacion.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo clasifica comentarios con cabecera `[Platform: <platform>]` y devuelve la etiqueta JUDOL o BUKAN_JUDOL con una puntuacion de confianza; puede integrarse en un pipeline que revise comentarios de Instagram, TikTok u otras plataformas en indonesio.
- Flujo combinado de clasificacion y extraccion: solo cuando la clasificacion devuelve JUDOL se invoca la tarea EXTRACTION sobre el comentario crudo, obteniendo las entidades relevantes para revision humana o para alimentar un sistema de tickets.
- Enriquecimiento de datasets de moderacion: la extraccion de `keywords_clean` y `remarks_clean` permite poblar bases de datos de patrones de spam de apuestas para entrenar o ajustar otros clasificadores.
- Despliegue en servidor con vLLM: el checkpoint FP16 en la branch main esta pensado para `vllm serve` con `--dtype half --max-model-len 2048`, adecuado para entornos con GPU de datacenter que necesiten baja latencia y structured outputs.
- Despliegue local o en edge con GGUF: la variante Q4_K_M permite ejecutar el modelo en runtimes GGUF (llama.cpp y compatibles) con modo JSON restringido, util para prototipado o entornos sin GPU de gran capacidad.
- Analisis de confianza en revision humana: el campo `confidence_score` permite priorizar manualmente los comentarios con puntuaciones bajas, aunque la documentacion advierte de que no es una probabilidad calibrada.
- Investigacion en PLN indonesio: el modelo sirve como punto de partida para estudiar extraccion de entidades y clasificacion de spam en un idioma con recursos limitados, con una licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

Los resultados publicados provienen de un retest sobre 1.666 comentarios de clasificacion y 977 de extraccion, con generacion detenida tras un objeto JSON completo. La documentacion aclara que no son resultados de reevaluacion de los pesos FP16 ni GGUF, y que las diferencias entre runs no deben leerse como comparaciones con decodificacion identica.

| Metrica de test | Score |
|---|---:|
| Macro F1 clasificacion | 99,88% |
| F1 JUDOL | 99,88% |
| F1 BUKAN_JUDOL | 99,88% |
| F1 confidence >= 85 | 96,14% |
| Strict F1 keywords_clean | 95,36% |
| Strict F1 remarks_clean | 76,33% |
| Coincidencia completa de extraccion | 65,30% |
| EOS nativo | No medido en el retest |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: alrededor de 8-9 GB solo para pesos, mas overhead de contexto y KV cache (con max-model-len 2048 el consumo adicional es moderado); en la practica se recomienda una GPU de 16 GB o mas para vLLM con margen.
- VRAM estimada para GGUF Q4_K_M: aproximadamente 2,5-3 GB para pesos, lo que permite ejecucion en GPU consumer de 4-8 GB o incluso en CPU con llama.cpp.
- GPU recomendadas para produccion con vLLM: A100, H100, L40S o similares; tambien funciona en RTX 4090 (24 GB) con holgura.
- GPU consumer: cabe en RTX 4090, RTX 3090 y, en cuantizacion Q4_K_M, en GPUs de 6-8 GB como RTX 3060 o RTX 4060.
- Opciones de despliegue: vLLM (recomendado por el autor con structured outputs), llama.cpp y runtimes compatibles con GGUF (Ollama, LM Studio, etc.), y text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KomdigiPNP-judol-multitask-4b | 4B | 2048 (recomendado) | Clasificacion y extraccion en indonesio | Apache 2.0 | Hugging Face (FP16 y GGUF) |
| Qwen/Qwen3-4B-Base | 4B | No disponible en la informacion | Modelo base generalista multilingue | Apache 2.0 | Hugging Face |
| KomdigiPNP-judol-multitask-4b-eos | No disponible | No disponible | Checkpoint distinto del mismo autor, no es solo otro formato | No disponible | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks comparativos con otros modelos especializados en moderacion de apuestas en indonesio en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no termina de forma fiable tras el JSON: hay que usar structured outputs en vLLM o modo JSON restringido en GGUF y no confiar en la etiqueta EOS `<|im_end|>`.
- El campo `confidence_score` no es una probabilidad calibrada; la documentacion recomienda no usar el modelo como unica base para decisiones de moderacion.
- Las metricas de extraccion son inferiores a las de clasificacion (coincidencia completa del 65,30% y strict F1 de remarks_clean del 76,33%), por lo que la extraccion requiere validacion adicional.
- El modelo esta entrenado unicamente en indonesio; no se garantiza un comportamiento correcto en otros idiomas.
- La longitud de contexto recomendada es de 2048 tokens, lo que limita comentarios muy largos o conversaciones multi-turno extensas.
- El dataset de entrenamiento, las predicciones por comentario y los logs de training no se publican, lo que dificulta la reproducibilidad y la auditoria de sesgos.
- Las metricas publicadas provienen de un retest con decodificacion especifica y no de los pesos FP16 o GGUF distribuidos, por lo que el rendimiento real en produccion puede diferir.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo upstream Qwen3-4B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b
- Branch GGUF: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b/tree/gguf
- Variante eos del mismo autor: https://huggingface.co/aitf-komdigi/KomdigiPNP-judol-multitask-4b-eos
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Documentacion de structured outputs de vLLM: https://docs.vllm.ai/en/stable/features/structured_outputs/
