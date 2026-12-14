# mo-tunn/SorgubazSQL-4B

## Resumen

Sorgubaz SQL 4B es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, especializado en la generacion de consultas SQLite a partir de preguntas en lenguaje natural en turco y del esquema de la base de datos. Lo desarrolla el autor mo-tunn y resuelve un problema acotado pero de alto valor practico: permitir que usuarios sin conocimientos de SQL formulen preguntas a una base de datos en turco y obtener una consulta ejecutable, sin depender de una API externa de LLM. El modelo devuelve una unica consulta delimitada por las etiquetas `sql`.

El adaptador se ha afinado sobre el dataset metunlp/birdturk y se evalua principalmente sobre los conjuntos TURSpider y BIRDTurk. Segun la model card, alcanza un 61,61 % de Strict EX en TURSpider dev (637/1.034) y un 36,60 % en BIRDTurk dev (560/1.530) con contexto adicional de base de datos. Su interes actual radica en que un modelo de solo 4B parametros, ejecutable en hardware modesto, se situa en la comparativa del autor por delante de especialistas de 7B y 9B y cerca de modelos propietarios de gran escala en la tarea text-to-SQL en turco.

El repositorio es pequeno (0,1 GB) porque contiene unicamente los pesos del adaptador, no el modelo base. La licencia no esta declarada en la informacion disponible, lo que constituye una limitacion relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer hibrido Qwen3.5-4B (bloques Gated DeltaNet + Full Attention con MLP) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4 y double quantization; cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida: su componente de lenguaje repite ocho veces una secuencia formada por tres bloques Gated DeltaNet y un bloque de Full Attention, con un MLP en cada uno de los 32 bloques. Sobre esta base se entreno un adaptador LoRA con los pesos del modelo base congelados, almacenados en 4-bit NF4 con double quantization. El ajuste combina SFT y GRPO (optimizacion de politica con recompensa verificable), segun indican las etiquetas y la model card; el checkpoint GRPO 2.151 se cita como referencia en las comparativas y el adaptador publicado es el resultado final de un SFT combinado.

Los datos de entrenamiento provienen del dataset metunlp/birdturk. La evaluacion se realiza sobre TURSpider dev (1.034 preguntas, 20 bases de datos) y BIRDTurk dev. En BIRDTurk, el autor anade al esquema y la pregunta las claves foraneas y valores de ejemplo, lo que eleva el EX del 26,86 % al 31,57 % en el mismo checkpoint GRPO 631; el resultado final del 36,60 % corresponde a una ejecucion en la que cambiaron conjuntamente el entrenamiento y el contexto de entrada. La salida se restringe a una unica consulta entre etiquetas `sql`, lo que simplifica el parseo en produccion.

## Capacidades

- Generacion de consultas SQLite a partir de una pregunta en turco y un esquema de base de datos.
- Salida estructurada: una unica consulta delimitada por etiquetas `sql`, facil de extraer y ejecutar.
- Razonamiento sobre esquemas: identifica tablas, columnas y relaciones (incluidas claves foraneas cuando se aportan) para construir la consulta.
- Uso de contexto adicional de base de datos: valores de ejemplo y claves foraneas mejoran la precision, segun los resultados de BIRDTurk.
- Capacidad multilingue limitada: el adaptador esta entrenado especificamente para turco; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de consultas para usuarios no tecnicos: el modelo traduce preguntas en turco a SQLite ejecutable, de modo que un empleado sin conocimientos de SQL puede consultar una base de datos interna a traves de una interfaz sencilla.
- Analitica de autoservicio en empresas turcas: integrado en un panel interno, permite generar informes ad hoc sobre bases SQLite sin escribir consultas a mano.
- Despliegue en local con datos sensibles: al ejecutarse con pesos locales y sin API externa, el esquema y los datos no salen del entorno de la organizacion, lo que encaja con requisitos de privacidad.
- Generacion de consultas en pipelines de datos: el formato de salida delimitado por etiquetas `sql` permite extraer la consulta y validarla o ejecutarla automaticamente en un proceso ETL.
- Educacion y formacion en SQL: el modelo puede servir como asistente que muestra como se traduce una pregunta en turco a una consulta, util en cursos de bases de datos.
- Prototipado rapido de interfaces text-to-SQL: su tamano de 4B y su condicion de adaptador LoRA permiten montar demos en GPU de consumo o incluso en CPU con cuantizacion, antes de invertir en modelos mayores.
- Preprocesado de preguntas en sistemas de BI: como primer paso que genera un borrador de consulta que luego se valida con reglas o con un humano.

## Benchmarks y rendimiento

Resultados publicados en la model card. Strict EX compara las filas devueltas por la consulta candidata y la de referencia, incluido orden y repeticiones; Order-aware EX comprueba el orden cuando la referencia usa ORDER BY; SQL ejecutable es el porcentaje de consultas que se ejecutan sin error dentro de los limites fijados.

| Conjunto | Metrica | Resultado |
|---|---|---|
| TURSpider dev | Strict EX | 61,61 % (637/1.034) |
| TURSpider dev | Order-aware EX | 62,67 % (648/1.034) |
| TURSpider dev | SQL ejecutable | 95,16 % (984/1.034) |
| BIRDTurk dev | EX con contexto adicional | 36,60 % (560/1.530) |
| BIRDTurk dev | SQL ejecutable | 85,62 % (1.310/1.530) |

Comparativa en TURSpider dev (1.034 preguntas, 20 bases de datos). La columna Sorgubaz corresponde al checkpoint GRPO 2.151 (62,48 % Strict EX); el adaptador final publicado obtiene 61,61 %.

