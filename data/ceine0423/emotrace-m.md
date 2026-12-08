# ceine0423/EmoTrace-M

## Resumen
EmoTrace-M es un adaptador LoRA (PEFT) publicado por el usuario ceine0423 en Hugging Face, obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen3-8B. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (rank 32) que deben cargarse junto al modelo base Qwen3-8B para funcionar. El repositorio ocupa 0,4 GB, coherente con un adaptador LoRA sobre un transformer denso de 8 mil millones de parametros.

El modelo esta orientado a generacion de texto conversacional en chino (unico idioma declarado en la model card) y hereda del base las capacidades de tool calling y de modo de razonamiento mediante etiquetas think. El entrenamiento se realizo con LLaMA-Factory durante 4 epocas con una tasa de aprendizaje de 1e-4, aunque la model card no detalla la composicion del dataset ni el volumen de tokens utilizados.

Su relevancia practica es limitada por el momento: cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados y con un README que contiene referencias cruzadas a otro repositorio del mismo autor (psytrace-qwen3-8b-lora) en el codigo de ejemplo, lo que sugiere un proyecto en fase temprana o de experimentacion. La licencia Apache-2.0 del adaptador y del base facilita su uso comercial, pero la ausencia de evaluacion publica obliga a validarlo antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-8B |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA con r=32 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-8B, un transformer denso de 8 mil millones de parametros. La configuracion LoRA emplea rank r=32, lora_alpha=64 y lora_dropout=0.05, con PEFT 0.18.1 como libreria de carga. El ajuste se realizo con LLaMA-Factory durante 4 epocas y una tasa de aprendizaje de 1e-4. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales; tampoco documenta innovaciones tecnicas propias mas alla de la herencia del base.

El repositorio incluye una plantilla de chat en formato Qwen3 (chat_template.jinja) que debe cargarse de forma explicita en el tokenizer, ya que el adaptador no la incorpora por defecto. Esa plantilla es la que habilita el modo de razonamiento (etiquetas think, controlado con el parametro enable_thinking) y el soporte de function calling.

## Capacidades
- Generacion de texto conversacional en chino, orientada a dialogos multi-turno.
- Herencia del modo de razonamiento del base Qwen3 mediante etiquetas think, activable o desactivable con enable_thinking.
- Soporte de tool calling / function calling a traves de la plantilla de chat Qwen3.
- Capacidad de seguir instrucciones y mantener contexto conversacional (longitud exacta no documentada).
- No se documentan capacidades de vision, audio ni otras modalidades.
- Capacidades multilingues limitadas al chino segun la model card, aunque el base Qwen3-8B soporta mas idiomas; el efecto del ajuste sobre ellos no esta evaluado.

## Casos de uso
- Prototipado de asistentes conversacionales en chino: el adaptador se carga sobre Qwen3-8B y permite experimentar con un tono o estilo ajustado sin reentrenar el modelo completo, gracias al bajo coste de almacenamiento del LoRA (0,4 GB).
- Investigacion en ajuste fino eficiente: sirve como ejemplo reproducible de configuracion LoRA (r=32, alpha=64, dropout=0.05) con LLaMA-Factory para estudiar el efecto del ajuste sobre un base de 8B.
- Integracion en pipelines con function calling: al heredar la plantilla Qwen3, puede emplearse en flujos donde el modelo invoca herramientas externas, siempre que se valide el comportamiento tras el ajuste.
- Experimentacion con modos de razonamiento: permite comparar respuestas con y sin etiquetas think en tareas de dialogo en chino.
- Base para ajustes incrementales: al ser un adaptador PEFT, puede combinarse o sustituirse por otros adaptadores en entornos de investigacion con recursos limitados.
- Evaluacion comparativa de adaptadores: util para medir deriva respecto al base Qwen3-8B en tareas conversacionales, dado que el delta de pesos es pequeno y rastreable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- El adaptador por si solo no es inferible: requiere cargar Qwen3-8B completo (aproximadamente 16 GB en bfloat16).
- VRAM estimada: en torno a 16-18 GB en bf16 para el base mas el adaptador; en cuantizacion de 4 bits del base, el requisito baja a unos 5-6 GB, aunque la combinacion con el LoRA debe validarse.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) es suficiente para bf16 del base.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza el base.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores; llama.cpp/Ollama requeririan fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EmoTrace-M (este) | 8B (base) + LoRA r=32 | no disponible | Apache-2.0 | Hugging Face, 0 descargas | Sin benchmarks publicados |
| Qwen/Qwen3-8B | 8B | no disponible en la informacion | Apache-2.0 | Hugging Face, ampliamente usado | Modelo base, con evaluacion publica por el autor original |
| Adaptadores LoRA comunitarios sobre Qwen3-8B | 8B (base) + LoRA | depende del base | variable (a menudo Apache-2.0) | Hugging Face | Ecosistema amplio; calidad muy variable y frecuentemente sin evaluar |

## Limitaciones y advertencias
- No hay benchmarks ni evaluacion publicada: el rendimiento real del adaptador frente al base es desconocido.
- El README contiene rutas a otro repositorio (ceine0423/psytrace-qwen3-8b-lora) en el codigo de ejemplo, lo que puede provocar errores si se copia tal cual; debe sustituirse por el ID correcto.
- Idioma declarado unicamente chino; el comportamiento en castellano u otros idiomas no esta garantizado tras el ajuste.
- Riesgo de alucinacion inherente al base Qwen3-8B, no cuantificado para este adaptador.
- Sesgos no documentados: la model card no describe la composicion del dataset de ajuste ni posibles sesgos introducidos.
- Requiere cargar la plantilla de chat de forma manual; sin ella, el formato de las respuestas puede degradarse.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse tambien la licencia del base Qwen3-8B.
- Proyecto con cero descargas y sin mantenimiento documentado: no recomendable para produccion sin validacion previa.

## Enlaces
- Hugging Face: https://huggingface.co/ceine0423/EmoTrace-M
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio referenciado en el README: https://huggingface.co/ceine0423/psytrace-qwen3-8b-lora
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria de carga): https://github.com/huggingface/peft
