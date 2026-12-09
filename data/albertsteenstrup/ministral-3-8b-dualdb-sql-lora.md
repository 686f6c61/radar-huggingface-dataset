# AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA

## Resumen

Ministral-3-8B-DualDB-SQL-LoRA es un adaptador LoRA de tipo PEFT sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por AlbertSteenstrup para la competicion White Circle Halo (track `ft-mistral`). Su proposito concreto es mejorar la generacion de consultas SQL de solo lectura para SQLite a partir de un esquema de base de datos y una pregunta en lenguaje natural. El adaptador se publica bajo licencia Apache-2.0 y solo declara soporte para ingles.

El elemento diferenciador del proyecto es su protocolo de evaluacion dual-DB: cada pregunta se comprueba sobre dos bases de datos con las mismas tablas pero filas distintas, y una consulta solo se considera correcta si devuelve el resultado esperado en ambas. Esto penaliza las consultas que se ajustan a un conjunto concreto de datos en lugar de capturar la logica del esquema, un fallo habitual en text-to-SQL.

El adaptador tiene un tamano de repositorio de 0,4 GB (solo pesos LoRA, no el modelo completo) y se entrena con rango 32 sobre las capas de atencion y MLP de las 34 capas de texto del modelo base. No es un modelo autonomo: requiere cargar el modelo base Ministral 3 8B Instruct y aplicar el adaptador encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral 3 8B Instruct) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (el ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones habituales de Mistral) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las capas de atencion y MLP de las 34 capas de texto del modelo base Ministral 3 8B Instruct. El entrenamiento consistio en 3 epocas, 294 pasos, batch de 16 y tasa de aprendizaje 3e-5, ejecutado en una unica GPU H100 en Modal con un tiempo de 29 a 49 minutos por semilla.

La metodologia de entrenamiento, denominada Diag-OPSD en el framework Halo, parte de un filtrado de datos: el modelo base intenta cada pregunta de entrenamiento 8 veces y se conservan aquellas que a veces o nunca resuelve. Para cada una se genera una pista a partir de un intento fallido (tipo de error, divergencia del resultado correcto y regla sobre el escollo SQL subyacente). Durante el entrenamiento el modelo aprende tanto de la respuesta correcta como de como respondería si pudiera ver la pista, de modo que internaliza la evitacion del error cuando no hay pista. Se anadieron 399 preguntas generales de SQL respondidas por el propio modelo base para preservar conocimiento previo. El dataset de entrenamiento es la configuracion `diag_opsd_12dom_rehearse` de AlbertSteenstrup/dualdb-sql-diag-opsd, con 1.567 filas (1.168 filas con pista de 12 dominios de entrenamiento mas 399 filas generales de SQL).

## Capacidades

- Generacion de consultas SQL de solo lectura para SQLite a partir de un esquema y una pregunta en lenguaje natural.
- Razonamiento multi-turno: el modelo maneja conversaciones de hasta 4 turnos segun los tests publicados.
- Salida estructurada: la consulta se devuelve dentro de las etiquetas `<final_sql>...</final_sql>`.
- Generalizacion a nuevos esquemas y datos: el entrenamiento excluye los dominios de test, de modo que el adaptador se evalua sobre tablas y filas no vistas.
- Capacidades generales heredadas del modelo base (MMLU-Pro, IFBench, LiveCodeBench, GPQA Diamond, AIME25) con variaciones no significativas estadisticamente (p < 0,05) respecto al base.
- Soporte de function calling heredado del base (BFCL_v3), aunque ligeramente degradado (224 frente a 227 aciertos de 250).
- No soporta vision, audio ni thinking mode explicito en la informacion disponible.

## Casos de uso

- Generacion de consultas SQL en produccion sobre SQLite: el adaptador recibe el DDL del esquema y la pregunta del usuario y devuelve una consulta de solo lectura lista para ejecutar, con la ventaja de que el entrenamiento dual-DB penaliza consultas que dependen de filas concretas.
- Asistentes de analitica para equipos no tecnicos: un usuario formula preguntas en lenguaje natural sobre un esquema conocido y el modelo traduce a SQL, reduciendo la dependencia de analistas para consultas exploratorias.
- Evaluacion de robustez de pipelines text-to-SQL: el protocolo dual-DB del proyecto sirve como metodo de validacion para detectar consultas sobreajustadas a un dataset concreto.
- Integracion en herramientas de BI y notebooks: al devolver la consulta en etiquetas `<final_sql>`, es sencillo extraerla y ejecutarla en un motor SQLite embebido.
- Agentes conversacionales de datos multi-turno: el modelo mantiene contexto de hasta 4 turnos, lo que permite refinar consultas de forma iterativa (por ejemplo, anadir filtros o agregaciones).
- Despliegue con vLLM y multiples adaptadores: al ser un LoRA de rango 32, puede servirse junto al modelo base con `--enable-lora`, permitiendo alternar entre el modelo general y el especializado en SQL sin duplicar pesos.
- Generacion de consultas para entornos de test y CI: util para poblar fixtures o validar migraciones de esquema en bases de datos de prueba.

## Benchmarks y rendimiento

