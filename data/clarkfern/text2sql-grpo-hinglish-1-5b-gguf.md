# clarkfern/text2sql-grpo-hinglish-1.5b-GGUF

## Resumen

`text2sql-grpo-hinglish-1.5b-GGUF` es un modelo de generacion de SQL especializado en traduccion de preguntas en lenguaje natural a consultas SQLite, desarrollado por el usuario de Hugging Face clarkfern. Se construye sobre `Qwen/Qwen2.5-Coder-1.5B-Instruct` (1.543.714.304 parametros) y se ha afinado con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization), usando como recompensa la ejecucion real de cada consulta generada contra la base de datos.

Su rasgo diferenciador es el soporte nativo de *Hinglish* (hindi escrito en alfabeto latino) ademas de ingles. Segun la model card, la inclusion de preguntas en Hinglish durante el entrenamiento mejora la precision en Hinglish en 5,4 puntos sobre Spider y 5,9 puntos en el conjunto propio del autor, sin perdida medible en ingles. El repositorio distribuye una unica cuantizacion GGUF de 4 bits (`q4_k_m`) de 0,99 GB, pensada para ejecucion en CPU con llama.cpp.

El modelo es relevante para desarrolladores que necesitan un generador de consultas SQLite ligero, desplegable en local y con soporte para usuarios que escriben en Hinglish. Su licencia Apache 2.0 y su base Qwen2.5-Coder lo hacen compatible con uso comercial, aunque la model card advierte explicitamente de una tasa de error significativa sobre esquemas no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF `q4_k_m` (4 bits) |
| Idiomas soportados | Ingles (en), Hindi en alfabeto latino / Hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer denso de 1.500 millones de parametros orientado a codigo. Sobre esa base se ha realizado un ajuste fino con LoRA de rango 32 y tasa de aprendizaje 5e-6, seguido de 1.200 pasos de GRPO con 8 respuestas generadas por pregunta. La particularidad del entrenamiento es la funcion de recompensa: no se basaba en etiquetas estaticas, sino en ejecutar cada consulta SQL generada contra la base de datos SQLite correspondiente y comprobar el resultado.

Los datos de entrenamiento proceden del conjunto de entrenamiento de Spider (licencia CC BY-SA 4.0): 4.508 preguntas en ingles, de las cuales 1.500 se tradujeron tambien a Hinglish. La model card indica que las preguntas en Hinglish fueron redactadas por un LLM, con revision humana de todas las preguntas de test y solo de una decima parte de las de entrenamiento. No se menciona el uso de RLHF ni DPO adicionales.

## Capacidades

- Generacion de consultas SQL para SQLite a partir de una pregunta en lenguaje natural y un esquema de base de datos.
- Comprension de preguntas en ingles y en Hinglish (hindi en alfabeto latino).
- Salida de una unica consulta SQL por pregunta, segun la descripcion del autor.
- Ejecucion en CPU mediante llama.cpp gracias a la cuantizacion GGUF `q4_k_m`.
- Soporte conversacional basico (etiqueta `conversational` en los metadatos del Hub).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta un modo "thinking" ni etiquetas think.

## Casos de uso

- Asistente de consulta sobre bases SQLite locales: el modelo traduce preguntas de usuario a SQL ejecutable contra un esquema dado, con la precaucion de ejecutar las consultas en modo solo lectura.
- Integracion en cuadros de mando y herramientas internas: permite que usuarios no tecnicos obtengan consultas a partir de preguntas en ingles o Hinglish, siempre con revision humana previa a la ejecucion.
- Soporte a usuarios hispanohablantes de la India o comunidades que escriben en Hinglish: es uno de los pocos modelos text-to-SQL publicados que declara soporte especifico para Hinglish, segun la model card.
- Prototipado en entornos sin GPU: la cuantizacion `q4_k_m` de 0,99 GB permite inferencia en CPU con llama.cpp, adecuada para pruebas de concepto y entornos de desarrollo sin acelerador.
- Generacion asistida de consultas en pipelines de analitica: puede actuar como primer borrador de consultas que un revisor valida antes de incluirlas en informes o procesos de ETL.
- Investigacion sobre aprendizaje por refuerzo en tareas estructuradas: el modelo y sus resultados documentados (comparativa antes/despues de GRPO) sirven como referencia reproducible para estudiar recompensas basadas en ejecucion.
- Educacion y formacion en SQL: puede generar consultas de ejemplo a partir de enunciados, utiles como material didactico tras revision.
- Evaluacion comparativa de modelos cuantizados: la model card reporta el impacto de la cuantizacion a 4 bits sobre la precision (61,3% en ingles y 39,5% en Hinglish frente a 57,1% y 40,3% del modelo completo en sus 119 preguntas).

