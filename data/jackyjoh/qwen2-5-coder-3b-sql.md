# JackyJoh/Qwen2.5-Coder-3B-SQL

## Resumen

Qwen2.5-Coder-3B-SQL es un ajuste fino mediante LoRA del modelo Qwen2.5-Coder-3B, desarrollado por el usuario JackyJoh, orientado especificamente a tareas de generacion y asistencia de SQL para Postgres y SQLite. El modelo resuelve cuatro tareas concretas: autocompletado dentro de una consulta, relleno de huecos en medio de una consulta, traduccion de lenguaje natural a SQL (text-to-SQL) y explicacion de consultas en ingles. Es el modelo por defecto de la herramienta text2sql del mismo autor y esta pensado para ejecutarse localmente.

Con 3.085.938.688 parametros, se distribuye unicamente en formato GGUF (cuantizaciones Q8_0 y BF16) para su uso con llama.cpp y derivados. El entrenamiento se realizo con LoRA de rango 32 sobre 300.000 ejemplos muestreados de un conjunto de aproximadamente 600.000, construido a partir de datasets publicos de text-to-SQL y pares sinteticos sobre esquemas de estilo aplicacion, con una division aproximada del 50% Postgres y 50% SQLite.

Su relevancia radica en la mejora sustancial frente al modelo base en tareas SQL medidas sobre BIRD Mini-Dev: la traduccion de ingles a SQL pasa del 14,9% al 33,7% y el autocompletado del 39,0% al 49,9%. La licencia Qwen Research heredada del modelo base impide el uso comercial, lo que limita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B) con ajuste LoRA rango 32 fusionado |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (3,3 GB) y BF16 (6,2 GB) en GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-research (Qwen Research License, prohibido uso comercial) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B, un transformer decoder-only denso de aproximadamente 3.086 millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 32, tras el cual el adaptador se fusiono en los pesos base antes de la conversion a GGUF, de modo que el modelo distribuido no requiere cargar un adaptador separado.

El dataset de entrenamiento consta de unos 300.000 ejemplos muestreados de un conjunto de aproximadamente 600.000, construidos a partir de datasets publicos de text-to-SQL y pares sinteticos generados sobre esquemas de estilo aplicacion. Aproximadamente la mitad de cada tarea corresponde a Postgres y la otra mitad a SQLite; las versiones Postgres de pares SQLite se conservaron solo cuando ambas consultas devolvian los mismos resultados. El entrenamiento se realizo durante una epoca en una unica GPU RTX 5070 Ti.

La innovacion principal esta en el formato de prompt: cada tarea se presenta como un pequeno repositorio con un hueco a rellenar en el ultimo fichero, empleando los tokens de repositorio y de FIM (fill-in-the-middle) propios de Qwen, con marcadores de dialecto en el esquema. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de SQL para Postgres y SQLite a partir de una descripcion en lenguaje natural (text-to-SQL).
- Autocompletado de consultas SQL en curso (continuacion a partir de un prefijo).
- Relleno de huecos en medio de una consulta (fill-in-the-middle) usando tokens FIM.
- Explicacion de una consulta SQL en ingles.
- Generacion de codigo general y completado de codigo, heredados del modelo base Qwen2.5-Coder.
- Formato conversacional (tag conversational) y compatibilidad con endpoints de inferencia.
- No dispone de tool calling ni de capacidades de agente documentadas especificamente para este ajuste.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Asistente de escritura SQL en el editor: integrado mediante llama.cpp, el modelo completa consultas a medida que el desarrollador escribe, con una tasa de acierto del 49,9% en continuacion de consulta sobre BIRD Mini-Dev.
- Traduccion de requisitos a SQL en herramientas internas: dado un esquema y una frase en ingles, genera la consulta correspondiente; adecuado para prototipado de paneles de analitica donde el usuario no domina SQL.
- Relleno de plantillas de consulta: en pipelines que generan SQL a partir de plantillas con huecos, el modelo rellena los fragmentos intermedios (45,8% de acierto en fill-middle) usando los tokens FIM.
- Documentacion automatica de consultas: genera explicaciones en ingles de consultas existentes para incluirlas en documentacion tecnica o revisiones de codigo.
- Generacion de consultas compatibles con multiples dialectos: al haber sido entrenado con pares equivalentes Postgres/SQLite, sirve para migraciones entre ambos motores.
- Herramienta local text2sql: es el modelo por defecto del proyecto text2sql del autor, pensado para descarga y ejecucion local sin dependencia de API.
- Entorno de desarrollo con GPU de consumo: el fichero Q8_0 (3,3 GB) cabe en una GPU de 6 GB con margen para contexto, lo que permite desplegarlo en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Evaluacion sobre BIRD Mini-Dev (SQLite), puntuada ejecutando el SQL generado y comparando resultados con la consulta de referencia. Los valores corresponden al fichero Q8_0 frente al modelo base en Q8_0 con los mismos prompts.

| Tarea | Modelo base | Ajustado |
|---|---|---|
| Ingles a SQL (sin pistas) | 14,9% | 33,7% |
| Continuar una consulta | 39,0% | 49,9% |
| Rellenar el medio de una consulta | 35,5% | 45,8% |
| Continuar (con comentario de proposito) | no disponible | 75,7% |
| Rellenar el medio (con comentario de proposito) | no disponible | 72,1% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,3 GB para el fichero Q8_0 y unos 6,2 GB para BF16, mas el espacio adicional para el contexto.
- El Q8_0 cabe en una GPU de 6 GB con margen para contexto, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0; el entrenamiento se realizo en una RTX 5070 Ti.
- Cabe en GPU de consumo: si, en modelos con 6 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp y cualquier herramienta construida sobre el (por ejemplo, Ollama o servidores compatibles con endpoints); el formato GGUF no es compatible directamente con vLLM ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-Coder-3B-SQL (este) | 3,09 B | no disponible | SQL Postgres/SQLite (LoRA) | qwen-research (no comercial) | GGUF |
| Qwen2.5-Coder-3B (base) | 3,09 B | no disponible | Codigo general | qwen-research (no comercial) | safetensors, GGUF |
| Alternativas especializadas en text-to-SQL | no disponible | no disponible | text-to-SQL | no disponible | no disponible |

Frente a su modelo base, la mejora medida es de +18,8 puntos en ingles a SQL, +10,9 en continuacion y +10,3 en fill-middle sobre BIRD Mini-Dev. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Qwen Research no permite el uso comercial; cualquier despliegue en produccion con animo de lucro queda excluido.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta garantizado.
- La longitud de contexto no esta documentada, lo que dificulta planificar esquemas o consultas largas.
- Los benchmarks se limitan a BIRD Mini-Dev en SQLite; el rendimiento en Postgres no se ha evaluado de forma independiente.
- La tasa de acierto en text-to-SQL sin pistas es del 33,7%, por lo que un tercio de las consultas generadas puede ser incorrecto; requiere validacion antes de ejecutar contra bases de datos reales.
- Riesgo de alucinacion en nombres de tablas o columnas no presentes en el esquema proporcionado.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web puede heredar sesgos del corpus original.
- El ajuste se realizo sobre esquemas de estilo aplicacion; su comportamiento en esquemas empresariales complejos no esta validado.
- Solo se distribuye en GGUF, lo que limita su uso con frameworks de inferencia que requieren safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackyJoh/Qwen2.5-Coder-3B-SQL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B/blob/main/LICENSE
- Herramienta text2sql del autor: https://github.com/JackyJoh/text2sql
