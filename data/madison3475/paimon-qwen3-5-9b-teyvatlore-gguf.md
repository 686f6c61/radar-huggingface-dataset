# Madison3475/Paimon-Qwen3.5-9B-TeyvatLore-GGUF

## Resumen
Paimon-Qwen3.5-9B-TeyvatLore-GGUF es un ajuste fino especializado en el universo de Genshin Impact, publicado por el usuario Madison3475 sobre la base Qwen/Qwen3.5-9B. El modelo responde encarnando al personaje Paimon y cubre la lore de Teyvat hasta la versión 7.3 (tareas principales, misiones de leyenda, eventos, libros, artefactos, armas, fichas de personaje y bestiario), con una orientación clara a la consulta enciclopédica en chino simplificado. El problema que resuelve es doble: por un lado, ofrece conocimiento denso y actualizado de la franquicia; por otro, separa el conocimiento objetivo de la personalidad del personaje mediante un entrenamiento en tres fases (CPT, SFT y DPO).

La relevancia práctica reside en que se distribuye en formato GGUF (un único archivo) y en cuantizaciones Q4_K_M y Q5_K_M, lo que permite ejecutarlo en GPUs de 8 GB de VRAM o incluso en CPU con 16 GB de RAM. Se apoya en la arquitectura híbrida de atención lineal Gated DeltaNet de la familia Qwen3.5 y conserva el congelado del torreón visual, de modo que puede complementarse con el `mmproj` del modelo original si se necesita entrada multimodal. El repositorio ocupa 12,2 GB y los pesos declarados en los metadatos del Hub suman 8.953.803.264 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated DeltaNet (Qwen3.5) |
| Parametros totales | 8.953.803.264 (8,95 B), según metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (la configuración de ejemplo usa -c 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M (~5,29 GB) y Q5_K_M (~6,05 GB) |
| Idiomas soportados | Chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / llama-server) |

## Arquitectura y entrenamiento
El modelo parte de **Qwen/Qwen3.5-9B**, una arquitectura híbrida que combina atención lineal Gated DeltaNet con atención clásica. El ajuste se realiza en tres etapas secuenciales. En la **Stage 1 (CPT, inyección de conocimiento)** se consume un corpus de 5,66 millones de caracteres de alta densidad compuesto por un 85 % de conocimiento íntegro de Teyvat y un 15 % de Wikipedia en chino simplificado para evitar el olvido catastrófico. La **Stage 2 (SFT)** utiliza 20.397 conversaciones depuradas, incluidas 400 de preguntas y respuestas de Paimon fuera del contexto del juego, destinadas a reproducir el registro verbal de la Paimon de las primeras versiones (Mondstadt y Liyue): vivaz, directa, propensa a enfadarse y aficionada al mora. La **Stage 3 (DPO)** aplica 537 pares de preferencia de alto contraste con sesgo de longitud cero para suprimir el tono de atención al cliente, las listas mecánicas en Markdown, las muletillas repetitivas y la alucinación leve.

Dos innovaciones destacan sobre una receta convencional. La primera es el **modo de pensamiento híbrido y conciso**: las etiquetas think se comprimen a un esquema de verificación objetiva, de 30 a 60 caracteres para hechos simples y de 100 a 180 para preguntas que cruzan varias fuentes, antes de pasar al registro de Paimon; con `--reasoning-budget 0` se obtiene salida directa con latencia cero. La segunda es el **tratamiento del system prompt**: durante el entrenamiento un 25 % de las muestras se vacían de system prompt, de modo que una conversación sin instrucción del sistema sigue activando la personalidad por defecto. El torreón visual permanece congelado durante todo el ajuste, y la model card recomienda combinar el archivo `mmproj` del Qwen3.5-9B original para reconocimiento de imágenes.

## Capacidades
- Generación de texto y consulta enciclopédica sobre la lore de Genshin Impact hasta la versión 7.3 (tareas de arconte, misiones de leyenda, eventos temporales, misiones del mundo, libros, artefactos, armas, fichas de personaje y bestiario).
- Razonamiento multihop conciso: verificación de cronología y de fuentes con el modo de pensamiento híbrido antes de responder.
- Preservación de personaje en respuesta abierta: registro de Paimon sin system prompt y con prompt opcional.
- Mecanismo de rechazo en tono de personaje ante datos erróneos, ajustes ficticios o contenido no implementado aún.
- Generación en chino simplificado; no se declaran otros idiomas.
- Soporte de tool calling y function calling: no disponible en la model card.
- Capacidades de agentes y razonamiento multi-paso en sentido amplio: no disponible (solo encadenamiento de consulta documental).
- Multimodalidad indirecta: el torreón visual se preserva congelado y puede activarse mediante el `mmproj` del modelo base.

