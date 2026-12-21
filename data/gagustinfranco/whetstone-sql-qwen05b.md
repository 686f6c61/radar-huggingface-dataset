# GAgustinFranco/whetstone-sql-qwen05b

## Resumen

Whetstone SQL es un adaptador LoRA sobre Qwen2.5-Coder-0.5B-Instruct, publicado por GAgustinFranco, entrenado para la tarea de text-to-SQL: convertir una pregunta en lenguaje natural junto con un esquema `CREATE TABLE` en una unica consulta SQL de solo lectura, con enfasis en analitica sobre PostgreSQL (esquema de comercio electronico del agente Quarry). Forma parte del proyecto Whetstone, que compara este adaptador con enfoques zero-shot, few-shot y un agente de recuperacion con bucle de reparacion, usando intervalos de confianza.

El modelo tiene 502.830.976 parametros en total, de los cuales 8.798.208 son entrenables en el adaptador LoRA, y se distribuye tanto como adaptador PEFT (safetensors) como en archivos GGUF fusionados. Su relevancia radica en demostrar que un modelo de 0,5B con un ajuste LoRA ligero (una epoca, 497 pasos, 7.950 registros, una Tesla T4) puede mejorar de forma significativa la exactitud de ejecucion frente al modelo base en un dominio concreto, lo que lo hace viable para despliegues locales de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 502.830.976 |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables | 8.798.208 |
| Longitud de contexto | no disponible (longitud maxima de secuencia en entrenamiento: 1024) |
| Tipos de cuantizacion | GGUF q4_k_m (fusionado); adaptador en safetensors (fp16 en entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY-SA 4.0 para el adaptador y los GGUF fusionados; el modelo base Qwen2.5-Coder-0.5B-Instruct es Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado) |
| Modelo base | Qwen/Qwen2.5-Coder-0.5B-Instruct |
| Libreria | peft |
| Dataset | xlangai/spider (Spider 1.0, train split) + pares sinteticos sobre esquema de comercio electronico |
| Tamano del repo | 1.0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el transformer decoder-only de Qwen2.5-Coder-0.5B-Instruct mediante LoRA de rango 16, alpha 32 y dropout 0,05, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El entrenamiento se realizo con PEFT y el `SFTTrainer` de TRL con perdida solo en la completion, tasa de aprendizaje 0,0002 con decaimiento coseno y warmup ratio 0,03, batch efectivo de 16 (4 x 4), precision fp16, semilla 42 y una epoca (497 pasos de optimizador) sobre 7.950 registros. El tiempo total fue de 1.256 segundos con un pico de memoria GPU de 7,97 GB en una Tesla T4.

Los datos de entrenamiento combinan el split de entrenamiento de Spider 1.0 (CC BY-SA 4.0, particionado por base de datos, sin usar dev/test) y pares sinteticos pregunta/SQL generados a partir de plantillas sobre el esquema de comercio electronico de Quarry, validados por ejecucion en PostgreSQL. Antes del entrenamiento se realizaron comprobaciones de fuga mediante coincidencia exacta y difusa de preguntas y SQL contra todos los conjuntos de evaluacion. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de consultas SQL `SELECT` de solo lectura a partir de una pregunta en lenguaje natural y un esquema `CREATE TABLE`.
- Enfoque especifico en PostgreSQL y en analitica sobre esquemas de comercio electronico.
- Generacion de texto conversacional conversacional (heredada del modelo base Instruct).
- Soporte de codigo en general, por su base Qwen2.5-Coder.
- Formato de prompt especifico del adaptador (no generico); requiere respetar la plantilla de chat del modelo base.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Asistentes de analitica sobre PostgreSQL: el adaptador traduce preguntas de negocio en consultas `SELECT` sobre un esquema dado, con una tasa de SQL valido del 78 % en `quarry_gold` y 75,1 % en `spider_dev`, lo que lo hace adecuado como primer paso de un asistente interno.
- Investigacion sobre modelos pequenos para text-to-SQL: el proyecto incluye intervalos de confianza y comparaciones pareadas frente a zero-shot, few-shot y un agente de reparacion, por lo que sirve como linea base reproducible para experimentos academicos.
- Generacion de consultas en pipelines de BI con validacion previa: al colocarse detras de un guard que valida y ejecuta SQL en solo lectura, puede alimentar cuadros de mando o informes automatizados sin riesgo de escritura accidental.
- Prototipado local en hardware modesto: con 0,5B de parametros y una version GGUF q4_k_m, puede ejecutarse en CPU o en GPUs de consumo mediante Ollama o llama.cpp, lo que facilita demos y entornos sin GPU dedicada.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de esquemas didacticos, aunque conviene revisar la salida por su tasa de error.
- Automatizacion de consultas exploratorias en entornos de staging: su bajo coste de inferencia permite integrarlo en herramientas de linea de comandos o notebooks para explorar bases de datos de prueba.
- Evaluacion de tecnicas de fine-tuning eficiente: el adaptador LoRA de rango 16 con 8,8M de parametros entrenables sirve como referencia para comparar LoRA frente a QLoRA (ambos reportados en la model card).

