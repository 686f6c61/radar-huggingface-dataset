# fedegr/zm6

## Resumen

`fedegr/zm6` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen3.5-4B` orientado a la toma de decisiones, publicado por el usuario `fedegr` el 1 de enero de 2027. El autor lo describe como un "Zils d3-mini decision body (outcomes fine-tune)": parte del modelo intermedio `geomslayer/zils-d3-mini-w53` (revisión `31bdbd9c63a42ec672a267bd89ff8c5b440538ab`), que a su vez deriva de `zils-ai/z3-mini-weekly`, y aplica sobre él un LoRA de rango 16 fusionado a escala 1,25 en los pesos de lenguaje.

El problema que aborda es la clasificación y predicción de resultados ("outcomes") sobre elementos de decisión: anuncios de categoría primaria de arXiv, revisiones de Wikipedia Articles for Creation, reversiones de ediciones de Wikipedia y de Wikidata, y filas de exámenes de decisión del proxy Zils. Se trata de un modelo de decisión de propósito bastante específico, no de un asistente generalista, aunque conserva la arquitectura y el conocimiento del Qwen3.5-4B subyacente.

Su relevancia es limitada a fecha de publicación: el repositorio tiene 0 descargas y 0 likes, no incluye pipeline declarado, no detalla idiomas soportados y no publica benchmarks. La información disponible es escasa y proviene exclusivamente de los metadatos del Hub y de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (detalle de capas y atención: no disponible) |
| Parametros totales | 4.539.265.536 (~4,54 mil millones, según metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (no declarados en la model card ni en los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3.5-4B`, un transformer de aproximadamente 4,54 mil millones de parámetros. El autor no documenta detalles de capas, cabezas de atención, mecanismos de atención lineal o decodificación especulativa; la única información arquitectónica concreta es la herencia del modelo base y la aplicación de un LoRA de rango 16 fusionado en los pesos de lenguaje con factor de escala 1,25 sobre el checkpoint `geomslayer/zils-d3-mini-w53`.

El entrenamiento se realizó sobre tres bloques de datos: (1) ítems resueltos de "Zils Outcomes" generados con `python -m zils.current` a partir de fuentes públicas, con etiquetas tal como se resolvieron (anuncios de categoría primaria de arXiv, metadatos bajo CC0; revisiones de Wikipedia Articles for Creation y reversiones de ediciones de Wikipedia, texto bajo CC BY-SA 4.0 con atribución mediante la URL de origen de cada ítem; y algunas reversiones de Wikidata bajo CC0); (2) filas de decisión públicas de los exámenes proxy de Zils, con objetivos suaves (*soft targets*) procedentes de un ajuste fino anterior de este mismo cuerpo; y (3) ítems de decisión escritos con la receta `author_exam.py` de Zils, entrenados únicamente con objetivos suaves del *soup* semanal 2026-w53 y de este *soup*, sin usar sus etiquetas escritas. El autor indica explícitamente que no se empleó material de GitHub ni de Stack Exchange. No se documenta el número de tokens de entrenamiento, la composición porcentual de cada bloque ni el uso de RLHF o DPO.

## Capacidades

- Clasificación y predicción de resultados de decisión sobre ítems estructurados (anuncios de arXiv, revisiones de AfC, reversiones de Wikipedia y Wikidata, exámenes proxy de Zils).
- Generación de texto en la medida en que la conserve el modelo base Qwen3.5-4B; el autor no documenta capacidades generativas específicas tras el ajuste.
- Razonamiento de un solo paso orientado a etiquetas de decisión mediante objetivos suaves; no se documenta modo de razonamiento extendido ni etiquetas think.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no declarados).
- Capacidades especiales (visión, audio, thinking mode): no documentadas.

## Casos de uso

