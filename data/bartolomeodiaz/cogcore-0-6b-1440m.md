# BartolomeoDiaz/cogcore-0.6b-1440m

## Resumen

CogCore 0.6B (1440M) es un modelo de lenguaje de 596 millones de parámetros derivado de Qwen/Qwen3-0.6B-Base mediante ajuste fino supervisado, desarrollado por el usuario BartolomeoDiaz. Su propósito es específico y poco convencional: ejecutar mentalmente funciones de Python, ya sea prediciendo el valor de retorno de una llamada concreta (dirección "forward") o, a la inversa, encontrando una llamada que devuelva un valor dado (dirección "backward"). El modelo genera trazas paso a paso del estado de las variables antes de emitir la respuesta final, lo que lo convierte en una herramienta de razonamiento simbólico sobre código más que en un asistente conversacional general.

El entrenamiento se realizó sobre 1.440 millones de tokens, mitad trazas de ejecución de CPython y mitad texto web de FineWeb-Edu, con un pico de learning rate de 2e-5 usando AdamW. El resultado es un modelo pequeño, ejecutable en hardware de consumo, que obtiene un 68,8% de pass@1 en CRUXEval-O, un benchmark de predicción de salidas de funciones Python. Su relevancia radica en que demuestra que un modelo de menos de 1.000 millones de parámetros puede aprender a simular la ejecución de código con precisión razonable, algo útil para verificación de programas, generación de tests y análisis estático asistido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B-Base) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (safetensors), F16 (GGUF); no se documentan otras |
| Idiomas soportados | no disponible (entrenado principalmente en inglés y código Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, fp32) y GGUF (F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base, un transformer decoder-only de 596 millones de parámetros, y se ajusta mediante supervisión completa (no se documenta RLHF ni DPO). El conjunto de entrenamiento combina al 50% trazas de ejecución de funciones Python —un 70% en formato forward y un 30% en formato backward— procedentes de funciones de KodCode-V1, kernels algorítmicos escritos a mano y programas generados, y al 50% texto de FineWeb-Edu. El optimizador es AdamW con un learning rate máximo de 2e-5.

La innovación técnica principal es el formato de prompt estructurado: el modelo recibe un programa Python y una llamada (forward) o un valor de salida (backward), y produce una traza paso a paso del estado de las variables antes de emitir el resultado. Se trata de un modelo de continuación de texto crudo, no ajustado para chat, y se recomienda decodificación greedy. El autor publica siete ejemplos en formato exacto de entrenamiento en `examples/training_examples.jsonl` y un script `example.py` que valida las respuestas ejecutando la función, lo que permite evaluar el modelo de forma objetiva.

## Capacidades

- Predicción de salida de funciones Python mediante trazas de ejecución paso a paso (dirección forward).
- Búsqueda inversa de entradas que producen una salida dada (dirección backward).
- Razonamiento simbólico sobre estructuras de control: bucles, recursión, condicionales y manipulación de variables.
- Generación de trazas explícitas del estado de variables, lo que facilita la inspección del razonamiento.
- Continuación de texto en formato de prompt crudo estructurado con secciones `### Program`, `### Input`, `### Trace`, `### Output`, `### Find`.
- No es un modelo de chat ni soporta tool calling, function calling ni agentes multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento tipo etiquetas think.
- Capacidades multilingües no documentadas; el entrenamiento se centra en inglés y código Python.

## Casos de uso

- Verificación de funciones Python en pipelines de CI: dado el código de una función y una llamada de prueba, el modelo predice la salida esperada y permite compararla con la ejecución real para detectar regresiones o comportamientos inesperados.
- Generación automática de casos de prueba: en dirección backward, dado un valor de salida deseado, el modelo propone una llamada que lo produce, lo que ayuda a construir tests unitarios con cobertura de casos límite.
- Análisis estático asistido de código heredado: para funciones sin documentación, el modelo puede generar trazas que expliquen el flujo de variables y facilitar la comprensión del comportamiento.
- Depuración interactiva: el desarrollador introduce una función y una llamada problemática y obtiene una traza paso a paso que señala dónde diverge el estado esperado del real.
- Educación en programación: las trazas explícitas del estado de variables sirven como material didáctico para explicar cómo evoluciona un algoritmo, por ejemplo un cálculo de máximo común divisor.
- Evaluación de modelos de razonamiento sobre código: al ser un modelo pequeño y con benchmark público (CRUXEval-O), sirve como línea base reproducible para comparar técnicas de ajuste fino en tareas de ejecución simbólica.
- Detección de bucles infinitos o condiciones de salida: al predecir trazas, el modelo puede señalar cuándo una llamada no alcanza un estado de retorno, útil en revisiones de código.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| CRUXEval-O | pass@1 | 68,8% | 784 items, greedy, dos ejemplos resueltos por pregunta, respuestas juzgadas por ejecución |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,4 GB solo para pesos, más overhead de activaciones y KV cache; alrededor de 3-4 GB en la práctica.
- VRAM estimada en F16 (GGUF): aproximadamente 1,2 GB para pesos, más overhead; cabe cómodamente en GPUs de 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); también funciona en CPU con llama.cpp.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más.
- Opciones de despliegue: transformers (safetensors fp32), llama.cpp (GGUF F16), text-generation-inference (tag `text-generation-inference` presente en el Hub), endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore 0.6B (1440M) | 596 M | no disponible | Ejecución simbólica de Python | Apache 2.0 | Hugging Face |
| Qwen3-0.6B-Base | 596 M | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Modelos especializados en CRUXEval de ~1B | no disponible | no disponible | Predicción de salidas de código | variable | no disponible |

La comparativa directa con alternativas especializadas en ejecución simbólica de código no está disponible en la información proporcionada. El modelo base Qwen3-0.6B-Base es el punto de partida y carece del ajuste específico para trazas de ejecución.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con FineWeb-Edu y código generado, puede heredar sesgos del corpus web y de los programas sintéticos.
- Riesgo de alucinación: alto en trazas largas o funciones complejas; el propio autor recomienda validar las respuestas ejecutando la función con `example.py`.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se centra en inglés y Python, por lo que el rendimiento en otros idiomas o lenguajes de programación es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- Es un modelo de continuación de texto crudo, no un modelo de chat; usarlo con plantillas conversacionales degrada el rendimiento.
- El script `example.py` ejecuta código Python del usuario; el autor advierte explícitamente de ejecutar solo código de confianza.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan cuantizaciones más allá de fp32 y F16; no hay versiones Q4/Q8 publicadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/BartolomeoDiaz/cogcore-0.6b-1440m
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio de ejemplos de entrenamiento: `examples/training_examples.jsonl` (incluido en el repositorio del modelo)
- Script de evaluación: `example.py` (incluido en el repositorio del modelo)
