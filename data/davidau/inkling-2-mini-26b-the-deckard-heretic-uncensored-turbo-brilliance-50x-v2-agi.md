# DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI

## Resumen

Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI es un fine-tune del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario DavidAU en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) disperso de 26.388.641.280 parametros totales, con 128 expertos y 8 activados por token, construido sobre una arquitectura de transformer con bucles (looping transformer) de tres pasadas sobre 16 capas interiores. El autor lo etiqueta como 26B-A5B (aproximadamente 5.4B parametros activos segun las especificaciones del creador original), y lo presenta como una variante "uncensored" y "abliterated", derivada de una version "Unbound" del modelo base.

El modelo incorpora el sistema propietario "Turbo Brilliance 50X-V2-AGI" del autor, que anade 27 modos de razonamiento, 27 modos de instruccion, 15 "AI Constructs" y variantes AGI (21 AGI Constructs, 5 Super AI Constructs), incluyendo constructos especificos para brainstorming, negocios, ensenanza universal, agentes y programacion. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no detalla la arquitectura de vision.

Es relevante ahora porque combina una arquitectura MoE con bucles poco comun (que reduce VRAM y acelera el fine-tuning, segun el autor, a unos 25 minutos por epoca en una RTX 5090) con un conjunto amplio de modos de razonamiento preconfigurados y una licencia Apache 2.0 permisiva. El autor advierte de que el lanzamiento final (GGUF y source) esta pendiente de pruebas y benchmarks adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con bucles (3 pasadas sobre 16 capas interiores; capas internas y externas procesadas una vez) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 5.4B (segun especificaciones del creador del modelo base; etiquetado como 26B-A5B) |
| Longitud de contexto | No disponible (la model card menciona pruebas con contexto de 2k, sin especificar el maximo) |
| Tipos de cuantizacion | bfloat16 en el repo; GGUF Q4KM referenciado en repos enlazados; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repos enlazados por el autor |

## Arquitectura y entrenamiento

El modelo se basa en un transformer MoE disperso con 128 expertos, de los cuales 8 se activan por token por defecto. Su rasgo distintivo es una arquitectura de transformer con bucles: 16 capas interiores se procesan tres veces, mientras que las capas internas y externas se procesan una sola vez. Segun el autor, esta configuracion reduce la VRAM necesaria (aproximadamente 24 GB con contexto de 2k en la muestra de prueba) y acelera enormemente el fine-tuning (unas 25 minutos por epoca sobre cinco datasets Deckard en una RTX 5090). El autor sostiene que la calidad de salida y los resultados de pruebas superan a los de un MoE disperso comparable de este tamano.

El entrenamiento consiste en cuatro fine-tunes (los datasets "DECKARD", cinco en total) realizados con Unsloth sobre hardware local, partiendo de una version "Unbound" (sin censura) de Inkling Mini. El autor distingue varias ramas: Deckard 1 (tuning normal sin cambios de configuracion), Deckard 2a ("Unbound Source", entrenado solo en la pasada 1 pero configurado a 3 pasadas en los GGUF finales) y Deckard 2b ("Heretic Source", con version heretica del source y los mismos checkpoints). No se detalla el numero de tokens de entrenamiento ni la composicion exacta de los datasets. Se menciona el uso de "NEO Imatrix" para la cuantizacion y de tecnicas de abliteration/heretic para eliminar rechazos.

## Capacidades

- Generacion de texto y razonamiento con 27 modos de razonamiento, incluidos 9 modos "Xhigh" de razonamiento extendido.
- 27 modos de instruccion preconfigurados y 15 "AI Constructs" (mas 5 Super AI Constructs y 21 AGI Constructs) para tareas especializadas.
- Constructos especificos: Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.
- Capacidades de programacion (etiqueta coder) y de escritura creativa en todos los generos: narrativa, ficcion, roleplaying y escritura creativa.
- Soporte de razonamiento multi-paso y modo thinking con etiquetas think (segun la model card).
- Capacidades multimodales declaradas via pipeline image-text-to-text (entrada de imagen y texto), aunque sin detalle tecnico en la model card.
- Multilinguee limitado a ingles y chino.
- Sistema de ayuda interactiva: escribir "help" en un chat nuevo despliega la ayuda de Turbo Brilliance, sistemas, modos y ayuda interactiva.
- Variante "uncensored"/"abliterated" que elimina los rechazos del modelo base.

## Casos de uso

