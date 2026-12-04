# lucataco/qwen3-14b-tweet-humanizer-dpo-v1

## Resumen

Qwen3-14B Tweet Humanizer (DPO+RPO) es un adaptador LoRA entrenado sobre Qwen/Qwen3-14B por el desarrollador lucataco. Su funcion es reescribir borradores de tuits generados por IA (Claude Opus 5.5, Grok 4.7, GPT o modelos abiertos) para que suenen como escritos por una persona real en X (Twitter), preservando hechos, cifras, entidades y postura del texto original. El adaptador tiene rango 32 y alpha 64, y se distribuye como pesos LoRA en safetensors con licencia Apache 2.0.

El modelo resuelve un problema concreto: los detectores de texto generado por IA identifican con facilidad los borradores de LLM por su cadencia, estructuras antiteticas del tipo "no es X, es Y", uso de guiones largos y frases de relleno. El adaptador se entrena en dos fases: primero SFT con NEFTune sobre un corpus paralelo de borradores IA y publicaciones humanas reales, y despues DPO con ancla RPO sobre pares de preferencia filtrados por un detector propio y verificacion NLI de fidelidad factual.

Es relevante porque aborda una tarea muy especifica (humanizacion de texto en redes) con una metodologia medible: el autor publica benchmarks sobre autores no vistos y evaluacion externa cruzada con un detector independiente, lo que permite cuantificar tanto la mejora en "humanidad" como el riesgo de perdida de fidelidad. El tamano del repo (0,5 GB) corresponde solo a los pesos del adaptador, no al modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | 14 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | no disponible para el adaptador; el repo de pesos fusionados menciona soporte para GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); existe repo separado con pesos fusionados BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-14B, un transformer denso de 14 mil millones de parametros. El entrenamiento se estructura en dos etapas. La primera es SFT con LoRA completo en BF16 (r=32, NEFTune alpha=5.0, enmascaramiento de perdida solo en tokens del asistente, ponderacion 3x de borradores frontier, LR coseno 3e-5), seleccionando el mejor checkpoint por NLL sobre autores no vistos (val_nll = 2.318 frente a 5.123 de la linea base). La segunda etapa es DPO on-policy con ancla RPO: se muestrean K=6 rollouts sobre 1.600 borradores (9.600 rollouts), se filtran con el detector tweet-human-detector-v2, entailment NLI direccional (source → rewrite ≥ 0.45, no contradiccion ≥ 0.85) y una voice_gate determinista, obteniendo 995 pares de preferencia verificados. Se entrena con DPO regularizado por KL (beta=0.15) mas un ancla NLL RPO de 0.10 con LR 8e-6.

El corpus de entrenamiento combina 5.497 publicaciones humanas limpias de 2.741 cuentas estrictamente disjuntas por autor (5.200 de Twitter anteriores a noviembre de 2022 y 800 de Bluesky) con un corpus paralelo de borradores IA generados por seis familias de modelos (Claude Opus 5.5, Grok 4.7, Qwen3-14B, Phi-4, Mistral-Nemo-12B y Llama-3.1-8B) sobre afirmaciones factuales neutrales extraidas con Qwen3-14B. La innovacion principal es el filtrado de preferencias mediante detector propio mas verificacion NLI, que evita premiar reescrituras que suenan humanas pero alteran hechos.

## Capacidades

- Reescritura de texto para eliminar marcas estilisticas de IA: rompe la cadencia, la estructura y las frases de relleno tipicas de los LLM.
- Preservacion de fidelidad factual: mantiene hechos, cifras, entidades y postura del borrador original, verificado con NLI en el pipeline de entrenamiento.
- Eliminacion de patrones concretos: sin hashtags, sin guiones largos, sin antithesis "no es X, es Y" y sin detalles inventados (segun el system prompt recomendado).
- Especializacion en el dominio de X (Twitter): registros estandar y casual, segun los borradores de entrenamiento (Opus 5.5 y Grok 4.7 en variantes Std y Casual).
- Generacion de una sola pasada: el prompt pide salida directa del tuit reescrito, sin texto adicional.
- Integracion con la plantilla de chat de Qwen3 con enable_thinking=False.
- No cubre tool calling, agentes, vision, audio ni razonamiento multi-paso como capacidades entrenadas; el modelo base las soporta, pero el adaptador esta especializado en reescritura.

## Casos de uso

- Humanizacion de borradores de marketing en X: un equipo genera el texto con un LLM frontier y lo pasa por el adaptador para que el tuit final no active los detectores de IA, manteniendo cifras y afirmaciones del borrador original.
- Gestion de cuentas corporativas: el community manager redacta con un asistente y usa el adaptador como paso final antes de publicar, reduciendo el tono "de robot" en comunicaciones de marca.
- Creacion de contenido para fundadores y creadores individuales: reescritura de hilos y tuits generados por IA para que mantengan la voz personal del autor, con la voice_gate como control de calidad.
- Evaluacion de pipelines de generacion de contenido: el adaptador sirve como referencia para medir cuanto texto IA pasa por un detector antes y despues del paso de humanizacion, usando el detector v2 del propio autor.
- Investigacion sobre deteccion y evasion de texto IA: permite estudiar la brecha entre detectores entrenados en el mismo dominio y detectores independientes (el benchmark con Inkling-2-Mini muestra una mejora menor en el detector externo).
- Preprocesado de datasets de texto sintetico: convertir borradores sinteticos en textos con distribucion estilistica mas cercana a la humana para entrenar o aumentar corpus de deteccion.
- Prototipado de asistentes de redaccion para redes sociales: integrado en una app que recibe un borrador y devuelve una version humanizada, con el system prompt fijo del autor.

