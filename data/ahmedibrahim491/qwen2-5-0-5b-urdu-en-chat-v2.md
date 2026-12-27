# AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2

## Resumen
`AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2` es un modelo de generacion de texto bilingue urdu-ingles de 0,5 mil millones de parametros, derivado de `Qwen/Qwen2.5-0.5B` mediante un pipeline de preentrenamiento continuado (CPT) en urdu seguido de fine-tuning supervisado (SFT) con plantilla ChatML. Lo desarrolla el usuario AhmedIbrahim491 como proyecto de asignatura universitaria, con el objetivo de disponer de un LLM compacto capaz de conversar en urdu e ingles sin perder el rendimiento base en ingles.

El modelo aborda un nicho con escasa oferta de modelos abiertos pequenos y especificamente entrenados para urdu. Su relevancia reside en que el CPT se hace sobre un corpus limpio de urdu (FineWeb-2 `urd_Arab`, Wikipedia en urdu y un corpus propio de la asignatura) combinado con un buffer de reproduccion en ingles (FineWeb-Edu y Wikipedia) para mitigar el olvido catastrofico. La salida es un checkpoint en formato `safetensors` con 494.032.768 parametros, licencia Apache 2.0, y se publica bajo el ID anteriormente citado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base Qwen/Qwen2.5-0.5B) con RoPE y atencion de causa completa; post-entrenamiento con CPT + SFT |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B; la model card no especifica el valor exacto) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors; no se documentan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | ur (urdu), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only denso de 0,5B parametros con pesos inicializados desde `Qwen/Qwen2.5-0.5B`. Sobre esa base se aplica un pipeline en dos fases. La primera es un preentrenamiento continuado (CPT) sobre texto en urdu limpio y deduplicado (corpus propio de la asignatura, `HuggingFaceFW/fineweb-2` en la variante `urd_Arab` y Wikipedia en urdu) mezclado con un buffer de reproduccion en ingles extraido de `HuggingFaceFW/fineweb-edu` y Wikipedia para reducir el olvido catastrofico. La segunda es un SFT con plantilla ChatML sobre una mezcla de instrucciones bilingues (entre otros `large-traversaal/urdu-instruct`, `CohereLabs/aya_dataset` y `yahma/alpaca-cleaned`), con calculo de perdida solo en los turnos del asistente (assistant-only loss).

La model card indica que para el SFT se empleo LoRA con `modules_to_save=[embed_tokens, lm_head]`, es decir, se ajustaron los embeddings y la cabeza de salida junto con los modulos LoRA y ademas se corrigio el token de fin de secuencia (EOS-fixed). No se documenta el numero de tokens consumidos en CPT ni el hiperparametraje de entrenamiento (tasa de aprendizaje, pasos, tamano de lote). No se menciona RLHF, DPO ni otro algoritmos de alineacion posteriores al SFT.

## Capacidades
- Generacion de texto conversacional bilingue urdu-ingles con plantilla ChatML.
- Mantenimiento del idioma de entrada: el prompt de sistema del ejemplo indica responder en el idioma de la solicitud salvo peticion expresa de traduccion.
- Capacidad basica de QA factual e instrucciones simples en ambos idiomas (limitada por el tamano del modelo).
- Generacion de codigo elemental y matematicas basicas (heredadas del base model, sin reforzamiento especifico documentado).
- No se documenta soporte de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No se documentan modos thinking, vision, audio ni otras modalidades.

