# ambitionmagician/drbrentallenjensen-hunting

## Resumen

`ambitionmagician/drbrentallenjensen-hunting` es un ajuste fino (LoRA, rango 8 sobre las proyecciones de query y value) de SmolLM2-1.7B, publicado por Dr. Brent Allen Jensen dentro de su linea "Deep Archives" de Radical Blueprinting Research. El modelo está especializado en caza mayor histórica estadounidense: rastreo, rifles, vida de campamento y fauna, con el lenguaje y el vocabulario de los autores de finales del siglo XIX y principios del XX. El autor lo presenta como el primer modelo de lenguaje publicado sobre esta materia, si bien esa afirmación es suya y no está verificada externamente.

El ajuste se realizó sobre 1.024 pares de pregunta-respuesta de entrenamiento y 182 de validación, extraídos con un pipeline propio ("QA Miner") de obras de dominio público de Project Gutenberg: títulos de Theodore Roosevelt, la colección del Boone and Crockett Club editada junto a George Bird Grinnell, y textos de Ernest Thompson Seton. Se hizo una auditoría de fuga contra un examen sellado de 50 preguntas, sin solapamiento.

El artefacto distribuido es un GGUF cuantizado en Q4_K_M de 1.055.608.896 bytes (aproximadamente 0,98 GiB), pensado para ejecutarse en CPU o en GPU de consumo. El modelo se entrenó en formato instrucción/respuesta plano, no de chat, lo que condiciona cómo hay que construir los prompts. Su relevancia práctica es limitada fuera del nicho, pero sirve como ejemplo de ajuste fino de bajo coste sobre un modelo base pequeño para una tarea documental muy concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; no se detalla más en la model card) |
| Parametros totales | 1.711.376.384 (según metadatos del Hub) |
| Parametros activos | No aplica: no es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único artefacto publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle adicional del artefacto: `hunting-Q4_K_M.gguf`, 1.055.608.896 bytes, SHA-256 `2291e1c8cc26b9cd979e70d36ed8a54b2960eea5850caa6e49ad2a401f2b1a3d`. Tamaño total del repositorio: 1,1 GB. Descargas registradas en el Hub: 109. Fecha de creación: 2026-12-06; última actualización: 2026-12-30.

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1,7 mil millones de parámetros, y le aplica un ajuste fino LoRA con rango 8 sobre las proyecciones de query y value. Los adaptadores se fusionan con los pesos base y se convierten a GGUF mediante el pipeline de publicación del propio autor. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; tampoco se describen innovaciones técnicas por encima del ajuste LoRA estándar.

La singularidad está en el corpus. Las fuentes citadas son *The Wilderness Hunter* (1893) y *Hunting the Grisly and Other Sketches* (1902) de Roosevelt; *American Big-Game Hunting: The Book of the Boone and Crockett Club* (1893) y *Hunting in Many Lands* (1895), editados por Roosevelt y Grinnell; *American Big Game in Its Haunts* (1904), editado por Grinnell; y *Wild Animals I Have Known* (1898) y *Johnny Bear, and Other Stories from Lives of the Hunted* (1901) de Seton. Todos son de dominio público y se obtuvieron de Project Gutenberg. El conjunto de entrenamiento se convirtió a pares pregunta-respuesta y se sometió a una auditoría de fuga contra el examen sellado, con solapamiento cero declarado. No se indica si hubo técnicas de regularización, mezcla con datos generales para mitigar olvido catastrófico ni calibración posterior.

## Capacidades

- Generación de texto en inglés sobre temas de caza mayor, rastreo, armas de fuego de época, campamento y fauna norteamericana.
- Recuperación de conocimiento y estilo de sus fuentes de dominio público; el modelo responde con el registro y el vocabulario de los textos originales.
- Respuesta a preguntas factuales y de procedimiento formuladas en el esquema `Instruction: ...` / `Response:`.
- Formato instrucción/respuesta plano, no conversacional: no está entrenado para encadenar turnos de chat.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; no es una capacidad objetivo del ajuste.
- Capacidades multilingües: sólo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente documental para archivo histórico y museística: responder consultas sobre prácticas de caza de finales del siglo XIX usando el vocabulario de la época, útil para comisarios que redactan fichas y cartelas con terminología original.
- Generación de guiones y textos de ambientación para recreación histórica: producir descripciones de campamento, equipo y técnica con el registro de Roosevelt o Seton a partir de una pregunta breve.
- Apoyo a la investigación genealógica y familiar: contestar preguntas concretas sobre quién cazó qué, dónde y con qué armas según las fuentes del corpus, siempre que la pregunta pertenezca al dominio cubierto.
- Creación de contenido editorial de nicho: elaborar borradores de artículos divulgativos sobre caza histórica en inglés, revisables editorialmente, con un coste de inferencia muy bajo en hardware convencional.
- Fine-tuning de demostración y docencia: utilizarse como ejemplo reproducible de ajuste LoRA sobre 1,7B con 1.024 pares de entrenamiento, para enseñar el flujo completo de cuantización y auditoría de fuga.
- Clasificación o etiquetado temático en pipelines de texto histórico: usarlo en lotes para puntuar o agrupar pasajes de archivo digitalizados relacionados con fauna, caza y vida silvestre, aprovechando su especialización léxica.
- Ejecución local sin GPU en portátiles: el GGUF Q4_K_M de menos de 1 GB cabe en cualquier equipo y permite inferencia en CPU para prototipos o demostraciones sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación que aporta la model card es un "examen sellado" propio de 50 preguntas con métrica token-set F1, que no es un benchmark estandarizado:

