# clarkfern/text2sql-grpo-hinglish-1.5b-GGUF

## Resumen

`clarkfern/text2sql-grpo-hinglish-1.5b-GGUF` es un modelo de generacion de SQL especializado en text-to-SQL para SQLite, desarrollado por el usuario de Hugging Face clarkfern. Parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct` (1.543.714.304 parametros) y se ha ajustado mediante aprendizaje por refuerzo con GRPO, usando como recompensa la ejecucion real de cada consulta generada contra el esquema de la base de datos.

Su rasgo diferencial es el soporte bilingue de facto: preguntas en ingles y en hinglish (hindi escrito en alfabeto latino), un registro muy habitual en la India. La model card reporta que anadir preguntas en hinglish al entrenamiento GRPO mejora la precision en hinglish en 5,4 puntos sobre Spider (p < 0,001) y 5,9 puntos en su conjunto de evaluacion propio (p = 0,016), sin perdida medible en ingles.

El repositorio distribuido es una cuantizacion GGUF de 4 bits (`text2sql-grpo-hinglish-q4_k_m.gguf`, 0,99 GB) pensada para ejecutarse en CPU con `llama.cpp`. La relevancia practica es acotada pero clara: permite montar un generador de consultas SQLite local, sin GPU, con soporte para consultas en ingl es e hinglish y bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-1.5B-Instruct), ajustada con LoRA y GRPO |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits); no se documentan otras variantes |
| Idiomas soportados | ingles (en) y hindi / hinglish (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`text2sql-grpo-hinglish-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

La base es `Qwen/Qwen2.5-Coder-1.5B-Instruct`, un transformer decoder-only de 1.543.714.304 parametros orientado a codigo. Sobre ese checkpoint se aplico un ajuste con aprendizaje por refuerzo mediante GRPO: 1.200 pasos, 8 respuestas muestreadas por pregunta, LoRA de rango 32 y tasa de aprendizaje 5e-6. La funcion de recompensa se obtiene ejecutando la consulta SQL generada contra la base SQLite correspondiente, de modo que el modelo se optimiza por correccion ejecutable y no por coincidencia textual con una consulta de referencia.

Los datos de entrenamiento proceden del conjunto de entrenamiento de Spider (licencia CC BY-SA 4.0): 4.508 preguntas en ingles, de las cuales 1.500 dispusieron tambien de version en hinglish. Las preguntas en hinglish fueron redactadas con ayuda de un LLM; en el conjunto de test todas fueron revisadas por personas, pero en el de entrenamiento solo una decima parte. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO adicionales.

## Capacidades

- Generacion de una unica consulta SQL a partir de una pregunta en lenguaje natural y un esquema de SQLite.
- Soporte bilingue de ingles y hinglish (hindi en alfabeto latino) en la pregunta de entrada.
- Entrenamiento por refuerzo con recompensa basada en ejecucion: el modelo esta optimizado para producir SQL que se ejecuta correctamente.
- Interfaz conversacional (`pipeline_tag: text-generation`, tag `conversational`), con prompt construido mediante `build_prompt` de `prompts.py` y temperatura 0.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Capacidades de codigo heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct (no evaluadas especificamente en la model card).
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Consulta de bases SQLite locales en aplicaciones de escritorio: una app puede convertir la pregunta del usuario en SQL, ejecutarlo en modo solo lectura y mostrar resultados, gracias a que el modelo cabe en 0,99 GB y corre en CPU con `llama.cpp`.
- Atencion al cliente o analitica interna en mercados hispanohablantes con usuarios de la India: el soporte de hinglish permite atender preguntas escritas con hindi romanizado sin traducir previamente al ingles.
- Generacion de SQL en pipelines de datos internos: con temperatura 0 y un esquema fijo, el modelo produce consultas deterministas para informes recurrentes sobre tablas conocidas.
- Asistente para equipos de desarrollo que trabajan sobre esquemas SQLite de pequeno tamano (prototipos, pruebas, herramientas CLI), integrado como paso previo a la ejecucion con permisos de solo lectura.
- Evaluacion y benchmarking academico de tecnicas de GRPO en tareas de text-to-SQL: el repositorio incluye codigo, resultados y conjunto de evaluacion, lo que permite reproducir la comparativa entre SFT y GRPO.
- Educacion y formacion en SQL: dado un esquema de ejemplo, el modelo sirve como generador de consultas de referencia para que estudiantes comparen su propia solucion.
- Despliegue en entornos con hardware restringido (servidores sin GPU, portatiles, contenedores pequenos) donde un modelo de 1,5B cuantizado a 4 bits es viable frente a alternativas de mayor tamano.

## Benchmarks y rendimiento

Precision por pregunta respondida correctamente, segun la model card. La fila "Este modelo" corresponde al modelo completo, no a la cuantizacion Q4_K_M.

