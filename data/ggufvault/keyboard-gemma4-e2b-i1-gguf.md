# ggufvault/keyboard-gemma4-e2b-i1-GGUF

## Resumen

keyboard-gemma4-e2b-i1-GGUF es una cuantización GGUF en formato IQ4_XS del modelo makes-sense/keyboard-gemma4-e2b, publicada por ggufvault. El modelo base es un ajuste fino de google/gemma-4-E2B-it orientado a tareas de teclado: autocompletado de texto y corrección de erratas (typo correction), entrenado con el dataset makes-sense/keyboard-train y técnicas de GRPO (Group Relative Policy Optimization). La arquitectura declarada es Gemma4ForConditionalGeneration, con 4.628.569.635 parámetros según los metadatos del Hub (la model card indica 5,10B), lo que lo sitúa en la categoría de modelos pequeños desplegables en local.

La relevancia de esta ficha radica en que ofrece una versión cuantizada con protección de tensores de salida/embeddings en Q8_0 y calibración con el corpus híbrido bartowski_v6 (chat, tool calling, código y chain-of-thought), pensada para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 4,0 GB y acumula 1534 descargas. La licencia es Apache 2.0 y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal image-text-to-text según tags) |
| Parametros totales | 4.628.569.635 (metadatos Hub); 5,10B según model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); versiones Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado ggufvault/keyboard-gemma4-e2b-GGUF |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base makes-sense/keyboard-gemma4-e2b deriva de google/gemma-4-E2B-it y se presenta bajo la clase Gemma4ForConditionalGeneration, con pipeline declarado text-generation aunque los tags incluyen image-text-to-text, lo que sugiere una arquitectura multimodal subyacente. El ajuste fino se realizó sobre el dataset makes-sense/keyboard-train con GRPO, una técnica de optimización de política por refuerzo con grupo relativo, orientada a mejorar tareas específicas de autocompletado y corrección de erratas. Los tags mencionan además "halo", "white-circle" y "halo-competition", sin más detalle disponible en la información proporcionada.

La cuantización IQ4_XS aplicada por ggufvault emplea cuantización no lineal compacta con protección de tensores de salida y embeddings en Q8_0 (perfil sota_protect). La calibración se realizó con el corpus bartowski_v6, una mezcla estratificada de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, cubriendo chat multi-turno, tool calling, matemáticas con chain-of-thought y fragmentos de código. La plantilla de chat embebida es Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja), con tokens de parada `<turn|>` y `<eos>`. Los valores por defecto de generación son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades

- Generación de texto en inglés con formato conversacional (Gemma 4 Turn Format).
- Autocompletado de teclado: métrica de "keystrokes saved per prompt" positiva (+0,443 en chat, +0,154 en commit messages) frente a valores negativos del Gemma 4 E2B base.
- Corrección de erratas: métrica "Fix" de keystrokes saved per 100 words positiva (+10,4 en chat, +7,4 en commit messages, +3,6 en erratas reales de commits) frente a valores muy negativos del base.
- Función "Guard" de mensajes: balanced accuracy de 0,895 y retención del 95,1% de mensajes riesgosos con 20 falsos bloqueos por 1.000, frente a 0,866 y 78,1% del base.
- Soporte de tool calling / function calling, evidenciado por la plantilla Jinja con macros format_parameters y format_argument.
- Capacidades multimodales declaradas en tags (image-text-to-text), aunque el pipeline del repo es text-generation.
- Modo thinking mencionado en la plantilla (content-ordering de contenido de razonamiento), sin detalle adicional disponible.
- No se declara soporte multilingüe más allá del inglés.

## Casos de uso

