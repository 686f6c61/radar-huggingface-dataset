# DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X

## Resumen

Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X es un ajuste fino (fine-tune) del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario DavidAU en Hugging Face. Se trata de una variante "heretic" o "abliterated", es decir, una version del modelo original a la que se le ha reducido deliberadamente la tendencia a rechazar peticiones (refusals), junto con un conjunto de system prompts denominados "Turbo Brilliance" que anaden modos de razonamiento y "constructs" de IA (instrucciones prefijadas de entre 6000 y 8000 tokens) para orientar el comportamiento del modelo.

El modelo base es un Mixture of Experts (MoE) de 26.388.641.280 parametros totales con una ventana de contexto declarada de hasta 1 millon de tokens y un mecanismo de "looping processing". El fine-tune conserva la licencia Apache 2.0 del original y se distribuye en formato safetensors (bfloat16), con cuantizaciones GGUF publicadas en un repositorio separado del mismo autor.

La relevancia de esta ficha es doble: por un lado documenta un modelo de 26B con contexto extremo y arquitectura MoE; por otro, ilustra una practica habitual en la comunidad (fine-tunes "uncensored" con capas de prompting propietarias) cuyas afirmaciones de rendimiento deben leerse con cautela, ya que gran parte de los datos provienen de la model card del autor y no de evaluaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con "looping processing"; tag `inkling2_loop` |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (declarado por el autor) |
| Tipos de cuantizacion | bfloat16 (repo principal); GGUF Q4_K_M y otras en repo separado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` emplea una arquitectura Mixture of Experts con un mecanismo que el autor denomina "looping processing" (etiqueta `inkling2_loop`), orientado a sostener contextos de hasta 1 millon de tokens. No se dispone de informacion detallada sobre el numero de expertos, el numero de parametros activos por token ni la composicion exacta del dataset de preentrenamiento en la informacion proporcionada.

El fine-tune de DavidAU aplica tecnicas de "abliteration"/"heretic" para reducir los rechazos: segun la model card, el modelo heretic evaluado pasa de 100/100 rechazos a 5/100 (7/97 con el modo thinking activado), con una caida de MMLU del 78,7 % al 77,0 % y una divergencia KL de 0,120 respecto al original. Sobre esa base se instalan los system prompts "Turbo Brilliance V2 50x AGI", que definen 27 modos de razonamiento, 27 modos instruct, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs". Estos constructs son bloques de instrucciones de 6000-8000 tokens que se prefijan dinamicamente segun el prompt del usuario. No se documenta si hubo RLHF, DPO ni el volumen de tokens de ajuste.

## Capacidades

- Generacion de texto conversacional y de razonamiento multi-paso, con modos de razonamiento configurables (minimal, medium, high, xhigh).
- Generacion de codigo, segun la etiqueta `coder` de la model card.
- Escritura creativa, ficcion, narrativa de genero y roleplaying.
- Procesamiento image-text-to-text (pipeline declarado), aunque no se detalla el encoder visual ni el alcance real de la capacidad multimodal.
- Modos "instruct" y "reasoning" seleccionables mediante los system prompts Turbo Brilliance.
- "AI Constructs" especializados: Brainstorm AI, Brainstorm Business AI, Universal Teacher AI, Agent AI, Coder AI.
- Soporte de agentes y razonamiento multi-paso mediante el construct Agent AI.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Modo "thinking" con etiquetas think visibles en la salida (el autor indica que estaban pendientes de parcheo en llama.cpp).

## Casos de uso

- Generacion creativa de ficcion y narrativa: el fine-tune esta orientado explicitamente a escritura creativa y roleplaying, con modos de razonamiento que permiten controlar la profundidad de la respuesta; adecuado para prototipado de contenido literario.
- Asistencia a la programacion: la etiqueta `coder` y el construct Coder AI permiten usar el modelo como asistente de codigo en entornos locales con GGUF, aunque sin garantias de calidad equiparable a modelos especializados.
- Procesamiento de documentos largos: la ventana declarada de 1M tokens permite resumir o consultar corpus extensos (contratos, expedientes, bases de conocimiento) en una sola pasada, si el hardware lo permite.
- Brainstorming estructurado: el construct Brainstorm Business AI genera ideas y marcos de analisis para equipos de producto o consultoria.
- Educacion y tutoria: el construct Universal Teacher AI esta pensado para explicar conceptos con distintos niveles de detalle.
- Experimentacion en investigacion sobre alineacion y rechazos: al ser una variante abliterated con metricas de rechazo documentadas, sirve para estudiar el trade-off entre supresion de refusals y degradacion de capacidades (MMLU 78,7 % → 77,0 %).
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF Q4_K_M permiten ejecutar el modelo en hardware de consumo, segun el ejemplo de la model card con LM Studio.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y comparan la variante heretic con el modelo original, no con modelos de referencia externos:

| Metrica | Modelo original | Variante heretic | Notas |
|---|---|---|---|
| Rechazos (refusals) | 100/100 | 5/100 | 7/97 con thinking activado |
| MMLU | 78,7 % | 77,0 % | Caida de 1,7 puntos |
| Divergencia KL | — | 0,120 | Respecto al original |

No se han publicado resultados de benchmarks independientes (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible, ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 53 GB solo para pesos (el repo ocupa 53,5 GB), por lo que requiere GPU de 80 GB (A100, H100) o multi-GPU para inferencia completa.
- VRAM estimada en GGUF Q4_K_M: en torno a 16-18 GB, viable en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB con cuantizaciones mas agresivas.
- GPU recomendadas: A100 80 GB o H100 para bfloat16; RTX 4090/3090 para GGUF Q4.
- Despliegue: llama.cpp y LM Studio (probados por el autor con Q4_K_M), transformers para safetensors; vLLM y TGI no estan confirmados para esta arquitectura MoE con looping.
- Latencia y throughput: no disponibles. El autor menciona actualizaciones en curso en llama.cpp y transformers para soportar Inkling, lo que puede afectar al rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-26B-Heretic (este) | 26,4B (MoE) | 1M declarado | Apache 2.0 | Hugging Face, safetensors + GGUF |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | 1M declarado | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Ultimate-Heretic (DavidAU) | ~27B | no disponible | no disponible | Hugging Face, GGUF |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El proceso de abliteration elimina parte de los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtro; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo elevado de alucinacion: no hay evaluaciones de factualidad y los constructs de 6000-8000 tokens pueden inducir respuestas largas con afirmaciones no verificadas.
- Los benchmarks de la model card son autodeclarados y no han sido replicados de forma independiente.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente.
- La ventana de 1M tokens es una declaracion del autor; no se documenta la degradacion de calidad en contextos muy largos ni el coste real de atencion.
- El soporte en llama.cpp y transformers estaba en evolucion en el momento de publicacion, por lo que pueden aparecer errores de formato o etiquetas think visibles en la salida.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante uncensored puede conllevar riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- El pipeline declarado es image-text-to-text, pero no se detalla el soporte multimodal real; conviene verificar antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-v2.0-50X
- Repositorio GGUF y documentacion Turbo Brilliance: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia de constructs Turbo Brilliance (Qwen3.8-27B): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Perfil del autor: https://huggingface.co/DavidAU
