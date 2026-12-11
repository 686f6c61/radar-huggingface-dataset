# albingeorgekurian/qwen2.5-coder-7b-instruct-spider-qlora

## Resumen

El modelo `albin-george-kurian/qwen2.5-coder-7b-instruct-spider-qlora` es un adaptador LoRA (concretamente QLoRA) entrenado sobre el modelo base Qwen2.5-Coder-7B-Instruct para la tarea de text-to-SQL. Lo desarrolla Albin George Kurian, un autor individual, y su proposito es convertir una pregunta en ingles y un esquema de base de datos en una unica consulta SQLite valida. El adaptador se entrena sobre el conjunto de datos Spider (xlangai/spider) y se distribuye como pesos PEFT en safetensors, con un tamano de repositorio de 0,1 GB y un adaptador de 81 MB.

La relevancia del modelo reside en su relacion calidad-coste: alcanza un 81,0% de execution accuracy en el conjunto de test de Spider partiendo de un modelo de 7B, con un entrenamiento de solo 125 minutos en una unica RTX 3090 y un pico de 9,2 GB de memoria GPU. El autor documenta de forma transparente tanto las ganancias (+3,7 puntos sobre el modelo base, IC 95% de +1,6 a +5,7) como los efectos secundarios negativos del ajuste fino supervisado, como la perdida de rendimiento en consultas anidadas.

Se trata de un adaptador, no de un modelo completo: requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct y aplicar los pesos LoRA mediante la libreria PEFT. La licencia declarada es Apache 2.0, heredada del modelo base, y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | 7B (modelo base); adaptador LoRA: 40,4M parametros entrenables (0,53%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta contexto largo, pero no se especifica en esta ficha) |
| Tipos de cuantizacion | Base cuantizado en 4-bit NF4 durante el entrenamiento (QLoRA); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere el modelo base en bfloat16 o cuantizado |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parametros especializado en codigo. La tecnica empleada es QLoRA: el modelo base se carga cuantizado en 4-bit NF4 y se entrenan adaptadores LoRA con rango r=16 aplicados a todas las capas lineales, lo que resulta en 40,4M parametros entrenables (0,53% del total). El entrenamiento usa la libreria TRL con supervised fine-tuning (SFT) sobre 8.410 ejemplos del conjunto Spider, durante 1 epoch, en 125 minutos sobre una unica RTX 3090 con un pico de 9,2 GB de memoria GPU.

El conjunto de datos Spider contiene pares de esquema de base de datos, pregunta en ingles y consulta SQL de referencia sobre SQLite. El autor documenta que el ajuste fino supervisado no solo ensena SQL, sino tambien los sesgos de anotacion del propio dataset: las etiquetas de Spider tienden a aplanar subconsultas, usan `ORDER BY ... LIMIT 1` (376 veces) mas que subconsultas con `MAX`/`MIN` (315 veces) para superlativos, y contienen algunas consultas incorrectas que el adaptador copia. No se menciona el uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural en ingles.
- Razonamiento sobre esquemas relacionales: interpreta sentencias `CREATE TABLE`, claves primarias y filas de ejemplo incluidas en el prompt.
- Manejo de operaciones de conjuntos (`EXCEPT`, `UNION`, `INTERSECT`): el adaptador mejora +11,6 puntos en este tipo de consultas respecto al modelo base.
- Consultas con dos o mas joins: mejora +11,5 puntos respecto al modelo base.
- Reduccion de SQL invalido: 27 de 2.147 consultas invalidas en test, frente a 50 del modelo base.
- Formato conversacional: usa el chat template de Qwen con un system message especifico que instruye al modelo a responder solo con la consulta SQL.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking de forma nativa en este adaptador.
- Capacidad multilingue limitada al ingles (unico idioma declarado).

## Casos de uso

- Asistente de consulta para analistas de datos: el modelo traduce preguntas de negocio en ingles a SQLite sobre esquemas conocidos, permitiendo a analistas sin conocimiento profundo de SQL obtener resultados de forma autonoma. Es adecuado porque el adaptador esta entrenado especificamente para el formato esquema + pregunta y reduce el SQL invalido a un 1,3% de las consultas en test.

- Generacion de SQL en herramientas de BI y notebooks: integrado en un pipeline que extrae el esquema de la base de datos y lo inyecta en el prompt, el modelo puede generar consultas para dashboards o analisis ad hoc. Su tamano de 7B y su adaptador de 81 MB permiten desplegarlo en infraestructura modesta.

- Educacion y formacion en SQL: el modelo puede servir como generador de ejemplos de consultas a partir de preguntas, util para crear ejercicios o comparar la solucion del estudiante con la generada. Conviene revisar las salidas por los sesgos de estilo documentados (por ejemplo, el uso excesivo de `ORDER BY ... LIMIT 1`).

- Prototipado rapido de interfaces text-to-SQL: gracias al entrenamiento en 125 minutos y 9,2 GB de pico de memoria, el adaptador sirve como base para experimentar con nuevos esquemas y dominios antes de invertir en modelos mayores o en datos propios.

