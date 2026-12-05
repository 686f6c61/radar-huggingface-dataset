# flintglass/Gemma-4-E4B-PrismSQL-GGUF

## Resumen

Flintglass Gemma-4-E4B-PrismSQL es un modelo especializado en text-to-SQL desarrollado por el usuario flintglass, derivado de un modelo base Gemma-4 de la familia E4B (aproximadamente 4.000 millones de parametros activos, 7.463 millones totales segun los pesos en safetensors). El modelo esta afinado especificamente para generar consultas SQL ejecutables contra bases de datos SQLite, con un enfoque declarado en el autor hacia escenarios analiticos y despliegue en el borde (edge). Esta version publicada en Hugging Face corresponde exclusivamente a las cuantizaciones GGUF del modelo original, pensadas para su uso con llama.cpp y Ollama.

La relevancia del modelo radica en su especializacion: el autor reporta un 81,00 % en el conjunto original PrismSQL y un 86,33 % en el conjunto fuera de distribucion PrismSQL-Hard, con un 100 % de SQL ejecutable en bruto. Estos datos, no obstante, provienen unicamente de la model card del autor y no han sido verificados de forma independiente.

La licencia Apache 2.0 facilita su integracion en productos comerciales, y las cuantizaciones disponibles (Q4_K_M, Q5_K_M, Q8_0) permiten ejecutarlo en portatiles y equipos Apple Silicon sin GPU dedicada. El modelo esta etiquetado unicamente en ingles y no se han publicado detalles sobre su arquitectura interna, datos de entrenamiento ni proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Gemma-4 E4B; no se detalla en la model card) |
| Parametros totales | 7.463.013.674 (pesos en safetensors del modelo base) |
| Parametros activos | no disponible (el autor no confirma si es MoE; la nomenclatura E4B sugiere ~4B activos, sin confirmacion oficial) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de llama-server de la model card) |
| Tipos de cuantizacion | Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. El modelo deriva de la familia Gemma-4 en su variante E4B, y los pesos en safetensors del modelo base suman 7.463.013.674 parametros. La model card no especifica si se trata de un transformer denso, un modelo con mezcla de expertos (MoE) o una arquitectura hibrida, ni aclara el numero de parametros activos por token. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT.

La unica innovacion documentada es el propio proceso de cuantizacion: el autor publica tres variantes GGUF verificadas con `llama-cli`, con tamanos que van de 5,0 GB a 7,5 GB. El modelo esta afinado para text-to-SQL sobre SQLite, lo que sugiere un entrenamiento supervisado con pares pregunta-SQL, pero no se aportan cifras de tokens ni metodologia.

## Capacidades

- Generacion de consultas SQL para SQLite a partir de lenguaje natural (text-to-SQL).
- Enfoque en consultas analiticas, segun la descripcion del autor ("Analytical SQL Specialist").
- Generacion de SQL ejecutable: el autor reporta un 100 % de SQL en bruto ejecutable en sus pruebas.
- Conversacional: la etiqueta `conversational` indica soporte de dialogos multi-turno.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp y Ollama.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consultas ad hoc sobre bases de datos SQLite en aplicaciones de escritorio: el modelo traduce preguntas en ingles a SQL que se ejecuta directamente contra el fichero `.sqlite`, con cuantizacion Q4_K_M que cabe en cualquier portatil.
- Asistentes de analisis de datos locales: integrado via llama.cpp u Ollama, permite a un usuario sin conocimientos de SQL explorar tablas y agregaciones sin enviar datos a la nube, lo que encaja con el enfoque edge del autor.
- Herramientas de BI embebidas en aplicaciones moviles o de escritorio: el tamano de 5,0 GB en Q4_K_M y su naturaleza de un solo fichero GGUF simplifican el empaquetado y la distribucion.
- Generacion de informes automatizados: dado un esquema de base de datos y una pregunta analitica, el modelo produce la consulta necesaria para extraer las metricas de un informe periodico.
- Educacion y formacion en SQL: el modelo puede servir como generador de ejemplos de consultas a partir de descripciones en lenguaje natural, util en entornos de ensenanza.
- Prototipado rapido de pipelines de datos: en fases de desarrollo, permite generar consultas de transformacion y validacion sobre SQLite sin escribir SQL manualmente.
- Automatizacion de tareas de extraccion en entornos con recursos limitados: al ejecutarse en CPU o en GPU de consumo, encaja en dispositivos de borde donde no es viable un modelo mayor.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado | Variacion reportada |
|---|---|---|
| PrismSQL (original) | 81,00 % | +25,10 pts frente a la referencia del autor |
| PrismSQL-Hard (out-of-distribution) | 86,33 % | +75,45 pts frente a la referencia del autor |
| Media de las dos suites | 83,67 % | no disponible |
| SQL ejecutable en bruto | 100,0 % | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 5,0 GB con Q4_K_M, 5,4 GB con Q5_K_M y 7,5 GB con Q8_0 (tamanos de fichero; el consumo real anade overhead de contexto y del runtime).
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4090, A100, H100) puede alojar las cuantizaciones.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas; Q4_K_M tambien funciona en CPU y en Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y cualquier runtime compatible con GGUF.
- Ejemplo oficial del autor: `llama-server -hf flintglass/Gemma-4-E4B-PrismSQL-GGUF:Q4_K_M --port 8080 --ctx-size 8192 --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos verificados de modelos comparables en la informacion proporcionada. Como referencia cualitativa, podrian considerarse modelos especializados en text-to-SQL de tamano similar o superiores (por ejemplo, variantes de CodeGemma o modelos SQLCoder), pero no se aportan parametros, contexto ni resultados que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flintglass Gemma-4-E4B-PrismSQL | 7.463 M totales | 8.192 tokens (uso recomendado) | apache-2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta disenado para text-to-SQL sobre SQLite; su rendimiento en otros dialectos (PostgreSQL, MySQL, BigQuery) no esta documentado y probablemente sea inferior.
- Idioma: solo se declara soporte de ingles; las peticiones en castellano no estan garantizadas.
- Sesgos: no se documentan sesgos conocidos, pero al no publicarse la composicion del dataset de entrenamiento no es posible evaluar sesgos de esquema, de dominio o de representacion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto; el 100 % de SQL ejecutable reportado no implica correccion logica.
- Benchmarks no verificados: los resultados de PrismSQL y PrismSQL-Hard provienen unicamente del autor y carecen de validacion independiente.
- Contexto limitado: el ejemplo oficial usa 8.192 tokens; esquemas de base de datos grandes pueden superar esa ventana.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma-4 del que deriva.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Produccion: no hay informacion sobre latencia, throughput ni estabilidad en cargas concurrentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-E4B-PrismSQL
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
