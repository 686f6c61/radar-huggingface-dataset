# mradermacher/Gemma-4-E4B-PrismSQL-GGUF

## Resumen

Gemma-4-E4B-PrismSQL es un modelo especializado en text-to-SQL (conversion de lenguaje natural a consultas SQL) construido sobre Gemma 4 E4B y afinado por el usuario flintglass. La version aqui descrita es la cuantizacion GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo y en entornos edge gracias a su licencia Apache 2.0 y a la disponibilidad de cuantizaciones desde Q2_K hasta f16.

El modelo resuelve el problema de traducir preguntas en ingles a sentencias SQL ejecutables sobre SQLite, un caso de uso muy demandado en asistentes de analisis de datos y aplicaciones de business intelligence. Su orientacion a edge y su tamano contenido (7.463 millones de parametros totales segun los pesos safetensors) lo hacen adecuado para despliegues locales donde no se quiere depender de APIs externas.

Esta ficha se centra en la version GGUF, que es la publicada en este repositorio. El modelo base es flintglass/Gemma-4-E4B-PrismSQL, afinado sobre el corpus flintglass/PrismSQL-Hard-Corpus. La informacion disponible sobre arquitectura interna, contexto y datos de entrenamiento es limitada, por lo que varios apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer basada en Gemma 4 E4B (detalles no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un afinamiento de Gemma 4 E4B, una variante de la familia Gemma 4 de Google. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto nativa. El nombre "E4B" sugiere una variante "edge" de 4B, aunque los pesos safetensors reportan 7.463 millones de parametros totales, lo que conviene tener en cuenta al planificar el despliegue.

El afinamiento se realizo sobre el corpus flintglass/PrismSQL-Hard-Corpus, orientado a text-to-SQL sobre SQLite. No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio proceso de cuantizacion estatica realizado por mradermacher (quantize_version 2, convert_type hf, output_tensor_quantised 1). No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Generacion de consultas SQL a partir de descripciones en lenguaje natural, orientada a SQLite.
- Especializacion en esquemas y consultas de dificultad alta, segun el nombre del corpus de entrenamiento (Hard-Corpus).
- Generacion de texto conversacional en ingles (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de analisis de datos en local: el modelo traduce preguntas de negocio en ingles a consultas SQL ejecutables sobre una base SQLite, sin enviar datos a servicios externos gracias a la licencia Apache 2.0 y al formato GGUF.
- Integracion en herramientas de BI para pymes: un usuario no tecnico formula preguntas en lenguaje natural y el modelo genera la consulta que alimenta un panel o un informe.
- Automatizacion de informes periodicos: el modelo puede generar consultas parametrizadas que un job programado ejecuta contra la base de datos para producir metricas recurrentes.
- Educacion y formacion en SQL: el modelo sirve como tutor que propone consultas a partir de enunciados, util en entornos de aprendizaje con hardware modesto.
- Prototipado rapido de interfaces text-to-SQL: al estar cuantizado en GGUF, se integra en aplicaciones de escritorio o moviles con llama.cpp u Ollama para validar ideas antes de escalar a un modelo mayor.
- Despliegue edge en dispositivos con poca VRAM: las cuantizaciones Q2_K (4,5 GB) y Q3_K_S (4,7 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU, adecuado para demos y entornos con recursos limitados.
- Generacion de consultas en pipelines de datos: el modelo puede formar parte de un flujo que convierte especificaciones en SQL para migraciones o validaciones de esquema en SQLite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,5 GB; Q3_K_S ~4,7 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,0 GB (los tamanos son los del archivo GGUF; la VRAM real depende de la ventana de contexto y del backend).
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4090 o A100/H100 para f16 y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB para cuantizaciones Q4 y Q5; las cuantizaciones Q2 y Q3 caben en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es de transformers, por lo que tambien puede usarse en ese ecosistema si se dispone de los pesos originales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismSQL (este) | 7.463 M | no disponible | text-to-SQL SQLite | apache-2.0 | GGUF y safetensors |
| Modelos text-to-SQL genericos de 7B | ~7B | variable | text-to-SQL generico | variable | variable |
| Gemma 4 E4B base | no disponible | no disponible | proposito general | Gemma license | safetensors |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y formato de distribucion.

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La especializacion en SQLite implica que las consultas generadas pueden no ser portables a otros motores SQL (PostgreSQL, MySQL, etc.) sin revision.
- Riesgo de alucinacion: como todo modelo generativo, puede producir consultas sintacticamente validas pero semanticamente incorrectas o referenciar tablas y columnas inexistentes.
- No se documentan sesgos conocidos, pero al derivar de Gemma 4 hereda los sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base Gemma 4, que puede imponer restricciones adicionales.
- El tamano del repositorio (74,8 GB) incluye todas las cuantizaciones; descargar solo el archivo GGUF necesario.
- No se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion, lo que puede afectar a la calidad en cuantizaciones bajas (Q2, Q3).
- La longitud de contexto no esta documentada, lo que dificulta planificar el uso con esquemas de base de datos extensos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-4-E4B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismSQL-Hard-Corpus
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-4-E4B-PrismSQL-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
