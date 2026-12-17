# Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo

## Resumen

`Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo` es un adaptador LoRA (formato PEFT) sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct`, especializado en generacion de consultas SQLite a partir de esquemas y preguntas en lenguaje natural (text-to-SQL) sobre el benchmark Spider. Lo desarrolla el usuario Fazzzal y se publica bajo licencia Apache 2.0.

El adaptador se ha post-entrenado en dos fases: primero un ajuste supervisado con QLoRA (4 bits NF4) y despues un refinamiento con Group Relative Policy Optimization (GRPO) guiado por un verificador determinista de ejecucion SQLite con penalizacion por alucinacion de esquema. El resultado es una mejora de +20,79 puntos porcentuales en Execution Accuracy (42,94% a 63,73%) y de +15,28 puntos en tasa de SQL valido (70,89% a 86,17%) respecto al modelo base cero-shot sobre el split de desarrollo completo de Spider (1.034 preguntas).

Es relevante porque demuestra que es posible obtener mejoras sustanciales en una tarea estructurada con un presupuesto de computo minimo (una unica GPU T4 de 16 GB en Kaggle) y porque documenta de forma inusual un proceso de ablacion con resultados negativos (GRPO en frio) y positivos (GRPO tras SFT). No obstante, el adaptador requiere cargar antes el adaptador SFT de la etapa 1; aplicarlo directamente sobre el modelo base degrada la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 1,5 mil millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | 4 bits NF4 con doble cuantizacion (QLoRA); el adaptador se distribuye en safetensors y se aplica sobre pesos fp16 o 4 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,5 mil millones de parametros de la familia Qwen2.5-Coder, en su variante Instruct. Sobre el se entrena un adaptador LoRA en dos etapas secuenciales. La etapa 1 (`qlora_sft`) aplica ajuste supervisado con QLoRA en 4 bits NF4, 2 epocas y 610 prompts del dataset `xlangai/spider`. La etapa 2, que corresponde a este repositorio, aplica GRPO con un verificador de ejecucion SQLite determinista que penaliza las alucinaciones de esquema con un termino de -0,3 y usa un filtrado de prompts basado en el rendimiento del SFT (G=6, 2 epocas).

Un detalle tecnico importante es que el adaptador GRPO se entrena sobre los pesos ya fusionados del SFT en fp16, no sobre el modelo base original. Esto mantiene la referencia KL de `GRPOTrainer` anclada a la politica SFT (62,57% EX) en lugar del modelo base en frio (42,94% EX). El entrenamiento completo cabe en una GPU T4 de 16 GB. La ablacion documentada muestra que GRPO en frio (sin SFT previo) eleva el cumplimiento del formato de etiquetas think al 83,6% pero dispara las alucinaciones de esquema al 40,4%, lo que justifica el calentamiento con SFT.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Razonamiento breve intermedio mediante etiquetas think antes de emitir la consulta final (aunque en la practica los adaptadores SFT y GRPO emiten directamente las etiquetas sql sin trazas de razonamiento).
- Cumplimiento de esquema: el entrenamiento penaliza el uso de tablas y columnas no definidas en el DDL proporcionado.
- Generacion de SQL ejecutable contra SQLite (tasa de SQL valido del 86,17% en el split de desarrollo de Spider).
- Salida estructurada mediante etiquetas sql delimitadas, facil de parsear en pipelines.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Asistentes de analitica conversacional: el modelo traduce preguntas de negocio en consultas SQLite ejecutables sobre un esquema dado, con una tasa de SQL valido del 86,17% que reduce la necesidad de reintentos en produccion.
- Generacion de consultas en herramientas de BI internas: integrado como componente de traduccion lenguaje natural a SQL dentro de un panel de exploracion de datos, donde el esquema se inyecta como DDL en el prompt.
- Automatizacion de informes bajo demanda: un bot que recibe una pregunta y un esquema y devuelve la consulta lista para ejecutar, aprovechando la latencia mediana de 889,3 ms en GPU T4.
- Educacion y formacion en SQL: el modelo puede generar consultas de referencia para ejercicios sobre bases de datos SQLite, con la ventaja de que su entrenamiento penaliza referencias a tablas inexistentes.
- Evaluacion de pipelines text-to-SQL: sirve como linea base ligera y reproducible (1,5B parametros, adaptador de ~0,1 GB) para comparar tecnicas de post-entrenamiento con RL en tareas estructuradas.
- Prototipado en entornos con recursos limitados: al caber en una GPU T4 de 16 GB en cuantizacion 4 bits NF4, permite desplegar un sistema text-to-SQL en infraestructura de bajo coste o en cuadernos gratuitos de Kaggle.
- Filtrado y validacion de consultas generadas: puede usarse como generador candidato en un esquema de muestreo multiple con verificacion por ejecucion, dado que el entrenamiento con GRPO ya optimiza contra un verificador SQLite.

## Benchmarks y rendimiento

Evaluacion sobre el split de desarrollo completo de Spider (N = 1.034, 20 bases de datos no vistas), decodificacion greedy (`do_sample=False`, `max_length=1536`, `batch_size=8`):

| Modelo | SQL valido % | Execution Accuracy (EX) | Alucinaciones de esquema | SQL valido con resultado incorrecto | Latencia mediana |
|---|---|---|---|---|---|
| `base_zero_shot` (Qwen2.5-Coder-1.5B-Instruct) | 70,89% | 42,94% (444/1034) | 26,5% (274) | 27,9% (289) | 2818,8 ms |
| `qlora_sft` (etapa 1: 2 epocas, 610 prompts) | 84,14% | 62,57% (647/1034) | 15,0% (155) | 21,6% (223) | 917,7 ms |
| `sft_targeted_grpo` (etapa 2, este adaptador) | 86,17% | 63,73% (659/1034) | 12,7% (131) | 22,4% (232) | 889,3 ms |

Ablacion diagnostica sobre un corte de 250 ejemplos:

| Ejecucion (n = 250) | Formato estricto % | SQL valido % | EX % | Alucinacion de esquema % | Latencia mediana |
|---|---|---|---|---|---|
| `base_zero_shot` | 0,0% | 64,8% | 43,6% | 33,6% | 2624,0 ms |
| `qlora_grpo` (arranque en frio, G=4, 1 epoca) | 83,6% | 58,0% | 42,8% | 40,4% | 3528,7 ms |
| `qlora_sft` | 0,0% | 77,2% | 58,0% | no disponible | 934,3 ms |
| `sft_then_grpo` (filtrado por base, G=4, 1 epoca) | 0,0% | 78,4% | 58,8% | 21,2% | 916,8 ms |
| `sft_targeted_grpo` (filtrado por SFT, G=6, 2 epocas) | 0,0% | 80,0% | 58,8% | 18,8% | 956,1 ms |

Ganancias clave respecto al modelo base: +20,79 pp de EX, +15,28 pp de SQL valido, reduccion relativa del 52,2% en alucinaciones de esquema y una latencia mediana 3,17 veces menor. Frente al adaptador SFT: corrige 36 fallos de EX y rompe 24 (neto +12 EX), y corrige 43 consultas no ejecutables y rompe 22 (neto +21 SQL valido).

## Requisitos de hardware

- VRAM estimada para inferencia: en 4 bits NF4 con doble cuantizacion, el modelo base de 1,5B ocupa aproximadamente 1-2 GB de pesos, mas el adaptador LoRA y las activaciones; cabe comodamente en 8 GB. En fp16, los pesos ocupan unos 3 GB y el pico con contexto de 1536 tokens ronda los 4-6 GB.
- GPU recomendadas: T4 de 16 GB (entorno de entrenamiento y evaluacion documentado), cualquier RTX con 8 GB o mas (RTX 3060, 3070, 4060, 4070, 4090), A100 y H100 para despliegue a escala.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas en cuantizacion 4 bits.
- Opciones de despliegue: `transformers` con `peft` y `bitsandbytes` (procedimiento documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion proporcionada y requeririan fusionar los adaptadores a los pesos base.
- Latencia y throughput estimados: latencia mediana de 889,3 ms por consulta en el entorno de evaluacion documentado (greedy, `max_length=1536`, `batch_size=8`). El throughput no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sft_targeted_grpo` (este adaptador) | 1,5B + LoRA | no disponible | 63,73% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `qlora_sft` (etapa 1, mismo autor) | 1,5B + LoRA | no disponible | 62,57% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `Qwen2.5-Coder-1.5B-Instruct` (modelo base) | 1,5B | no disponible | 42,94% | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparables de otros modelos text-to-SQL (por ejemplo, variantes de 7B o modelos especializados en SQL) evaluados bajo el mismo protocolo de ejecucion SQLite, por lo que la comparativa se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Dependencia obligatoria de la etapa 1: aplicar este adaptador directamente sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct` sin fusionar antes el adaptador `qwen2.5-coder-1.5b-spider-qlora-sft` produce salidas degradadas.
- Riesgo de alucinacion de esquema: pese a la penalizacion, el 12,7% de las consultas del split de desarrollo referencian tablas o columnas inexistentes.
- Tasa de error en ejecucion: el 22,4% de las consultas son SQL valido pero devuelven un resultado incorrecto, por lo que no debe confiarse en la salida sin verificacion.
- Dominio restringido: entrenado exclusivamente sobre el benchmark Spider (SQLite), lo que limita su generalizacion a otros dialectos (PostgreSQL, MySQL, T-SQL) y a esquemas muy grandes.
- Idioma: solo ingles; las preguntas en castellano no estan cubiertas por el entrenamiento.
- Formato: aunque el prompt de sistema solicita trazas de razonamiento en etiquetas think, los adaptadores SFT y GRPO emiten directamente las etiquetas sql, de modo que el cumplimiento estricto del formato de razonamiento es del 0,0%.
- Licencia: Apache 2.0 en el adaptador, pero la model card advierte de que hay que verificar la compatibilidad con los terminos del modelo base y del dataset `xlangai/spider` antes de publicar o usar comercialmente.
- Contexto: la longitud de contexto efectiva del modelo base no se detalla en la informacion proporcionada; las evaluaciones usan `max_length=1536`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Repositorio GitHub: https://github.com/Fazzzal/text-to-sql-grpo-slm
- Adaptador etapa 1 (SFT): `Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft` (referenciado en la model card; URL no proporcionada)
- Aplicacion Streamlit de exploracion de benchmarks: enlace pendiente de publicacion segun la model card