- Autocompletado en editores de código y texto: el modelo está afinado específicamente para predecir continuaciones de teclado; su métrica de keystrokes saved por prompt (+0,443 en chat, +0,154 en commit messages) lo hace adecuado para integraciones en IDE o editores que necesiten sugerencias locales sin depender de la nube.
- Corrección de erratas en tiempo real: la métrica Fix (+10,4 keystrokes saved por 100 palabras en chat, +3,6 en erratas reales de commits) indica utilidad en correctores ortográficos o de tecleo que actúan sobre texto recién escrito.
- Generación y corrección de mensajes de commit: el modelo muestra mejora específica en el conjunto "commit messages" tanto en autocompletado como en corrección, por lo que encaja en herramientas de CLI o hooks de Git que asistan al redactar commits.
- Filtrado o moderación de mensajes ("Guard"): con balanced accuracy de 0,895 y 95,1% de retención de mensajes riesgosos, puede usarse como capa ligera de clasificación de mensajes sospechosos en chats o formularios.
- Asistente conversacional local con tool calling: la plantilla Jinja incluye macros para parámetros de herramientas, lo que permite integrarlo en agentes locales con llama.cpp u Ollama que invoquen funciones.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ser un GGUF IQ4_XS de ~4 GB, puede ejecutarse en CPU con llama.cpp o en GPU consumer, útil para prototipos y entornos de desarrollo aislados.
- Evaluación de cuantizaciones: el repo sirve como referencia para comparar IQ4_XS con protección de tensores frente a los K-quants estándar del repo hermano, en pipelines de benchmarking de cuantización.

## Benchmarks y rendimiento

Datos copiados de la model card del modelo base (cifras pre-cuantización, referencia frente a Base Gemma 4 E2B):

| Tarea (unidad) | Conjunto | Base Gemma 4 E2B | Este modelo | Cambio |
|---|---|---|---|---|
| Complete (keystrokes saved per prompt) | chat | -1,148 | +0,443 | +1,591 [+1,512, +1,665] |
| Complete (keystrokes saved per prompt) | commit messages | -1,287 | +0,154 | +1,441 [+1,364, +1,513] |
| Fix (keystrokes saved per 100 words, 1 slip in 50) | chat | -218,6 | +10,4 | +229,3 [+208,5, +251,5] |
| Fix (keystrokes saved per 100 words, 1 slip in 50) | commit messages | -83,9 | +7,4 | +91,2 [+70,0, +116,2] |
| Fix (keystrokes saved per 100 words, 1 slip in 50) | real typos from commits | -121,3 | +3,6 | +124,9 [+100,7, +153,3] |
| Guard (balanced accuracy) | mixed messages | 0,866 | 0,895 | +0,029 [+0,016, +0,043] |
| Guard (risky messages held at 20 false holds per 1.000) | mixed messages | 78,1% | 95,1% | +19,1 pts [+10,4, +24,9] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB con cuantización IQ4_XS (el repo completo ocupa 4,0 GB, incluyendo todos los ficheros).
- GPU recomendadas: no disponible de forma explícita; por tamaño, cabe en GPUs consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en A100/H100 sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 6 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); compatible con endpoints según el tag endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ggufvault/keyboard-gemma4-e2b-i1-GGUF (este) | 4,63B (5,10B según card) | no disponible | apache-2.0 | GGUF IQ4_XS |
| ggufvault/keyboard-gemma4-e2b-GGUF | mismos | no disponible | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| makes-sense/keyboard-gemma4-e2b | mismos | no disponible | apache-2.0 | pesos originales (transformers) |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | pesos originales |

La comparativa se limita a la familia del propio modelo porque la información proporcionada no incluye alternativas de otros autores. El repo hermano con K-quants estándar permite comparar el perfil IQ4_XS con protección de tensores frente a cuantizaciones más convencionales.

## Limitaciones y advertencias

- Idioma: solo inglés declarado; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo afinado para autocompletado y corrección, su comportamiento fuera de ese dominio no está evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E2B-it puede tener sus propios términos que conviene revisar antes de producción.
- Las cifras de benchmarks son del modelo base pre-cuantización; la cuantización IQ4_XS puede introducir degradación no medida en la información disponible.
- La longitud de contexto no está documentada, lo que dificulta planificar integraciones con ventanas largas.
- El pipeline declarado es text-generation aunque los tags incluyen image-text-to-text; la capacidad multimodal no está confirmada en la información disponible.
- El tamaño del repo (4,0 GB) incluye varios ficheros; el fichero IQ4_XS individual es menor, pero no se detalla su tamaño exacto.
- La discrepancia entre parámetros del Hub (4,63B) y de la model card (5,10B) debe tenerse en cuenta al estimar requisitos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-i1-GGUF
- Modelo base: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Linaje upstream: https://huggingface.co/google/gemma-4-E2B-it
- Repo hermano con K-quants: https://huggingface.co/ggufvault/keyboard-gemma4-e2b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de entrenamiento: makes-sense/keyboard-train (referenciado en la model card)
- llama.cpp: https://github.com/ggml-org/llama.cpp
