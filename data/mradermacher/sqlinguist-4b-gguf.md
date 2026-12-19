# mradermacher/SQLinguist-4B-GGUF

## Resumen

SQLinguist-4B-GGUF es la versión cuantizada en formato GGUF del modelo Aureliolo/SQLinguist-4B, un modelo de 4.205.751.296 parámetros especializado en text-to-SQL y tareas de generación de consultas SQL. La cuantización la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos open source para su uso con llama.cpp, Ollama y otros motores de inferencia local.

El modelo base está entrenado sobre datasets específicos de text-to-SQL multilingüe (Aureliolo/sqlinguist-spider-multilingual, birdsql/bird23-train-filtered y seeklhy/SynSQL-2.5M) y soporta diez idiomas: inglés, alemán, francés, español, japonés, chino, vietnamita, portugués, italiano e hindi. Su relevancia radica en ofrecer una alternativa ligera y ejecutable en hardware de consumo para pipelines de generación de SQL, con licencia Apache 2.0 que permite uso comercial sin restricciones.

Al tratarse de una cuantización estática del modelo base, no añade capacidades nuevas: reproduce el comportamiento del original con distintos niveles de compresión y calidad, desde Q2_K (2,1 GB) hasta f16 (8,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalles no publicados en la información disponible) |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, de, fr, es, ja, zh, vi, pt, it, hi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas; el modelo base está en formato transformers/safetensors) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Aureliolo/SQLinguist-4B más allá de que es un modelo de 4,2 B de parámetros con librería transformers. Los tags indican que es un modelo conversacional orientado a text-to-SQL, con soporte para endpoints compatibles.

Los datos de entrenamiento declarados en la model card son tres datasets: Aureliolo/sqlinguist-spider-multilingual (probablemente derivado del benchmark Spider para text-to-SQL multilingüe), birdsql/bird23-train-filtered (derivado del BIRD benchmark de text-to-SQL) y seeklhy/SynSQL-2.5M (dataset sintético de SQL). No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La cuantización GGUF realizada por mradermacher es estática (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicación, y que los archivos mmproj (Q8_0 y f16) son suplementos multimodales, aunque la model card no describe capacidades de visión.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural (text-to-SQL), tarea principal del modelo.
- Soporte multilingüe en diez idiomas: inglés, alemán, francés, español, japonés, chino, vietnamita, portugués, italiano e hindi.
- Formato conversacional, adecuado para interacción multi-turno.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- Los archivos mmproj sugieren soporte multimodal en el modelo base, pero no se detalla en la model card.

## Casos de uso

- Asistentes de consulta a bases de datos: el modelo traduce preguntas en lenguaje natural a SQL, permitiendo a usuarios no técnicos consultar bases de datos relacionales sin escribir código.
- Integración en herramientas de BI y analítica: generación automática de consultas SQL para dashboards y exploración de datos, aprovechando el soporte multilingüe para equipos internacionales.
- Pipelines de desarrollo con CI/CD: generación y validación de consultas SQL en pruebas automatizadas o migraciones, ejecutando el modelo en local con llama.cpp u Ollama.
- Educación y formación en SQL: el modelo puede explicar o generar consultas a partir de descripciones, útil en entornos de aprendizaje.
- Prototipado rápido en hardware de consumo: al ocupar entre 2,1 GB (Q2_K) y 4,6 GB (Q8_0), puede ejecutarse en portátiles con GPU modesta o incluso en CPU, facilitando experimentación sin infraestructura cloud.
- Automatización de informes: generación de consultas parametrizadas para extracción de métricas periódicas en sistemas de reporting.
- Soporte multilingüe en aplicaciones empresariales: consultas generadas a partir de preguntas en español, francés, alemán, etc., para bases de datos con esquemas en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; Q4_K_S ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,1 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Añadir overhead de contexto KV cache (no cuantificado en la información disponible).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores son adecuadas. Para f16 se recomienda una GPU con 10-12 GB o más.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más para cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base puede desplegarse con transformers, vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa, modelos de tamaño similar (4 B) orientados a generación de código o SQL incluyen alternativas como CodeQwen1.5-7B o SQLCoder, pero no se han encontrado datos comparativos en la información disponible para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SQLinguist-4B-GGUF | ~4,2 B | no disponible | Apache 2.0 | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre datasets de text-to-SQL (Spider, BIRD, SynSQL), puede heredar sesgos de esos corpus en cuanto a esquemas y dialectos SQL cubiertos.
- Riesgo de alucinación: como todo modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto; se recomienda validación y ejecución en entornos controlados.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el soporte multilingüe se declara para diez idiomas, pero no se especifica el rendimiento por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad (el autor marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior para producción. No hay cuantizaciones imatrix/ponderadas disponibles, lo que puede afectar la calidad relativa frente a otras alternativas. Los archivos mmproj sugieren multimodalidad, pero no está documentada su funcionalidad.

## Enlaces

- Hugging Face (cuantización GGUF): https://huggingface.co/mradermacher/SQLinguist-4B-GGUF
- Modelo base: https://huggingface.co/Aureliolo/SQLinguist-4B
- Página de descargas del autor: https://hf.tst.eu/model#SQLinguist-4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset Spider multilingüe: https://huggingface.co/datasets/Aureliolo/sqlinguist-spider-multilingual
- Dataset BIRD 23 filtrado: https://huggingface.co/datasets/birdsql/bird23-train-filtered
- Dataset SynSQL-2.5M: https://huggingface.co/datasets/seeklhy/SynSQL-2.5M