| Modelo | Strict EX | SQL ejecutable |
|---|---:|---:|
| Claude Sonnet 5 | 67,21 % | 99,52 % |
| Gemini 3.6 Flash | 63,25 % | 80,17 % |
| Sorgubaz SQL 4B (GRPO 2.151) | 62,48 % | 96,71 % |
| gpt-oss-120b | 61,70 % | 98,65 % |
| XiYanSQL-QwenCoder-7B-2504 | 58,61 % | 89,94 % |
| Hati Glint SQL 9B v1 | 58,03 % | 92,84 % |
| GPT-4 | 57,45 % | 90,04 % |
| GPT-3.5 Turbo | 56,19 % | 95,65 % |
| TurkcellSQL | 47,68 % | 69,15 % |
| SambaLingoSQL | 23,21 % | 53,48 % |
| TrendyolSQL | 20,89 % | 29,59 % |

Desglose por dificultad en TURSpider (Strict EX):

| Modelo | Easy | Medium | Hard | Extra |
|---|---:|---:|---:|---:|
| Sorgubaz SQL 4B (GRPO 2.151) | 82,26 % | 65,70 % | 50,57 % | 36,75 % |
| Claude Sonnet 5 | 83,47 % | 67,49 % | 64,94 % | 44,58 % |
| Gemini 3.5 Flash-Lite | 82,66 % | 66,82 % | 57,47 % | 50,60 % |
| gpt-oss-120b | 79,44 % | 59,42 % | 59,77 % | 43,37 % |
| XiYanSQL-QwenCoder-7B-2504 | 77,42 % | 61,21 % | 48,28 % | 34,34 % |
| Hati Glint SQL 9B v1 | 77,02 % | 60,99 % | 48,28 % | 31,93 % |

Nota de alcance: en TURSpider el presupuesto de generacion fue de 512 tokens para Sorgubaz y de 1.024 para los modelos de API externa, XiYanSQL y Hati. Los resultados son de ejecuciones observadas en el conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada: el adaptador anade poco sobre el modelo base de 4B. En FP16 el modelo base requiere del orden de 8-9 GB de VRAM; en cuantizacion de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090, RTX 3090 o L4 para despliegue de produccion moderado.
- GPU de consumo: cabe en tarjetas de 8 GB o mas en cuantizacion de 4 bits; en 16 GB (RTX 4060 Ti, RTX 4070) o 24 GB (RTX 4090) con holgura.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria transformers y PEFT sobre Qwen3.5-4B; para servicio se puede usar vLLM o TGI tras fusionar el adaptador con el modelo base. llama.cpp u Ollama requeririan convertir los pesos fusionados a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona ejecuciones en GPU de Kaggle y, para el piloto de Bilge, en CPU con llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict EX (TURSpider dev) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Sorgubaz SQL 4B | 4B (LoRA sobre Qwen3.5-4B) | no disponible | 61,61 % (adaptador final) / 62,48 % (GRPO 2.151) | no disponible | Hugging Face (adaptador) |
| XiYanSQL-QwenCoder-7B-2504 | 7B | no disponible | 58,61 % | no disponible | Hugging Face |
| Hati Glint SQL 9B v1 | 9B | no disponible | 58,03 % | no disponible | Hugging Face |
| TurkcellSQL | no disponible | no disponible | 47,68 % | no disponible | no disponible |
| Claude Sonnet 5 (referencia propietaria) | no disponible | no disponible | 67,21 % | propietaria | API |

Sorgubaz SQL 4B destaca por obtener un Strict EX superior a especialistas de 7B y 9B con la mitad o menos de parametros, y por quedar a menos de seis puntos de Claude Sonnet 5, aunque con menor SQL ejecutable (96,71 % frente a 99,52 %) y peor rendimiento en los niveles Hard y Extra.

## Limitaciones y advertencias

- Solo turco: el adaptador esta entrenado para preguntas en turco; no se documenta rendimiento en castellano ni en otros idiomas.
- Licencia no declarada: al no figurar licencia en la informacion disponible, no se puede asumir permiso para uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Dependencia del esquema: la calidad de la consulta depende de la calidad y el formato del esquema y del contexto aportado; en BIRDTurk el EX sube al anadir claves foraneas y valores de ejemplo, lo que indica sensibilidad a esa informacion.
- Riesgo de alucinacion de columnas o tablas: el modelo puede referenciar nombres inexistentes; el 95,16 % de SQL ejecutable en TURSpider implica que cerca de un 5 % de consultas no se ejecutan sin error.
- Consulta ejecutable no equivale a consulta correcta: el propio autor advierte que una consulta que devuelve resultados erroneos cuenta como ejecutable, por lo que el EX es la metrica fiable.
- Resultados de desarrollo: las cifras proceden del conjunto dev y de ejecuciones observadas, no de un test ciego independiente.
- Presupuesto de generacion distinto entre modelos en la comparativa (512 frente a 1.024 tokens), lo que limita la comparacion directa.
- Repositorio con 0 descargas y creado recientemente: no hay validacion externa de la comunidad.
- Requiere cargar el modelo base Qwen3.5-4B ademas del adaptador; el repositorio de 0,1 GB no es autosuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mo-tunn/SorgubazSQL-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset metunlp/birdturk: https://huggingface.co/datasets/metunlp/birdturk
- TURSpider (resultados y archivo): https://github.com/alibugra/TURSpider#results
