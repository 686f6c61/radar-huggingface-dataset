# Amir64657/Nexora-1.5B-GGUF

## Resumen

Nexora-1.5B-GGUF es una versión cuantizada en formato GGUF del modelo Nexora, un ajuste fino (fine-tuning) del conocido Qwen2.5-1.5B-Instruct de Alibaba. Lo publica el usuario Amir64657 bajo la etiqueta del equipo "Open Nexora", y está pensado como asistente conversacional bilingüe en inglés y persa (farsi). El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con aproximadamente 1.540 millones de parámetros y una ventana de contexto de 32.768 tokens (la nativa de Qwen2.5-1.5B).

La relevancia de esta ficha es limitada: se trata de una publicación con cero descargas y cero likes en el momento de la consulta, sin model card técnica más allá de una línea descriptiva, y sin benchmarks publicados. Es útil, eso sí, como ejemplo de cómo un modelo base pequeño y bien documentado (Qwen2.5-1.5B-Instruct) sirve de punto de partida para ajustes finos comunitarios orientados a un idioma concreto, en este caso el persa.

Al estar en formato GGUF y licencia Apache 2.0, el modelo es desplegable en CPU y GPU de consumo mediante llama.cpp u Ollama, lo que lo hace accesible para prototipos locales. No obstante, la ausencia de evaluación publicada obliga a tratarlo con cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,54 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | GGUF (el repo pesa 1,0 GB; variantes concretas no detalladas) |
| Idiomas soportados | fa (persa), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención por ventana deslizante combinada con atención completa, normalización RMSNorm, activación SwiGLU y embeddings atados. El modelo base fue preentrenado por Alibaba con un corpus multilingüe de billones de tokens y posteriormente alineado mediante instrucciones y preferencias (SFT y optimización de preferencias). Sobre esa base, el autor de Nexora aplicó un ajuste fino adicional, presumiblemente orientado a conversación en persa e inglés, aunque la model card no detalla el dataset, el número de tokens de ajuste ni la metodología (no se indica RLHF, DPO ni LoRA).

La innovación técnica de esta publicación no está en la arquitectura, sino en el empaquetado: la conversión a GGUF permite ejecución en CPU y GPU de consumo mediante llama.cpp. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones propias. El repo ocupa 1,0 GB, lo que sugiere una única cuantización de pesos (probablemente Q8_0 o similar) o un conjunto reducido de variantes.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y persa.
- Razonamiento básico e instrucciones de complejidad media, heredadas del modelo base Qwen2.5-1.5B-Instruct.
- Generación de código y matemáticas elementales, limitada por el tamaño del modelo.
- Soporte de tool calling / function calling heredado del formato de chat de Qwen2.5 (no verificado en el ajuste fino).
- Capacidad multilingüe limitada a fa y en según la model card.
- No se documenta modo de razonamiento extendido (thinking), visión, audio ni otras capacidades especiales.

## Casos de uso

- Asistente conversacional en persa para atención al cliente: el modelo puede mantener diálogos multi-turno en farsi e inglés, adecuado para empresas que atienden a diáspora iraní, aunque requiere validación previa por la falta de benchmarks.
- Prototipado local en portátil: al ser GGUF de 1,0 GB, cabe en CPU y en GPU de consumo, lo que permite iterar en un cuaderno sin infraestructura cloud.
- Traducción asistida fa-en en dominios acotados: útil para borradores de correos o documentación interna, siempre con revisión humana.
- Generación de respuestas FAQ: para bases de conocimiento cerradas donde el contexto se inyecta en el prompt y el modelo reformula en persa o inglés.
- Educación y práctica de idiomas: como tutor conversacional de bajo coste en farsi e inglés.
- Filtrado y clasificación de texto en pipelines: el modelo puede etiquetar o resumir textos cortos en ambos idiomas como paso previo a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,0-1,5 GB para la cuantización incluida en el repo; en FP16 serían unos 3,1 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); para mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU con 4 GB o más, e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (previa conversión a safetensors), TGI (previa conversión).
- Latencia y throughput: no disponibles; para un modelo de 1,5 B en GGUF se espera decodificación interactiva en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nexora-1.5B-GGUF | 1,54 B | no disponible (base: 32.768) | Apache 2.0 | GGUF en HF | Ajuste fino comunitario fa/en, sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Apache 2.0 | safetensors y GGUF en HF | Modelo base, ampliamente evaluado |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 | Llama 3.2 Community License | safetensors y GGUF | Multilingüe, requiere aceptar licencia |
| Gemma 2 2B IT | 2,6 B | 8.192 | Gemma Terms of Use | safetensors y GGUF | Buen rendimiento en inglés, licencia restrictiva |

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia de que el ajuste fino mejore al modelo base en persa o inglés.
- Riesgo elevado de alucinación, inherente a modelos de 1,5 B y agravado por la falta de evaluación.
- Sesgos desconocidos: el dataset de ajuste fino no está documentado, por lo que no se puede auditar su composición.
- Contexto efectivo no verificado: aunque el modelo base soporta 32.768 tokens, el ajuste fino puede degradar el uso de contextos largos.
- Cobertura idiomática limitada a fa y en; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar también las condiciones del modelo base.
- Publicación con cero descargas y cero likes: no hay comunidad que valide su calidad ni reporte errores.
- Fecha de creación futura en los metadatos (2026-12-14), lo que sugiere posible error de registro o republicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amir64657/Nexora-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
