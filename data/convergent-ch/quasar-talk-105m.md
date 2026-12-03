# Convergent-ch/Quasar-Talk-105M

## Resumen

Quasar Talk-105M es un modelo de lenguaje conversacional en inglés desarrollado por Convergent, entrenado desde cero (inicialización aleatoria, pipeline de datos propio y tokenizador propio) con 105.045.120 parámetros. No es un fine-tune de un modelo existente: la arquitectura, los datos y el tokenizador son originales del autor. Su objetivo es acotado y explícito: mantener conversaciones cotidianas fluidas en inglés, y deliberadamente no ha sido entrenado en matemáticas ni en código.

Arquitectónicamente es un decoder estilo Llama con 18 capas, dimensión oculta de 640, 10 cabezas de atención y 5 cabezas KV (GQA), SwiGLU de 1792 y RoPE. La forma "profunda y estrecha" sigue la estela de SmolLM2 y MobileLLM, que encontraron que esta proporción rinde mejor que una disposición ancha y poco profunda en este rango de tamaño. El contexto es de 2.048 tokens y el tokenizador es un BPE propio de 32.768 tokens compartido con otros modelos de la casa (Zynthos-1 y Quasar 3.0).

Es relevante ahora por su tamaño extremo (0,3 GB de repo, 113 MB en GGUF Q8_0) y porque el autor publica con transparencia inusual los detalles de entrenamiento, incluido un DPO que corrigió bucles de repetición. El propio autor lo califica de modelo de investigación y hobby: escribe inglés fluido y bien formado, pero su contenido a menudo es incorrecto o fuera de tema. No debe confundirse con un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 18 capas, hidden size 640, 10 cabezas / 5 cabezas KV (GQA), SwiGLU 1792, RoPE |
| Parámetros totales | 105.045.120 (embeddings de entrada y salida atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | GGUF Q8_0 publicado; safetensors en bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0) |
| Tokenizador | Convergent BPE, 32.768 tokens |
| Formato de chat | etiquetas de rol `user` / `assistant` / `system`, cada turno termina con etiqueta `end` |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con atención de consultas agrupadas (GQA, 10 cabezas de consulta y 5 de clave/valor), normalización y activación SwiGLU, y embeddings de entrada y salida atados. La elección de 18 capas con anchura 640 sigue los hallazgos de SmolLM2 y MobileLLM sobre la eficiencia de formas profundas y estrechas a esta escala.

El preentrenamiento consumió 1.230 millones de tokens: 75 % de FineWeb-Edu y 25 % de FineWeb (ambos sample-10BT), mezclados en bloques barajados de 64k tokens. Se usó learning rate 2e-3, 200 pasos de warmup y un schedule warmup-stable-decay (decaimiento en el último 20 % hasta el 10 % del pico), con 524k tokens por paso y 2.350 pasos totales. Una única ejecución de 32 minutos en una GPU en la nube. La pérdida de validación en un fichero retenido de FineWeb-Edu fue 3,254 al final; para comparar, Quasar 3.0-800M alcanzó ~3,13 en el mismo fichero tras el mismo número de tokens.

El fine-tune conversacional se hizo sobre SmolTalk (Hugging Face), con pérdida solo en las respuestas del asistente: unas 244.000 conversaciones y 212M tokens, 1.744 pasos (0,8 épocas). Las fuentes incluyen everyday-conversations (repetida 3 veces), smol-magpie-ultra (escritura creativa, edición, rol, brainstorming, planificación, consejo, búsqueda de información y razonamiento, sin código ni matemáticas), systemchats-30k, smol-rewrite, explore-instruct-rewriting, smol-summarize y chats de identidad propios. Se eliminaron las respuestas con rechazos enlatados del tipo "como IA no tengo la capacidad", que en un primer fine-tune provocaban rechazos ante preguntas normales. La pérdida de validación en chats retenidos bajó de 2,775 a 1,680.

Tras el fine-tune el modelo entraba en bucles de repetición. Para corregirlo se aplicó DPO: se muestrearon 6 respuestas a cada uno de ~900 prompts cotidianos, con criterios de aceptación (termina por sí sola, sin secuencia de 6 palabras repetida, entre 8 y 220 palabras, y respuesta adecuada a agradecimientos). Se formaron 327 pares, más 75 pares de instrucciones verificadas automáticamente (número exacto de ítems de lista, frases o límites de palabras). DPO con beta 0,1, un término de verosimilitud sobre la respuesta elegida (peso 0,2), learning rate 5e-5 y 2 épocas. Precisión en pares retenidos: 0,88. Una segunda ronda con Quasar 3.0 2B como juez se descartó por ruido excesivo (precisión 0,45).

## Capacidades

- Generación de texto conversacional en inglés: charla cotidiana, empatía, consejo y búsqueda de información básica.
- Escritura creativa, edición, role play, brainstorming y planificación (entrenado explícitamente en estas tareas vía smol-magpie-ultra).
- Reescritura y resumen de texto (smol-rewrite, explore-instruct-rewriting, smol-summarize).
- Seguimiento de instrucciones con restricciones verificables (número de ítems, frases, límites de palabras).
- Seguimiento de system prompt (systemchats-30k).
- Identidad propia: responde "I am Quasar Talk, made by Convergent".
- Formato de chat con etiquetas de rol y plantilla `apply_chat_template` de Transformers.
- No soporta tool calling ni function calling (no documentado, no entrenado para ello).
- No soporta agentes ni razonamiento multi-paso (el autor indica que se entrenó sin código, matemáticas ni análisis de datos).
- No tiene visión ni audio.
- No tiene modo thinking.
- Multilingüe: no, solo inglés.

