# gnshx/codepulse-coach-qwen25-7b-v2-lora

## Resumen

`codepulse-coach-qwen25-7b-v2-lora` es un adaptador LoRA publicado por el usuario `gnshx` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. El adaptador está entrenado para actuar como entrenador de programación competitiva ("AI coach") dentro del proyecto CodePulse, generando respuestas estructuradas en JSON con identificadores de problemas reales de Codeforces, prerrequisitos y errores frecuentes.

El entrenamiento se realizó con QLoRA en 4 bits NF4 sobre un conjunto de datos SFT de 1.600 ejemplos de entrenamiento, 120 de validación y 60 de test reservado, construido con la API de Codeforces y con anclaje RAG. El adaptador ocupa aproximadamente 0,2 GB, lo que lo hace ligero de distribuir, aunque requiere cargar el modelo base de 7.000 millones de parámetros para su uso.

Su relevancia es acotada: se trata de un adaptador experimental de nicho (programación competitiva), con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de benchmarks independientes publicados. Es útil como ejemplo reproducible de un pipeline SFT con QLoRA para una tarea muy estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; adaptador LoRA con r=16, alpha=32, dropout=0.05 sobre todas las proyecciones lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 (QLoRA); el adaptador en si se distribuye en safetensors, la cuantizacion de inferencia depende del base |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA adapter) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parámetros. El fine-tuning se realizó con QLoRA en 4 bits NF4, con rango `r=16`, `alpha=32`, `dropout=0.05` sobre todas las proyecciones lineales, durante 1 época, con tasa de aprendizaje `3e-4` y enmascaramiento de pérdida solo en la parte de completado (completion-only loss masking).

El conjunto de datos es el "CodePulse AI Coach v2 RAG-grounded dataset": 1.600 ejemplos de entrenamiento, 120 de validación y 60 de test reservado, construido a partir de un banco de problemas real de la API de Codeforces. La tarea objetivo es producir respuestas JSON con campos verificables (identificadores de Codeforces, prerrequisitos, "pitfalls"). No se menciona RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Generación de respuestas estructuradas en JSON orientadas a coaching de programación competitiva.
- Identificación de problemas reales de Codeforces por identificador verificado.
- Generación de prerrequisitos ("prereqs") y errores frecuentes ("pitfalls") asociados a un problema.
- Anclaje RAG sobre el banco de problemas de Codeforces (según la descripción del dataset).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Tutor de programación competitiva: el modelo recibe el enunciado o el identificador de un problema de Codeforces y devuelve un JSON con el problema verificado, prerrequisitos y errores frecuentes, útil para un asistente de estudio dentro de una plataforma de práctica.
- Generación de itinerarios de aprendizaje: a partir de un conjunto de problemas, el adaptador puede producir listas estructuradas de prerrequisitos que alimenten un plan de estudio personalizado.
- Análisis de errores comunes: el campo de "pitfalls" permite construir paneles de retroalimentación que muestran los fallos típicos antes de que el usuario envíe una solución.
- Integración en pipelines RAG: el adaptador está entrenado con anclaje RAG, por lo que encaja en un sistema que recupera problemas de Codeforces y pide al modelo que complete metadatos verificables.
- Evaluación de calidad de respuestas estructuradas: el formato JSON estricto lo hace adecuado para pipelines que validan esquema y consistencia de salida antes de mostrarla al usuario.
- Prototipado de asistentes educativos de bajo coste: al ser un adaptador de 0,2 GB sobre un base de 7B cuantizable en 4 bits (6,0 GB en la evaluación del autor), puede desplegarse en GPUs de consumo como una RTX 3060 de 12 GB.

## Benchmarks y rendimiento

El autor publica métricas de evaluación sobre un conjunto de test reservado de 60 ejemplos, con `max_new_tokens=600` en una RTX 3060 de 12 GB:

| Metrica | Valor |
|---|---|
| JSON valido | 100,0% |
| Esquema valido | 100,0% |
| IDs de Codeforces verificados | 100,0% |
| Pitfalls | 100,0% |
| Prereqs | 100,0% |
| VRAM en 4-bit NF4 | 6,0 GB |
| Latencia | 10,01 s/muestra en RTX 3060 12GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son autoinformadas por el autor y no comparan con modelos alternativos.

## Requisitos de hardware

- VRAM estimada: 6,0 GB en 4-bit NF4 según la evaluación del autor; en fp16 el base de 7B requiere aproximadamente 14-16 GB.
- GPU recomendadas: RTX 3060 12 GB (validada por el autor), RTX 4090, A100, H100.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 4-bit NF4.
- Opciones de despliegue: PEFT + Transformers (uso mostrado en la model card); compatible con frameworks que soporten adaptadores LoRA sobre Qwen2.5 (vLLM, TGI, llama.cpp con conversión a GGUF, Ollama) siempre que se cargue el base y se aplique el adaptador.
- Latencia y throughput: 10,01 s/muestra en RTX 3060 12GB con `max_new_tokens=600` (dato del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| codepulse-coach-qwen25-7b-v2-lora | 7B base + LoRA r=16 | No disponible | 100% JSON/esquema/IDs en test propio de 60 ejemplos | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | Sin datos de coaching estructurado | apache-2.0 | Hugging Face |
| Adaptadores LoRA de programación competitiva comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas independientes con otros adaptadores de coaching de programación competitiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el adaptador hereda los sesgos del modelo base Qwen2.5-7B-Instruct.
- Riesgo de alucinación: el autor reporta 100% de IDs de Codeforces verificados en su test de 60 ejemplos, pero no hay validación independiente; en problemas fuera del banco de Codeforces la verificación puede fallar.
- Limitaciones de contexto o idioma: no se especifican; dependen del base.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribución, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia que debe respetarse.
- Caveats para producción: el adaptador está entrenado para una tarea muy específica (JSON de coaching de programación competitiva) y no debe usarse como asistente general; el conjunto de test es pequeño (60 ejemplos) y las métricas son autoinformadas; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria; el adaptador requiere cargar el base de 7B, por lo que el coste de despliegue no es el de 0,2 GB.

## Enlaces

- Hugging Face: https://huggingface.co/gnshx/codepulse-coach-qwen25-7b-v2-lora
- Repositorio con código, datasets e informe: https://github.com/gnshx/dsa-coach-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
