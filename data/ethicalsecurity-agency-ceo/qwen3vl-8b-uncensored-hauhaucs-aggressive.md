# EthicalSecurity-Agency-ceo/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3VL-8B-Uncensored-HauhauCS-Aggressive es una variante "sin censura" (uncensored) del modelo multimodal Qwen3-VL-8B de Alibaba Qwen, publicada por el usuario EthicalSecurity-Agency-ceo en formato GGUF. Se trata de un modelo de visión y lenguaje de 8.190.735.360 parámetros que acepta texto e imágenes y mantiene la ventana de contexto de 256K del modelo original.

El autor declara que no ha modificado los datos de entrenamiento ni las capacidades del modelo base: el ajuste se orienta únicamente a eliminar los rechazos (refusals) del modelo original, ofreciendo una variante "Aggressive" con un desbloqueo más fuerte que la variante "Balanced" del mismo autor. Resuelve, por tanto, el problema de obtener respuestas sin filtros de seguridad en tareas donde el modelo original rechaza peticiones legítimas, a costa de una menor fiabilidad en tareas críticas.

Es relevante ahora porque combina un modelo de visión-lenguaje moderno con contexto de 256K, cuantización GGUF lista para consumidores (desde 4,7 GB en Q4_K_M) y compatibilidad con llama.cpp, LM Studio o koboldcpp, todo bajo licencia Apache 2.0. El repositorio ocupa 38,0 GB y agrupa varias cuantizaciones más el proyector multimodal (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), no disponible el detalle exacto |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (más proyector mmproj en f16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-VL-8B de Qwen (Alibaba), un modelo de visión y lenguaje de 8B parámetros con 256K de contexto. Para el procesamiento de imágenes requiere un archivo proyector multimodal (mmproj) separado en formato GGUF, que en este repositorio se distribuye en precisión f16 (1,1 GB). No se dispone de detalles sobre la arquitectura interna concreta (número de capas, tipo de atención, mecanismo de fusión visual) en la información proporcionada.

Según la model card, el autor no ha modificado los datasets ni las capacidades del modelo original: el trabajo consiste en un ajuste para eliminar los rechazos, sin datos públicos sobre la técnica empleada (por ejemplo, si fue fine-tuning, abliteration u otra). No se indica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Existen dos variantes declaradas: "Aggressive" (esta ficha) y "Balanced", orientada a codificación agéntica y tareas críticas de fiabilidad.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Comprensión de imágenes: descripción, respuesta a preguntas sobre imágenes y tareas visuales, siempre que se cargue el archivo mmproj.
- Ventana de contexto de 256K tokens, apta para entradas extensas y conversaciones largas.
- Capacidad de razonamiento y código heredada del modelo base Qwen3-VL-8B (no se detallan métricas).
- Comportamiento "uncensored": el autor indica que elimina los rechazos del modelo original, con un ajuste más agresivo que la variante Balanced.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes en pipelines de documentos: extraer descripciones o responder preguntas sobre capturas y figuras usando el proyector mmproj en llama.cpp, con cuantización Q4_K_M para entornos con poca VRAM.
- Asistencia conversacional de contexto largo: chats multi-turno sobre documentos extensos aprovechando la ventana de 256K, útil para resúmenes y preguntas sobre textos largos.
- Investigación en seguridad y alineación: estudio de comportamiento de modelos sin filtros de rechazo, comparando variantes Aggressive y Balanced en evaluaciones controladas.
- Prototipado local en estaciones de trabajo: ejecución con LM Studio o koboldcpp en GPU de consumo (Q4_K_M, 4,7 GB) para pruebas de visión-lenguaje sin infraestructura cloud.
- Generación de descripciones de imágenes en aplicaciones internas en inglés o chino, donde el modelo original rechaza contenidos legítimos por falsos positivos.
- Evaluación comparativa de cuantizaciones: medir degradación de calidad entre BF16, Q8_0, Q6_K y Q4_K_M en tareas de visión y texto con un mismo modelo base.
- Tareas de codificación agéntica: el autor recomienda la variante Balanced para estos escenarios; con esta variante Aggressive no se garantiza la misma fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según archivo GGUF): BF16 ~16 GB; Q8_0 ~8,2 GB; Q6_K ~6,3 GB; Q4_K_M ~4,7 GB; añadir ~1,1 GB para el proyector mmproj-f16 si se usa visión.
- GPU recomendadas: A100/H100 para BF16 y contexto largo; RTX 4090 (24 GB) para Q8_0 o Q6_K con margen; GPUs de 8-12 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070); con contexto de 256K la caché KV puede requerir más memoria de la indicada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, koboldcpp; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API conversacional.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3VL-8B-Uncensored-HauhauCS-Aggressive (esta ficha) | 8,19B | 256K | Apache 2.0 | GGUF en este repo | Variante uncensored agresiva, visión con mmproj |
| Qwen3-VL-8B (Qwen) | 8B | 256K | Apache 2.0 | Hugging Face (modelo base) | Modelo original con filtros de rechazo |
| Qwen3VL-8B-Uncensored-HauhauCS-Balanced | 8B | 256K | Apache 2.0 | Hugging Face (HauhauCS) | Variante uncensored equilibrada, recomendada para tareas críticas |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Al eliminar los rechazos, el modelo puede generar contenido dañino o inapropiado; el uso en producción requiere filtros propios y revisión humana.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados para esta variante.
- El autor advierte que para codificación agéntica y tareas de fiabilidad crítica conviene la variante Balanced en lugar de esta Aggressive.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento correcto en castellano.
- La cuantización Q4_K_M puede degradar la calidad respecto a BF16, especialmente en tareas de visión.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado por un modelo sin filtros sigue siendo responsabilidad del usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni auditorías conocidas.
- La ventana de 256K exige una gestión cuidadosa de la memoria KV en despliegues locales.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3VL-8B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3-VL-8B: https://huggingface.co/Qwen/Qwen3-VL-8B
- Variante Balanced de HauhauCS: https://huggingface.co/HauhauCS/Qwen3VL-8B-Uncensored-HauhauCS-Balanced
- Discord del autor: https://discord.gg/SZ5vacTXYf
