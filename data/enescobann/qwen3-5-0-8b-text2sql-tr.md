# enescobann/qwen3.5-0.8b-text2sql-tr

## Resumen

qwen3.5-0.8b-text2sql-tr es un modelo de generacion de SQL especializado en turco, desarrollado por el usuario independiente enescobann a partir del modelo base Qwen/Qwen3.5-0.8B. Su funcion es traducir preguntas en lenguaje natural turco a consultas SQL ejecutables sobre SQLite o PostgreSQL, tomando como entrada el esquema de la base de datos y el dialecto indicado en el mensaje de sistema. El modelo se ha afinado con LoRA y posteriormente se han fusionado los pesos del adaptador en el modelo final.

La relevancia de esta ficha radica en su relacion rendimiento/tamano: con solo 752 millones de parametros reales (etiquetado comercialmente como 0.8B) alcanza un 59.7 de exactitud estricta (EX strict) en el conjunto de evaluacion TURSpider, superando ligeramente a un fine-tune de 7.4B (TurkcellSQL, 58.2) y a GPT-4 (57.3) en la configuracion del articulo original. Es, por tanto, un ejemplo de especializacion agresiva sobre un modelo pequeno para una tarea concreta y un idioma concreto.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y una version GGUF publicada en un repositorio separado. Esta pensado para integraciones en pipelines de text-to-SQL en produccion donde el coste de inferencia y la latencia importan mas que la generalidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tune con LoRA fusionado |
| Parametros totales | 752.393.024 (0.75B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe repositorio GGUF separado |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo enescobann/qwen3.5-0.8b-text2sql-tr-GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. Sobre el se aplico un fine-tune con LoRA orientado a text-to-SQL, y los pesos del adaptador se fusionaron en el modelo final, de modo que el artefacto publicado es un modelo denso estandar cargable con transformers y pipeline text-generation. El prompt de inferencia sigue el formato: mensaje de sistema que declara el dialecto (SQLite o PostgreSQL), seguido de un esquema con sentencias `CREATE TABLE` y la pregunta en turco.

Los datos de entrenamiento combinan el dataset AliBugra/TURSpider (preguntas turcas sobre esquemas de bases de datos) y seeklhy/SynSQL-2.5M. Segun el historial de versiones de la model card, la version v1 se entreno solo con TURSpider en turco y SQLite; la v2 anadio esquemas en ingles, cinco plantillas de prompt y variacion en el contenido del esquema; la v3 incorporo 8.533 preguntas complejas de SynSQL traducidas al turco; y la v4 (version actual) anadio 6.322 ejemplos de PostgreSQL. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la especializacion por dialecto mediante instruccion en el mensaje de sistema y la curaduria de datos por versiones con metricas de validacion por etapa.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en turco, con soporte de dos dialectos: SQLite y PostgreSQL, seleccionables mediante el mensaje de sistema.
- Comprension de esquemas de base de datos expresados como sentencias `CREATE TABLE`, incluyendo tablas, columnas y tipos.
- Manejo de esquemas en turco e ingles: segun la model card, con esquemas en ingles (los originales de Spider) y preguntas en turco obtiene 62.8 de EX.
- Robustez a plantillas de prompt no vistas durante el entrenamiento: 50.0 de EX con una plantilla completamente nueva.
- Razonamiento multi-paso implicito para consultas con joins, agregaciones y filtros, segun los resultados por dificultad (easy 83.1, medium 59.9, hard 51.7).
- Generacion de consultas ejecutables: la metrica EX ejecuta la prediccion y la compara con el resultado de la consulta de referencia, por lo que el modelo esta optimizado para producir SQL valido y semanticamente correcto.
- Capacidad de generalizacion a bases de datos no vistas en entrenamiento: 63.4 de EX en validacion con 20 bases de datos separadas.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes de consulta a bases de datos en turco: el modelo traduce preguntas de usuarios a SQL sobre SQLite o PostgreSQL, lo que permite construir interfaces de lenguaje natural sobre bases de datos corporativas sin que el usuario final conozca SQL.
- Analitica de autoservicio en empresas turcas: integrado en una herramienta de BI, permite a analistas no tecnicos formular preguntas en turco y obtener consultas ejecutables contra el almacen de datos, con la ventaja de que el modelo cabe en una unica GPU de consumo.
- Generacion de SQL en pipelines de datos: por su tamano reducido y su capacidad de producir consultas ejecutables (10.6% de consultas no ejecutables frente al 56.2% del modelo base), puede actuar como primer paso en un pipeline de generacion y validacion de consultas.
- Migracion y traduccion entre dialectos: al soportar SQLite y PostgreSQL con el mismo modelo y declarar el dialecto en el mensaje de sistema, sirve para generar la version de una consulta en el motor destino a partir de la pregunta original.
- Educacion y formacion en SQL: el modelo puede usarse para mostrar la consulta equivalente a una pregunta en turco, con fines didacticos en cursos de bases de datos.
- Prototipado rapido de aplicaciones text-to-SQL: al ser un modelo de 0.75B con licencia Apache 2.0 y pesos GGUF disponibles, permite desplegar un prototipo funcional en local o en una GPU modesta antes de invertir en modelos mayores.
- Evaluacion comparativa de tecnicas de fine-tune: por su historial de versiones documentado con metricas por etapa, sirve como referencia para estudiar el efecto de anadir datos de esquema en ingles, datos sinteticos traducidos o ejemplos de otro dialecto.

## Benchmarks y rendimiento

TURSpider dev (1034 preguntas), configuracion del articulo (solo tablas relevantes, sin valores de ejemplo, EX strict):

| Modelo | Parametros | EX strict |
|---|---|---|
| qwen3.5-0.8b-text2sql-tr (este modelo) | 0.8B | 59.7 |
| TurkcellSQL (fine-tune de Turkcell-LLM-7b-v1) | 7.4B | 58.2 |
| GPT-4 | no disponible | 57.3 |
| GPT-3.5 | no disponible | 56.0 |
| SambaLingoSQL (fine-tune de SambaLingo-Turkish-Base) | 7.0B | 30.7 |
| TrendyolSQL (fine-tune de Trendyol-LLM-7b-base-v0.1) | 6.8B | 25.0 |
| Qwen3.5-0.8B (base, mismo prompt) | 0.8B | 15.5 |

TURSpider dev con esquema completo y valores de ejemplo (formato principal de entrenamiento):

| Modelo | EX | EX strict | Consultas no ejecutables | easy | medium | hard | extra |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B (base) | 10.7 | 10.5 | 56.2% | 25.0 | 8.1 | 5.8 | 1.8 |
| Este modelo | 60.7 | 60.0 | 10.6% | 83.1 | 59.9 | 51.7 | 39.2 |

BIRDTurk dev (1533 preguntas), sin entrenamiento sobre BIRD ni BIRDTurk:

| Modelo | Entrenado en BIRDTurk | EX |
|---|---|---|
| gemini-2.5-flash-lite + DIN-SQL (articulo) | no (agente) | 49.0 |
| gemini-2.5-flash-lite (articulo) | no (prompt) | 43.2 |
| Qwen2.5-Coder-3B-Instruct (articulo) | si | 15.4 |
| Este modelo | no | 14.6 |
| Qwen2.5-Coder-1.5B-Instruct (articulo) | si | 7.2 |
| Qwen2.5-Coder-0.5B-Instruct (articulo) | si | 1.2 |
| Qwen3.5-0.8B (base) | no | 1.8 |

PostgreSQL (TURSpider dev traducido, 824 preguntas):

| Modelo | EX | Consultas no ejecutables |
|---|---|---|
| Qwen3.5-0.8B (base) | 10.7 | 57.9% |
| Version v3 (solo datos SQLite) | 46.1 | 31.1% |
| Este modelo (v4) | 60.7 | 15.9% |

Modelos pequenos sin fine-tune, TURSpider validation (895 preguntas, 20 bases de datos no vistas), mismo prompt:

| Modelo | Parametros | EX |
|---|---|---|
| Este modelo | 0.8B | 63.4 |
| granite-4.0-1b | 1.6B | 34.0 |
| Qwen3.5-0.8B | 0.8B | 11.3 |
| granite-4.0-350m | 0.35B | 2.1 |
| LFM2.5-1.2B-Instruct | 1.2B | 2.0 |
| LFM2.5-350M | 0.35B | 0.0 |
| ufakzeka-1 | no disponible | 0.0 |

Nota de la model card: la incertidumbre estadistica en 1034 preguntas es de aproximadamente ±1.5 puntos, por lo que la diferencia con TurkcellSQL (58.2) queda dentro de ese margen y debe leerse como un empate con ligera ventaja.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 752 millones de parametros, en fp16 ocupa aproximadamente 1.5 GB de pesos; en cuantizacion de 8 bits alrededor de 0.8 GB y en 4 bits alrededor de 0.4 GB, mas el espacio para la cache KV y el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en cuantizacion; una RTX 3060, RTX 4060 o superior lo ejecuta en fp16 sin problema. Para despliegues con mayor concurrencia, A100 o H100 permiten batchear muchas peticiones.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) e incluso en GPUs integradas con suficiente memoria compartida mediante llama.cpp.
- Opciones de despliegue: transformers (libreria indicada en la model card), llama.cpp y Ollama a traves del repositorio GGUF, y servidores compatibles con la API de transformers como vLLM o TGI (la model card incluye la etiqueta endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia baja en GPU de consumo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TURSpider EX strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-text2sql-tr | 0.75B | no disponible | 59.7 | apache-2.0 | Hugging Face (safetensors y GGUF) |
| TurkcellSQL (fine-tune de Turkcell-LLM-7b-v1) | 7.4B | no disponible | 58.2 | no disponible en esta ficha | Hugging Face (modelo base) |
| GPT-4 | no disponible | no disponible | 57.3 | propietaria | API de OpenAI |
| SambaLingoSQL (fine-tune de SambaLingo-Turkish-Base) | 7.0B | no disponible | 30.7 | no disponible en esta ficha | Hugging Face (modelo base) |
| TrendyolSQL (fine-tune de Trendyol-LLM-7b-base-v0.1) | 6.8B | no disponible | 25.0 | no disponible en esta ficha | Hugging Face (modelo base) |

La comparativa se limita a los modelos incluidos en la tabla del articulo TURSpider referenciada en la model card. No se dispone de datos de contexto ni de otras metricas para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para text-to-SQL en turco; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Idiomas: solo se declara soporte de turco. Aunque acepta esquemas en ingles, las preguntas deben formularse en turco.
- Dialectos: solo cubre SQLite y PostgreSQL; no se ha validado en MySQL, SQL Server, Oracle ni otros motores.
- Dependencia del formato de prompt: con una plantilla de prompt no vista durante el entrenamiento el rendimiento cae de 60.7 a 50.0 de EX, por lo que en produccion conviene replicar el formato de la model card.
- Alucinacion de esquema: como todo modelo text-to-SQL, puede referenciar tablas o columnas inexistentes; la model card reporta un 10.6% de consultas no ejecutables en su formato principal, lo que exige validacion y ejecucion controlada antes de usar la salida.
- Rendimiento en bases de datos complejas: en BIRDTurk, con bases de datos mas grandes y consultas mas dificiles, el EX baja a 14.6, con solo 3.2 en dificultad moderada; no es adecuado para esquemas muy grandes sin tecnicas adicionales de recuperacion de esquema.
- Incertidumbre estadistica: la ventaja sobre TurkcellSQL (59.7 frente a 58.2) esta dentro del margen de ±1.5 puntos, por lo que no debe interpretarse como una superioridad clara.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al estar entrenado sobre TURSpider y SynSQL, puede heredar sesgos de esos datasets.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar las licencias de los datasets de entrenamiento (TURSpider y SynSQL-2.5M) si se redistribuye el modelo.
- Modelo de autor independiente: con 412 descargas y 0 likes en el momento de la consulta, no cuenta con el respaldo de una organizacion grande; la validacion en produccion corre por cuenta del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr
- Version GGUF: https://huggingface.co/enescobann/qwen3.5-0.8b-text2sql-tr-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Articulo TURSpider (IEEE): https://ieeexplore.ieee.org/document/10753591
- Repositorio TURSpider: https://github.com/alibugra/TURSpider
- Dataset BIRDTurk: https://huggingface.co/datasets/metunlp/birdturk
- Modelo Turkcell-LLM-7b-v1: https://huggingface.co/TURKCELL/Turkcell-LLM-7b-v1
- Modelo SambaLingo-Turkish-Base: https://huggingface.co/sambanovasystems/SambaLingo-Turkish-Base
- Modelo Trendyol-LLM-7b-base-v0.1: https://huggingface.co/Trendyol/Trendyol-LLM-7b-base-v0.1
