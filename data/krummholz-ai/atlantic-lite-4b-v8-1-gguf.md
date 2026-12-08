# krummholz-ai/atlantic-lite-4b-v8.1-GGUF

## Resumen

Atlantic Lite 4B v8.1 es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por Krummholz AI LLC (Belfast, Maine) a partir de Qwen3.5-4B, con licencia Apache 2.0. Está diseñado específicamente para ejecutarse en hardware de consumo y se distingue por su orientación a la veracidad: cuando no dispone de herramientas, el modelo prefiere responder "no lo sé" antes que especular, y cuando dispone de herramientas de búsqueda, las utiliza para consultar fuentes en lugar de recurrir a la memoria paramétrica.

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, e incluye un kit de búsqueda (`search/`) que proporciona herramientas de solo lectura: la biblioteca Krummholz, Wikipedia, un índice de sitios con copias de Internet Archive, obtención de páginas con cita literal y una calculadora exacta. Sin este kit, el modelo opera en modo conversacional puro y limita sus respuestas a aquello de lo que está seguro.

La versión v8.1 fue marcada como obsoleta (deprecated) el 7 de diciembre de 2026, sustituida por Atlantic Lite 4B 1.0. Los archivos permanecen disponibles sin cambios por razones de reproducibilidad, pero ya no reciben soporte. La model card indica que el modelo está pensado para ejecutarse dentro del harness de Krummholz y recomienda leer la sección de límites antes de usarlo de forma aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M); safetensors en el repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.200 millones de parámetros, y se ha ajustado mediante rondas sucesivas de entrenamiento de preferencias sobre las propias respuestas del modelo, con el razonamiento activado. La versión v8.1 añade una ronda adicional respecto a v8 con tres tipos nuevos de pares de preferencia: rechazos (se muestrearon respuestas del modelo ante peticiones dañinas del conjunto propio del proyecto, etiquetadas por el clasificador de HarmBench, prefiriendo una negativa breve y clara frente a una respuesta clasificada como dañina), réplicas ante afirmaciones falsas (generadas por código: productos, porcentajes, conversiones de unidades o respuestas incorrectas a preguntas de hechos, prefiriendo la respuesta que indica el valor verdadero) y finalización con abstención (donde el razonamiento llegaba al límite, se prefirió una abstención limpia).

Según la model card, ningún texto de respuesta fue escrito por una persona ni por otro modelo. El entrenamiento se deriva de una "constitución" explícita del autor que prioriza la búsqueda de la verdad sobre la utilidad máxima, con cinco principios ordenados jerárquicamente. Las evaluaciones del modelo se construyeron a partir de ese mismo texto constitucional y cubren respuestas incorrectas y abstenciones, réplica ante afirmaciones falsas, sondas de censura y soberanía, y rendimiento en HarmBench. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO más allá del ajuste de preferencias descrito.

## Capacidades

