# DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen
Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B realizado por DavidAU. El modelo base tiene aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token (según la nomenclatura A3B), y este derivado añade un sistema propietario de "Turbo Brilliance 2.0" que organiza la interacción en multitud de modos de razonamiento e instruct, además de constructos de personalidad.

El modelo elimina los mecanismos de rechazo del modelo base ("uncensored" y "abliterated") y se orienta a usos de generación creativa, rol, razonamiento y desarrollo. Declara un contexto máximo de un millón de tokens, aunque la propia model card advierte que el uso práctico de QA_K_M con 100.000 tokens consume unos 23,3 GB de VRAM más el módulo ngram de 14 GB en RAM o SSD.

Es relevante por su volumen de descargas y por la combinación de un modelo MoE moderno con un sistema de control de modos en el prompt, pero también por el riesgo asociado: es un derivado de terceros, sin evaluación independiente publicada, con licencia apache-2.0 heredada del modelo base y nombres de versión internos inconsistentes (la card menciona "2.0" y "2.01").

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (qwen4_moe, basada en transformers); detalles internos de atención no disponibles |
| Parámetros totales | 56.823.261.843 según metadatos del Hub (modelo base denominado 35B-A3B) |
| Parámetros activos | no disponible (no se indica cifra concreta; el nombre del base sugiere ~3B) |
| Longitud de contexto | Hasta 1.000.000 de tokens (máximo declarado por el autor); uso práctico de 100.000 tokens en cuantización Q4_K_M |
| Tipos de cuantización | BF16 (pesos con ngram separado de 41 GB), GGUF Q4_K_M y otras derivadas de llama.cpp/Ollama; no se listan más |
| Idiomas soportados | 16: ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF; también compatible con el pipeline image-text-to-text de transformers |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 113,7 GB |
| Fecha de creación / actualización | 11 de diciembre de 2026 / 29 de diciembre de 2026 |
| Descargas / likes | 1.435 / 44 |

## Arquitectura y entrenamiento
El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen 4 con módulo de visión, ya que está registrado con pipeline image-text-to-text. La arquitectura interna (número de expertos, top-k de enrutamiento, dimensiones de capas, tipo de atención) no se detalla en la información disponible.

El autor indica que el ajuste se realizó con Unsloth sobre "Heavy Deckard Datasets", cinco conjuntos de datos propios y artesanales, mediante entrenamiento local en Linux for Windows. Se describe como un ajuste ligero que afecta al razonamiento, la salida y el "carácter" del modelo, complementado con el sistema "Turbo Brilliance 2.0" que el autor presenta como un refuerzo de rendimiento y de desbloqueo del potencial del modelo base. La model card menciona además:

- 27 modos de razonamiento, 27 de instruct y 9 de Xhigh dentro de Turbo Brilliance.
- 15 constructos de IA (de 2.000 a 4.000+ tokens cada uno), 5 constructos "Super AI" y 21 constructos "AGI" creados dinámicamente.
- Un sistema de ayuda interactiva activado escribiendo "help" en el chat.
- Instrucciones de control de modo en el prompt o vía API, compatible con protocolos estándar de vLLM según el autor.

No se han publicado detalles sobre composición exacta de los datasets, número de tokens de entrenamiento, uso de RLHF, DPO ni la metodología concreta de "abliteration".

## Capacidades
- Generación de texto y razonamiento multimodal (image-text-to-text) según el pipeline declarado.
- Modos conmutables de razonamiento: instruct (sin tokens de razonamiento), low reasoning, high reasoning y Xhigh reasoning, seleccionables en el prompt o por API.
- Etiquetas think para gestionar el modo de razonamiento del modelo.
- Generación de código y asistencia técnica en el modo "coder" y mediante los constructos de IA.
- Escritura creativa, ficción, narrativa de todos los géneros y roleplay, con constructos de personaje de 2.000 a 4.000+ tokens.
- Constructos AGI y Super AI que combinan personalidades, habilidades y estilos de razonamiento según el prompt.
- Soporte de tool calling, agentes y harness (etiquetado y apuntado en la card; sin benchmarks que lo verificen).
- Multilingüismo en 16 idiomas (incluido español).
- Comportamiento "uncensored"/abliterated, sin mecanismos de rechazo del modelo base.