- Automatizacion de informes recurrentes: para preguntas repetitivas sobre bases de datos SQLite de tamano pequeno o medio, el modelo puede generar la consulta que alimenta un informe periodico. Es adecuado por su bajo coste de inferencia y su capacidad de manejar joins multiples.

- Evaluacion comparativa de pipelines text-to-SQL: el autor publica codigo, tests y metricas por ejecucion en GitHub, lo que permite reproducir el entrenamiento y comparar variantes (1.5B vs 7B, base vs LoRA) con la misma metodologia.

- Filtrado y preprocesamiento de consultas en entornos controlados: el modelo puede generar SQL candidato que luego se valida con un parser o un motor de base de datos antes de ejecutarse, reduciendo el riesgo de consultas invalidas en produccion.

## Benchmarks y rendimiento

| Modelo | Spider test (execution accuracy) | SQL invalido (de 2.147) |
|---|---|---|
| Qwen2.5-Coder-1.5B base | 65,4% | No disponible |
| Qwen2.5-Coder-1.5B + LoRA | 72,4% | No disponible |
| Qwen2.5-Coder-7B base | 77,4% | 50 |
| Qwen2.5-Coder-7B + QLoRA (este adaptador) | 81,0% | 27 |

El autor reporta una ganancia de +3,7 puntos (IC 95% de +1,6 a +5,7) del adaptador sobre el modelo base en el test de Spider. En el conjunto de desarrollo, el adaptador y el modelo base empataron estadisticamente (78,5% vs 77,3%, p = 0,28), con un IC 95% de aproximadamente ±3,8 puntos. En consultas anidadas el adaptador no mejora al modelo base (75,2% vs 78,2% en test, no significativo). Las mayores ganancias se concentran en operaciones de conjuntos (+11,6 puntos) y consultas con dos o mas joins (+11,5 puntos). No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 9,2 GB de pico con el base en 4-bit NF4; para inferencia en bfloat16 se estima un requisito mayor (no especificado en la informacion disponible). El adaptador en si ocupa 81 MB.
- GPU recomendadas: RTX 3090 (usada para el entrenamiento), asi como GPUs con al menos 16-24 GB de VRAM para inferencia en bfloat16. Para cuantizacion en 4-bit, GPUs consumer de 8-12 GB podrian ser suficientes (estimacion no confirmada en la informacion).
- Cabe en GPU consumer: si, el entrenamiento se realizo en una unica RTX 3090; la inferencia cuantizada es viable en GPUs consumer de gama alta.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor con `PeftModel.from_pretrained` y `merge_and_unload`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-7B + QLoRA) | 7B + 40,4M adaptador | No disponible | 81,0% | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | 77,4% | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B + LoRA | 1,5B | No disponible | 72,4% | Apache 2.0 (presumible) | No disponible |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible | 65,4% | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes evaluadas por el propio autor en el mismo conjunto de test. No se dispone de datos de otros modelos text-to-SQL comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador hereda los sesgos de anotacion de Spider: tiende a aplanar subconsultas, prefiere `ORDER BY ... LIMIT 1` frente a subconsultas con `MAX`/`MIN` para superlativos y puede reproducir etiquetas incorrectas del dataset. En consultas anidadas rinde peor que el modelo base (75,2% vs 78,2% en test).
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto, o inventar columnas y tablas no presentes en el esquema.
- Limitacion de idioma: solo soporta ingles; las preguntas en otros idiomas no estan cubiertas por el entrenamiento.
- Dependencia del formato de prompt: el autor advierte que debe usarse el formato exacto de entrenamiento (system message especifico, `Database schema:`, `CREATE TABLE`), lo que limita su uso fuera de ese contrato.
- El adaptador requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct; no es un modelo autonomo.
- La decision de seleccion del autor (regla pre-registrada que elegia el modelo base por empate en dev) se mantuvo pese a la mejora en test, lo que indica que la ventaja del adaptador no era detectable con el conjunto de validacion disponible; el propio autor senala que el empate significaba "no se puede determinar", no "no hay diferencia".
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset Spider (xlangai/spider) para usos derivados.
- Para produccion, se recomienda validar el SQL generado con un parser o motor de base de datos antes de ejecutarlo, dado el 1,3% de consultas invalidas observado en test.

## Enlaces

- Hugging Face: https://huggingface.co/albingeorgekurian/qwen2.5-coder-7b-instruct-spider-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Repositorio GitHub (codigo, tests y metricas): https://github.com/albin-george-kurian/text2sql-qwen2.5-coder-7b-qlora
- Registro de seleccion pre-registrado: https://github.com/albin-george-kurian/text2sql-qwen2.5-coder-7b-qlora/blob/main/results/selection_record.md
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Imagen de resultados: https://huggingface.co/albingeorgekurian/qwen2.5-coder-7b-instruct-spider-qlora/resolve/main/assets/results.png