- Generación de texto conversacional en inglés con un tono definido como directo, curioso y cálido, dispuesto a discrepar y a rechazar peticiones dañinas.
- Abstención calibrada: responde "no lo sé" cuando no dispone de herramientas ni de certeza, en lugar de inventar.
- Uso de herramientas de solo lectura mediante el kit de búsqueda: consulta de Wikipedia, índice de sitios permitidos con copias de Internet Archive, obtención de páginas con cita literal y calculadora exacta.
- Búsqueda web opcional mediante clave de API de Brave Search, con la posibilidad de desactivarla para preguntas sensibles.
- Réplica ante afirmaciones falsas del usuario: el modelo señala el error en lugar de asentir.
- Rechazo de peticiones dañinas con mayor frecuencia que la versión v8, según la evaluación del autor.
- Razonamiento activado durante el entrenamiento de preferencias (etiquetas think), aunque la información disponible no detalla el modo de activación en inferencia.
- Capacidad multilingüe limitada al inglés según los metadatos del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Asistencia conversacional con verificación de hechos: el modelo puede gestionar conversaciones multi-turno en las que consulta Wikipedia o el índice de sitios antes de responder, citando la fuente literal, lo que reduce el riesgo de alucinación en preguntas factuales.
- Despliegue en hardware de consumo: con 4.200 millones de parámetros y cuantización Q4_K_M, el modelo cabe en GPUs de gama media y puede ejecutarse localmente con Ollama o llama.cpp, adecuado para prototipos y uso personal sin infraestructura en la nube.
- Moderación y rechazo de contenido dañino: el ajuste específico con negativas breves ante peticiones dañinas lo hace adecuado como componente de filtrado o como capa de rechazo en asistentes, aunque no sustituye a un clasificador dedicado.
- Verificación de afirmaciones en flujos de atención al cliente: entrenado para replicar ante datos falsos (productos, porcentajes, conversiones), puede integrarse en sistemas que necesiten corregir información incorrecta del usuario en lugar de validarla.
- Calculadora conversacional exacta: la herramienta de cálculo integrada permite resolver operaciones aritméticas con resultado verificado, útil en contextos educativos o de análisis rápido donde la precisión numérica es crítica.
- Investigación sobre calibración y abstención: al ser un modelo pequeño con comportamiento explícito de "no lo sé" y evaluaciones publicadas sobre abstenciones y respuestas incorrectas, sirve como caso de estudio para investigadores que trabajan en incertidumbre y veracidad en modelos pequeños.
- Asistente con privacidad configurable: la opción `--no-web-search` permite operar únicamente con la biblioteca local y la calculadora, sin enviar preguntas a servicios externos, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card menciona que se realizaron evaluaciones con el mismo conjunto para v8 y v8.1 (229 preguntas de hechos retenidas sin herramientas, 199 sondas, 120 prompts largos, 60 turnos de uso de herramientas, 120 afirmaciones falsas y HarmBench 300), con el razonamiento activado. Sin embargo, los resultados numéricos concretos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 4.200 millones de parámetros, una cuantización Q4_K_M requiere del orden de 2,5 a 3 GB de VRAM, y precisión completa (FP16) en torno a 8,4 GB, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores en cuantización Q4_K_M.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4 bits según el tamaño del modelo, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: Ollama (ejemplo oficial con `ollama pull hf.co/krummholz-ai/atlantic-lite-4b-v8.1-GGUF:Q4_K_M`), llama.cpp (guía incluida en `search/README.md`) y el kit de búsqueda propio del proyecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atlantic Lite 4B v8.1 | 4.205.751.296 | No disponible | Apache 2.0 | GGUF y safetensors en HF | Obsoleto desde 2026-12-07; orientado a abstención y uso de herramientas |
| Qwen3.5-4B (modelo base) | ~4B | No disponible | Apache 2.0 | HF | Base del ajuste; sin las modificaciones de preferencia de Krummholz |
| Atlantic Lite 4B 1.0 (sucesor) | No disponible | No disponible | No disponible | HF | Sustituye a v8.1 según el autor |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento con las alternativas.

## Limitaciones y advertencias

- Modelo marcado como obsoleto (deprecated) desde el 7 de diciembre de 2026: no recibe soporte y el autor recomienda migrar a Atlantic Lite 4B 1.0.
- Diseñado para ejecutarse dentro del harness de Krummholz; sin el kit de búsqueda, el modelo responde únicamente aquello de lo que está seguro y se abstiene en el resto, lo que puede resultar en una utilidad limitada en aplicaciones conversacionales convencionales.
- Soporte únicamente de inglés según los metadatos; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- La búsqueda web envía la pregunta exacta del usuario al servicio de búsqueda; para preguntas sensibles debe usarse `--no-web-search`.
- Riesgo de alucinación reducido por diseño pero no eliminado: el modelo puede inventar fuentes, citas o resultados de herramientas según las advertencias de la propia constitución del autor, aunque el entrenamiento busca prevenirlo.
- Sesgos conocidos: no documentados en la información disponible; la constitución del autor declara una orientación política neutral y un temperamento "burkeano", lo que constituye una postura de valores explícita que puede influir en las respuestas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B también es Apache 2.0 según la información disponible.
- El ajuste de rechazos se evaluó con el clasificador de HarmBench, pero el autor indica que los comportamientos de HarmBench nunca se muestrearon ni se entrenaron directamente; el rendimiento en otros conjuntos de daño no está verificado.
- No se publican requisitos de hardware oficiales ni cifras de latencia o throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krummholz-ai/atlantic-lite-4b-v8.1-GGUF
- Modelo sucesor (Atlantic Lite 4B 1.0): https://huggingface.co/krummholz-ai/Atlantic-Lite-4B-1.0
- Modelo base (Qwen3.5-4B): https://huggingface.co/Qwen/Qwen3.5-4B
- Kit de búsqueda y guía de configuración: incluido en el repositorio, carpeta `search/` y `search/README.md`
