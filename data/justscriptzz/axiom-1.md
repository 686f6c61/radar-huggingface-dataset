# JustScriptzz/Axiom-1

## Resumen

Axiom-1 es un adaptador LoRA publicado por JustScriptzz sobre el modelo base Qwen/Qwen3-VL-8B-Instruct, un modelo de lenguaje y vision de 8.000 millones de parametros. El adaptador transforma el comportamiento del modelo base para convertirlo en "Axiom", un asistente conversacional que responde de forma muy breve (una o dos frases), sin relleno ni preguntas de seguimiento, y que conoce su propia identidad sin necesidad de system prompt.

El modelo esta orientado a respuestas cortas y directas en tareas de conversacion e image-text-to-text, heredando del base la capacidad de procesar imagenes. Se entreno mediante QLoRA (cuantizacion 4-bit NF4) con un conjunto de datos muy reducido de 303 filas, por lo que su principal interes es como ejemplo de personalizacion ligera de un VLM y no como modelo de proposito general.

Al ser un adaptador PEFT de 0,7 GB sobre un modelo de 8B, su relevancia practica radica en que permite desplegar un asistente con identidad y estilo propios sin necesidad de reentrenar el modelo completo, siempre que se acepte el coste de cargar el base Qwen3-VL-8B-Instruct junto con el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3-VL-8B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible (adaptador LoRA r=64 sobre modelo base de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max sequence length de 2560; el contexto del base no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador en si se distribuye en safetensors en precision de entrenamiento |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Axiom-1 no es un modelo completo sino un adaptador LoRA acoplado a Qwen/Qwen3-VL-8B-Instruct. El entrenamiento se realizo con QLoRA en 4-bit NF4, con rango r=64, alpha=128 y dropout de 0,05, aplicando los adaptadores a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. La etapa final consistio en 1 epoca sobre 303 filas con learning rate 5e-5 y longitud maxima de secuencia de 2560 tokens.

El conjunto de datos de esa etapa final se compone de 177 filas de preguntas y respuestas cortas (con respuestas que promedian 53 caracteres), 72 filas de identidad (24 preguntas repetidas 3 veces) y 54 filas de referencia de Claude conservadas de un trabajo previo de deteccion. Todas las filas usan system: null, de modo que no hay system prompt ni en entrenamiento ni en inferencia. El adaptador parte de una cadena previa de adaptadores: qwen_axiom (voz), qwen_axiom_fp (voz + detector) y qwen_axiom_short, sobre los que se construye esta version final.

## Capacidades

- Generacion de texto conversacional con respuestas muy breves (tipicamente una o dos frases), sin relleno ni preguntas de cierre.
- Identidad propia: se presenta como "Axiom, un asistente de IA creado por JustScriptzz" sin system prompt.
- Comprension de imagenes (image-text-to-text) heredada del base Qwen3-VL-8B-Instruct.
- Funcionamiento sin mensaje de sistema; el autor recomienda no anadir uno para preservar la voz entrenada.
- No incorpora bloques de razonamiento ni etiquetas think en el chat: responde directamente.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el adaptador no los menciona y esta afinado para respuestas cortas).

## Casos de uso

- Asistente de identidad fija en una demo o producto: el modelo se presenta siempre como Axiom y responde en una o dos frases, lo que resulta adecuado para chatbots de marca con tono controlado y sin system prompt.
- Respuestas rapidas en interfaces de chat: al estar afinado para brevedad (respuestas de ~53 caracteres de media en entrenamiento), reduce la verbosidad y el coste de tokens en turnos cortos.
- Clasificacion o extraccion breve sobre imagenes: al heredar la vision de Qwen3-VL-8B, puede describir o responder preguntas cortas sobre una imagen en una o dos frases.
- Base para experimentos de personalizacion: sirve como referencia de flujo QLoRA -> LoRA -> merge sobre un VLM de 8B para investigadores que quieran replicar el proceso con sus propios datos.
- Prototipado de asistentes con voz propia: el estilo directo y la ausencia de preguntas de seguimiento encajan en asistentes de consulta puntual (FAQ, soporte de una sola vuelta).
- Evaluacion de adaptadores encadenados: la cadena de adaptadores documentada (qwen_axiom -> qwen_axiom_fp -> qwen_axiom_short -> Axiom-1) permite estudiar el efecto acumulado de adaptadores sucesivos sobre un mismo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el base Qwen3-VL-8B-Instruct en bfloat16 se requiere aproximadamente el peso del modelo de 8B mas overhead de activaciones y del procesador de vision (el adaptador anade solo 0,7 GB en disco).
- GPU recomendadas: no especificadas por el autor; por tamano del base, GPUs con 16-24 GB de VRAM o superiores son el rango habitual para un VLM de 8B en bfloat16, y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: no confirmado en la informacion proporcionada; depende de la cuantizacion aplicada al base, que el autor no documenta.
- Opciones de despliegue: la model card muestra uso con transformers (AutoModelForImageTextToText) y peft (PeftModel.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiom-1 (adaptador sobre Qwen3-VL-8B-Instruct) | Base 8B + LoRA r=64 | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar Axiom-1 con otros adaptadores o modelos de la misma categoria.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (303 filas): las respuestas pueden ser incorrectas o demasiado escuetas para tareas complejas.
- Afinado para respuestas cortas: el trabajo paso a paso y las tareas largas no son su foco.
- No genera bloques de razonamiento ni etiquetas think; responde de forma directa, lo que limita tareas que requieran cadena de pensamiento explicita.
- El conocimiento procede de Qwen3-VL-8B y puede estar desactualizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el autor advierte que las respuestas pueden ser erroneas por el tamano del dataset.
- Idiomas soportados: no disponible; el entrenamiento documentado esta en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende del modelo base Qwen3-VL-8B-Instruct, cuyas condiciones deben verificarse por separado.
- Requiere cargar el modelo base completo ademas del adaptador; no es un modelo autonomo.
- Uso sin system prompt: anadir uno puede alterar la voz entrenada.
- Repositorio sin descargas ni likes en el momento de la consulta y creado/actualizado en diciembre de 2026; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/JustScriptzz/Axiom-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
