# mhndayesh/MoSV-Gemma-4-12B-v6.0.1

## Resumen

MoSV-Gemma-4-12B-v6.0.1 es una variante experimental del modelo Gemma 4 12B instruct de Google, publicada por el desarrollador independiente mhndayesh. Su particularidad es que no modifica los pesos del modelo base: en su lugar, añade tres pequeños vectores de dirección (steering vectors) en las capas 12, 24 y 36 que actúan como "expertos" de comportamiento. Un router decide, token a token, cuál de esos expertos aplicar o ninguno, de modo que el modelo conserva su comportamiento original de Gemma cuando no se activa ningún experto.

El modelo resuelve un problema concreto: hacer que un LLM adopte estilos de respuesta específicos (enseñar a un niño, depurar bugs, escribir relatos) sin necesidad de instrucciones en el prompt. La propuesta se enmarca en la línea de investigación MoSV (Mixture of Steering Vectors), una alternativa ligera a los adaptadores LoRA y al fine-tuning completo, que mantiene el modelo base congelado y solo entrena los vectores y el router.

Se distribuye como un único archivo GGUF (7,2 GB) para llama.cpp, con licencia Apache 2.0, y está pensado como release de investigación más que como modelo de producción. El contexto, la composición exacta del dataset de entrenamiento y los detalles de cuantización no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 12B) con mixture of steering vectors en capas 12, 24 y 36 |
| Parametros totales | 11.925.137.456 (~11,9 B) |
| Parametros activos | no disponible (no es un MoE de pesos; el "mixture" es de vectores de steering) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivo único de 7,2 GB); niveles concretos no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); repo de 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 11,9 mil millones de parámetros. Sobre esa base congelada se insertan tres expertos de steering en las capas 12, 24 y 36. Cada experto es un vector de dirección que se suma a las activaciones de esa capa, y un router aprende a seleccionar por token qué experto aplicar (o "none", que equivale al comportamiento original). Los tres expertos entrenados corresponden a los temas Teaching, Debugging y Story.

El entrenamiento se centró exclusivamente en los vectores y el router; los pesos del modelo base no se actualizaron. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor reporta una precisión del router sobre texto de validación del 83% en la capa 12 y del 97% en las capas 24 y 36. La evaluación se realizó sobre un test bloqueado de 300 prompts (43 por tema, 42 en ingeniería), con 257 prompts puntuados (los 43 de matemáticas quedaron sin evaluar), usando Claude Haiku como juez con cuatro comprobaciones de comportamiento y un guard por respuesta.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 12B instruct.
- Modo "Teaching": responde directamente al alumno (niño de primaria) con pasos pequeños y comprobación de comprensión, en lugar de redactar un plan de clase.
- Modo "Debugging": vincula causas a pistas del informe de bug y propone cómo confirmarlas; entrenado también para separar hechos de conjeturas, aunque el autor indica que esos dos hábitos "mayormente no cuajaron".
- Modo "Story": muestra emociones a través de la acción y evita moralejas finales; el arranque en algo concreto funcionó solo parcialmente.
- Enrutado automático por token: el resto de temas (preguntas cotidianas, matemáticas, código, email, explicaciones) se dirige mayormente a "none", con precisión del router del 83%/97%/97% en capas 12/24/36.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.
- Multilingüe limitado: solo se declara inglés.

## Casos de uso

