# KernelMedia/marquee-ai

## Resumen

Marquee es un modelo de lenguaje especializado en generación de recomendaciones para servidores de medios autoalojados (Plex, Jellyfin). Desarrollado por KernelMedia, parte del modelo base Qwen3-4B-Instruct-2507 (versión cuantizada de Unsloth) y se ajusta para una tarea muy concreta: dado un ítem de una biblioteca, decidir qué filas de recomendaciones mostrar, en qué orden y con qué título, devolviendo referencias por índice a candidatos que le proporciona un recuperador externo.

La arquitectura subyacente es un transformer denso de 4B parámetros con ventana de contexto de 6144 tokens, distribuido en formato GGUF (Q6_K) y safetensors. Su relevancia radica en el enfoque de diseño: el modelo no elige los ítems (eso lo hace un retriever mediante similitud de embeddings y metadatos compartidos de reparto, equipo y franquicia), sino la estructura editorial de las filas. Al responder con índices sobre candidatos ya filtrados, la alucinación de títulos inexistentes es estructuralmente imposible.

La versión 1.5 amplía la cobertura a películas, series, álbumes, pistas, libros y audiolibros, e incorpora filas temáticas festivas (Navidad, Halloween, Acción de Gracias, etc.) con control de edades de espectador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 6144 tokens |
| Tipos de cuantizacion | GGUF Q6_K (distribución principal); safetensors del modelo base |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (marquee-media-q6_k.gguf) y safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros ajustado mediante instrucciones. KernelMedia realiza un ajuste específico (fine-tuning) para la tarea de estructuración de filas de recomendación, con un contrato de salida versionado ("contract v1") que define el formato JSON de respuesta: tipo de fila, título y referencias por índice a los candidatos recibidos.

El entrenamiento se centra en tres capacidades: selección y ordenación de filas editoriales (thematic, franchise, director, cast, crew), generación de títulos de fila coherentes y agrupación de conjuntos festivos con restricciones de edad. El modelo base aporta el razonamiento y la generación estructurada; el ajuste añade el dominio específico de medios y el contrato de salida. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

Una innovación destacable es el diseño anti-alucinación: el modelo nunca ve identificadores de ítems, solo índices numéricos de la lista de candidatos, de modo que no puede inventar títulos ausentes de la biblioteca. El pipeline combina un retriever (similitud de embeddings y metadatos) con el modelo generador de filas, y el servicio `marquee serve` orquesta ambos.

## Capacidades

- Generación de filas de recomendación estructuradas en JSON para bibliotecas de medios (películas, series, álbumes, pistas, libros, audiolibros).
- Selección y ordenación de filas por tipo: temática, franquicia, director, reparto y equipo.
- Generación de títulos de fila ("Shows like The Sopranos", "More from Tim Van Patten").
- Filas temáticas festivas (Navidad, Halloween, Acción de Gracias, Año Nuevo, San Valentín, Pascua, 4 de julio, San Patricio, Janucá, Día de la Madre, Día del Padre, Día de Muertos, Año Nuevo Lunar) con separación por medio (películas, TV o canciones, nunca mezclados).
- Control de edades de espectador: cada título tiene una edad mínima recomendada (22.000 basadas en clasificaciones oficiales MPA, BBFC, FSK; el resto estimadas) y los perfiles infantiles solo reciben títulos adecuados.
- Enlaces cruzados entre medios: un libro enlaza con su audiolibro, una película con su banda sonora y con el libro en que se basa, una pista con su álbum.
- Soporte de salida estructurada y contrato de respuesta versionado.
- Manejo de títulos ambiguos: devuelve HTTP 409 con los candidatos en lugar de adivinar.
- Capacidades multilingües limitadas al inglés.
- No dispone de tool calling, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- **Servidor de medios autoalojado (Plex/Jellyfin):** el modelo genera las filas de "recomendados" en la interfaz del servidor a partir de la biblioteca del usuario, con latencia de ~1 s por petición en una RTX 3060 y respuestas en caché instantáneas. Es su caso de uso principal y el único para el que está diseñado.
- **Recomendaciones de música y libros:** con el catálogo ampliado de 1,60 millones de ítems (170k películas, 22,5k series, 100k álbumes, 1,21M pistas, 98k libros), el modelo genera filas como "Albums like OK Computer" o enlaza un libro con su audiolibro, usando datos de 314k artistas (éxitos, artistas similares, géneros, estados de ánimo).
- **Perfiles infantiles con control de edad:** el modelo filtra por edad mínima adecuada en filas festivas y recomendaciones regulares, manteniendo títulos infantiles fuera de filas de terror, lo que permite ofrecer catálogo seguro a perfiles de menores sin lógica adicional en el cliente.
- **Curaduría temática estacional:** para campañas de Navidad o Halloween, el modelo agrupa los candidatos que pertenecen a filas temáticas coherentes ("Family Halloween", "Halloween Horror") a partir de los conjuntos festivos precalculados, reduciendo el trabajo manual de configuración de colecciones.
- **Integración en pipelines de descubrimiento de contenido:** mediante la API HTTP (`POST /recommend`) con parámetros `seed_id` o `title`, `year`, `media_type`, `row_size`, `owned_only` y `semantic_k`, el modelo puede alimentar frontends web o aplicaciones móviles propios que necesiten filas de recomendación sin implementar lógica editorial.
- **Bibliotecas con títulos ambiguos o remakes:** el modelo devuelve un 409 con los candidatos coincidentes (por ejemplo, 22 ítems para "Macbeth") en lugar de elegir al azar, lo que permite al cliente desambiguar por año o tipo de medio antes de reintentar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona que "las recomendaciones regulares no cambian en calidad (mismas puntuaciones de holdout que v1.4)", pero no se proporcionan cifras concretas de dichas puntuaciones ni comparaciones con otros modelos.