Los datos publicados por el autor (media de 3 semillas de evaluacion a temperatura 0,2; "este adaptador" corresponde a la semilla de entrenamiento 1001; "3 semillas" es la media de las semillas 1001, 1002 y 1003):

| Test | Modelo base | Este adaptador | 3 semillas |
|---|---:|---:|---:|
| Held-out SQL, hasta 4 turnos (312 preguntas, 6 dominios no vistos) | 35,69 | 68,37 | 74,39 (68,37 / 83,54 / 71,26) |
| Held-out SQL, un turno | 33,45 | 77,24 | 75,85 |
| Nuevos dominios, puntuados una vez (fresh_v2, 104 preguntas) | 58,34 | 68,58 | 71,79 (68,58 / 74,35 / 72,43) |
| Nuevos dominios usados durante el trabajo (fresh_v1, 104 preguntas) | 67,63 | 63,78 | 70,29 (63,78 / 66,98 / 80,12) |
| BIRD Mini-Dev exactitud de ejecucion (500) | 13,20 | 15,60 | 14,86 |
| MMLU-Pro (300) | 64,78 | 62,88 | 64,44 |
| IFBench prompt-strict (300) | 23,78 | 24,00 | 23,29 |
| BFCL_v3, aciertos de 250 (greedy) | 227 | 224 | 223,66 |

Comparacion por pregunta de habilidades generales de este adaptador frente al base (greedy): MMLU-Pro (1.000) 64,70 a 64,00; IFBench 25,00 a 23,00; LiveCodeBench (175) 29,15 a 30,28; GPQA Diamond 45,96 a 44,94; AIME25 26,67 a 23,33. Ninguno de estos cambios es significativo a p < 0,05.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB; el modelo base Ministral 3 8B Instruct requiere aproximadamente 16 GB en BF16 y alrededor de 5-6 GB en cuantizacion de 4 bits (estimacion estandar para un modelo de 8B, no confirmada en la model card).
- GPU recomendadas: H100 para entrenamiento (el autor uso una H100 en Modal, 29-49 minutos por semilla). Para inferencia, A100, H100 o RTX 4090 son suficientes para el modelo base en BF16 o cuantizado.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 4080, RTX 3090) usando cuantizacion o BF16 con contexto moderado.
- Despliegue: el autor documenta vLLM con `--enable-lora --max-lora-rank 32 --lora-modules dualdb=...` y `--max-model-len 16384`. Tambien es compatible con cualquier stack que soporte PEFT (transformers + peft) y, si se fusiona el adaptador, con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-DualDB-SQL-LoRA | 8B (base) + LoRA r32 | no disponible (ejemplo vLLM a 16k) | Text-to-SQL SQLite especializado | Apache-2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8B | no disponible | Modelo general instruct | Apache-2.0 | Hugging Face |
| Adaptadores text-to-SQL genericos sobre modelos 7-8B | 7-8B | variable | Text-to-SQL sin validacion dual-DB | variable | variable |

No se dispone de datos de benchmarks de terceros para comparar directamente con otros adaptadores text-to-SQL; la comparativa mas fiable es contra el propio modelo base, donde el adaptador mejora el held-out SQL de 35,69 a 68,37 en la semilla 1001.

## Limitaciones y advertencias

- Los dominios de evaluacion son sinteticos y escritos por un unico equipo; las preguntas de cada dominio provienen de 13 plantillas, por lo que la puntuacion held-out mide nuevos esquemas y datos, no nuevos tipos de pregunta.
- Alta varianza entre semillas de entrenamiento: 68,37 / 83,54 / 71,26 en held-out para las semillas 1001, 1002 y 1003.
- En fresh_v1 el adaptador queda por debajo del modelo base (63,78 frente a 67,63); los modelos afinados aciertan aproximadamente la mitad de preguntas de dificultad moderada que el base.
- El adaptador nunca ejecuta una consulta de sondeo antes de responder; el modelo base a veces si lo hace.
- BFCL_v3 baja 3 elementos respecto al base (224 frente a 227), lo que sugiere una ligera degradacion en function calling.
- Las puntuaciones BIRD son bajas para todos los modelos porque la revision del 26-10-2026 de BIRD Mini-Dev es mas dificil.
- Una fila general de entrenamiento SQL comparte el nombre de tabla `recipes` con un dominio held-out, posible fuga menor.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- Riesgo de alucinacion en esquemas no vistos: el modelo puede inventar columnas o tablas si el DDL no se proporciona de forma explicita.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Ministral 3 8B Instruct.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/AlbertSteenstrup/Ministral-3-8B-DualDB-SQL-LoRA
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/AlbertSteenstrup/dualdb-sql-diag-opsd
- Framework Halo: https://github.com/whitecircle/halo
- Script de destilacion Diag-OPSD: `scripts/training/distillation/self_distill.py` (dentro del repositorio Halo)
- Configuracion de entrenamiento: `competition_ft/configs/diag-opsd-12dom-rehearse-ministral3-8b-lora.yaml` (dentro del repositorio Halo)
- Script de evaluacion vLLM: `competition_ft/eval_vllm.py` (dentro del repositorio Halo)