## Casos de uso

- Prototipado de chatbots conversacionales: sirve para validar pipelines de diálogo multi-turno y plantillas de chat con un coste de cómputo mínimo, aunque con contexto limitado a 2.048 tokens y contenido poco fiable.
- Aplicaciones embebidas y de borde: con ~200 MB de RAM en Q8_0 y ejecución en cualquier CPU, encaja en dispositivos con recursos muy limitados donde un modelo mayor no es viable.
- Generación de respuestas de cortesía y small talk: el fine-tune repitió everyday-conversations tres veces, por lo que produce respuestas fluidas en saludos, agradecimientos y charla trivial.
- Reescritura y resumen de textos cortos: entrenado en smol-rewrite y smol-summarize; útil para tareas de edición de frases o párrafos breves en inglés.
- Seguimiento de restricciones de formato: puede generar listas con un número exacto de ítems o respetar límites de palabras, útil en pruebas de evaluación de instrucciones.
- Docencia e investigación sobre entrenamiento de LLM: al publicar el autor todos los hiperparámetros, la pérdida de validación y el proceso de DPO, sirve como caso de estudio reproducible de un pipeline completo desde cero.
- Generación de texto creativo breve (role play, brainstorming): adecuado para demos y entornos de ocio, no para producción con requisitos de exactitud.
- Base para experimentos de alineación: el DPO con pares generados y verificados automáticamente es un ejemplo práctico de corrección de bucles de repetición en modelos pequeños.

## Benchmarks y rendimiento

El autor publica su propio test de chat de 60 prompts (conversación cotidiana, empatía, conocimiento, instrucciones con restricción verificable, problemas verbales, escritura, resumen y edición, identidad, consejo), de los cuales 37 tienen comprobación automática, respondidos tres veces cada uno (semillas 7, 1, 2) con los ajustes del Modelfile.

| Modelo | Checks superados | Respuestas con bucles (de 180) | Palabras medias | Instrucciones | Conocimiento | Problemas verbales | Edición | Identidad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tras el fine-tune de chat | 38/111 | 42 | 179 | 3/30 | 13/36 | 4/24 | 12/15 | 6/6 |
| **Quasar Talk-105M (tras DPO)** | 37/111 | **2** | 80 | 5/30 | 11/36 | 4/24 | 12/15 | 5/6 |

Definición de bucle: alguna secuencia de 6 palabras aparece al menos tres veces en una respuesta. El DPO eliminó casi todos los bucles y redujo a la mitad la longitud de las respuestas; las diferencias de unos pocos checks están dentro del ruido entre ejecuciones (convertir los mismos pesos a GGUF dos veces movió la puntuación hasta 8 checks). En una comparación ciega de los 18 prompts abiertos, el evaluador prefirió el modelo con DPO 2 veces, el previo 2 veces y calificó 14 como empate.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q8_0 necesita unos 200 MB de RAM; el safetensors bf16 ocupa aproximadamente 210 MB de pesos.
- Ejecuta en cualquier CPU, sin GPU.
- GPU recomendadas: cualquiera con al menos ~1 GB de VRAM libre; el autor reporta unos 760 tokens por segundo en una RTX 3060 Ti con Ollama.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna.
- Opciones de despliegue: Ollama (Modelfile incluido con temperatura 0,3, top_p 0,9 y repeat_penalty 1,15), Transformers con `AutoModelForCausalLM`, llama.cpp vía GGUF, y text-generation-inference (tag `text-generation-inference` en el repo).
- Latencia: no disponible de forma sistemática; el dato de ~760 tok/s en RTX 3060 Ti con Ollama es la única referencia publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Quasar Talk-105M | 105M | 2.048 | en | Apache 2.0 | Entrenado desde cero, solo conversación; sin código ni matemáticas |
| SmolLM2-135M | 135M | 8.192 (según versión) | en (multilingüe parcial) | Apache 2.0 | Referencia arquitectónica del autor; más contexto y entrenamiento más amplio |
| MobileLLM-125M | 125M | 2.048 (típico) | en | licencia propia de Meta (revisar) | Inspiración de la forma profunda y estrecha; enfoque en eficiencia en dispositivo |
| Quasar 3.0-800M | 800M | no disponible | en | no disponible | Mismo autor y tokenizador; pérdida de validación ~3,13 frente a 3,254 del 105M |

La comparación directa de rendimiento con SmolLM2 o MobileLLM no está disponible en la información proporcionada; solo se conoce la referencia de pérdida de validación frente a Quasar 3.0-800M.

## Limitaciones y advertencias

- El propio autor lo describe como modelo de investigación y hobby: el contenido es a menudo incorrecto o fuera de tema, con riesgo alto de alucinación.
- No entrenado en matemáticas ni código; no debe usarse para tareas de programación o cálculo.
- Contexto muy corto (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; no hay soporte multilingüe.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre FineWeb-Edu y FineWeb, hereda los sesgos de esos corpus web.
- Riesgo de bucles de repetición: el DPO los redujo de 42 a 2 respuestas con bucles sobre 180, pero no los elimina por completo.
- El formato de chat usa etiquetas de rol propias; hay que respetar la plantilla para obtener respuestas coherentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y desaconseja producción por la fiabilidad del contenido.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integración en pipelines automatizados.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Talk-105M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Ollama: https://ollama.com
- Transformers: https://huggingface.co/docs/transformers
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