## Requisitos de hardware

- **VRAM:** ~4,7 GB con Q6_K a contexto de 6144 tokens. Funciona en tarjetas de 6 GB o en CPU.
- **RAM:** ~2,5 GB para el índice del catálogo de 195.000 títulos (la versión ampliada de 1,60M ítems requiere ~4 GB de RAM).
- **Disco:** ~3,3 GB de modelo + ~240 MB de catálogo + ~300 MB de embeddings (la descarga completa con catálogo ampliado ocupa ~3,6 GB; el repositorio completo, 25,6 GB).
- **GPU recomendadas:** RTX 3060 (latencia ~1 s por petición); cualquier GPU con 6 GB o más de VRAM; también ejecutable en CPU.
- **Opciones de despliegue:** Ollama (`ollama create marquee -f Modelfile`), servicio propio `marquee serve`, y compatible con endpoints (tag `endpoints_compatible`). El paquete `marquee-ai` se instala con `pip install marquee-ai`.
- **Latencia y throughput:** ~1 s por petición en RTX 3060; respuestas en caché instantáneas. No se dispone de datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marquee (KernelMedia) | 4B | 6144 | Recomendación estructurada para servidores de medios | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en esta ficha | Generación de texto general | Apache 2.0 | Hugging Face, Ollama |
| Modelos de recomendación generalistas | No disponible | No disponible | Recomendación genérica | Variable | No disponible |

No se dispone de información sobre modelos comparables específicos de recomendación para servidores de medios. El modelo base Qwen3-4B-Instruct-2507 es el único punto de referencia directo: Marquee hereda su tamaño y licencia, pero sustituye la generación de texto general por un contrato de salida estructurado y un dominio acotado.

## Limitaciones y advertencias

- **El modelo por sí solo no es útil:** requiere un retriever externo que seleccione los candidatos y un catálogo con embeddings; sin ellos no puede generar recomendaciones. La documentación lo advierte explícitamente ("The model alone does nothing useful").
- **Solo inglés:** el modelo está entrenado y etiquetado únicamente para inglés (`language: [en]`); no se garantiza calidad en otros idiomas.
- **Dependencia del catálogo:** la calidad de las recomendaciones depende de la cobertura y precisión del catálogo (195k títulos en la versión básica, 1,60M en la ampliada) y de los metadatos de reparto, equipo y franquicia.
- **Edades estimadas:** 22.000 edades provienen de clasificaciones oficiales (MPA, BBFC, FSK), pero el resto son estimaciones; pueden existir errores en títulos poco documentados.
- **Títulos ambiguos:** el modelo devuelve 409 en lugar de adivinar, lo que exige lógica de desambiguación en el cliente (pasar `seed_id` o restringir por año/tipo de medio).
- **Riesgo de alucinación:** estructuralmente nulo para títulos (el modelo solo devuelve índices de candidatos), pero los títulos de fila generados y la agrupación temática podrían ser imprecisos en casos límite.
- **Licencia Apache 2.0:** permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse para despliegues comerciales.
- **Recuento de parámetros sin verificar:** el tamaño del repositorio (25,6 GB) no debe interpretarse como tamaño de pesos; la inferencia se realiza con GGUF Q6_K de ~3,3 GB.
- **Contexto limitado a 6144 tokens:** suficiente para la tarea de estructuración de filas, pero restrictivo si se intentara reutilizar para otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KernelMedia/marquee-ai
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- Paquete Python: `pip install marquee-ai` (no se proporciona URL del repositorio en la información disponible)
