# anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF

## Resumen

Qwen4-35B-A3B-10GB-Merged-GGUF es una versión podada y cuantizada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario anik-jha. Se trata de un modelo de mezcla de expertos (MoE) al que se le han aplicado técnicas de poda de expertos (expert pruning, REAP) para reducir el peso en disco de 23,0 GB a 7,6 GB y permitir su ejecución en tarjetas gráficas de 10 GB de VRAM con un contexto de 32K.

La innovación principal de esta versión es que las correcciones del adaptador de la versión anterior (Qwen4-35B-A3B-10GB-GGUF) se han fusionado directamente en los pesos del modelo, eliminando la necesidad de cargar un adaptador separado y recuperando velocidad de generación (56,8 tokens/s frente a 36,6 tokens/s de la versión anterior). Además, se incluye un modelo auxiliar opcional DFlash2 para decodificación especulativa que eleva la velocidad a 102,5 tokens/s.

El modelo está orientado principalmente a tareas de código y razonamiento, se distribuye bajo licencia Apache 2.0 y utiliza el formato GGUF para su uso con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 256 expertos por capa, 8 activos por token; 66 expertos conservados por capa (64 principales + 2 restaurados y reentrenados) |
| Parametros totales | 11.114.509.440 (metadatos del Hub, pesos completos); el archivo del modelo pesa 7,6 GB tras poda y cuantización |
| Parametros activos | 8 expertos por token (no se especifica el número de parámetros activos) |
| Longitud de contexto | 32K y 128K (medidos en memoria GPU); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL para el modelo principal; IQ4_NL para la tabla n-gram; BF16 para el helper DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 subredes expertas por capa, de las que se activan 8 por cada token. Esta versión aplica una poda del 25 % de expertos por capa (se conservan 66 de 256: los 64 más relevantes en texto con alta proporción de código, más 2 restaurados y reentrenados). Adicionalmente, se han fusionado en los pesos las correcciones de un adaptador de la versión anterior, de modo que el modelo se ejecuta a la velocidad de un archivo podado simple sin cargar adaptadores externos.

El proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallado en la información disponible. La model card sí documenta el proceso de poda y reentrenamiento de los 2 expertos restaurados por capa, así como las evaluaciones comparativas frente a una poda simple del 25 % y frente a la versión anterior con adaptador. Se incluye además un modelo auxiliar DFlash2 (RadixArk) convertido a GGUF para decodificación especulativa, y una tabla n-gram (lookup table) obligatoria de 10,7 GB que permanece en disco y se lee bajo demanda (16 filas por palabra).

## Capacidades

