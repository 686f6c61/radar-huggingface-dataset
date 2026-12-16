# GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K

## Resumen

LFM3-VL-2B-Uncensored-GGUF-Q6_K es una cuantización en formato GGUF (Q6_K) del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de un modelo de tipo image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto como salida. La variante "Uncensored" indica que se ha modificado el comportamiento de rechazo del modelo base, presumiblemente mediante técnicas de abliteration (la etiqueta "abliterix" aparece en los metadatos).

El modelo base pertenece a la familia LFM3 de LiquidAI, con aproximadamente 1.728 millones de parámetros (1,73B) según los metadatos del Hub. El repositorio contiene únicamente los pesos cuantizados en Q6_K junto con un proyector de visión en F16 (mmproj), con un tamaño total de descarga de aproximadamente 1,683 GiB. Está pensado para despliegue en entornos edge y consumer mediante llama.cpp u otros backends compatibles con GGUF.

Su relevancia radica en ofrecer un modelo de visión-lenguaje compacto (~1,7B parámetros) en formato cuantizado de alta precisión (Q6_K), lo que permite ejecutarlo en hardware modesto manteniendo una calidad cercana al modelo original, aunque con las advertencias de seguridad derivadas de la eliminación de mecanismos de rechazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-VL de LiquidAI; arquitectura exacta no especificada en la información) |
| Parámetros totales | 1.728.801.600 (~1,73B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q6_K (GGUF); proyector de visión en F16 |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (LFM3-VL-Q6_K.gguf) + mmproj-LFM3-VL-F16.gguf |
| Pipeline | image-text-to-text |
| Tamaño del repositorio | 1,8 GB (descarga ~1,683 GiB) |
| Modelo base | LiquidAI/LFM3-VL-2B |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los metadatos indican que se trata de un modelo multimodal de la familia LFM3-VL de LiquidAI, con 1,73B de parámetros, diseñado para tareas de image-text-to-text. La presencia de un proyector de visión separado (mmproj en F16) confirma una arquitectura típica de modelo visión-lenguaje con un codificador visual conectado a un modelo de lenguaje mediante un proyector.

La variante publicada por GCSA-AiLab es una cuantización Q6_K del modelo base, con modificaciones en el comportamiento de rechazo (etiqueta "abliterix", descrita como "Uncensored"). No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen + texto).
- Comprensión de imágenes y descripción de contenido visual (pipeline image-text-to-text).
- Conversación multi-turno (etiqueta "conversational").
- Soporte multilingüe limitado a inglés y chino.
- Comportamiento de rechazo debilitado o eliminado ("Uncensored"), lo que cambia la respuesta ante solicitudes que el modelo base rechazaría.
- Diseñado para entornos edge (etiqueta "edge"), con tamaño reducido apto para hardware limitado.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Descripción automática de imágenes en dispositivos edge: el modelo, con ~1,7B de parámetros en Q6_K, puede ejecutarse en hardware con recursos limitados para generar descripciones de imágenes en aplicaciones de accesibilidad o catalogación.
- Asistencia visual en aplicaciones móviles o embebidas: al caber en memoria de GPUs consumer y sistemas con poca VRAM, es adecuado para prototipos de asistentes que interpretan capturas o fotos.
- Procesamiento de documentos con imágenes en local: extracción de información de capturas, diagramas o fotografías sin depender de servicios en la nube.
- Investigación sobre alineación y seguridad: la variante "Uncensored" permite estudiar el efecto de la eliminación de mecanismos de rechazo en modelos multimodal compactos.
- Clasificación y anotación visual semiautomática: generación de etiquetas textuales para datasets de imágenes en inglés o chino.
- Experimentación con cuantización GGUF en pipelines de llama.cpp: útil para evaluar el impacto de Q6_K frente al modelo base en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 1,683 GiB en disco; en memoria se requiere algo más por el contexto y el proyector de visión F16. Una estimación razonable es de 2 a 3 GB de VRAM para contexto moderado, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la documentación. Por tamaño, debería caber en GPUs consumer como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores, así como en Apple Silicon.
- Cabe en consumer GPU: sí, previsiblemente en GPUs con 4 GB o más de VRAM, dado el tamaño del modelo cuantizado.
- Opciones de despliegue: llama.cpp (se indica que se requiere una build que soporte LFM3-VL y su proyector F16); oMLX se menciona en la model card como cliente de descarga. No se confirma compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-GGUF-Q6_K | ~1,73B | no disponible | imagen + texto | lfm1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1,73B | no disponible | imagen + texto | lfm1.0 | Hugging Face |
| Otros VLM compactos (p. ej. familias ~2B) | no disponible | no disponible | imagen + texto | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La modificación "Uncensored" debilita o elimina los mecanismos de rechazo del modelo base, lo que puede producir respuestas inapropiadas o inseguras; la propia model card advierte de revisar la calidad y seguridad de las salidas.
- Riesgo de alucinación inherente a modelos de ~1,7B parámetros, especialmente en tareas de razonamiento complejo o descripción visual detallada.
- Idiomas soportados limitados a inglés y chino; no se garantiza un buen rendimiento en castellano.
- La licencia lfm1.0 (LFM Open License v1.0) es "other": deben revisarse sus términos antes de uso comercial; no se detallan restricciones específicas en la información disponible.
- La model card indica que una descarga correcta no garantiza que el backend (oMLX u otro) pueda ejecutar el modelo; se requiere una build de llama.cpp compatible con LFM3-VL.
- El proyector de visión (mmproj F16) debe mantenerse junto al modelo para la entrada de imágenes; sin él, el modelo no procesa imágenes.
- No se documentan límites de contexto ni comportamiento en conversaciones largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Licencia (LFM Open License v1.0): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF-Q6_K/blob/main/LICENSE
- Guía original (README fuente): https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/blob/528aa4253b5483f6373878f7b71dcf73bace8971/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-GGUF/tree/528aa4253b5483f6373878f7b71dcf73bace8971