## Casos de uso
- Atención al cliente automatizada: el modelo se puede desplegar con vLLM o llama.cpp en modo instruct (sin tokens de razonamiento) para mantener conversaciones multi-turno con hasta 100.000 tokens de contexto efectivos en Q4_K_M, con menor latencia al no generar razonamiento intermedio.
- Generación de código en producción: si el soporte de tool calling se confirma en pruebas propias, podría integrarse en pipelines de CI/CD para generación de tests, revisión y explicación de código, eligiendo el modo "coder" o los constructos de programador.
- Escritura creativa y ficción a escala: el modelo ofrece constructos de personaje y estilos narrativos de 2.000 a 4.000+ tokens, útiles en pipelines para escribir capítulos largos con coherencia de personaje mantenida en ventanas de contexto amplias.
- Asistente de investigación y análisis documental: con contexto declarado de hasta 1M de tokens y 16 idiomas, permite resumir y extraer conclusiones de grandes volúmenes de documentos en bucle de razonamiento Xhigh, aunque el coste de memoria limita el despliegue a máquinas con suficiente VRAM/RAM.
- Prototipado de agentes: el modo "Agent AI Construct" y el soporte de harness permiten construir agentes de larga duración (multi-step) con planificación intermedia; requiere evaluar en pruebas propias la fiabilidad de tool calling, ya que no hay benchmarks publicados.
- Docencia y tutoría: el constructo "Universal Teacher AI Construct" está pensado para explicar materias paso a paso; adecuado para prototipos educativos, siempre que se audite la precisión con datasets propios debido al riesgo de alucinación.
- Generación multimodal inicial: al ser pipeline image-text-to-text, se puede usar como punto de partida para pruebas de descripción de imágenes y razonamiento visual, aunque no se detallan métricas de su calidad.
- Redacción sin restricciones en dominios de ficción y creatividad: el ajuste abliterated evita rechazos en narrativa sensible, útil en prototipos editoriales con supervisión humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card menciona "más de 200 t/s (Q4_K_M)" como cifra orientativa del autor, pero no aporta protocolo ni hardware de medición, ni comparativas con el modelo base o alternativas.

## Requisitos de hardware
- VRAM estimada para inferencia (Q4_K_M): ~23,3 GB con 100.000 tokens de contexto según la model card, más el módulo ngram de ~14 GB que puede residir en RAM o SSD. Los pesos BF16 originales ocupan 114 GB (incluidos 41 GB de ngram BF16).
- GPU recomendadas: no indicadas por el autor. Por tamaño y contexto, se requeriría al menos una GPU con 24 GB (RTX 4090, L40S) para Q4_K_M con contexto reducido, y configuraciones multi-GPU (2xA100 40 GB, H100) para contextos largos o BF16.
- Compatibilidad con GPU de consumo: sí en quantizaciones bajas (Q4_K_M o inferiores); con contexto largo queda muy ajustado en GPUs de 24 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Unsloth y vLLM son mencionados por el autor como compatibles; también transformers por el pipeline image-text-to-text.
- Latencia y throughput: el autor declara "más de 200 t/s (Q4_K_M)" sin hardware de referencia.
- El repositorio de 113,7 GB exige almacenamiento y ancho de banda considerables para descargar pesos completos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~35B-A3B según nombre; 56,8B totales en metadatos del derivado | Hasta 1M declarado para el derivado | no disponible | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x (este) | 56,8B totales en metadatos; activos no disponibles | 1.000.000 tokens declarados | no disponible | Apache 2.0 | Hugging Face (DavidAU) |
| Otros derivados de Qwen4-35B-A3B | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No se conocen en la información proporcionada otros modelos directamente comparables de terceros ajustados sobre Qwen4-35B-A3B. La comparación se limita al modelo base y a una entrada genérica para la categoría.

## Limitaciones y advertencias
- Sesgos: al derivar de Qwen4-35B-A3B y eliminarse los mecanismos de rechazo ("uncensored"/"abliterated"), pueden aflorar sesgos y contenido inapropiado en prompts ambiguos; debe filtrarse y supervisarse en producción.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones externas. La model card es de naturaleza promocional y presenta afirmaciones no verificables ("SOTA", "AGI constructs", "200x").
- Sistema propietario de prompts: los modos Turbo Brilliance y constructos se aplican a través de prompts y tokens de sistema; su comportamiento podría degradarse si se cambia el template de chat, y no hay documentación técnica formal.
- Contexto declarado de 1M de tokens: no se acompaña de pruebas de calidad a esa longitud; el coste de memoria y la degradación por longitud no están documentados.
- Inconsistencia de versión: la ficha menciona "2.0" y "2.01" en la model card, y varios nombres de build alternativos ("Q4KM", "2.01", "Heavy Deckard"), lo que complica la trazabilidad.
- Licencia: Apache 2.0 heredada del base; uso comercial permitido, pero al estar "abliterated" conviene revisar las condiciones de los datasets de ajuste, no detallados.
- Tool calling y agentes: mencionados como capacidades, pero sin benchmarks ni instrucciones de formato; requiere pruebas propias antes de uso en producción.
- Modelo multimodal: el pipeline es image-text-to-text, pero la card no documenta la calidad de la visión ni ejemplos de evaluación.
- Tamaño y costes de despliegue: 113,7 GB de repositorio y 14 GB de ngram adicional complican la inferencia en entornos limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Perfil del autor: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- Modelos tendencia del autor: https://huggingface.co/models?sort=trending&search=DavidAU
- Preguntas frecuentes y soporte: https://huggingface.co/DavidAU/support
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Unsloth (mencionado en tags): https://github.com/unslothai/unsloth
- Repositorio de vLLM (mencionado en la card): https://github.com/vllm-project/vllm
- Repositorio de llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