- Generación de texto y razonamiento, con orientación específica a código.
- Generación de código en múltiples lenguajes (evaluado con LiveCodeBench, HumanEval+ y MBPP+).
- Decodificación especulativa mediante el helper DFlash2 opcional, que acelera la generación.
- Ejecución con contexto largo (32K y 128K verificados en memoria).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de conversación multi-turno (tag `conversational`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en GPU de 10 GB: el modelo puede desplegarse en tarjetas como la RTX 3080 o RTX 4070 con 32K de contexto usando 8,2 GB de VRAM, lo que lo hace adecuado para autocompletado y generación de código en estaciones de trabajo locales.
- Generación de código en pipelines de CI/CD: con 86/130 problemas resueltos en LiveCodeBench y 137/164 en HumanEval+, puede integrarse en flujos de revisión automática de parches o generación de tests donde el presupuesto de VRAM es limitado.
- Evaluación y prototipado de modelos MoE podados: la carpeta `selections/` y `eval/` documenta los expertos conservados y las métricas, lo que permite reproducir y comparar estrategias de poda en investigación.
- Servicio de chat multi-turno con contexto largo: con 128K de contexto y 9,8 GB de VRAM, puede gestionar conversaciones extensas en entornos con una sola GPU consumer.
- Generación acelerada con decodificación especulativa: el helper DFlash2 permite alcanzar 102,5 tokens/s en una NVIDIA DGX Spark, útil para aplicaciones interactivas de baja latencia.
- Razonamiento sobre código en entornos sin adaptadores: al estar las correcciones fusionadas en los pesos, simplifica el despliegue en producción al eliminar la carga de archivos adicionales.
- Inferencia en memoria mixta (GPU + disco): la tabla n-gram de 10,7 GB permanece en disco y se lee bajo demanda, lo que permite ejecutar el modelo en equipos con almacenamiento rápido pero VRAM limitada.

## Benchmarks y rendimiento

| Benchmark | Poda simple 25 % | Este repo | Versión 10 GB anterior | Unsloth UD-Q4_K_XL (sin podar) |
|---|---|---|---|---|
| LiveCodeBench (de 130) | 65 | 86 | 87 | no ejecutado |
| HumanEval+ (de 164) | 126 | 137 | 135 | no disponible |
| MBPP+ (de 378) | 233 | 250 | 233 | no disponible |
| Velocidad, 1 petición (tokens/s) | no disponible | 56,8 | 36,6 | 55,3 |
| Velocidad con DFlash (tokens/s) | no disponible | 102,5 | 59,2 | 91,3 |
| Memoria GPU, 32K (GB) | no disponible | 8,2 | 8,8 | 23,1 |
| Memoria GPU, 128K (GB) | no disponible | 9,8 | 10,4 | 24,7 |

Las velocidades se midieron en una NVIDIA DGX Spark, con una petición a la vez, temperatura 0 y sin penalizaciones, sobre 30 problemas de código. Con los ajustes de muestreo recomendados por el autor, la velocidad con DFlash baja a 75,4 tokens/s. Las diferencias en HumanEval+ y MBPP+ frente a la poda simple son borderline (p = 0,07 y p = 0,06 en la prueba de McNemar), por lo que no se consideran concluyentes.

## Requisitos de hardware

- VRAM estimada: 8,2 GB con contexto de 32K; 9,8 GB con contexto de 128K (medido en NVIDIA DGX Spark).
- GPU recomendadas: tarjetas de 10 GB o más (RTX 3080 10 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100). El autor indica que en una tarjeta de 10 GB los números pueden variar.
- Cabe en GPU consumer: sí, en tarjetas de 10 GB o superiores con contexto de 32K.
- Opciones de despliegue: llama.cpp (formato GGUF, con flag `-m` para el modelo y carga de la tabla n-gram obligatoria); compatible con endpoints; el helper DFlash2 es opcional.
- Latencia y throughput: 56,8 tokens/s en una petición (DGX Spark, temperatura 0); 102,5 tokens/s con DFlash2; 75,4 tokens/s con DFlash2 y ajustes de muestreo del autor. El modelo sin podar requiere 23,1 GB de VRAM y, en una tarjeta de 10 GB, parte se ejecutaría desde memoria del sistema (no medido).
- Almacenamiento: el repo ocupa 20,5 GB, incluyendo el modelo (7,6 GB), la tabla n-gram (10,7 GB), el helper DFlash2 (0,75 GB) y scripts de evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (LiveCodeBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B-10GB-Merged-GGUF) | 11,1B (pesos completos en metadatos); 7,6 GB en disco | 32K / 128K | 86/130 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-10GB-GGUF (versión anterior con adaptador) | similar | 32K / 128K | 87/130 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-16GB-DFlash-GGUF | conserva la mitad de expertos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B sin podar) | 35B (según nombre) | no disponible | no ejecutado | Apache 2.0 (base) | Hugging Face |
| Poda simple 25 % (referencia interna del autor) | 25 % de expertos | no disponible | 65/130 | Apache 2.0 | no disponible como repo independiente |

## Limitaciones y advertencias

- La poda de expertos puede degradar capacidades fuera del dominio de código; el autor indica que los 64 expertos conservados se seleccionaron con texto con alta proporción de código.
- Las mejoras en HumanEval+ y MBPP+ frente a la poda simple son estadísticamente borderline (p = 0,07 y p = 0,06), por lo que no deben interpretarse como ganancias concluyentes.
- El autor no encuentra explicación para la diferencia en MBPP+ frente a la versión anterior; los resultados no son directamente atribuibles a la fusión del adaptador.
- La tabla n-gram (10,7 GB) es obligatoria y debe permanecer accesible en disco; sin ella el modelo no funciona correctamente.
- El contexto nativo del modelo base no está documentado en la información disponible; las medidas de contexto (32K y 128K) son de memoria GPU, no de longitud máxima soportada.
- Los idiomas soportados no están disponibles, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se recomienda validación en producción.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no detalladas en esta ficha.
- Las mediciones de velocidad se realizaron en una NVIDIA DGX Spark con una petición a la vez; el rendimiento en tarjetas de 10 GB puede diferir.
- El script `redraw.py` se incluye para detener respuestas repetitivas, lo que sugiere que el modelo puede entrar en bucles de repetición con ciertos ajustes de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF
- Versión anterior con adaptador: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Versión de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
