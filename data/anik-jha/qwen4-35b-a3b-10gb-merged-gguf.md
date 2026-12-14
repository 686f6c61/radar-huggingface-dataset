# anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF

## Resumen

Qwen4-35B-A3B-10GB-Merged-GGUF es una versión podada y cuantizada del modelo mixto de expertos Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario anik-jha. El objetivo es permitir la ejecución de un modelo de aproximadamente 35.000 millones de parámetros totales en una GPU de 10 GB de VRAM, mediante la poda selectiva de expertos (técnica REAP) y la fusión de las correcciones de un adaptador directamente en los pesos del modelo. Esta versión "merged" elimina la necesidad de cargar un adaptador LoRA en tiempo de inferencia, lo que reduce el uso de memoria y aproximadamente duplica la velocidad de generación respecto a la versión anterior de 10 GB.

El modelo base emplea una arquitectura de mezcla de expertos con 256 subredes por capa, de las que se activan 8 por token. Esta compilación conserva 66 expertos por capa (los 64 más relevantes para texto de programación, más 2 restaurados y reentrenados), reduciendo el archivo del modelo de 23,0 GB a 7,6 GB. Según la model card, en la prueba LiveCodeBench resolvió 86 de 130 problemas, un rendimiento estadísticamente indistinguible del build anterior de 10 GB (87 de 130).