| Modelo | Spider (500), ingles | Spider (500), hinglish | Propio (119), ingles | Propio (119), hinglish |
|---|---|---|---|---|
| Antes del entrenamiento | 53,0 % | 35,2 % | 34,5 % | 23,5 % |
| Fine-tuning (SFT), solo ingles | 79,4 % | 52,2 % | 55,5 % | 31,9 % |
| GRPO, solo ingles | 75,0 % | 52,0 % | 55,5 % | 34,5 % |
| Este modelo: GRPO, ingles y hinglish | 74,6 % | 57,4 % | 57,1 % | 40,3 % |

Datos adicionales:

| Medicion | Resultado |
|---|---|
| Spider dev completo (1.034 preguntas), modelo completo | 75,0 % |
| Version GGUF Q4_K_M, conjunto propio (119), ingles | 61,3 % |
| Version GGUF Q4_K_M, conjunto propio (119), hinglish | 39,5 % |
| Diferencia Q4_K_M frente a modelo completo | p = 0,23 (ingles) y p = 1,0 (hinglish), no significativa |

Notas metodologicas de la model card: una unica ejecucion de entrenamiento por modelo; el autor no afirma que el refuerzo supere al fine-tuning, ya que los dos modelos solo-ingles estan igualados en hinglish y no se ajusto un modelo SFT con preguntas en hinglish.

## Requisitos de hardware

- VRAM/RAM estimada: 0,99 GB de pesos para la cuantizacion Q4_K_M; el consumo total en CPU depende del contexto configurado, no documentado en la model card.
- GPU recomendadas: no se especifican; el autor indica ejecucion en CPU con `llama.cpp`.
- Compatibilidad con GPU de consumo: si, cualquier GPU con al menos ~2 GB de memoria libre puede cargar el GGUF Q4_K_M; el modelo completo en precision original rondaria los 3 GB en fp16, aunque no se distribuye en ese formato.
- Opciones de despliegue: `llama.cpp` (formato GGUF, el caso documentado) y endpoints compatibles segun los tags del repositorio. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se indica que se use temperatura 0 para la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GRPO hinglish, Q4_K_M) | 1,54 B | no disponible | Text-to-SQL SQLite, en + hinglish | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,54 B | no disponible | Modelo general de codigo | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct fine-tuned (SFT, solo ingles) segun la model card | 1,54 B | no disponible | Text-to-SQL SQLite, en | Apache 2.0 (del base) | No publicado como repo propio en la informacion disponible |
| GRPO solo ingles (segun la model card) | 1,54 B | no disponible | Text-to-SQL SQLite, en | Apache 2.0 (del base) | No publicado como repo propio en la informacion disponible |

La comparativa con otros modelos text-to-SQL de la comunidad (por ejemplo, variantes basadas en Code Llama, StarCoder o Qwen2.5-Coder de mayor tamano) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada sobre esquemas no vistos: segun el autor, falla en aproximadamente 4 de cada 10 preguntas en ingles y 6 de cada 10 en hinglish. Toda consulta generada debe revisarse y ejecutarse con permisos de solo lectura.
- Errores tipicos identificados en el modelo GRPO solo-ingles: joins ausentes o incorrectos y columnas equivocadas.
- Las preguntas en hinglish de entrenamiento y test fueron redactadas con ayuda de un LLM; solo el 100 % de las de test y una decima parte de las de entrenamiento fueron revisadas por personas, por lo que el estilo real de los usuarios puede diferir.
- Solo SQLite: no hay garantia de funcionamiento con PostgreSQL, MySQL, SQL Server u otros dialectos.
- Formato de prompt sensible: solo se ha probado el construido con `build_prompt` de `prompts.py` y temperatura 0; otros formatos y temperaturas no han sido evaluados.
- Los resultados de benchmark provienen de una unica ejecucion por modelo, sin repetibilidad estadistica; las diferencias entre configuraciones pueden ser ruido.
- La cuantizacion Q4_K_M reduce la precision respecto al modelo completo (61,3 % frente a 57,1 % en ingles y 39,5 % frente a 40,3 % en hinglish, diferencias no significativas segun la propia model card).
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento de Spider se distribuyen bajo CC BY-SA 4.0, lo que debe tenerse en cuenta al redistribuir derivados.
- La longitud de contexto no esta documentada, lo que impide prever el comportamiento con esquemas grandes.
- Sesgos: no se documentan sesgos concretos, aunque la cobertura linguistica se limita a ingles e hindi romanizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/clarkfern/text2sql-grpo-hinglish-1.5b-GGUF
- Conjunto de evaluacion: https://huggingface.co/datasets/clarkfern/text2sql-hinglish-eval
- Codigo y resultados: https://github.com/clarkf19/text2sql-rl
- Write-up: https://github.com/clarkf19/text2sql-rl/blob/main/docs/write-up.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Spider (dataset de referencia): https://yale-lily.github.io/spider