## Benchmarks y rendimiento

Datos publicados en la model card (porcentaje de preguntas respondidas correctamente; modelo completo, no la cuantizacion):

| Modelo / configuracion | Spider (500), ingles | Spider (500), Hinglish | Conjunto propio (119), ingles | Conjunto propio (119), Hinglish |
|---|---|---|---|---|
| Antes del entrenamiento (base) | 53,0% | 35,2% | 34,5% | 23,5% |
| Fine-tuning supervisado (SFT), solo ingles | 79,4% | 52,2% | 55,5% | 31,9% |
| GRPO, solo ingles | 75,0% | 52,0% | 55,5% | 34,5% |
| Este modelo: GRPO, ingles y Hinglish | 74,6% | 57,4% | 57,1% | 40,3% |

Datos adicionales reportados:

| Medicion | Valor |
|---|---|
| Spider dev completo (1.034 preguntas), modelo completo | 75,0% |
| Cuantizacion `q4_k_m`, conjunto propio (119), ingles | 61,3% |
| Cuantizacion `q4_k_m`, conjunto propio (119), Hinglish | 39,5% |
| Significacion de la mejora en Hinglish sobre Spider (vs. GRPO solo ingles) | +5,4 puntos, p < 0,001 |
| Significacion de la mejora en Hinglish en conjunto propio (vs. GRPO solo ingles) | +5,9 puntos, p = 0,016 |
| Diferencia de la cuantizacion vs. modelo completo (ingles / Hinglish) | p = 0,23 / p = 1,0 |

El autor aclara que no sostiene que el aprendizaje por refuerzo supere al ajuste fino supervisado: los dos modelos solo en ingles estan igualados en Hinglish y no se afino un modelo SFT sobre las preguntas en Hinglish. Las cifras corresponden a una unica ejecucion de entrenamiento por modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para la cuantizacion `q4_k_m` (archivo de 0,99 GB), mas el espacio de contexto y el estado del modelo. El modelo completo sin cuantizar requeriria del orden de 3 a 4 GB en FP16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar la version cuantizada; el modelo completo requiere al menos 4 GB en FP16. No se han publicado requisitos especificos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, con la cuantizacion `q4_k_m`, en cualquier GPU con 4 GB o mas (por ejemplo, RTX 3060 o superiores), y tambien en CPU.
- Opciones de despliegue: llama.cpp; la model card menciona ejecucion en CPU con llama.cpp. Otros formatos de prompt no fueron probados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparativas con otros modelos text-to-SQL de tamano similar. La unica comparativa documentada es interna al desarrollo del autor (base sin entrenar, SFT solo en ingles, GRPO solo en ingles y GRPO bilingue), recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El autor advierte que el modelo se equivoca a menudo con bases de datos no vistas: aproximadamente 4 de cada 10 preguntas en ingles y 6 de cada 10 en Hinglish fallan.
- Errores frecuentes documentados: joins ausentes o incorrectos y columnas equivocadas (observados en el modelo GRPO solo en ingles).
- Las consultas generadas deben revisarse manualmente y ejecutarse con acceso de solo lectura.
- Soporte exclusivo de SQLite; no se ha validado con otros dialectos SQL.
- Las preguntas de entrenamiento y test en Hinglish fueron redactadas por un LLM, con revision humana completa solo en test; el lenguaje real de los usuarios puede diferir.
- Limitacion a dos idiomas (ingles y Hinglish); el castellano no esta soportado y no hay datos sobre su comportamiento fuera de esos idiomas.
- Longitud de contexto no documentada: no se especifica la ventana maxima del modelo, dato relevante en esquemas de base de datos extensos.
- La cuantizacion `q4_k_m` reduce la precision en ingles (61,3% frente a 57,1% del modelo completo en el conjunto propio de 119 preguntas), aunque las diferencias no son estadisticamente significativas segun el autor.
- Entrenado con una sola ejecucion por configuracion; los resultados pueden variar con otra semilla o regimen de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero las preguntas de entrenamiento de Spider estan bajo CC BY-SA 4.0, lo que puede tener implicaciones de atribucion y comparticion.
- El prompt debe construirse con `build_prompt` de `prompts.py` del repositorio y temperatura 0; no se han probado otros formatos de prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clarkfern/text2sql-grpo-hinglish-1.5b-GGUF
- Conjunto de evaluacion propio: https://huggingface.co/datasets/clarkfern/text2sql-hinglish-eval
- Repositorio de prompts: `prompts.py` dentro del repositorio del modelo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Spider dataset: https://yale-lily.github.io/spider
