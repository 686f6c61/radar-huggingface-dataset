# BartolomeoDiaz/cogcore-0.6b-1440m

## Resumen

CogCore 0.6B (1.44B tokens) es un modelo de lenguaje de 0,6 mil millones de parámetros derivado de Qwen3-0.6B-Base, ajustado por BartolomeoDiaz para una tarea muy concreta: trazar la ejecución de funciones Python paso a paso. En modo *forward* predice qué devuelve una llamada a partir del código fuente y la entrada; en modo *backward*, dado el código y un valor de salida, busca una llamada que produzca ese valor. Se entrenó durante 1.440 millones de tokens sobre trazas de ejecución de CPython y texto web de FineWeb-Edu.

El modelo no es un asistente conversacional ni un generador de código generalista: es un predictor de ejecución simbólica aproximada que se evalúa con CRUXEval. Su interés radica en que demuestra que un modelo de 0,6B, con un ajuste fino específico y una licencia permisiva (Apache 2.0), puede alcanzar un 68,88 % en CRUXEval-O y un 50,29 % en CRUXEval-I, con alta reproducibilidad entre ejecuciones (acuerdo por ítem del 99,5–100 %). Se distribuye en safetensors fp32 y en un único GGUF F16 para llama.cpp, lo que facilita su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (safetensors) y F16 (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards `model-0000{1..5}-of-00005.safetensors`) y GGUF F16 (`cogcore-0.6b-1440m-f16.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 596 millones de parámetros, y se ajusta mediante fine-tuning supervisado con AdamW y un learning rate máximo de 2e-5. El conjunto de entrenamiento se compone al 50 % de trazas de ejecución de funciones Python (70 % en dirección forward y 30 % en backward) procedentes de funciones de KodCode-V1, kernels algorítmicos escritos a mano y programas generados; el otro 50 % es texto de FineWeb-Edu, lo que preserva parte de la capacidad lingüística del modelo base.

No se menciona RLHF, DPO ni decodificación especulativa. La innovación principal es el formato de prompt estructurado con marcadores `### Program`, `### Input`, `### Trace`, `### Output` (forward) y `### Program`, `### Output`, `### Find`, `### Input` (backward), junto con la inclusión de dos ejemplos resueltos por pregunta en la evaluación. El modelo no es de chat: se usa con prompts en bruto y decodificación greedy (`do_sample=False`).

## Capacidades

- Predicción de salida de funciones Python (forward): genera una traza paso a paso y el valor de retorno.
- Búsqueda de entrada a partir de una salida (backward): devuelve una llamada que produce el valor indicado.
- Razonamiento algorítmico de ámbito reducido (bucles, recursión, aritmética) sobre funciones cortas.
- Generación de texto genérica limitada, heredada del ajuste con FineWeb-Edu.
- No es un modelo conversacional: no soporta formato chat ni system prompts.
- No se documenta soporte de tool calling, function calling, agentes ni multi-step reasoning fuera del propio trazado.
- No se documenta soporte multilingüe ni capacidades de visión, audio o modo thinking.

## Casos de uso

- Verificación de funciones en pipelines de CI: dado el código de una función y una llamada de prueba, el modelo predice el valor esperado y se compara con la ejecución real para detectar regresiones.
- Generación automática de casos de prueba inversos: en modo backward, a partir de una salida conocida, propone una entrada que la produce, útil para ampliar suites de tests.
- Tutoría de programación: muestra trazas paso a paso de funciones cortas para explicar cómo evoluciona el estado de las variables.
- Análisis estático asistido: estimar el retorno de fragmentos de código sin ejecutarlos, en entornos donde ejecutar código de terceros no es seguro.
- Indexación semántica de fragmentos de código: usar el modelo para anotar funciones con ejemplos de entrada/salida que alimenten un buscador de código.
- Detección de código malicioso o sospechoso: predecir el comportamiento de funciones desconocidas antes de ejecutarlas, como primera barrera de revisión.
- Evaluación de modelos de razonamiento: servir como baseline ligero y reproducible en CRUXEval para comparar técnicas de prompting o ajuste fino.

## Benchmarks y rendimiento

Evaluación en CRUXEval (784 ítems por suite), juzgada ejecutando la respuesta, con decodificación greedy y dos ejemplos resueltos por pregunta. Diez repeticiones con semillas 1–10:

| Suite | Media | Rango | Acuerdo por ítem con semilla 1 |
|---|---|---|---|
| CRUXEval-O (predicción de salida) | 68,88 | 68,62–69,13 | 99,5–99,7 % |
| CRUXEval-I (predicción de entrada) | 50,29 | 50,00–50,51 | 99,6–100,0 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,4 GB en fp32 (596M parámetros × 4 bytes), unos 1,2 GB en F16/GGUF F16 y por debajo de 1 GB con cuantizaciones de 4 bits no publicadas oficialmente.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; también cabe en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales.
- Opciones de despliegue: transformers (safetensors fp32), llama.cpp (GGUF F16), text-generation-inference y endpoints compatibles según los tags del Hub; también es compatible con Ollama y vLLM mediante conversión, aunque no se documenta explícitamente.
- Latencia y throughput: no disponibles. El script `example.py` incluido permite ejecutar ambos modos y verificar la respuesta ejecutando la función.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CRUXEval-O | CRUXEval-I | Licencia |
|---|---|---|---|---|---|
| CogCore 0.6B (1.44B tokens) | 596M | no disponible | 68,88 | 50,29 | Apache 2.0 |
| Qwen3-0.6B-Base | 596M | no disponible | no disponible | no disponible | Apache 2.0 |
| Qwen3-0.6B | 596M | no disponible | no disponible | no disponible | Apache 2.0 |

No se dispone de resultados de CRUXEval para los modelos base en la información proporcionada, por lo que la comparativa cuantitativa se limita al propio CogCore. Frente a Qwen3-0.6B-Base, CogCore comparte arquitectura, tamaño y licencia, pero sustituye el comportamiento conversacional por la predicción de ejecución. No se han encontrado otros modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con FineWeb-Edu puede heredar sesgos del corpus web.
- Riesgo de alucinación: alto en trazas largas o funciones complejas; el propio autor recomienda verificar ejecutando la función.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada y el modelo no es multilingüe ni conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- Caveat de producción: el script de ejemplo ejecuta código Python no confiable; debe aislarse en un sandbox. El modelo no está pensado para generación de código generalista ni para atención al cliente.
- Reproducibilidad: aunque el acuerdo entre ejecuciones es del 99,5–100 %, la decodificación greedy con dos ejemplos resueltos es parte del protocolo; cambiar el formato del prompt degrada el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-1440m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Paper de CRUXEval: no disponible en la información proporcionada
- Repositorio o demo adicionales: no disponibles en la información proporcionada
