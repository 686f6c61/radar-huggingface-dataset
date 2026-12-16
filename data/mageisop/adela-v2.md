# Mageisop/Adela-v2

## Resumen

Adela-v2 es una cuantización en formato GGUF publicada por el usuario Mageisop en el Hub de Hugging Face, derivada del modelo base Qwen/Qwen3.5-4B. Se trata, por tanto, de un artefacto de distribución de pesos cuantizados más que de un modelo entrenado desde cero: el autor no documenta entrenamiento adicional, ajuste fino ni destilación, y la model card se limita a los metadatos de licencia, idioma y modelo base.

El interés práctico reside en que empaqueta un modelo de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) en un repositorio de 2,7 GB, lo que reduce el peso frente a los pesos en precisión completa y facilita la ejecución en hardware de consumo mediante motores compatibles con GGUF como llama.cpp u Ollama. La licencia Apache 2.0 y la etiqueta `endpoints_compatible` lo hacen desplegable en infraestructuras de inferencia gestionadas.

No obstante, la ficha debe leerse con cautela: el repositorio no incluye información sobre la arquitectura interna, la longitud de contexto, el esquema de cuantización concreto ni resultados de evaluación, por lo que todos esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen/Qwen3.5-4B; detalles no publicados en la ficha) |
| Parametros totales | 4.205.751.296 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (esquema concreto no especificado) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo. Los metadatos indican que Adela-v2 es una cuantización de Qwen/Qwen3.5-4B, por lo que hereda la arquitectura y el entrenamiento del modelo base, pero el autor no publica detalles sobre tipo de transformer, mecanismos de atención, número de capas, dimensiones ocultas ni uso de mezcla de expertos.

Tampoco se documenta ningún proceso de entrenamiento adicional: no hay mención a conjuntos de datos, número de tokens, ajuste supervisado, RLHF, DPO ni a técnicas de optimización como decodificación especulativa o atención lineal. La única operación verificable es la conversión y cuantización de los pesos del modelo base a GGUF, con un tamaño de repositorio de 2,7 GB para 4,2 mil millones de parámetros.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` sugiere uso en diálogo multi-turno, aunque no se detallan capacidades específicas.
- Razonamiento, código y matemáticas: no disponible; no hay evaluación ni descripción que lo confirme.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Prototipado local de asistentes conversacionales: al estar en GGUF y ocupar 2,7 GB, el modelo puede cargarse en un portátil con GPU de consumo para probar flujos de chat antes de migrar a un modelo mayor.
- Inferencia en el borde o en equipos sin GPU dedicada: la cuantización GGUF permite ejecución en CPU mediante llama.cpp, útil para demos offline o entornos con recursos restringidos.
- Despliegue en endpoints gestionados: la etiqueta `endpoints_compatible` indica que el repositorio puede servirse en infraestructuras de inferencia compatibles con el Hub, simplificando la exposición de una API.
- Evaluación comparativa de cuantizaciones: al derivar de Qwen/Qwen3.5-4B, sirve para medir la pérdida de calidad de una cuantización concreta frente a los pesos originales en tareas de generación de texto en inglés.
- Generación de texto en inglés para tareas auxiliares: resúmenes, reescritura o clasificación simple en pipelines donde el coste por token debe ser bajo.
- Integración en aplicaciones de chat con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su incorporación en productos comerciales sin obligaciones de copyleft, siempre que se respeten las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,2 mil millones de parámetros y un repositorio de 2,7 GB, la cuantización incluida cabe en GPUs con 4-6 GB de VRAM, aunque el esquema exacto no se especifica.
- GPU recomendadas: no disponible; por tamaño, cabría en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100, pero no hay datos del autor.
- Cabe en GPU de consumo: previsiblemente sí, en tarjetas con al menos 4-6 GB de VRAM, sujeto al esquema de cuantización real.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en endpoints gestionados del Hub. vLLM y TGI no están confirmados para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Adela-v2 (Mageisop) | 4,2 mil millones | No disponible | Apache 2.0 | GGUF | Cuantización de Qwen/Qwen3.5-4B; sin benchmarks |
| Qwen/Qwen3.5-4B | 4,2 mil millones (aprox.) | No disponible en esta ficha | No disponible en esta ficha | Pesos originales | Modelo base del que deriva Adela-v2 |
| Alternativas de ~4B en GGUF | No disponible | No disponible | Variable | GGUF | No se dispone de datos verificados en la información proporcionada |

La comparación se limita al modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay evaluación de sesgos publicada.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad factual.
- Limitaciones de contexto e idioma: el modelo está etiquetado solo en inglés y no se especifica la longitud de contexto, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben cumplirse las obligaciones de la licencia y las del modelo base Qwen/Qwen3.5-4B.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, no incluye model card detallada ni evaluación, y el esquema de cuantización no está documentado; se recomienda validar la calidad frente al modelo base antes de desplegarlo.
- Trazabilidad: al ser una cuantización de terceros, conviene verificar la integridad de los pesos y la correspondencia con el modelo base publicado por Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mageisop/Adela-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
