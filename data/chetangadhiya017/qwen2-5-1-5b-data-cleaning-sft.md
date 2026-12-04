# chetangadhiya017/qwen2.5-1.5b-data-cleaning-sft

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario chetangadhiya017 como componente del proyecto open-env-nuclei, un entorno de agentes para tareas de limpieza de datos tabulares. El adaptador convierte al modelo base en un agente especializado que, en cada paso, lee una descripcion textual de una tabla "sucia" y responde con una unica accion de limpieza en formato JSON (por ejemplo `fill_missing`, `drop_duplicates` o `cast_type`); el entorno aplica la accion y puntua el resultado.

El problema que resuelve es acotado pero concreto: hacer que un modelo de 1.500 millones de parametros emita acciones validas y coherentes dentro de un esquema cerrado, reduciendo a cero la tasa de acciones invalidas que presenta el modelo base en modo zero-shot (que oscila entre el 30 % y el 74 %). El adaptador alcanza una puntuacion media de 0,967 en la tarea easy-clean, 0,960 en medium-clean y 0,968 en hard-clean sobre semillas de test no vistas, igualando al experto basado en reglas que se uso como profesor.

Es relevante como ejemplo de destilacion de politicas deterministas en modelos pequenos desplegables en una sola GPU de consumo: el entrenamiento completo costo 2,6 horas en una NVIDIA RTX 4000 Ada de 20 GB, y el resultado es un agente con formato de salida fiable y sin alucinaciones de esquema. No es un modelo de proposito general ni un asistente de limpieza de datos: es un componente de un entorno especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre capas lineales |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un conjunto reducido de pesos (r=16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el entrenamiento uso bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el prompt y las acciones del entorno estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. La configuracion LoRA es r=16, alpha=16, dropout=0,014 y se aplica a todas las capas lineales. Estos hiperparametros se eligieron mediante una busqueda Optuna de 8 ensayos sobre la perdida de validacion (semillas 60-89). El entrenamiento uso el optimizador con learning rate 2,4e-4, schedule coseno, 50 pasos de warm-up, batch efectivo de 16, una epoca (900 pasos), precision bf16 y gradient checkpointing. Se ejecuto en una NVIDIA RTX 4000 Ada de 20 GB durante 2,6 horas, con transformers 5.24.1, trl 1.19.0 y peft 0.22.0.

El dataset de entrenamiento consta de 14.398 pares (prompt, accion del experto) generados a partir de semillas del entorno 100-699. El prompt es exactamente el que el agente envia en inferencia y la perdida se calcula solo sobre la completion, no sobre el prompt. Las acciones del experto provienen de una politica basada en reglas escrita a mano, de modo que el adaptador es esencialmente un destilado de esa politica: imita sus aciertos y tambien sus puntos ciegos. No hay RLHF ni DPO; es SFT puro sobre demostraciones.

## Capacidades

- Generacion de una unica accion de limpieza en formato JSON valido dentro del esquema del entorno (por ejemplo `fill_missing`, `drop_duplicates`, `cast_type`).
- Lectura e interpretacion de descripciones textuales de tablas con datos sucios.
- Cumplimiento estricto del esquema de acciones: 0 % de acciones invalidas en las semillas de test, frente al 30-74 % del modelo base en zero-shot.
- Razonamiento de un solo paso por turno (el bucle multi-paso lo gestiona el entorno, no el modelo).
- No soporta tool calling generico, ni vision, ni audio, ni modo thinking.
- Capacidades multilingues: no documentadas; el entrenamiento y el formato de prompt estan en ingles.

## Casos de uso

- Agente de limpieza tabular dentro de open-env-nuclei: el modelo recibe la descripcion de la tabla y emite la siguiente accion de limpieza; el entorno la aplica y puntua. Es su uso previsto y el unico para el que fue entrenado.
- Automatizacion de pipelines de preprocesado de datos: integrado en un bucle que encadene acciones hasta que el grader alcance un umbral, puede sustituir heuristicas fragiles por un agente que respeta el esquema de acciones.
- Generacion de propuestas de limpieza para revision humana: dado que la tasa de acciones invalidas es 0 %, las acciones emitidas se pueden registrar y auditar sin descartes por formato.
- Destilacion de politicas expertas en modelos pequenos: sirve como referencia de como convertir un experto basado en reglas en un modelo de 1,5 B desplegable en una GPU de 20 GB en 2,6 horas.
- Evaluacion de entornos de agentes: util como baseline de agente entrenado frente a zero-shot y do-nothing en pruebas de entornos open-env.
- Experimentos de investigacion sobre SFT con LoRA en tareas de accion estructurada: la configuracion de hiperparametros y el protocolo de semillas de validacion/test estan documentados y son reproducibles.

## Benchmarks y rendimiento

Puntuacion del grader del entorno, media ± desviacion tipica sobre 10 semillas de test (0-9, no usadas en entrenamiento ni seleccion de modelo), decodificacion greedy:

| Agente | easy-clean | medium-clean | hard-clean | Acciones invalidas |
|---|---|---|---|---|
| do-nothing | 0,854 | 0,795 | 0,608 | 0 % |
| Qwen2.5-1.5B-Instruct zero-shot | 0,876 ± 0,033 | 0,894 ± 0,048 | 0,669 ± 0,056 | 30-74 % |
| Este adaptador | 0,967 ± 0,005 | 0,960 ± 0,003 | 0,968 ± 0,003 | 0 % |
| Experto basado en reglas (profesor) | 0,967 ± 0,006 | 0,960 ± 0,004 | 0,968 ± 0,003 | 0 % |

El adaptador iguala al experto que lo genero y no lo supera, ya que las demostraciones provienen de el y las tareas actuales ya estan resueltas al nivel del experto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 ocupa aproximadamente 3 GB de pesos; con el adaptador LoRA y el contexto de prompt, cabe holgadamente en GPUs de 8 GB o menos. En cuantizacion de 4 bits el modelo base ronda los 1 GB, aunque no se documentan cuantizaciones del adaptador.
- GPU de entrenamiento documentada: una NVIDIA RTX 4000 Ada de 20 GB durante 2,6 horas.
- GPU recomendadas para inferencia: cualquier GPU consumer con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) o GPUs de datacenter (A100, H100) si se sirve en lote.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: transformers + peft (documentado en la model card); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador y requeririan fusionar el LoRA con el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 1,5 B | no disponible | 0,967 / 0,960 / 0,968 (easy/medium/hard) | apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct zero-shot | 1,5 B | no disponible | 0,876 / 0,894 / 0,669; 30-74 % acciones invalidas | apache-2.0 | Hugging Face |
| Experto basado en reglas (profesor) | no aplica | no aplica | 0,967 / 0,960 / 0,968 | no disponible | repositorio open-env-nuclei |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente para el formato de prompt y el esquema de acciones de este entorno; no es un asistente general de limpieza de datos.
- Imita la politica basada en reglas, incluidos sus puntos ciegos: no puede resolver casos que el experto no resuelva.
- No supera al profesor; su valor esta en la velocidad y flexibilidad de despliegue, no en la calidad maxima.
- Riesgo de alucinacion fuera del dominio: si se le presenta un prompt distinto al de entrenamiento, puede emitir acciones fuera de esquema o texto no JSON.
- Idiomas soportados no documentados; el entrenamiento esta en ingles.
- Sin datos publicados de sesgos; al ser un destilado de una politica determinista, los sesgos heredados son los del experto y los del modelo base Qwen2.5.
- Licencia apache-2.0, que permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse por separado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- Para produccion, conviene fijar la version del entorno y del esquema de acciones, ya que cualquier cambio en el formato de prompt invalida el adaptador.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/chetangadhiya017/qwen2.5-1.5b-data-cleaning-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del entorno open-env-nuclei: https://github.com/chetangadhiya5062/open-env-nuclei
