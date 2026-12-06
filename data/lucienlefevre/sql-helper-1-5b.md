# LucienLefevre/sql-helper-1.5b

## Resumen

SQL Helper 1.5B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-1.5B-Instruct orientado especificamente a la generacion de consultas SQL a partir de un esquema de base de datos expresado en sentencias `CREATE TABLE` y de una pregunta en lenguaje natural. Lo desarrolla LucienLefevre como proyecto educativo, con el objetivo de facilitar la escritura y el aprendizaje de SQL, y se distribuye bajo licencia Apache 2.0. El modelo tiene 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y un repositorio de 3,1 GB en formato safetensors.

La relevancia de esta ficha es acotada: se trata de un adaptador LoRA entrenado sobre un unico GPU T4 de Google Colab y con una muestra de solo 1.000 pares esquema/pregunta/consulta del dataset `b-mc2/sql-create-context`. No es un modelo de proposito general ni compite en benchmarks de razonamiento o codigo, sino una demostracion de text-to-SQL de bajo coste que hereda la arquitectura y el conocimiento base de Qwen2.5-Coder.

El modelo declara soporte para frances e ingles, lo que encaja con el origen del autor y con el prompt de ejemplo que aparece en la model card. Al estar construido sobre un modelo base de 1,5B, es ligero, desplegable en hardware de consumo y adecuado para entornos de prototipado, docencia o asistentes internos de generacion de consultas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA/PEFT sobre Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | frances (fr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2, y se ha ajustado mediante aprendizaje supervisado con LoRA (PEFT) usando PyTorch sobre una GPU T4 de Google Colab. El dataset de entrenamiento es una muestra de 1.000 pares esquema/pregunta/consulta extraidos de `b-mc2/sql-create-context`, un corpus publico de text-to-SQL con esquemas representados como sentencias `CREATE TABLE`.

No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset mas alla de la fuente citada, la configuracion de hiperparametros del LoRA (rango, alpha, modulos objetivo), ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes tecnico reside en el ajuste de bajo coste sobre un modelo base ya competente en codigo.

## Capacidades

- Generacion de consultas SQL a partir de un esquema `CREATE TABLE` y una pregunta en lenguaje natural, siguiendo el formato de prompt de tres bloques (`### Schema SQL:`, `### Question:`, `### Requete SQL:`).
- Comprension de esquemas relacionales con tablas, columnas y tipos declarados en el propio prompt.
- Soporte de frances e ingles en las preguntas de entrada, segun los idiomas declarados en la model card.
- Hereda del modelo base Qwen2.5-Coder-1.5B-Instruct capacidades generales de generacion de codigo y comprension de instrucciones, aunque el ajuste esta orientado a SQL.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Asistente de text-to-SQL para analistas: el usuario pega el esquema de una base de datos y formula una pregunta en lenguaje natural; el modelo devuelve una consulta SQL que el analista revisa antes de ejecutar. Es adecuado por su formato de prompt especifico y su tamano reducido.
- Aplicacion web de demostracion con ejecucion SQLite: la model card menciona un Space que permite importar un CSV y ejecutar la consulta generada, un escenario realista para prototipos y formacion.
- Soporte docente en cursos de bases de datos: los estudiantes escriben la pregunta y comparan su propia consulta con la generada por el modelo, usando el resultado como material de aprendizaje (el autor lo presenta explicitamente como proyecto educativo).
- Generacion de consultas en herramientas internas de BI: integrado como paso previo a un validador o linter de SQL, puede acelerar la creacion de consultas de reporting sobre esquemas conocidos.
- Automatizacion de tareas repetitivas de consulta: para patrones frecuentes (filtros por ciudad, agregaciones, joins sencillos) el modelo puede proponer una primera version que el ingeniero de datos refina.
- Prototipado rapido de interfaces de lenguaje natural sobre bases de datos: al ser un modelo de 1,5B en safetensors, se puede desplegar en una GPU de consumo o incluso en CPU con cuantizacion, lo que facilita iterar en local antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 3-4 GB solo para pesos, mas el overhead de activaciones y cache KV; el repo ocupa 3,1 GB en safetensors.
- En cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF o se aplica bitsandbytes, no publicados en el repo) cabria en GPUs de 6-8 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para fp16 (RTX 3060/4060 en adelante); para produccion, A10G, L4 o A100/H100 si se necesita throughput alto, aunque el modelo es pequeno y no requiere estas ultimas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares en fp16; en 4 bits cabria en GPUs de 6 GB.
- Opciones de despliegue: transformers con PEFT (el adaptador LoRA requiere cargar el base y fusionar o aplicar el adaptador), vLLM o TGI tras fusionar el adaptador en los pesos, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados). El despliegue mas directo es transformers + PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SQL Helper 1.5B (este) | 1,54B | no disponible | Text-to-SQL especializado (LoRA) | Apache 2.0 | Hugging Face, 203 descargas |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible en esta ficha | Codigo general e instrucciones | Apache 2.0 | Hugging Face |
| Modelos text-to-SQL de mayor tamano (p. ej. variantes de 7B o superiores) | no disponible | no disponible | Text-to-SQL | variable | variable |

La comparativa cuantitativa con alternativas especializadas en text-to-SQL no esta disponible en la informacion proporcionada, ya que no se han publicado resultados de benchmarks para este modelo.

## Limitaciones y advertencias

- El entrenamiento se realizo sobre solo 1.000 ejemplos, por lo que la cobertura de esquemas, dialectos SQL y patrones de consulta complejos es limitada.
- El dataset `b-mc2/sql-create-context` esta orientado a SQL generico; no se garantiza correccion en dialectos especificos como PostgreSQL, MySQL, BigQuery o T-SQL.
- Riesgo de alucinacion: puede inventar columnas, tablas o funciones que no existen en el esquema, o generar SQL sintacticamente valido pero semanticamente incorrecto. El propio autor advierte de verificar siempre las consultas antes de ejecutarlas en produccion.
- Idiomas declarados solo frances e ingles; el rendimiento en castellano no esta documentado.
- No se documentan sesgos especificos, pero al heredar el modelo base puede reproducir sesgos presentes en sus datos de preentrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor presenta el proyecto como educativo y no ofrece garantias de calidad para produccion.
- No se publican pesos GGUF ni cuantizaciones listas para usar, lo que anade trabajo de conversion para despliegues ligeros.
- La model card incluye emojis y enlaces de ejemplo que apuntan a la pagina principal de Hugging Face en lugar de a URLs concretas, lo que dificulta localizar el Space mencionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucienLefevre/sql-helper-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Space de demostracion: no disponible (la model card enlaza a https://huggingface.co sin URL concreta)
- Paper o blog del autor: no disponible
