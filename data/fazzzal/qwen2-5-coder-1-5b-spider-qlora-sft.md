# Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft

## Resumen

`Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft` es un adaptador LoRA (PEFT) de tipo QLoRA SFT entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B-Instruct` para la tarea de text-to-SQL sobre el conjunto de datos Spider (`xlangai/spider`). Lo desarrolla el usuario Fazzzal y se publica en Hugging Face bajo licencia Apache 2.0, con un tamano de repositorio de 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo.

El adaptador resuelve un problema muy concreto: convertir preguntas en lenguaje natural y un esquema SQLite (DDL) en una consulta SQL ejecutable. Segun la model card, alcanza un 62,57 % de Execution Accuracy y un 84,14 % de SQL valido sobre el split completo de Spider dev (N = 1.034), frente al 42,94 % y 70,89 % del modelo base sin ajuste. Ademas, reduce la latencia mediana de 2.818,8 ms a 917,7 ms.

Su relevancia radica en que demuestra que un ajuste QLoRA de bajo coste (entrenado en una unica GPU T4 de 16 GB en Kaggle) sobre un modelo de 1.500 millones de parametros puede mejorar de forma sustancial la generacion de SQL, y sirve ademas como etapa 1 obligatoria para un adaptador GRPO de etapa 2 (`Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | No disponible (el adaptador LoRA se publica sobre un modelo base de 1,5 B de parametros; el numero exacto de parametros del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantizacion (`bnb_4bit_use_double_quant=True`); inferencia documentada con `BitsAndBytesConfig` en 4-bit NF4 y `compute_dtype=float16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga en fp16 o 4-bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1,5 B de parametros orientado a generacion de codigo. El ajuste es un QLoRA SFT (supervised fine-tuning) en precision 4-bit NF4 con doble cuantizacion, ejecutado en una unica GPU T4 de 16 GB en el entorno gratuito de Kaggle. La libreria de carga es `peft` y el pipeline es `text-generation`.

Los datos provienen del split `train` de `xlangai/spider`, barajado con `random.seed(42)`, y se filtraron mediante un criterio de dificultad Pass@4 (la model card describe el proceso como "Pass@4 difficulty-filtered prompts"). El prompt de entrenamiento e inferencia usa un system prompt que instruye al modelo a razonar brevemente dentro de etiquetas `reasoning` y a emitir unicamente la consulta SQLite final dentro de etiquetas `sql`. No se documentan en la informacion disponible detalles sobre numero total de tokens de entrenamiento, hiperparametros de LoRA (rango, alpha), epocas ni uso de RLHF/DPO en esta etapa 1. La etapa 2 (GRPO) se distribuye como adaptador separado.

## Capacidades

- Generacion de consultas SQLite a partir de un esquema DDL y una pregunta en lenguaje natural.
- Razonamiento breve previo a la respuesta (traza de razonamiento en etiquetas `reasoning`) aunque, segun la model card, el adaptador de etapa 1 emite directamente la consulta dentro de etiquetas `sql` sin trazas de razonamiento.
- Generacion de texto conversacional en formato chat (pipeline `text-generation`, plantilla de chat de Qwen).
- Soporte de esquemas con multiples tablas y columnas (evaluado sobre 20 bases de datos no vistas en Spider dev).
- Capacidad de ejecucion de SQL valido: 84,14 % de las consultas generadas son ejecutables en SQLite.
- Capacidades multilingues: solo ingles.
- No se documentan tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente de consultas sobre bases de datos SQLite: el modelo recibe el DDL de una base de datos y una pregunta del usuario y devuelve una consulta SQL ejecutable, con un 62,57 % de acierto exacto en Spider dev, adecuado para prototipos y herramientas internas.
- Generacion de SQL en aplicaciones de analitica: integrado en un backend que expone un esquema y una pregunta en lenguaje natural, el adaptador produce SQL para ejecutar contra SQLite con una latencia mediana de 917,7 ms, apta para uso interactivo.
- Educacion y formacion en SQL: el modelo puede mostrar la consulta generada a partir de una pregunta y un esquema, sirviendo como ayuda para estudiantes que aprenden a traducir requisitos a SQL.
- Preprocesamiento en pipelines de datos: generacion automatica de consultas para extraer informes o agregados a partir de esquemas conocidos, reduciendo el trabajo manual de escritura de SQL.
- Base para ajuste en dos etapas: el adaptador es la etapa 1 obligatoria para el adaptador GRPO de etapa 2 (`Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo`), que mejora el EX hasta el 63,73 %; se usa fusionandolo en fp16 antes de cargar el adaptador GRPO.
- Evaluacion de investigacion en text-to-SQL: sirve como linea base reproducible de QLoRA SFT sobre Spider para comparar con tecnicas de RL (GRPO) y medir mejoras en Execution Accuracy y reduccion de alucinaciones de esquema.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,5 B, puede ejecutarse en GPU de consumo con cuantizacion 4-bit, lo que permite prototipar text-to-SQL en portatiles o estaciones de trabajo modestas.

## Benchmarks y rendimiento

Evaluacion sobre el split completo de Spider dev (N = 1.034, 20 bases de datos no vistas), con decodificacion greedy (`do_sample=False`, `max_length=1536`, `batch_size=8`) y ejecucion SQLite de solo lectura:

| Modelo | SQL valido % | Execution Accuracy (EX) | Alucinaciones de esquema | SQL valido, resultado incorrecto | Latencia mediana |
|---|---|---|---|---|---|
| `base_zero_shot` (Qwen2.5-Coder-1.5B-Instruct) | 70,89 % | 42,94 % (444/1.034) | 26,5 % (274) | 27,9 % (289) | 2.818,8 ms |
| `qlora_sft` (este adaptador) | 84,14 % | 62,57 % (647/1.034) | 15,0 % (155) | 21,6 % (223) | 917,7 ms |
| `sft_targeted_grpo` (etapa 2, sobre este adaptador) | 86,17 % | 63,73 % (659/1.034) | 12,7 % (131) | 22,4 % (232) | 889,3 ms |

Mejoras del adaptador frente al modelo base: +19,63 puntos porcentuales de Execution Accuracy, +13,25 puntos de SQL valido, reduccion relativa del 43,4 % en alucinaciones de esquema y latencia mediana 3,07 veces menor. Desglose de fallos de `qlora_sft`: 647 aciertos exactos (62,6 %), 223 SQL valido con resultado incorrecto (21,6 %), 155 alucinaciones de esquema (15,0 %), 9 otros errores de SQL (0,9 %) y 0 sin SQL extraido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una T4 de 16 GB con cuantizacion 4-bit NF4. Con el modelo base de 1,5 B en 4-bit y el adaptador, la huella es reducida (del orden de pocos GB), aunque la cifra exacta no se documenta.
- GPU recomendadas: el autor uso una NVIDIA T4 de 16 GB para el entrenamiento; para inferencia cabe en GPU de consumo con cuantizacion 4-bit, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: si, segun el entrenamiento en T4 de 16 GB y la carga documentada en 4-bit; no se detallan modelos de consumo concretos.
- Opciones de despliegue: carga documentada con `transformers` + `peft` + `bitsandbytes` (4-bit NF4, `attn_implementation="sdpa"`, `device_map="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: latencia mediana de 917,7 ms por consulta en la evaluacion sobre Spider dev con decodificacion greedy; no se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Execution Accuracy (Spider dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft` (este adaptador) | Adaptador sobre 1,5 B | No disponible | 62,57 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| `Qwen/Qwen2.5-Coder-1.5B-Instruct` (modelo base, zero-shot) | 1,5 B | No disponible | 42,94 % | Apache 2.0 | Hugging Face |
| `Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo` (etapa 2) | Adaptador sobre 1,5 B | No disponible | 63,73 % | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo con datos en ingles de Spider, su cobertura linguistica es limitada.
- Riesgo de alucinacion: un 15,0 % de las consultas generadas presentan alucinaciones de esquema (referencias a tablas o columnas inexistentes) y un 21,6 % son SQL valido pero con resultado incorrecto; conviene validar las consultas antes de ejecutarlas en produccion.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no se documenta y depende del modelo base.
- Restricciones de licencia: el adaptador es Apache 2.0, pero la propia model card advierte de verificar la compatibilidad con la licencia del modelo base y con los terminos de `xlangai/spider` antes de publicar o usar comercialmente.
- Caveat de formato: el adaptador emite directamente etiquetas `sql` sin trazas de razonamiento, por lo que una comprobacion estricta de etiquetas `reasoning` + `sql` da 0,0 % aunque la extraccion de SQL funcione en todas las consultas.
- Caveat de dependencias: con versiones antiguas de `peft` puede aparecer un aviso `UserWarning: Unexpected keyword arguments ['astra_config']` al cargar los pesos; se recomienda actualizar `peft`.
- Uso en produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso real ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/Fazzzal/qwen2.5-coder-1.5b-spider-qlora-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Repositorio GitHub: https://github.com/Fazzzal/text-to-sql-grpo-slm
- Adaptador etapa 2 (GRPO): `Fazzzal/qwen2.5-coder-1.5b-spider-sft-targeted-grpo` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