| Modelo | Puntuación (token-set F1, examen sellado de 50 preguntas) |
|---|---|
| SmolLM2-1.7B (base) | 0,2324 |
| ckpt-200 | 0,3079 |
| ckpt-225 | 0,3071 |
| ckpt-250 | 0,3070 |
| ckpt-275 (este modelo) | 0,3082 |
| ckpt-300 | 0,3027 |

El umbral de aceptación declarado era base + 0,05 (0,2824) y ningún libro fuente por debajo del base; según el autor se cumplió. No hay MMLU, HumanEval, GSM8K ni comparación frente a terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB en Q4_K_M, más el overhead de contexto y de la librería; con el contexto por defecto del runtime suele bastar con menos de 2 GB.
- GPU recomendadas: cualquiera con 2 GB de VRAM o más. No requiere A100 ni H100; un mismo perfil cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 o GPUs integradas con memoria compartida.
- Cabe en GPU de consumo, incluidas tarjetas de gama baja con 2 GB, y ejecuta de forma notablemente usable en CPU.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio), además de la distribución del autor en Ollama como `ambitionmagician/drbrentallenjensen-hunting`. No se publican pesos en safetensors para vLLM o TGI, por lo que estos dos no son directamente utilizables.
- Latencia y throughput estimados: no disponibles. El tamaño del fichero (1,1 GB) y el contexto no documentado impiden estimar cifras fiables.

## Comparativa con modelos similares

No existen modelos comparables directamente en la misma categoría (LLM especializado en caza mayor histórica estadounidense) en la información disponible. Como referencia del ámbito generalista del mismo tamaño y familia, se ofrecen las alternativas de base:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-hunting | 1,71B | No disponible | F1 0,3082 en examen propio (50 preguntas) | Apache 2.0 | GGUF (HF y Ollama) |
| SmolLM2-1.7B (base) | 1,71B | No disponible en esta ficha | F1 0,2324 en el mismo examen | Apache 2.0 | Safetensors, GGUF y Ollama |
| Modelos generalistas de ~1-2B (p. ej. Qwen, Llama pequeños) | ~1-2B | No disponible | No comparable: no especializados | Distintas por modelo | Múltiples formatos |

Las alternativas generalistas no cubren la tarea específica y no tienen evaluación sobre este corpus, por lo que la comparación de rendimiento es únicamente válida frente a su propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus proviene de autores estadounidenses de finales del XIX y principios del XX y contiene visiones de la fauna, la caza y los pueblos indígenas propias de su época; cabe esperar reproducción de esos estereotipos.
- Riesgo de alucinación: ámbito de conocimiento muy estrecho y modelo base de 1,7B; es probable que invente detalles técnicos de armas, lugares o fechas fuera del corpus.
- Limitaciones de contexto e idioma: únicamente inglés; el contexto máximo no está documentado y puede depender del runtime con el que se despliegue el GGUF.
- Formato de instrucción plano: no usar plantillas de chat; los prompts deben seguir `Instruction: ...` / `Response:`. Fuera de ese formato los resultados no están validados.
- Evaluación limitada: los únicos datos de rendimiento son el examen sellado propio de 50 preguntas con token-set F1, no reproducido por terceros; la ganancia sobre el base es modesta (0,2324 → 0,3082).
- Restricciones de licencia: pesos bajo Apache 2.0 por herencia del modelo base; fuentes de dominio público. El autor reserva derechos de compilación y del paquete de entrenamiento, sin declarar más condiciones que las de la licencia del modelo.
- Estado del repositorio: cero likes y 109 descargas en el momento de consulta, con documentación mínima; no hay aviso de versionado ni de soporte. El mensaje del autor incluye enlaces promocionales a una tienda externa, ajenos a la ficha técnica.
- Cuantización única: sólo se distribuye Q4_K_M; no hay versión en fp16 ni en cuantizaciones mayores o menores para comparar pérdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-hunting
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Distribución en Ollama: `ambitionmagician/drbrentallenjensen-hunting`
- Tienda del autor (enlaces promocionales de la model card): https://drbrentallenjensen.gumroad.com
- Fuentes originales: Project Gutenberg (dominio público; no se proporcionan URL concretas en la documentación disponible)
- Papers, blogs y demos adicionales: no disponibles en la información consultada