## Casos de uso
- Prototipo de asistente conversacional en urdu para chatbot educativo o de atencion al usuario: el modelo puede gestionar turnos breves en urdu e ingles gracias a la plantilla ChatML y al ajuste bilingue, siendo adecuado en entornos con recursos GPU muy reducidos.
- Traduccion asistida urdu-ingles de frases cortas: util como base para pipelines de traduccion en aplicaciones de bajo coste, aunque con calidad limitada y necesidad de revision humana.
- Deteccion y clasificacion de intenciones en mensajes en urdu: el modelo puede etiquetar consultas cortas de usuarios para enrutarlas a otros sistemas.
- Generacion de respuestas en aplicaciones de soporte en areas geograficas donde el urdu es dominante, con peticiones acotadas y verificacion posterior.
- Fine-tuning ligero posterior (LoRA) para dominios especificos en urdu (por ejemplo, atencion al cliente de un sector concreto) partiendo de este checkpoint, ya que el usuario ha validado que el ajuste con `modules_to_save` embeddings/lm_head funciona.
- Experimentacion academica y benchmarks de CPT bilingue: util como punto de partida para comparar estrategias de preentrenamiento continuado en lenguas de bajo recurso.
- Ejecucion en entornos con restricciones de memoria (edge, portatiles sin GPU dedicada, CPU): su tamano reduce el coste operativo frente a modelos mayores, a costa de mayor tasa de errores factuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,0-1,5 GB para los pesos, mas overhead de activaciones y cache KV; con contexto corto suele caber en ~2-3 GB de VRAM.
- VRAM estimada en cuantizacion 8 bits: alrededor de 0,6-1,0 GB; en 4 bits: alrededor de 0,4-0,7 GB (siempre que el usuario aplique una cuantizacion propia, no documentada en la model card).
- GPU recomendadas: cualquier GPU consumer con >=4 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060, RTX 4090 como caso sobrado) y tambien aceleradores tipo T4/L4 en cloud.
- Cabe en CPU: si, mediante `llama.cpp` o `transformers` con `device_map="cpu"` aunque el rendimiento sera mucho menor.
- Opciones de despliegue: `transformers` (documentado en la model card), `vLLM` u otras librerias compatibles con modelos Qwen2, `text-generation-inference` (tag presente en el repo) y endoints compatibles. `llama.cpp`, Ollama o GGUF no estan documentados por el autor y requeririan conversion manual del checkpoint.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2 | 494 M | no disponible | Bilingue urdu-ingles, CPT + SFT | Apache 2.0 | Publicado en Hub, 0 descargas, 0 likes |
| Qwen/Qwen2.5-0.5B (base) | 494 M | no disponible en esta ficha (base Qwen2.5) | Modelo generalista multilingue | Apache 2.0 | Muy usado en la comunidad; base del modelo actual |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible en esta ficha | Chat generalista | Apache 2.0 | Muy usado en la comunidad |
| Modelos bilingues urdu comparables (por ejemplo, adaptaciones de Qwen2.5-0.5B a urdu en el Hub) | 494 M o similar | no disponible | Fine-tuning especifico para urdu | Habitualmente Apache 2.0 | No disponibles datos concretos para esta comparativa |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al derivar de Qwen2.5-0.5B y entrenar con mezcla de urdu e ingles, hereda los sesgos del corpus base, no evaluados en esta model card.
- Riesgo de alucinacion: alto segun el propio autor, especialmente en urdu, por el tamano reducido (0,5B) y la ausencia de alineacion RLHF/DPO.
- No esta sometido a safety tuning; no incorpora guardarrailes de contenido y puede producir respuestas inapropiadas.
- La tokenizacion de Qwen consume aproximadamente 3 tokens por palabra en urdu frente a ~1,1 en ingles, lo que reduce de facto la ventana de contexto util en urdu.
- La model card no documenta la ventana de contexto oficial; los desarrolladores deben comprobar la configuracion del checkpoint antes de asumirla.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la atribucion y condiciones de la licencia base de Qwen2.5 antes de distribuirlo en productos.
- Bilingue limitado a urdu e ingles; el rendimiento en otros idiomas no esta evaluado.
- Se trata de un proyecto academico con 0 descargas y 0 likes en el momento del registro: no hay validacion externa ni pruebas comunitarias.
- El proceso de entrenamiento ha empleado LoRA con `modules_to_save` en embeddings y lm_head y una correccion de EOS; no se documentan hiperparametros ni reproducibilidad.
- No se proporcionan versiones cuantizadas precalculadas ni despliegue en formatos GGUF; el desarrollador que las necesite debera generarlas.

## Enlaces
- Hugging Face: https://huggingface.co/AhmedIbrahim491/qwen2.5-0.5b-urdu-en-chat-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Wikipedia multilingue: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Urdu-instruct: https://huggingface.co/datasets/large-traversaal/urdu-instruct
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
