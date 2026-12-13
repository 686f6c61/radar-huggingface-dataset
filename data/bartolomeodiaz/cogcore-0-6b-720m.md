# BartolomeoDiaz/cogcore-0.6b-720m

## Resumen

CogCore 0.6B (720M) es un modelo de lenguaje especializado en ejecución simbólica de programas Python, desarrollado por BartolomeoDiaz y publicado en Hugging Face. Se trata de un fine-tuning del modelo base Qwen/Qwen3-0.6B-Base (596 millones de parámetros) entrenado durante 720 millones de tokens sobre trazas de ejecución de CPython y texto web. Su tarea central es el razonamiento sobre ejecución de código: dado un programa y una llamada, predice el valor de retorno (dirección forward), o bien, dado un programa y un valor de salida, encuentra una llamada que lo produzca (dirección backward).

El modelo no es conversacional: funciona con prompts crudos con formato estructurado (`### Program`, `### Input`, `### Trace`, `### Output`, `### Find`) y decodificación greedy. Está pensado como una herramienta de razonamiento procedural sobre código Python, no como un asistente general. Su relevancia radica en que aborda una tarea concreta (predicción de ejecución y búsqueda inversa de entrada) con un modelo pequeño que cabe en hardware modesto, y publica una métrica verificable en CRUXEval-O.

La arquitectura subyacente es la de Qwen3-0.6B-Base, un transformer decoder-only. El autor distribuye los pesos en fp32 (cinco shards safetensors) y una cuantización F16 en formato GGUF para llama.cpp. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (safetensors), F16 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 5 shards), GGUF (F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de 596 millones de parámetros. El fine-tuning se realizó sobre una mezcla de 50% trazas de ejecución de funciones Python y 50% texto de FineWeb-Edu. Las trazas se componen en un 70% de dirección forward (programa + entrada → traza → salida) y un 30% de dirección backward (programa + salida → búsqueda de entrada). Las funciones provienen de KodCode-V1, kernels algorítmicos escritos a mano y programas generados.

El entrenamiento usó AdamW con una tasa de aprendizaje máxima de 2e-5, dividido en dos etapas de 360M tokens cada una (720M en total). El autor publica siete ejemplos en el formato exacto de entrenamiento en `examples/training_examples.jsonl`. No se menciona uso de RLHF ni DPO. La innovación principal es el formato de prompt estructurado que fuerza al modelo a emitir una traza paso a paso antes de la respuesta final, y la tarea dual forward/backward sobre el mismo modelo.

## Capacidades

- Predicción de ejecución (forward): dado un programa Python y una llamada, genera una traza paso a paso y el valor de retorno.
- Búsqueda inversa (backward): dado un programa y un valor de salida, propone una llamada de entrada que lo produzca.
- Razonamiento procedural sobre código Python (bucles, recursión, aritmética, estructuras de control).
- Generación de trazas intermedias explícitas antes de la respuesta final.
- No es un modelo conversacional: no soporta chat multi-turno ni formato de mensajes.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning fuera de la traza interna.
- Capacidades multilingües: no disponibles (entrenado sobre Python y texto web en inglés presumiblemente, sin datos confirmados).

## Casos de uso

- Verificación de ejecución en pipelines de evaluación de código: el modelo predice el retorno de una función sin ejecutarla, útil para entornos sandbox donde ejecutar código es costoso o inseguro.
- Generación de casos de prueba inversos: dada una función y una salida esperada, el modelo propone entradas que la producen, lo que ayuda a construir tests de regresión.
- Enseñanza de trazas de ejecución: genera explicaciones paso a paso de cómo se evalúa una función, aprovechable en herramientas educativas de depuración.
- Análisis estático asistido: como capa de razonamiento sobre el comportamiento de fragmentos de código en revisión de PRs.
- Detección de divergencias semánticas: comparar la salida predicha por el modelo con la salida real de ejecución para señalar posibles bugs.
- Preprocesamiento para modelos mayores: usar CogCore como generador de trazas que alimenten a un modelo de razonamiento de mayor tamaño en un pipeline en cascada.
- Herramienta local en estaciones de trabajo: al ser un modelo de 0.6B con GGUF F16, puede ejecutarse en CPU o GPU de consumo para tareas puntuales de predicción de ejecución.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| CRUXEval-O (output prediction, 784 items) | 68.9% pass@1 | Greedy, dos ejemplos resueltos por pregunta, respuesta juzgada por ejecución |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp32, los 596M parámetros ocupan aproximadamente 2,4 GB; en F16 (GGUF), aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para F16 basta con 2 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también en CPU mediante llama.cpp con el GGUF F16.
- Opciones de despliegue: transformers (fp32, según la model card), llama.cpp (GGUF F16), y potencialmente TGI por los tags del Hub. No se documenta vLLM ni Ollama.
- Latencia y throughput: no disponibles. La decodificación es greedy y con `max_new_tokens=2048`, lo que implica generación de trazas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore 0.6B (720M) | 596M | no disponible | CRUXEval-O 68.9% pass@1 | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596M | no disponible | no disponible para CRUXEval-O | Apache 2.0 | Hugging Face |
| Modelos especializados en ejecución de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos en la informacion proporcionada. La comparación más directa es con su modelo base Qwen3-0.6B-Base, sobre el que se aplicó el fine-tuning, pero no se aportan métricas del base en CRUXEval-O.

## Limitaciones y advertencias

- Modelo no conversacional: no soporta chat, roles ni formato de mensajes; requiere prompts crudos con el formato exacto de entrenamiento.
- Especializado exclusivamente en Python: no se documenta soporte para otros lenguajes de programación.
- Riesgo de alucinación en trazas: puede generar pasos de ejecución plausibles pero incorrectos, especialmente en programas con efectos secundarios, E/S o dependencias externas.
- La evaluación se realizó con dos ejemplos resueltos por pregunta y decodificación greedy; el rendimiento puede degradarse con otros formatos de prompt o muestreo.
- Contexto máximo no documentado: el rendimiento en programas largos o trazas extensas es incierto.
- Idiomas soportados no documentados; el texto web de entrenamiento (FineWeb-Edu) sugiere predominancia del inglés.
- El script `example.py` ejecuta código para verificar respuestas; el propio autor advierte de ejecutar solo código de confianza.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantías de exactitud en la predicción de ejecución.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y validación comunitaria mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-720m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Ejemplos de entrenamiento: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-720m/tree/main/examples
- CRUXEval (benchmark referenciado): no disponible enlace en la informacion proporcionada
- KodCode-V1 (dataset de entrenamiento): no disponible enlace en la informacion proporcionada
- FineWeb-Edu (dataset de entrenamiento): no disponible enlace en la informacion proporcionada
