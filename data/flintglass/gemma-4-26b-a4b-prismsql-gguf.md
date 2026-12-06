# flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF

## Resumen

Gemma-4-26B-A4B-PrismSQL es un modelo especializado en text-to-SQL construido sobre la familia Gemma 4 en su variante Mixture-of-Experts (MoE) de 26B de parámetros totales y aproximadamente 4B activos por token. Lo desarrolla el usuario flintglass y se distribuye bajo licencia Apache 2.0. El modelo resuelve la traducción de lenguaje natural a SQL (concretamente SQLite) y se presenta como el número uno de código abierto en su categoría según las métricas que reporta el autor.

La versión documentada aquí es la cuantización GGUF del modelo original, verificada con `llama-cli` y pensada para inferencia local con llama.cpp u Ollama. El repositorio incluye dos cuantizaciones (Q4_K_M y Q5_K_M) que caben en GPUs de consumo de 24 GB o en Apple Silicon, lo que hace viable un modelo de 25.233.142.046 parámetros en hardware asequible.

Su relevancia radica en la combinación de una arquitectura MoE con solo ~4B parámetros activos, un rendimiento declarado del 91,77% en el benchmark OOD PrismSQL-Hard y del 82,40% en SQLite-1000, y un formato de pesos listo para desplegar. No obstante, los datos disponibles proceden exclusivamente de la model card del autor y no están contrastados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Gemma 4 |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (~16 GB), Q5_K_M (~18 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4, un transformer con capas de mezcla de expertos (MoE) que activa aproximadamente 4B parámetros de los 26B totales en cada paso de inferencia. Esta configuración reduce el coste computacional de la generación manteniendo una capacidad de representación propia de un modelo de mayor tamaño. El ajuste fino posterior (PrismSQL) está orientado específicamente a la generación de sentencias SQL para SQLite.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura MoE y el proceso de cuantización GGUF verificado con `llama-cli`. Los datos de entrenamiento y el procedimiento de ajuste del modelo base no están disponibles en la información proporcionada.

## Capacidades

- Generación de SQL para SQLite a partir de esquemas y preguntas en lenguaje natural (text-to-SQL).
- Salida de SQL "en bruto" (raw SQL) en el 100% de los casos según el autor, sin envoltorios ni explicaciones.
- Razonamiento sobre esquemas de bases de datos (tablas, columnas, tipos) para construir consultas correctas.
- Conversación multi-turno (etiqueta `conversational` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de ejecución local mediante llama.cpp y Ollama.
- Capacidades multilingües limitadas: el modelo declara únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de analítica de datos en local: el modelo traduce preguntas de negocio a SQL sobre esquemas SQLite, ejecutable en una GPU de 24 GB con la cuantización Q4_K_M, lo que permite integrar analítica conversacional sin depender de la nube.
- Generación de consultas en herramientas de BI: dado un esquema de tablas, el modelo produce consultas de agregación (por ejemplo, "Top 3 regiones por ventas totales") que pueden alimentar paneles internos.
- Automatización de informes periódicos: pipelines que reciben una pregunta parametrizada y generan el SQL correspondiente para extraer métricas de una base SQLite embebida.
- Prototipado rápido de aplicaciones data-centric: desarrolladores que necesitan un motor text-to-SQL local para validar ideas antes de invertir en infraestructura mayor.
- Educación y formación en SQL: el modelo puede generar consultas de referencia a partir de descripciones, útil en entornos de aprendizaje con bases de datos de ejemplo.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local con llama.cpp u Ollama, los esquemas y datos no salen del equipo, adecuado para datos sensibles.
- Integración en asistentes de desarrollo: como componente de un IDE o CLI que convierte peticiones en lenguaje natural en consultas SQLite para pruebas automatizadas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| PrismSQL-Hard (OOD) | 91,77% |
| SQLite-1000 (original) | 82,40% |
| Macro de 2 suites | 87,08% |
| SQL en bruto (raw SQL) | 100% |

El autor afirma que se trata del "número uno histórico de código abierto en text-to-SQL". No se dispone de comparaciones numéricas con otros modelos en la información proporcionada, por lo que no se incluyen cifras de terceros.

## Requisitos de hardware

- VRAM estimada: ~16 GB para Q4_K_M y ~18 GB para Q5_K_M (tamaño de los ficheros GGUF).
- GPU recomendadas: tarjetas con 24 GB o más (RTX 3090, RTX 4090, A100, H100) para Q4_K_M y Q5_K_M con margen para el contexto.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y en Apple Silicon con memoria unificada suficiente (el autor menciona Apple Silicon).
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama; el modelo base admite `transformers`.
- Latencia y throughput: no disponibles. La arquitectura con ~4B parámetros activos sugiere un coste de generación inferior al de un modelo denso de 26B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, este modelo se posiciona frente a otros text-to-SQL de código abierto por su combinación de arquitectura MoE (~4B activos), licencia Apache 2.0 y disponibilidad en GGUF para inferencia local; sin embargo, no se pueden ofrecer cifras comparativas contrastadas.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismSQL | ~26B (4B activos) | no disponible | Apache 2.0 | GGUF, safetensors |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para text-to-SQL sobre SQLite; su rendimiento en otras tareas o en otros dialectos SQL (PostgreSQL, MySQL) no está documentado.
- Idioma: solo declara soporte de inglés, lo que limita su uso con preguntas en castellano u otros idiomas.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de Gemma 4 puede heredar los del modelo base.
- Alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto; se recomienda validar las consultas antes de ejecutarlas en producción.
- Resultados no verificados: las cifras de benchmarks proceden exclusivamente del autor y no se han contrastado de forma independiente.
- Contexto: la longitud de contexto no está disponible, lo que impide garantizar el manejo de esquemas de base de datos muy extensos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 por si imponen restricciones adicionales.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismSQL
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