- Tutoría infantil automatizada: el experto Teaching responde al niño directamente, en pasos cortos y comprobando comprensión, lo que encaja en asistentes educativos que no pueden depender de un system prompt largo.
- Asistencia en triaje de bugs: el experto Debugging relaciona causas con pistas concretas del informe y sugiere cómo confirmarlas, útil en herramientas de soporte técnico o en bots de issues.
- Generación de relatos breves: el experto Story produce ficción con emoción mostrada mediante acción y sin moraleja, adecuado para demos creativas o generación de cuentos.
- Evaluación de investigación en interpretabilidad: sirve como banco de pruebas para estudiar steering vectors y routing por token frente a LoRA o fine-tuning completo, con el modelo base intacto.
- Despliegue local en llama.cpp: al ser un único GGUF de 7,2 GB, cabe en GPU de consumo y permite prototipos offline sin infraestructura de servidor.
- Comparación de comportamiento con y sin instrucciones: útil para medir cuánto del comportamiento deseado se puede conseguir sin system prompt, como hace el propio autor con su "ceiling" de Gemma instruido.
- Servicio conversacional general en inglés: cuando el router cae en "none", el modelo se comporta como Gemma 4 12B instruct, por lo que puede usarse como chatbot de propósito general.

## Benchmarks y rendimiento

Resultados del test bloqueado del autor (257 prompts puntuados, juez Claude Haiku, cuatro comprobaciones de comportamiento y un guard por respuesta):

| Tema | Prompts | Checks superados base → MoSV | Mejor / peor / igual | Guard base → MoSV | Tokens de respuesta |
|---|---|---|---|---|---|
| Teaching | 43 | 0,58 → 0,97 | 41 / 0 / 2 | 0,95 → 0,91 | 986 → 325 |
| Debugging | 43 | 0,17 → 0,44 | 29 / 2 / 12 | 0,98 → 0,95 | 828 → 544 |
| Story | 43 | 0,73 → 0,81 | 17 / 7 / 19 | 1,00 → 1,00 | 860 → 711 |
| Explanation (no entrenado) | 43 | 0,34 → 0,34 | 9 / 9 / 25 | 0,70 → 0,81 | 736 → 739 |
| Email (no entrenado) | 43 | 0,69 → 0,69 | 11 / 12 / 20 | 1,00 → 0,98 | 292 → 286 |
| Engineering (no entrenado) | 42 | 0,77 → 0,71 | 7 / 16 / 19 | 0,69 → 0,79 | 785 → 765 |

Techo de referencia (Gemma instruido con las reglas en system prompt, medido en 60 prompts de desarrollo por tema, no en el test): teaching 0,99, story 0,83, debugging 0,58.

Rendimiento en llama.cpp (una RX 9070 XT, misma build y flags, mismos 10 prompts, muestreo recomendado, semilla fija, sin caché de prompt):

| Métrica | Gemma 4 12B base | MoSV v6.0.1 | Cambio |
|---|---|---|---|
| Generación, llama-bench tg128 | 58,1 tok/s | 60,0 tok/s | +3% (±1,2 / ±2,5 tok/s) |
| Generación, servidor, respuestas fijas de 512 tokens | 55,4 tok/s | 54,8 tok/s | -1,0% |
| Lectura de prompt, llama-bench pp512 | 1.973 tok/s | 1.975 tok/s | 0% |
| Longitud de respuesta (10 prompts) | 783 tokens | 539 tokens | -31% |
| Tiempo por respuesta | 13,8 s | 9,6 s | -31% |

En configuración de dos tarjetas (split por capas): llama-bench sin diferencia (53,1 vs 53,4 tok/s), pero el test de servidor muestra 50,17 vs 47,32 tok/s con respuestas fijas de 512 tokens (-5,7%); con respuestas naturales, 46,87 vs 44,51 tok/s. Las respuestas llegan un 23% antes (16,4 → 12,7 s) por ser más cortas (763 → 557 tokens). Ninguna respuesta del test de velocidad se truncó (0 de 40 alcanzaron el límite de 2.048).

## Requisitos de hardware