La relevancia de esta ficha radica en que demuestra una vía práctica para desplegar modelos de gran tamaño en hardware de consumo, aunque con concesiones importantes: requiere un archivo de tabla n-gram auxiliar de 10,7 GB que permanece en disco, y el modelo podado tiende a entrar en bucles de repetición que deben mitigarse con penalizaciones y un script de reintento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), podado con REAP |
| Parametros totales | 11.114.509.440 (según metadatos del Hub); modelo base declarado como 35B-A3B |
| Parametros activos | 8 expertos de 256 por capa (modelo base); esta versión conserva 66 expertos por capa |
| Longitud de contexto | 32.768 tokens en la configuración recomendada; soporta hasta 128K con mayor uso de memoria |
| Tipos de cuantizacion | UD-Q4_K_XL (modelo); IQ4_NL (tabla n-gram auxiliar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos por capa y 8 activos por token. Esta compilación aplica la técnica REAP (expert pruning) para conservar 66 expertos por capa: los 64 con mayor relevancia sobre texto orientado a programación, más 2 expertos adicionales restaurados y reentrenados. Las correcciones que en la versión anterior se aplicaban mediante un adaptador LoRA se han fusionado de forma anticipada en los pesos de los expertos, de modo que el modelo se ejecuta a la velocidad de un archivo podado simple.

El proceso de poda y fusión está documentado en el repositorio mediante registros de entrenamiento y del merge (`eval/`). El autor no detalla el volumen de tokens de entrenamiento ni la composición del dataset del modelo base, ni si hubo RLHF o DPO. La innovación principal es la fusión del adaptador en los pesos, que elimina la sobrecarga de inferencia del adaptador y reduce el uso de VRAM de 8,8 GB a 8,2 GB con contexto de 32K. El modelo requiere un archivo de tabla n-gram (lookup table) de 10,7 GB que se lee desde disco mediante mmap, sin ocupar VRAM.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación de código y resolución de problemas de programación (evaluado en LiveCodeBench).
- Razonamiento matemático y lógico (heredado del modelo base, sin medición específica en esta compilación).
- Soporte de tool calling y function calling (heredado del modelo base; no verificado en esta compilación).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think (heredado del modelo base; la model card menciona que el modelo "razona" y tiende a repetirse durante el razonamiento).

## Casos de uso

- Asistencia de programación en GPU de consumo: el modelo puede generar funciones y resolver problemas de código en una GPU de 10 GB, adecuado para desarrolladores con hardware limitado que necesitan un asistente local de coding.
- Autocompletado y generación de código en IDE local: con 32K de contexto y 56,8 tokens/s en el hardware de prueba, permite integrarse en flujos de edición con latencia aceptable para un solo usuario.
- Prototipado de agentes de código: el soporte heredado de tool calling y razonamiento multi-paso permite construir agentes que ejecutan y corrigen código en entornos de desarrollo locales.
- Experimentación académica con poda de MoE: el repositorio incluye las selecciones exactas de expertos y registros de entrenamiento, útil para investigar técnicas REAP y fusión de adaptadores.
- Despliegue en estaciones de trabajo con una sola GPU: con 8,2 GB de VRAM a 32K de contexto, cabe en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, dejando margen para el sistema.
- Evaluación comparativa de modelos podados: sirve como referencia para medir la pérdida de calidad al reducir expertos (86 vs 65 problemas resueltos frente a un corte simple del 25%).
- Servicio local de generación de texto para un único usuario: el servidor llama.cpp con `--parallel 1` está pensado para uso individual, no para alta concurrencia.

## Benchmarks y rendimiento

| Benchmark | Este repo | Build anterior 10 GB | Corte simple 25% | UD-Q4_K_XL sin podar |
|---|---|---|---|---|
| LiveCodeBench (de 130) | 86 | 87 | 65 | no ejecutado |
| HumanEval+ (de 164) | no medido | no disponible | 126 | no disponible |
| MBPP+ (de 378) | no medido | no disponible | 233 | no disponible |
| Velocidad (tokens/s, 1 petición) | 56,8 | 36,6 | no disponible | 55,3 |
| VRAM a 32K contexto | 8,2 GB | 8,8 GB | no disponible | 23,1 GB |
| VRAM a 128K contexto | 9,8 GB | 10,4 GB | no disponible | 24,7 GB |

Las mediciones de velocidad se realizaron en una NVIDIA DGX Spark, no en una tarjeta de 10 GB, según la model card. La diferencia entre este repo y el build anterior en LiveCodeBench (86 vs 87) está dentro del margen de error estadístico con 130 problemas.

## Requisitos de hardware

- VRAM estimada: 8,2 GB con contexto de 32K; 9,8 GB con contexto de 128K (medido en el hardware del autor).
- GPU recomendadas: cualquier GPU con al menos 10 GB de VRAM; probado en NVIDIA DGX Spark. Cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080 y RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 10 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (versión con soporte Qwen4, PR #33626, commit `a274a3948` verificado). No se mencionan vLLM, TGI ni Ollama.
- Requisito adicional: archivo de tabla n-gram de 10,7 GB en disco, cargado con `--ple` y `-lm mmap -lzm on` para no ocupar VRAM.
- Latencia y throughput: 56,8 tokens/s en generación de una petición en DGX Spark; el autor advierte que los números variarán en otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench (de 130) | VRAM (32K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B-10GB-Merged) | 11,1B en metadatos; base 35B-A3B | 32K / 128K | 86 | 8,2 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-10GB-GGUF (build anterior) | igual | 32K / 128K | 87 | 8,8 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-16GB-GGUF | igual, 50% expertos | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsloth UD-Q4_K_XL (sin podar) | 35B-A3B | 32K / 128K | no ejecutado | 23,1 GB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos de otros autores comparables en la información proporcionada.

## Limitaciones y advertencias

- La poda agresiva de expertos provoca que el modelo se quede en bucles de repetición durante el razonamiento; es obligatorio usar las penalizaciones `--presence-penalty 1.5 --repeat-last-n 20480` y el script `redraw.py` (o una lógica equivalente de reintento con máximo tres intentos).
- El modelo requiere el archivo de tabla n-gram de 10,7 GB; sin él no arranca. Este archivo debe residir en disco y su caché compite por memoria del sistema.
- No se debe aplicar el adaptador `--lora-scaled` del build anterior: las correcciones ya están fusionadas y se aplicarían dos veces.
- Los benchmarks solo cubren LiveCodeBench; HumanEval+ y MBPP+ no se han medido en esta compilación, por lo que el rendimiento en otras tareas de código es incierto.
- El rendimiento medido corresponde a una DGX Spark, no a una GPU de 10 GB; la velocidad y el uso de memoria en tarjetas de consumo pueden diferir.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base o de esta compilación.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta compilación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los archivos derivados deben verificarse con la licencia original de Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-Merged-GGUF
- Build anterior de 10 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-10GB-GGUF
- Versión de 16 GB: https://huggingface.co/anik-jha/Qwen4-35B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Qwen4 en llama.cpp: PR #33626 (merged 2026-12-03)