## Benchmarks y rendimiento

Exactitud de ejecucion (EX, %) con intervalos de confianza al 95 %, comparando el modelo base (zero-shot y few-shot) con el adaptador LoRA y una variante QLoRA:

| Conjunto | Sistema | n | EX % [IC 95 %] | SQL valido % [IC 95 %] |
|---|---|---|---|---|
| quarry_gold | zero_shot | 100 | 17,0 [10,0, 25,0] | 45,0 [36,0, 54,0] |
| quarry_gold | few_shot | 100 | 23,7 [16,0, 31,3] | 51,3 [42,7, 59,7] |
| quarry_gold | lora-qwen05b | 100 | 35,0 [26,0, 46,0] | 78,0 [69,0, 86,0] |
| quarry_gold | qlora-qwen05b | 100 | 34,0 [25,0, 44,0] | 76,0 [67,0, 84,0] |
| quarry_adapted | zero_shot | 13 | 0,0 [0,0, 0,0] | 15,4 [0,0, 38,5] |
| quarry_adapted | few_shot | 13 | 5,1 [0,0, 12,8] | 46,2 [25,6, 64,1] |
| quarry_adapted | lora-qwen05b | 13 | 23,1 [0,0, 46,2] | 61,5 [38,5, 84,6] |
| spider_dev | zero_shot | 1034 | 44,0 [41,0, 47,3] | 61,3 [58,4, 64,3] |
| spider_dev | few_shot | 1034 | 45,7 [43,2, 48,4] | 66,5 [64,2, 69,1] |
| spider_dev | lora-qwen05b | 1034 | 57,6 [54,4, 60,7] | 75,1 [72,3, 77,6] |
| spider_dev | qlora-qwen05b | 1034 | 54,9 [51,8, 57,9] | 73,0 [70,1, 75,6] |

Diferencias pareadas frente a zero-shot (mismos items):

| Conjunto | Comparacion | Items | Delta EX pp [IC 95 %] | Significativo |
|---|---|---|---|---|
| quarry_gold | lora-qwen05b - zero_shot | 100 | +18,0 [+10,0, +28,0] | si |
| quarry_gold | qlora-qwen05b - zero_shot | 100 | +17,0 [+10,0, +26,0] | si |
| quarry_adapted | lora-qwen05b - zero_shot | 13 | +23,1 [+0,0, +46,2] | no (el IC incluye 0) |
| spider_dev | lora-qwen05b - zero_shot | 1034 | +13,6 [+10,5, +16,3] | si |
| spider_dev | qlora-qwen05b - zero_shot | 1034 | +10,9 [+7,8, +13,6] | si |

Paridad GGUF (modelo fusionado fp16 frente a GGUF servido por Ollama, temperatura 0, muestra de 100 prompts de Spider dev):