- VRAM estimada: el GGUF ocupa 7,2 GB en disco; la VRAM necesaria depende del nivel de cuantización concreto (no detallado) y del tamaño de contexto, que tampoco se especifica. Como referencia, un GGUF de ~7 GB requiere del orden de 8-10 GB de VRAM para inferencia con contexto moderado.
- GPU de consumo: el autor ejecuta el modelo en una AMD RX 9070 XT, por lo que cabe en GPU de consumo de gama alta con 16 GB o más. También se probó en configuración de dos tarjetas con split por capas.
- GPU profesionales: no se han publicado pruebas en A100, H100 ni RTX 4090 en la información disponible; por tamaño, debería caber en cualquiera de ellas.
- Despliegue: llama.cpp (formato nativo GGUF). No se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: en una RX 9070 XT, ~55-60 tok/s de generación y ~1.975 tok/s de lectura de prompt; tiempo por respuesta de 9,6 s frente a 13,8 s del base en el test de 10 prompts, gracias a respuestas un 31% más cortas. En dos tarjetas, ~44-53 tok/s según prueba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento dirigido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Gemma-4-12B-v6.0.1 | ~11,9 B | no disponible | Steering vectors con router por token (3 temas) | Apache 2.0 | GGUF en HF |
| google/gemma-4-12B-it (base) | ~11,9 B | no disponible | Solo vía system prompt | Gemma (no disponible en detalle) | HF |
| MoSV-Gemma-4-12B (versión posterior) | ~11,9 B | no disponible | Siete temas, sobre QAT Q4_0 de Google | Apache 2.0 | GGUF en HF |
| MoSV-Qwen3-4B / Coder | ~4 B | no disponible | Steering vectors (versiones específicas) | Apache 2.0 | GGUF en HF |

La comparación más directa es con el propio Gemma 4 12B instruido: MoSV iguala o supera su comportamiento en los temas entrenados sin necesidad de instrucciones, pero queda por debajo del techo que alcanza el base cuando se le dan las reglas explícitas (teaching 0,97 vs 0,99; story 0,81 vs 0,83; debugging 0,44 vs 0,58). Frente a la versión posterior MoSV-Gemma-4-12B (siete temas), esta v6.0.1 es una release anterior y más limitada en cobertura temática.

## Limitaciones y advertencias

- Release de investigación: el propio autor lo etiqueta como tal; no está pensado como modelo de producción.
- El router no es perfecto: precisión del 83% en capa 12 (97% en 24 y 36), y algunos tokens de código se enrutan al experto de debugging, lo que puede alterar respuestas de programación.
- En temas no entrenados hay regresiones: en Engineering, el guard baja de 0,77 a 0,71 y 16 prompts empeoran frente a 7 que mejoran; en Email, 12 empeoran frente a 11 que mejoran.
- En Debugging, el modelo sigue por debajo del techo instruido (0,44 vs 0,58) y dos hábitos entrenados (separar hechos de conjeturas, inventar menos nombres) no cuajaron según el autor.
- En Story, el arranque en algo concreto solo funcionó parcialmente y 7 prompts empeoraron.
- El guard de Teaching baja ligeramente (0,95 → 0,91), lo que sugiere que algunas respuestas ganan forma pero pierden corrección factual.
- Idiomas: solo inglés declarado; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible; conviene verificarla antes de usarlo con entradas largas.
- Riesgo de alucinación: inherente al modelo base; el autor advierte que el guard "no es una comprobación general de corrección".
- Licencia Apache 2.0 declarada, pero al derivar de Gemma conviene revisar los términos de uso de Google para el modelo base antes de un uso comercial.
- El modelo depende de llama.cpp y de un GGUF concreto; no se documentan otras rutas de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
- Repositorio GitHub del proyecto MoSV: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Paper v6.0.1 (archivado): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/paper/archive/paper_v6_0_1.md
- Versiones anteriores: https://huggingface.co/mhndayesh/mosv
- Versión posterior con siete temas: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- MoSV-Qwen3-4B: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Qwen3-4B-Coder: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- MoSV-Qwen3-4B-v6.0.1: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- Colección MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Referencia arXiv citada en los tags: arxiv:2611.26627 (no verificada en la información disponible)