## Casos de uso
- **Asistente de consulta de lore para jugadores**: el modelo responde preguntas sobre arcos argumentales, cronologías o relaciones entre personajes en chino, verificando primero la línea temporal con el modo de pensamiento híbrido (30-180 caracteres) y luego explicando en registro de Paimon.
- **Enciclopedia conversacional embebible en una web o foro**: desplegado con `llama-server` detrás de una API compatible con OpenAI, gestiona sesiones de preguntas encadenadas sobre Teyvat y sirve como backend de búsqueda semántica conversacional.
- **Chatbot temático para comunidad**: gracias al vaciado del 25 % de system prompts, puede ejecutarse sin instrucción de sistema y mantener el personaje en un chat de grupo o de discord.
- **Herramienta de guionista o creador de contenido**: sirve para contrastar coherencia de guiones o fanfics con la cronología oficial hasta la versión 7.3 y detectar inconsistencias.
- **Módulo de prefiltrado en pipelines de contenido**: con `--reasoning-budget 0` funciona como clasificador rápido de consultas sobre terminología de Teyvat, filtrando entradas antes de pasarlas a un modelo mayor.
- **Aplicación de escritorio con GPU de gama media**: con Q5_K_M (~6,05 GB) cabe en una GPU de 8 GB y ofrece inferencia a plena velocidad sin la latencia añadida del modo de pensamiento.
- **Entorno sin GPU (CPU con 16 GB de RAM)**: con Q4_K_M (~5,29 GB) y pensamiento desactivado es viable en portátiles modestos para consultas esporádicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: Q4_K_M ~5,29 GB y Q5_K_M ~6,05 GB en GGUF; con `-c 8192` el consumo real supera el tamaño del archivo por la caché KV, por lo que conviene reservar 1-2 GB adicionales.
- **GPU recomendadas**: la model card apunta a GPUs de 8 GB o más de VRAM como objetivo principal (por ejemplo, RTX 3060/4060 en modelos de 8 GB); no se citan A100, H100 ni otros aceleradores.
- **Consumer GPU**: sí entra en GPUs de consumo de 8 GB o más en las dos cuantizaciones publicadas.
- **CPU**: viable con 16 GB de RAM en Q4_K_M y `--reasoning-budget 0`.
- **Opciones de despliegue**: llama.cpp / `llama-server` como vía recomendada; la etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con Endpoints de Hugging Face; no se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no se publican cifras. La model card describe el modo `--reasoning-budget 0` como de latencia cero adicional, pero no aporta tokens por segundo.
- **Parámetros de muestreo sugeridos en el autor**: `--temp 0.75 --top-p 0.90 --repeat-penalty 1.08`, `-ngl 99`, `-c 8192`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paimon-Qwen3.5-9B-TeyvatLore-GGUF | 8,95 B | no disponible (ejemplos con 8192) | sin benchmarks publicados | Apache-2.0 | GGUF en Hugging Face y ModelScope |
| Qwen/Qwen3.5-9B (base) | 8,95 B | no disponible | no disponible | no disponible en esta información | Hugging Face |
| Otros ajustes de lore de Genshin Impact | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables específicos del mismo nicho en la información consultada.

## Limitaciones y advertencias
- **Sesgo e idioma**: entrenado exclusivamente sobre material en chino simplificado y sobre una única fama; las respuestas en castellano u otros idiomas no tienen garantía de calidad ni de conservación del personaje.
- **Riesgo de alucinación**: aunque el DPO suprime "leve" la alucinación y el modelo tiene un mecanismo de rechazo en tono de personaje, no hay garantía sobre hechos posteriores a la versión 7.3 ni sobre ajustes ficticios; verificar las respuestas críticas.
- **Dependencia de fuente**: los datos provienen de material de la franquicia; la model card declara que no se distribuyen textos extraídos de la descompilación del juego, pero el origen del corpus no se detalla.
- **Ventana de contexto**: no se declara explícitamente; las recetas de ejemplo usan 8192 tokens. Ventanas mayores cargan más memoria y podrían degradar la precisión.
- **Licencia y derechos de terceros**: los pesos se publican con Apache-2.0, pero el personaje Paimon y la propiedad intelectual de Teyvat pertenecen a miHoYo/HoYoverse. El autor lo declara como proyecto no comercial de investigación y fan, de modo que el uso comercial del personaje o de la marca no está cubierto.
- **Mantenimiento**: el repositorio tiene 0 descargas y 0 me gusta en el momento de la ficha; es un proyecto recién creado (31 de diciembre de 2026) y sin garantía de soporte.
- **Configuración obligatoria para desarrollo**: los parámetros de muestreo sugeridos y el presupuesto de razonamiento afectan mucho al registro y a la latencia; no reproducir sin ellos.

## Enlaces
- [Hugging Face: Madison3475/Paimon-Qwen3.5-9B-TeyvatLore-GGUF](https://huggingface.co/Madison3475/Paimon-Qwen3.5-9B-TeyvatLore-GGUF)
- [ModelScope: Madison3475/Paimon-Qwen3.5-9B-TeyvatLore-GGUF](https://modelscope.cn/models/Madison3475/Paimon-Qwen3.5-9B-TeyvatLore-GGUF)
- Modelo base: [Qwen/Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B)
- Proyecto llama.cpp: [https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- LLaMA-Factory (agradecido en la model card, sin URL explícita): [https://github.com/hiyouga/LLaMA-Factory](https://github.com/hiyouga/LLaMA-Factory)
- Paper o blog del modelo: no disponible
- Demo: no disponible