| GGUF | Modo | Items | Same SQL % | Same result % | EX HF % | EX GGUF % | Diferencia EX (GGUF - HF) |
|---|---|---|---|---|---|---|---|
| whetstone-sql-q4_k_m.gguf | chat | 100 | 47,0 [37,0, 57,0] | 66,0 [56,0, 75,0] | 52,0 [43,0, 62,0] | 50,0 [40,0, 60,0] | -2,0 [-8,0, 4,0] |
| whetstone-sql-q4_k_m.gguf | raw | 100 | 47,0 [37,0, 57,0] | 66,0 [56,0, 75,0] | 52,0 [43,0, 62,0] | 50,0 [40,0, 60,0] | -2,0 [-8,0, 4,0] |

La diferencia de exactitud entre GGUF y el modelo fusionado en Hugging Face no es significativa (el intervalo incluye 0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El entrenamiento requirio un pico de 7,97 GB en una Tesla T4 con precision fp16 y longitud maxima de 1024.
- GPU recomendadas: Tesla T4 (usada en entrenamiento); por el tamano del modelo base (0,5B), cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar la version cuantizada.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y en CPU mediante llama.cpp u Ollama con el GGUF q4_k_m.
- Opciones de despliegue: Ollama (el proyecto exporta y sirve el GGUF con un Modelfile), llama.cpp, y cualquier runtime compatible con PEFT/transformers para el adaptador en safetensors.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo duro 1.256 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whetstone SQL (adaptador LoRA) | 0,5B (8,8M entrenables) | no disponible | 57,6 % | CC BY-SA 4.0 (adaptador); Apache-2.0 (base) | Hugging Face, GGUF via Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base, zero-shot) | 0,5B | no disponible | 44,0 % | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base, few-shot) | 0,5B | no disponible | 45,7 % | Apache-2.0 | Hugging Face |
| Whetstone SQL QLoRA | 0,5B | no disponible | 54,9 % | CC BY-SA 4.0 | Hugging Face |
| Agente de recuperacion con bucle de reparacion (Whetstone) | no disponible | no disponible | no disponible | no disponible | Repositorio Whetstone |

No se dispone de datos de benchmarks de otros modelos text-to-SQL de tamano comparable en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia CC BY-SA 4.0 del adaptador y de los GGUF fusionados exige atribucion y compartir bajo la misma licencia; los GGUF contienen pesos del modelo base Apache-2.0 (copia en `gguf/LICENSE-Qwen2.5-Coder-0.5B-Instruct`).
- El modelo esta disenado exclusivamente para generar consultas `SELECT` de solo lectura; no debe ejecutarse directamente contra una base de datos de produccion sin un guard que valide y ejecute en solo lectura.
- La tasa de SQL valido es del 78 % en `quarry_gold` y del 75,1 % en `spider_dev`, por lo que una parte no despreciable de las salidas no es SQL ejecutable.
- La exactitud de ejecucion es del 35,0 % en `quarry_gold` y del 57,6 % en `spider_dev`; el modelo acierta en menos de dos tercios de los casos, lo que limita su uso sin revision humana.
- En `quarry_adapted` (n=13) las mejoras no son estadisticamente significativas porque los intervalos de confianza incluyen 0.
- Soporte solo en ingles; no se documentan capacidades multilingues.
- La longitud de contexto del modelo base no se indica en la informacion proporcionada; el entrenamiento se realizo con secuencias de hasta 1024 tokens.
- Riesgo de alucinacion en nombres de tablas, columnas y funciones SQL no presentes en el esquema; la validacion por ejecucion es imprescindible.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.
- Requiere respetar la plantilla de prompt del modelo base; el modo `raw` y `chat` del GGUF producen resultados equivalentes en la evaluacion, pero desviarse de la plantilla puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GAgustinFranco/whetstone-sql-qwen05b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Repositorio Whetstone: https://github.com/GAgustinFranco/Whetstone-Fine-tuning-small-LLMs-for-text-to-SQL
- Dataset Spider 1.0: https://yale-lily.github.io/spider
- Dataset en Hugging Face: https://huggingface.co/datasets/xlangai/spider
