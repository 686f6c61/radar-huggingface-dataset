# mradermacher/Text2SQL-R1-1.5B-GGUF

## Resumen

Text2SQL-R1-1.5B-GGUF es la version cuantizada en formato GGUF del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros especializado en traduccion de lenguaje natural a SQL (text-to-SQL / NL2SQL). El modelo original lo desarrolla slmagents y esta construido sobre la base de Qwen2.5-Coder, segun las etiquetas de la model card. La cuantizacion la realiza mradermacher, que publica una bateria de variantes GGUF desde Q2_K hasta f16 para facilitar el despliegue en local y en entornos edge.

El modelo esta orientado a un nicho concreto pero muy demandado: convertir preguntas en lenguaje natural en consultas SQL validas para motores como SQLite, PostgreSQL, MySQL y DuckDB, incorporando tecnicas de razonamiento y autocorreccion (etiquetas think y "self-correction" segun los tags). Su tamano reducido (1,5 B de parametros) permite ejecutarlo en GPU de consumo e incluso en dispositivos con pocos recursos, lo que resulta relevante para agentes de bases de datos, asistentes de analitica y pipelines de automatizacion donde la privacidad y el coste de inferencia son criticos.

Su relevancia actual radica en la combinacion de un modelo especializado en SQL, con soporte de razonamiento tipo R1 y autocorreccion, empaquetado en cuantizaciones ligeras (Q4_K_S de 1,0 GB, por ejemplo) que caben en memoria de forma holgada. La licencia Apache 2.0 y el soporte para vLLM y transformers amplian su atractivo tanto para prototipado como para despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen2.5-Coder (segun tags de la model card); detalles internos no disponibles |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos del modelo base: `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base SLMAgents-Text2SQL-R1-1.5B esta construido sobre Qwen2.5-Coder, segun los tags de la model card, lo que sugiere una arquitectura transformer decoder-only optimizada para codigo. Los tags indican tecnicas de razonamiento tipo R1 (etiquetas think), autocorreccion ("self-correction") y "weight-space-programming", ademas de estar orientado a agentes ("agentic-ai", "slmagents"). No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Los datasets referenciados en la model card son `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`, ambos orientados a la tarea text-to-SQL. La model card de esta ficha corresponde a la version cuantizada por mradermacher, quien genera las variantes GGUF estaticas a partir del modelo base en safetensors; no se mencionan cuantizaciones ponderadas o con imatrix disponibles en el momento de la publicacion. La model card indica que la cuantizacion se realizo con `quantize_version: 2` y `convert_type: hf`.

## Capacidades

- Generacion de consultas SQL a partir de descripciones en lenguaje natural (text-to-SQL / NL2SQL).
- Soporte de multiples motores de bases de datos: SQLite, PostgreSQL, MySQL y DuckDB (segun tags).
- Razonamiento tipo R1 con etiquetas think, orientado a descomponer el problema antes de emitir la consulta.
- Autocorreccion ("self-correction"): capacidad declarada en la model card para revisar y corregir la consulta generada.
- Especializacion en codigo y SQL gracias a su base Qwen2.5-Coder.
- Uso en entornos de agentes ("agentic-ai", "slmagents"), aunque no se detallan protocolos de tool calling concretos.
- Capacidades conversacionales basicas (tag `conversational` en los metadatos del Hub).
- Compatibilidad con transformers y vLLM para el modelo base; formato GGUF para llama.cpp y derivados.

## Casos de uso

- Asistentes de analitica para bases de datos: un usuario formula una pregunta en lenguaje natural ("ventas por region el ultimo trimestre") y el modelo genera la consulta SQL correspondiente para SQLite, PostgreSQL o MySQL, aprovechando su entrenamiento especifico en text-to-SQL.
- Agentes de datos en pipelines de BI: el modelo puede integrarse como paso de traduccion NL a SQL dentro de un agente que despues ejecuta la consulta y presenta resultados, con la autocorreccion actuando como salvaguarda ante errores de sintaxis.
- Despliegue local en entornos con privacidad estricta: al ser un modelo de 1,5 B y cuantizable a ~1 GB en Q4_K_S, puede ejecutarse en portatiles o estaciones de trabajo sin enviar esquemas ni datos de bases de datos a la nube.
- Automatizacion de tareas de consulta en herramientas internas: integracion en chatbots de soporte a equipos de datos que necesitan traducir preguntas frecuentes en consultas reutilizables.
- Generacion de consultas para DuckDB en flujos de analitica embebida: el modelo soporta DuckDB segun los tags, lo que permite usarlo en pipelines de procesamiento de datos locales.
- Educacion y formacion en SQL: el modelo puede explicar y generar consultas a partir de enunciados, sirviendo como apoyo en plataformas de aprendizaje.
- Prototipado rapido de interfaces NL2SQL: gracias a su compatibilidad con vLLM y llama.cpp, puede desplegarse como servicio de bajo coste para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero GGUF como referencia):
  - Q2_K: ~0,8 GB de pesos.
  - Q4_K_S / Q4_K_M: ~1,0-1,1 GB de pesos (recomendados por el autor para velocidad).
  - Q6_K: ~1,4 GB de pesos.
  - Q8_0: ~1,7 GB de pesos.
  - f16: ~3,2 GB de pesos.
- En la practica, con overhead de contexto y KV cache, se recomienda al menos 2-4 GB de VRAM para cuantizaciones Q4-Q8 y 6-8 GB para f16.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien funciona en CPU. En entornos de servidor, A100, H100 o L40S quedan sobredimensionadas para este tamano, pero permiten alto throughput.
- Cabe en GPU de consumo sin problema, incluso en GPUs integradas con memoria compartida para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (para el modelo base en safetensors), transformers (modelo base), TGI (modelo base). El formato GGUF es directamente compatible con llama.cpp y sus derivados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Text2SQL-R1-1.5B-GGUF (este) | ~1,5 B | no disponible | Text-to-SQL con razonamiento y autocorreccion | Apache 2.0 | GGUF en HF; base en safetensors |
| SLMAgents-Text2SQL-R1-1.5B (base) | ~1,5 B | no disponible | Text-to-SQL con razonamiento | Apache 2.0 | safetensors en HF |
| Qwen2.5-Coder-1.5B | ~1,5 B | no disponible en esta ficha | Codigo generalista | Apache 2.0 | safetensors y GGUF en HF |
| Otros SLM text-to-SQL (p. ej. variantes de 1-3 B) | 1-3 B | no disponible | Text-to-SQL | variable | variable |

La comparativa se limita a modelos de la misma familia y tamano; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas especializadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado principalmente con datasets en ingles (Spider, SQaLe), es probable un sesgo hacia esquemas y terminologia en ingles.
- Riesgo de alucinacion: como todo modelo generativo, puede producir columnas, tablas o funciones SQL inexistentes; la autocorreccion declarada no elimina este riesgo.
- Limitaciones de contexto o idioma: el modelo declara solo ingles (`language: en`); el soporte para otros idiomas no esta garantizado. La longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Spider y SQaLe) por si imponen restricciones adicionales.
- Caveat para produccion: la model card no documenta el proceso de entrenamiento ni benchmarks; antes de usar en produccion conviene validar la calidad de las consultas generadas contra el esquema real de la base de datos.
- Las cuantizaciones bajas (Q2_K, Q3_K) pueden degradar la calidad de las consultas SQL generadas; se recomienda Q4_K_M o superior para tareas de codigo.
- No se dispone de informacion sobre cuantizaciones ponderadas o con imatrix en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Pagina de descargas del autor: https://hf.tst.eu/model#Text2SQL-R1-1.5B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