- Escritura creativa y ficcion: el modelo esta afinado especificamente para narrativa, story, ficcion y roleplaying en todos los generos, con modos de instruccion dedicados que permiten ajustar tono y estilo sin prompts largos.
- Generacion de codigo asistida: el Coder AI Construct y la etiqueta coder permiten usar el modelo en tareas de programacion, con modos de razonamiento Xhigh para problemas complejos de depuracion o diseno de algoritmos.
- Agentes autonomos y razonamiento multi-paso: el Agent AI Construct y los modos de razonamiento encadenado facilitan pipelines de agentes que requieren planificacion, descomposicion de tareas y ejecucion secuencial.
- Brainstorming y generacion de ideas de negocio: el Brainstorm Business AI Construct esta disenado para sesiones de ideacion estructurada, con modos que fuerzan divergencia y convergencia de ideas.
- Ensenanza y tutoria: el Universal Teacher AI Construct permite generar explicaciones adaptadas a distintos niveles, apropiado para plataformas educativas que necesitan reformular contenidos.
- Prototipado rapido en local: gracias a su bajo requisito de VRAM (unos 24 GB con contexto de 2k) y a la velocidad de fine-tuning, es adecuado para iterar rapidamente sobre un modelo propio en una estacion de trabajo con RTX 5090.
- Investigacion sobre desbloqueo de modelos: al ser una variante abliterated con licencia Apache 2.0, sirve como base para estudiar tecnicas de eliminacion de rechazos y sus efectos en calidad y sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo esta "en pruebas y benchmarks" y que el lanzamiento final esta pendiente, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares. El autor aporta datos de throughput observados: 80-85 T/s en GGUF Q4KM con una RTX 5090 en la configuracion normal, y 225-235 T/s en la variante de una sola pasada (Q4KM, 5090). Tambien menciona una mejora de velocidad en llama.cpp de 80-85 T/s a 100-110 T/s tras optimizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 24 GB con contexto de 2k para la muestra de prueba (bfloat16 en el repo principal); las cuantizaciones GGUF Q4KM reducen el requisito.
- GPU recomendadas: RTX 5090 (probada por el autor para fine-tuning e inferencia), A100 y H100 para despliegues en bfloat16 sin cuantizar.
- Cabe en GPU de consumo: si, en RTX 5090 y probablemente en GPUs con 24 GB o mas (RTX 4090, RTX 3090) usando cuantizacion Q4KM.
- Opciones de despliegue: llama.cpp y GGUF (probado por el autor), vLLM y TGI como opciones para safetensors en bfloat16; Ollama no confirmado.
- Latencia y throughput: 80-85 T/s en Q4KM con RTX 5090 en configuracion de 3 pasadas; 225-235 T/s en la variante de una sola pasada; 100-110 T/s tras optimizacion de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-26B-The-DECKARD-Heretic (este) | 26B totales, ~5.4B activos | No disponible | Apache 2.0 | Hugging Face (safetensors) | Fine-tune heretico con Turbo Brilliance |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales, ~5.4B activos | No disponible | No disponible | Hugging Face | Modelo original sin fine-tune |
| thinkingmachines/TML-d24-varloop-research | No disponible | No disponible | No disponible | Hugging Face | Version de investigacion con hasta 5x looping y benchmarks por loop |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo esta explicitamente "uncensored" y "abliterated": se han eliminado los rechazos, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal sin filtros. No es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo elevado de alucinacion, especialmente en los modos de razonamiento Xhigh y en tareas de hechos verificables; el autor no aporta benchmarks que lo cuantifiquen.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La longitud maxima de contexto no se especifica en la model card; las pruebas mencionadas usan solo 2k de contexto.
- El lanzamiento esta pendiente de pruebas y benchmarks finales; la version actual puede contener inestabilidades o regresiones no documentadas.
- El sistema Turbo Brilliance y los AI Constructs son mecanismos propietarios del autor, sin documentacion tecnica detallada ni validacion independiente.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o normativas locales.
- El modelo base es de thinkingmachines; conviene verificar las condiciones del modelo original antes de redistribuir.
- El pipeline image-text-to-text sugiere vision, pero no hay detalle sobre resolucion, tipos de imagen ni calidad del componente multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-The-DECKARD-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version de investigacion con varloop: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Documentacion de Turbo Brilliance: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante GGUF de una pasada: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-A1.5B-Warp-Speed-DECKARD-Heretic-Turbo-Brilliance-50X-V2-AGI-gguf
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs y soporte: https://huggingface.co/DavidAU/support
