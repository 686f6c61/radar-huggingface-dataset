# hugo74130/beauvais4.8

## Resumen

beauvais4.8 es una cuantización en formato GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por el usuario hugo74130 en Hugging Face. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE), según las etiquetas de la ficha, derivado del MiniCPM5-15B-A2.5B de OpenBMB. La cuantización emplea la técnica de imatrix (importance matrix), que permite reducir el peso de los tensores preservando las activaciones más relevantes del modelo original.

El modelo está orientado a generación de texto conversacional y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia locales. El repositorio ocupa 46,7 GB y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La fecha de creación es el 20 de diciembre de 2026 y la actualización más reciente es del mismo día.

La relevancia de esta ficha radica en que permite evaluar rápidamente una cuantización GGUF de un MoE de la familia MiniCPM, un formato pensado para despliegue en llama.cpp y entornos con recursos limitados. No obstante, la información pública disponible es escasa: no se detallan idiomas soportados, resultados de benchmarks ni especificaciones completas de la arquitectura original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según etiquetas de la ficha |
| Parametros totales | No disponible (el nombre del modelo base sugiere 15B, sin verificar) |
| Parametros activos | No disponible (el nombre del modelo base sugiere 2.5B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (importance matrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La ficha identifica el modelo como una mezcla de expertos (MoE), cuantizada en GGUF mediante imatrix a partir de openbmb/MiniCPM5-15B-A2.5B. La técnica imatrix calcula una matriz de importancia a partir de activaciones representativas para decidir qué pesos pueden cuantizarse con mayor agresividad sin degradar la calidad de la inferencia. El resultado es un artefacto GGUF optimizado para motores de inferencia como llama.cpp u Ollama.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas específicas del modelo base. Tampoco se detalla si la cuantización emplea un esquema concreto (Q4_K_M, Q5_K_S, etc.) ni el nivel de precisión resultante, más allá de la mención a imatrix en las etiquetas.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" y el pipeline text-generation.
- Arquitectura MoE con activación dispersa (según etiquetas), lo que en principio reduce el coste computacional por token frente a un modelo denso de tamaño equivalente.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con APIs de inferencia estándar.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Despliegue local de un MoE cuantizado en GGUF: el formato permite ejecutar el modelo en llama.cpp u Ollama sobre hardware de consumo, aprovechando la activación dispersa del MoE para reducir el coste por token.
- Generación de texto conversacional en aplicaciones de chat: la etiqueta "conversational" y el pipeline text-generation lo hacen adecuado para asistentes de conversación multi-turno, siempre que se valide la longitud de contexto real del modelo base.
- Prototipado de pipelines de inferencia con endpoints compatibles: la etiqueta "endpoints_compatible" facilita integrarlo en servidores de inferencia que exponen una API compatible con OpenAI.
- Evaluación comparativa de cuantizaciones imatrix: el artefacto sirve como referencia para medir la pérdida de calidad frente al modelo original en tareas de generación de texto.
- Investigación sobre eficiencia de MoE en formato GGUF: permite estudiar el comportamiento de la activación dispersa bajo cuantización de baja precisión.
- Integración en entornos con restricciones de memoria: al ser GGUF, puede cargarse por capas y ajustarse a la VRAM disponible, lo que facilita su uso en estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (46,7 GB) incluye potencialmente varias cuantizaciones o ficheros auxiliares, por lo que no permite inferir directamente la VRAM necesaria para una única carga.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantización concreta seleccionada dentro del repositorio.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; también servidores con endpoints compatibles según la etiqueta correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| beauvais4.8 (esta ficha) | No disponible (base sugerida 15B/2.5B activos) | No disponible | Apache 2.0 | GGUF (imatrix) | Gated en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | No disponible en la ficha | No disponible | No disponible en la ficha | No disponible en la ficha | Modelo base referenciado |
| Otras cuantizaciones GGUF de MiniCPM | No disponible | No disponible | No disponible | GGUF | No disponible |

La comparativa se limita al modelo base referenciado, ya que no se dispone de datos verificados de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo, lo que puede bloquear automatizaciones y pipelines de CI.
- Información incompleta: no se especifican idiomas, longitud de contexto, esquema de cuantización exacto ni resultados de benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de degradación por cuantización: aunque imatrix mitiga la pérdida de calidad, no se han publicado métricas que cuantifiquen la degradación frente al modelo original.
- Sesgos y alucinaciones: no hay información sobre sesgos conocidos ni sobre la tasa de alucinación del modelo base o de la cuantización.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base openbmb/MiniCPM5-15B-A2.5B comparte condiciones compatibles.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo base.
- Fecha de creación futura (2026-12-20): la ficha presenta una fecha de creación posterior a la actual, lo que puede indicar un artefacto de prueba o una inconsistencia en los metadatos.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/hugo74130/beauvais4.8
- Modelo base referenciado: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