- Moderación de revisiones en Wikipedia: el modelo puede puntuar propuestas de Articles for Creation y predecir si una revisión se aceptará o rechazará, aprovechando que su entrenamiento incluye revisiones reales de AfC con etiquetas resueltas.
- Detección de reversiones en Wikipedia y Wikidata: puede clasificar ediciones candidatas a revertirse, útil en paneles de control de calidad de ediciones o en herramientas de patrullaje comunitario.
- Triaje de anuncios de arXiv: clasificar envíos por categoría primaria y señalar posibles discrepancias entre la categoría declarada y la asignada, con datos de metadatos arXiv usados durante el ajuste.
- Evaluación automática de ítems de examen de decisión: el modelo puede asignar objetivos suaves a nuevas filas de exámenes proxy, integrándose en el pipeline `zils.current` como anotador auxiliar.
- Investigación en métodos de ajuste fino con objetivos suaves: el checkpoint sirve como referencia reproducible de una receta LoRA (rango 16, escala 1,25) sobre un modelo base de 4,5B con datos de decisión etiquetados débilmente.
- Pipelines internos de decisión binaria o multicategoría: al ser un modelo de ~4,5B bajo Apache-2.0 y con pesos safetensors, puede desplegarse en infraestructura propia para tareas de clasificación de bajo coste, siempre que se valide su calidad en el dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación del modelo; como referencia orientativa para un transformer de ~4,54B parámetros en precisión de 16 bits, cabe esperar en torno a 9-10 GB de VRAM (pesos más caché de clave/valor), y del orden de 3-4 GB en cuantizaciones de 4 bits, aunque el autor no publica cuantizaciones.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo encaja en GPUs de gama alta de consumo como RTX 4090 (24 GB) o RTX 3090 en FP16, y en GPUs de datacenter como A100, H100 o L40S con holgura.
- ¿Cabe en GPU de consumo? Sí en GPUs con 12-24 GB en FP16/BF16; en GPUs de 8 GB sería necesario cuantizar, y el repositorio no incluye versiones GGUF.
- Opciones de despliegue: al ser pesos safetensors compatibles con la familia Qwen3.5, cabría esperar soporte en vLLM y TGI, y conversión a GGUF para llama.cpp u Ollama, aunque el autor no lo documenta. No hay archivos GGUF ni configuración de despliegue en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `fedegr/zm6` | ~4,54B | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste de decisión sobre Zils d3-mini |
| `geomslayer/zils-d3-mini-w53` | No disponible en la información | No disponible | No disponible | Hugging Face (revisión 31bdbd9c) | Modelo intermedio del que parte `zm6` |
| `Qwen/Qwen3.5-4B` | ~4B | No disponible en la información | No disponible en la información | Hugging Face | Modelo base generalista |

No se dispone de datos de rendimiento comparativo ni de otros modelos de decisión directamente comparables con información verificable en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento mezcla fuentes con licencias y sesgos propios (metadatos de arXiv, Wikipedia, Wikidata) y el autor no publica análisis de sesgo.
- Riesgo de alucinación: no evaluado; al tratarse de un fine-tune de clasificación de decisiones, las salidas pueden ser etiquetas plausibles pero incorrectas, y no hay validación en benchmarks.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; los datos de entrenamiento son de fuentes principalmente en inglés.
- Restricciones de licencia: el modelo se publica bajo Apache-2.0, pero los datos derivados de Wikipedia están bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartición si se redistribuyen derivados; el autor indica que la atribución se hace mediante la URL de origen de cada ítem.
- Objetivos suaves sin etiquetas verificadas: parte del entrenamiento usa objetivos suaves procedentes de ajustes finos anteriores, lo que puede propagar errores de esos modelos.
- Estado del repositorio: 0 descargas, 0 likes, sin pipeline declarado y actualizado apenas un minuto después de su creación; no hay evidencia de uso en producción ni de validación independiente.
- Uso en producción: no se recomienda desplegar sin una evaluación propia en el dominio objetivo, dado que no hay benchmarks, ni configuración de inferencia, ni versiones cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fedegr/zm6
- Modelo intermedio: https://huggingface.co/geomslayer/zils-d3-mini-w53 (revisión `31bdbd9c63a42ec672a267bd89ff8c5b440538ab`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo `zils-ai/z3-mini-weekly`: no disponible como enlace verificado en la información proporcionada
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada
