# anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF

## Resumen
Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF es una versión podada y cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario anik-jha. El modelo base es un transformer de mezcla de expertos (MoE) con 256 expertos por capa y 8 activos por token. Esta build aplica poda de expertos mediante la técnica REAP: conserva 66 expertos por capa (los 64 más relevantes en texto con abundante código, más 2 restaurados y reentrenados), reduciendo el archivo del modelo de 23,0 GB a 7,6 GB.

La innovación principal es que el adaptador de corrección del modelo se ha fusionado dentro de los pesos del archivo GGUF, de modo que ya no es necesario cargar un adaptador externo durante la inferencia. Según la model card, esto permite ejecutar el modelo en una GPU de 10 GB con contexto de 32K usando 8,2 GB de VRAM y una velocidad de 56,8 tokens/s sin decodificación especulativa, o 102,5 tokens/s con el helper DFlash incluido.

El modelo está orientado a generación de código y razonamiento, se distribuye en formato GGUF para llama.cpp y se publica bajo licencia Apache 2.0. El repositorio incluye además una tabla n-gram requerida por la arquitectura Qwen4, un helper opcional para decodificación especulativa y un script de redibujado para evitar repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos por capa, 8 activos por token); poda REAP a 66 expertos por capa |
| Parametros totales | 11.114.509.440 (metadatos del Hub; el modelo base se denomina 35B-A3B) |
| Parametros activos | 8 expertos por token (no se indica el número exacto de parámetros activos) |
| Longitud de contexto | 32K y 128K medidos en la model card (contexto máximo nativo no disponible) |
| Tipos de cuantizacion | UD-Q4_K_XL (archivo principal); IQ4_NL (tabla n-gram); BF16 (helper DFlash) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 sub-redes expertas por capa, de las cuales se activan 8 por cada token. Esta build aplica poda de expertos REAP: se seleccionan los 64 expertos más importantes según su relevancia en texto con abundante código, se restauran los 2 siguientes del ranking y se reentrenan. El resultado conserva 66 expertos por capa y reduce el archivo de 23,0 GB a 7,6 GB.

La model card indica que el adaptador de corrección de la build anterior de 10 GB se ha fusionado en los pesos de los expertos antes de la inferencia, de forma que el modelo corre a la velocidad de un archivo podado plano. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. La arquitectura Qwen4 requiere una tabla n-gram (lookup table) que el modelo lee 16 filas por palabra; esta tabla se distribuye como archivo separado y debe permanecer en disco. El repositorio incluye también un helper DFlash2 en BF16 para decodificación especulativa.

## Capacidades
- Generación de texto conversacional y de código en formato GGUF para llama.cpp.
- Razonamiento y resolución de problemas de programación (evaluado en LiveCodeBench, HumanEval+ y MBPP+).
- Decodificación especulativa opcional mediante el helper DFlash2 incluido (0,75 GB), que acelera la generación.
- Script `redraw.py` para detener respuestas repetitivas y reintentar la generación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Asistente de programación en GPU de 10 GB: el modelo cabe en 8,2 GB de VRAM con contexto de 32K, lo que permite ejecutar un asistente de código local en tarjetas consumer como la RTX 3080 o 4070 con 10 GB.
- Autocompletado y generación de código en IDE: con 56,8 tokens/s sin DFlash y 102,5 tokens/s con DFlash en una DGX Spark, es adecuado para sugerencias de código en tiempo casi real.
- Evaluación de problemas de programación: los resultados publicados (86/130 en LiveCodeBench, 137/164 en HumanEval+, 250/378 en MBPP+) permiten usarlo como banco de pruebas local de técnicas de poda y cuantización.
- Despliegue en servidores con VRAM limitada: con contexto de 128K consume 9,8 GB de VRAM, lo que permite atender conversaciones largas en una única GPU de 10 GB.
- Investigación en poda de expertos MoE: el repositorio incluye `selections/` con los expertos conservados y restaurados por capa, útil para reproducir experimentos REAP.
- Generación de código en pipelines de CI/CD: el formato GGUF y la compatibilidad con llama.cpp facilitan la integración en flujos automatizados de revisión o generación de pruebas.
- Chat conversacional con contexto largo: la ventana de 32K–128K y el script `redraw.py` permiten mantener diálogos multi-turno con control de repeticiones.

## Benchmarks y rendimiento
La model card publica resultados de evaluación en tareas de código. Las cifras comparan esta build con un corte plano del 25 % de expertos y con la build anterior de 10 GB:

| Benchmark | Corte plano (25 % expertos) | Build anterior 10 GB | Esta build |
|---|---|---|---|
| LiveCodeBench (sobre 130) | 65 | 87 | 86 |
| HumanEval+ (sobre 164) | 126 | 135 | 137 |
| MBPP+ (sobre 378) | 233 | 233 | 250 |

Rendimiento medido en una NVIDIA DGX Spark, una petición a la vez, temperatura 0 y sin penalizaciones, sobre 30 problemas de código:

| Métrica | Unsloth UD-Q4_K_XL (sin podar) | Build anterior 10 GB | Esta build |
|---|---|---|---|
| Archivo del modelo | 23,0 GB | 7,6 GB | 7,6 GB |
| Archivo adaptador | ninguno | 0,6 GB | ninguno |
| VRAM a 32K | 23,1 GB | 8,8 GB | 8,2 GB |
| VRAM a 128K | 24,7 GB | 10,4 GB | 9,8 GB |
| Velocidad sin DFlash | 55,3 tokens/s | 36,6 tokens/s | 56,8 tokens/s |
| Velocidad con DFlash | 91,3 tokens/s | 59,2 tokens/s | 102,5 tokens/s |

La model card advierte que con los ajustes de muestreo recomendados la velocidad con DFlash baja a 75,4 tokens/s. Las diferencias en HumanEval+ y MBPP+ frente al corte plano se describen como borderline (prueba de McNemar con p = 0,07 y p = 0,06). No se han publicado resultados de benchmarks de propósito general (MMLU, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: 8,2 GB con contexto de 32K y 9,8 GB con contexto de 128K (medido en DGX Spark con el comando de la model card).
- GPU recomendadas: NVIDIA DGX Spark (donde se midieron las cifras); tarjetas de 10 GB o más para ejecutar el modelo completo en GPU.
- Cabe en GPU consumer de 10 GB (por ejemplo, RTX 3080 o RTX 4070); en tarjetas de 8 GB no cabría con contexto de 32K según las mediciones.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con flags `--presence-penalty 1.5` y `--repeat-last-n 20480` usados en la evaluación); vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: 56,8 tokens/s sin DFlash y 102,5 tokens/s con DFlash en DGX Spark (una petición, temperatura 0); 75,4 tokens/s con DFlash usando los ajustes de muestreo recomendados.
- El helper DFlash2 añade 0,75 GB en BF16 y la tabla n-gram (10,7 GB) permanece en disco y se lee bajo demanda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF) | 11,1 B en metadatos (base 35B-A3B) | 32K / 128K medidos | Apache 2.0 | GGUF en Hugging Face | Podado a 66 expertos por capa, adaptador fusionado |
| Build anterior 10 GB (anik-jha/Qwen4-35B-A3B-10GB-GGUF) | igual | 32K / 128K | Apache 2.0 | GGUF en Hugging Face | Requiere adaptador de 0,6 GB; 36,6 tokens/s sin DFlash |
| Unsloth UD-Q4_K_XL (sin podar) | 35B-A3B | no disponible | Apache 2.0 | GGUF en Hugging Face | 23,0 GB de archivo; 23,1 GB de VRAM a 32K; 55,3 tokens/s |
| Versión de 16 GB (anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF) | 35B-A3B | no disponible | Apache 2.0 | GGUF en Hugging Face | Conserva la mitad de los expertos en lugar de un cuarto |

## Limitaciones y advertencias
- La poda a 66 expertos por capa puede degradar capacidades fuera del dominio de código; la evaluación publicada se centra en benchmarks de programación.
- La model card reconoce que las mejoras en HumanEval+ y MBPP+ frente al corte plano son borderline y no pueden descartar el azar con un test estricto (p = 0,07 y p = 0,06).
- No hay explicación para la diferencia de 17 problemas en MBPP+ frente a la build anterior; el autor indica que la fusión del adaptador debía reproducir, no mejorar, la build anterior.
- La tabla n-gram (10,7 GB) es obligatoria y debe permanecer en disco; sin ella el modelo no funciona correctamente.
- El rendimiento medido corresponde a una DGX Spark con una petición a la vez y temperatura 0; en tarjetas de 10 GB los números pueden diferir.
- El script `redraw.py` es necesario para evitar respuestas repetitivas con los ajustes de muestreo recomendados.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de esta build.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base Qwen4-35B-A3B no se detallan en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-DFlash-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build anterior de 10 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Versión de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-DFlash-GGUF
