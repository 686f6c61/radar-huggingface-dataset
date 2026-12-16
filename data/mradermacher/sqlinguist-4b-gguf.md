# mradermacher/SQLinguist-4B-GGUF

## Resumen

SQLinguist-4B-GGUF es la versión cuantizada en formato GGUF de SQLinguist-4B, un modelo especializado en generación de consultas SQL a partir de lenguaje natural (text-to-SQL) desarrollado por el usuario Aureliolo y cuantizado por mradermacher. El modelo base cuenta con aproximadamente 4.205 millones de parámetros y está orientado a tareas de traducción de instrucciones en lenguaje natural a SQL sobre esquemas de bases de datos, con soporte multilingüe en diez idiomas (inglés, alemán, francés, japonés, chino, español, vietnamita, portugués, italiano e hindi).

La relevancia de esta ficha radica en que ofrece una alternativa ligera y desplegable localmente para pipelines de text-to-SQL, con licencia Apache 2.0 permisiva y múltiples niveles de cuantización que permiten ejecutarlo desde GPUs de consumo hasta infraestructura de servidor. El repositorio GGUF incluye cuantizaciones desde Q2_K (2,1 GB) hasta f16 (8,5 GB), además de ficheros mmproj para suplementos multimodales.

Al tratarse de una cuantización estática del modelo base, no se dispone de información detallada sobre la arquitectura interna, el proceso de entrenamiento ni resultados de benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en, de, fr, ja, zh, es, vi, pt, it, hi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas) y safetensors en el modelo base |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atención, si emplea decodificación especulativa u otras innovaciones). Los metadatos indican únicamente que se trata de un modelo de aproximadamente 4,2 mil millones de parámetros, orientado a text-to-SQL y con soporte conversacional.

El dataset de entrenamiento referenciado es `Aureliolo/sqlinguist-spider-multilingual`, lo que sugiere el uso del benchmark Spider en su variante multilingüe como base para el ajuste. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. La cuantización GGUF fue realizada por mradermacher mediante cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas por imatrix disponibles en el momento de la publicación.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural (text-to-SQL).
- Soporte multilingüe en diez idiomas: inglés, alemán, francés, japonés, chino, español, vietnamita, portugués, italiano e hindi.
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte multimodal aparente, dado que el repositorio incluye ficheros `mmproj` (suplemento multimodal), aunque no se detallan las capacidades concretas.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Asistentes de consulta a bases de datos para usuarios no técnicos: el modelo traduce preguntas en lenguaje natural a SQL, permitiendo que usuarios de negocio consulten bases de datos sin conocer el lenguaje SQL, en cualquiera de los diez idiomas soportados.
- Integración en herramientas de BI y analítica: generación automática de consultas SQL a partir de preguntas formuladas en paneles de business intelligence, reduciendo la dependencia del equipo de datos.
- Desarrollo de chatbots internos de datos: el modelo puede gestionar conversaciones multi-turno (etiqueta `conversational`) para refinar consultas SQL iterativamente según las aclaraciones del usuario.
- Automatización de informes y ETL: generación de consultas SQL sobre esquemas conocidos para extraer datos en pipelines de procesamiento, aprovechando la licencia Apache 2.0 para uso comercial.
- Soporte a desarrolladores en entornos de bajo recursos: las cuantizaciones Q4_K_M (2,8 GB) y Q4_K_S (2,7 GB) permiten desplegar el modelo en portátiles o estaciones de trabajo sin GPU dedicada de gama alta, integrándolo en IDEs o herramientas de desarrollo local.
- Educación y formación en SQL: uso del modelo como tutor que convierte enunciados en lenguaje natural a consultas SQL explicadas, útil en plataformas de aprendizaje multilingües.
- Localización de consultas: al soportar diez idiomas, el modelo permite que equipos distribuidos formulen consultas en su idioma nativo sobre el mismo esquema de base de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q2_K ~2,1 GB; Q3_K_S ~2,2 GB; Q3_K_M ~2,4 GB; Q3_K_L ~2,6 GB; Q4_K_S ~2,7 GB; IQ4_XS ~2,7 GB; Q4_K_M ~2,8 GB; Q5_K_S ~3,1 GB; Q5_K_M ~3,2 GB; Q6_K ~3,6 GB; Q8_0 ~4,6 GB; f16 ~8,5 GB. Añadir overhead de contexto KV-cache (no cuantificado en los tamaños indicados).
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4070, RTX 4090 con cuantizaciones Q4_K_M o superiores. Para f16 se recomienda una GPU con al menos 10-12 GB de VRAM. En entornos de servidor, A100, H100 o L40S son sobredimensionadas para este tamaño, pero permiten alto throughput.
- Cabe en consumer GPU: sí, en la mayoría de GPUs con 6 GB o más usando cuantizaciones Q4 o inferiores; en CPU también es viable con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. Para el modelo base en safetensors: transformers, vLLM, TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información comparable suficiente en la documentación proporcionada para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos text-to-SQL de ~4B parámetros). Se indica "no disponible".

## Limitaciones y advertencias

- Alucinación de esquemas: como todo modelo text-to-SQL, puede generar referencias a tablas o columnas inexistentes si el esquema no se proporciona con precisión en el prompt.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide garantizar el manejo de esquemas de bases de datos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; sin embargo, conviene verificar la licencia del modelo base Aureliolo/SQLinguist-4B (los metadatos indican apache-2.0).
- Calidad de cuantizaciones: las cuantizaciones Q2_K y Q3_K_M están marcadas por el autor como de menor calidad; para producción se recomienda Q4_K_M o superior.
- Ausencia de cuantizaciones ponderadas (imatrix): el autor indica que no están disponibles en el momento de la publicación, lo que puede afectar la calidad relativa de las cuantizaciones de baja precisión.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines agénticos sin validación previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SQLinguist-4B-GGUF
- Modelo base: https://huggingface.co/Aureliolo/SQLinguist-4B
- Dataset: https://huggingface.co/datasets/Aureliolo/sqlinguist-spider-multilingual
- Página de descargas del autor: https://hf.tst.eu/model#SQLinguist-4B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Referencia sobre uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
