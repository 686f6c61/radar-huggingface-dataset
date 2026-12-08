# assetsart/lokal-n1-inkling-2-mini

## Resumen

lokal-n1-inkling-2-mini es un modelo derivado por cuantizacion y destilacion del modelo Inkling 2 Mini de Thinking Machines Lab, desarrollado por el usuario assetsart dentro del proyecto lokal. Mantiene la arquitectura del modelo original (24 capas, con las 12 centrales ejecutadas tres veces por token, 128 expertos por capa y 8 activos por token, contexto de hasta 1M tokens) pero comprime el repositorio de 19,5 GB a 6,5 GB conservando los 3.072 expertos originales.

El modelo esta disenado especificamente para tool calling, generacion de codigo, trabajo web y flujos de agente, con soporte multimodal image-text-to-text y un modo de razonamiento configurable mediante el parametro reasoning_effort. Su interes practico reside en que cabe en una unica GPU NVIDIA (unos 8 GB de VRAM mas contexto) o en un Mac con Apple Silicon de 16 GB, lo que lo hace accesible para despliegues locales sin infraestructura de datacenter.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card del autor. No se dispone de datos de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (24 capas, las 12 centrales se ejecutan 3 veces por token), 128 expertos por capa y 8 activos por token |
| Parametros totales | 26.100 millones en las formas de Inkling 2 Mini (segun model card); 6.222.355.968 segun safetensors del repo |
| Parametros activos | Aproximadamente 2.600 millones por token |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | 3 bits (24 expertos mas usados por capa), binario low-rank (~1,75 bits en capas con bucle, 1,0 bits en el resto), 4 bits (atencion, tablas de tokens, encoder de vision); formato propio de 8 bits en tags |
| Idiomas soportados | Ingles (entrenado tambien con tailandes en datos de texto general, aunque el tag de idioma declara solo en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con codebase propio (lokal_n1); no compatible con el codigo de Inkling 2 |

## Arquitectura y entrenamiento

El modelo replica el diseno de bucle de Inkling 2 Mini: 24 capas transformer con mezcla de expertos, donde las 12 capas centrales se ejecutan tres veces por token, con 128 expertos por capa y 8 activos por token. El formato de expertos, los anchos de bit y el layout de ficheros son propios de lokal-n1, por lo que requiere su propio codigo de modelo (lokal_n1) y no funciona con el codigo de Inkling 2. Incluye un encoder de vision para la tarea image-text-to-text.

El proceso de compresion conserva los 3.072 expertos: en cada capa, los 24 expertos mas utilizados se almacenan en 3 bits y los 104 restantes como matrices binarias de bajo rango al estilo LittleBit (W ≈ diag(h)·sign(U)·diag(ℓ)·sign(V)ᵀ·diag(g)), lo que supone unos 1,75 bits por peso en las 12 capas con bucle y 1,0 bits en el resto. La atencion, las tablas de tokens y el encoder de vision se guardan en 4 bits. Posteriormente el modelo se reentrena por destilacion: en cada posicion aprende la distribucion del siguiente token del modelo original sobre datos publicos de uso de herramientas, agentes y codigo (Rust, TypeScript, Python, HTML, CSS, JavaScript), transcripciones multiagente generadas por el modelo original, trabajo web (aplicaciones React + TypeScript + Tailwind, HTML/CSS, componentes Tailwind, escenas Three.js) y texto general (Wikipedia en ingles y tailandes, chat, preguntas de trivia y puzzles de busqueda multi-paso). Ademas, incorpora de forma implicita tres habilidades que el modelo original recibia en contexto: karpathy-guidelines, vibe-arch y bun.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante reasoning_effort (valores de 0 a 0,99 o etiquetas none, minimal, low, medium, high, xhigh, max).
- Tool calling y function calling, con servidor compatible con la API de OpenAI en el runtime lokal.
- Soporte de agentes y razonamiento multi-paso, incluyendo transcripciones multiagente.
- Generacion de codigo en Rust, TypeScript, Python, HTML, CSS y JavaScript.
- Trabajo web: aplicaciones React + TypeScript + Tailwind, componentes Tailwind, escenas Three.js y preguntas de frontend.
- Capacidades multimodales image-text-to-text mediante encoder de vision en 4 bits.
- Soporte multilingue limitado: ingles como idioma principal, con presencia de tailandes en el corpus de entrenamiento.
- Habilidades integradas para agentes: karpathy-guidelines, vibe-arch y bun (TypeScript sobre Bun, no Node/npm), con ficheros disponibles en el directorio skills/ del repo.

## Casos de uso

- Agentes de codigo en local: el modelo puede generar y modificar codigo en Rust, TypeScript, Python y JavaScript con tool calling, integrándose en un servidor compatible con OpenAI levantado con lokal o vLLM sobre una unica GPU.
- Desarrollo de frontend asistido: genera aplicaciones React + TypeScript + Tailwind y componentes Tailwind, ademas de escenas Three.js, gracias al entrenamiento especifico en datos web y a la habilidad vibe-arch integrada.
- Automatizacion de tareas web y scripts: la habilidad bun integrada permite producir TypeScript ejecutable sobre Bun sin necesidad de cargar instrucciones en contexto, lo que simplifica pipelines de automatizacion.
- Asistente conversacional multi-turno con contexto largo: con hasta 1M tokens de contexto y velocidad sostenida (125 tokens/s tras un prompt de 12K, 111 tras 49K y 103 tras 73K con kv-bits 4), es adecuado para conversaciones largas o analisis de documentos extensos.
- Despliegue en estaciones de trabajo Apple Silicon: con 7,6 GB en Mac (MLX) cabe en un equipo de 16 GB, lo que permite prototipado y uso personal sin GPU dedicada.
- Servicio de inferencia de alto throughput: con el drafter DFlash2 alcanza 3.354 tokens/s agregados con 32 peticiones en una GPU Colab G4, adecuado para servir a varios usuarios concurrentes en una sola tarjeta.
- Procesamiento de imagenes con texto (image-text-to-text): al incluir encoder de vision, puede emplearse en tareas que combinan entrada visual y generacion de texto, aunque la model card no detalla casos concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente proporciona mediciones de velocidad de inferencia:

| Runtime | Hardware | 1 peticion | 8 peticiones | 32 peticiones |
|---|---|---|---|---|
| lokal | Colab G4 GPU | 182 tok/s | 882 tok/s | 2.085 tok/s |
| lokal con --draft | Colab G4 GPU | 597 tok/s | 1.910 tok/s | 3.354 tok/s |
| vLLM (fork) | Colab G4 GPU | 133 tok/s | 819 tok/s | 2.050 tok/s |

Lectura de prompts: aproximadamente 12.000 tokens/s (1K tokens) y 15.700 tokens/s (4K) con lokal; 12.600 y 16.200 con vLLM. En conversaciones largas con lokal: 125 tokens/s tras prompt de 12K, 111 tras 49K y 103 tras 73K (kv-bits 4). El drafter DFlash2 mejora respuestas de chat de 172 a 386 tokens/s en una peticion, y de 1.925 a 2.158 tokens/s con 32 peticiones y de 2.180 a 2.887 con 64.

## Requisitos de hardware

- VRAM estimada: unos 8 GB en GPU mas el contexto; 7,6 GB en Mac con MLX.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM; las mediciones publicadas se hicieron en una Colab G4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, 4060 Ti, 4070 en adelante).
- Apple Silicon: funciona en Mac de 16 GB mediante MLX.
- Opciones de despliegue: runtime lokal (binario Rust con kernels CUDA propios, servidor compatible con OpenAI y chat de terminal) y un fork de vLLM; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la seccion anterior; el modo con drafter DFlash2 multiplica por mas de tres el throughput en una peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lokal-n1-inkling-2-mini | 26,1B totales, ~2,6B activos | 1M tokens | Apache 2.0 | Hugging Face, runtime lokal y fork de vLLM | Cuantizado y destilado, 6,5 GB |
| Inkling 2 Mini (modelo base) | 26,1B en las mismas formas | 1M tokens | Apache 2.0 | Hugging Face, codigo original | 19,5 GB, requiere mas VRAM |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion agresiva (3 bits, binario low-rank y 4 bits) puede degradar la calidad frente al modelo original; la model card no publica comparativas de calidad.
- El modelo esta entrenado principalmente en ingles; el soporte de otros idiomas es limitado y no declarado oficialmente.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- La temperatura recomendada es 1,0 (rango 0,6-1,0) y se advierte de que evitar el valor 0 porque las respuestas largas codiciosas pueden entrar en bucle.
- El formato de pesos y el layout son propios: no funciona con el codigo de Inkling 2 ni con herramientas estandar de transformers sin adaptacion.
- El uso con vLLM requiere un fork especifico, lo que limita la portabilidad a infraestructuras estandar.
- No esta afiliado ni respaldado por Thinking Machines Lab.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y de los datos de destilacion antes de un uso comercial a gran escala.
- El rendimiento medido se obtuvo en una Colab G4; en otras GPU los numeros pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/assetsart/lokal-n1-inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio lokal: https://github.com/AssetsArt/lokal
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- LittleBit (referencia de cuantizacion binaria low-rank): https://github.com/mgiachetti/little-bit
- Habilidad karpathy-guidelines: https://github.com/multica-ai/andrej-karpathy-skills
- Habilidad vibe-arch: https://github.com/AssetsArt/vibe-arch