## Benchmarks y rendimiento

Resultados sobre borradores frontier en test con autores no vistos (n=200: 50 Opus 5.5 Std, 50 Opus 5.5 Casual, 50 Grok 4.7 Std, 50 Grok 4.7 Casual):

| Metrica | Borrador IA crudo | SFT (N=1 / BoN-4) | DPO+RPO (N=1 / BoN-4) |
|---|---:|---:|---:|
| detector-v2 p_human medio | 0.158 | 0.771 / 0.930 | 0.781 / 0.912 |
| detector-v2 pass @ 0.5 | 9.0% | 77.5% / 96.5% | 81.0% / 95.5% |
| Detector independiente Inkling-2-Mini tweet-v5 (p_human) | 0.287 (16% pass) | 0.350 / 0.396 | 0.435 (38%) / 0.476 (46%) |
| Voice gate limpia | no disponible | 76.5% / 96.5% | 91.5% / 99.5% |
| NLI fidelidad factual (no contradiccion) | no disponible | 90.5% / 99.5% | 96.5% / 100.0% |

Transferencia externa cruzada (poseljacob/tweet-human-vs-ai-v5, borradores Opus 5.5, n=114):

| Metrica | Crudo | DPO N=1 | BoN-4 |
|---|---:|---:|---:|
| detector-v2 pass @ 0.5 | 28.1% | 91.2% | 100.0% (media 0.972) |
| Detector Jacob v5 (p_human) | 0.114 (1.8% pass) | 0.341 (26.3% pass) | 0.393 (30.7% pass) |
| Voice gate limpia / NLI fiel | no disponible | 95.6% / 98.2% | 100.0% / 100.0% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB; requiere cargar el modelo base Qwen3-14B completo para inferencia.
- VRAM estimada para el modelo base en BF16: aproximadamente 28 GB de pesos, mas overhead de activaciones y KV cache; en cuantizacion 8 bits, unos 15-16 GB; en 4 bits, unos 9-10 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar; RTX 4090 (24 GB) suficiente para 8 bits o 4 bits.
- Cabe en GPU de consumo con cuantizacion: RTX 4090, RTX 3090 (24 GB) en 8 bits o 4 bits; RTX 4080/4070 Ti (16 GB) solo en 4 bits con contexto reducido.
- Opciones de despliegue: vLLM o SGLang con el repo de pesos fusionados BF16 (lucataco/Qwen3-14B-Tweet-Humanizer); llama.cpp u Ollama con la variante GGUF del repo fusionado; TGI para servir el adaptador sobre el base.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion es de un solo tuit, por lo que la latencia depende principalmente del tiempo de decodificacion del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B Tweet Humanizer DPO+RPO (este) | 14B + LoRA | no disponible | Humanizacion de tuits en ingles | apache-2.0 | Hugging Face (adaptador y pesos fusionados) |
| Qwen3-14B Tweet Humanizer SFT v1 | 14B + LoRA | no disponible | Etapa previa de SFT, sin DPO | apache-2.0 | Hugging Face |
| Qwen3-14B base | 14B | no disponible en la informacion | Modelo generalista multilingue | apache-2.0 | Hugging Face |
| Detector tweet-human-detector-v2 | no disponible | no disponible | Deteccion de texto IA en tuits | no disponible | Hugging Face |

No se dispone de comparativas con otros adaptadores de humanizacion de tuits en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en ingles; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Dominio muy acotado: tuits de X; su comportamiento fuera de ese formato (parrafos largos, documentacion tecnica, correo) no esta validado.
- Riesgo de alucinacion o deriva factual: aunque el pipeline filtra con NLI, la reescritura puede introducir cambios sutiles de matiz; el benchmark de fidelidad reporta 96.5% de no contradiccion en N=1, no el 100%.
- La mejora medida con detectores independientes es notablemente menor que con el detector propio (0.435 frente a 0.781 de p_human en el benchmark principal), lo que sugiere cierto grado de sobreajuste al detector usado en el filtrado.
- El adaptador depende del system prompt y de enable_thinking=False; usarlo con otra plantilla o con thinking activado puede degradar los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-14B tiene sus propios terminos que deben respetarse.
- Sin datos publicados de latencia, throughput ni consumo de VRAM especificos para el adaptador.
- Uso etico: la humanizacion de texto puede emplearse para evadir la deteccion de contenido generado por IA; conviene valorar la transparencia en el contexto de publicacion.

## Enlaces

- Modelo (adaptador LoRA): https://huggingface.co/lucataco/qwen3-14b-tweet-humanizer-dpo-v1
- Pesos fusionados BF16: https://huggingface.co/lucataco/Qwen3-14B-Tweet-Humanizer
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/lucataco/tweet-human-vs-ai-v2
- Detector ensemble v2: https://huggingface.co/lucataco/tweet-human-detector-v2
- Checkpoint SFT previo: https://huggingface.co/lucataco/qwen3-14b-tweet-humanizer-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Detector independiente externo: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset externo de evaluacion: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
