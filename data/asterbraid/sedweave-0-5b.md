# asterbraid/sedweave-0.5b

## Resumen

Sedweave 0.5B es un modelo de generación de texto especializado en traducir peticiones de procesamiento de texto en inglés, junto con una muestra representativa de entrada, a un único comando `sed` ejecutable. Lo desarrolla el usuario asterbraid y se distribuye como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local y offline sin necesidad de clave de API. El modelo base aporta una arquitectura transformer decoder-only de 494 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (heredada de la familia Qwen2.5), aunque el entrenamiento se realizó con longitud máxima de secuencia de 1024.

Su relevancia actual radica en la especialización extrema: frente a modelos generalistas que tienden a envolver las respuestas en Markdown o a proponer pipelines de shell, Sedweave impone un contrato de salida estricto (un comando `sed` desnudo, sin nombre de fichero, sin pipes ni explicaciones). El autor reporta un 100% de validez y corrección exacta en un test sintético de 1700 filas y un 71,4% de validez con un 23,8% de corrección exacta en 42 preguntas reales derivadas de Stack Overflow, lo que evidencia tanto la solidez en distribución como la brecha con el uso real.

Se publica bajo licencia Apache-2.0, con builds GGUF (Q4_K_M y Q8_0) y soporte para Ollama y llama.cpp, lo que lo convierte en una opción de muy bajo coste computacional (0,52 GiB de RSS pico en Q4_K_M) para automatizar tareas de edición de texto en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado sobre Qwen2.5-Coder-0.5B-Instruct |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos del modelo base; entrenado con longitud máxima de secuencia de 1024 |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 publicados; pesos Transformers en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only con atención causal estándar y 494 millones de parámetros. Sobre él se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0,05, dirigido a las proyecciones de atención y MLP, con el adaptador fusionado posteriormente en los pesos ordinarios. El entrenamiento usó una época con decaimiento coseno, learning rate 5e-05, batch efectivo de 64, longitud máxima de secuencia de 1024 y precisión BF16 con gradient checkpointing, AdamW no fusionado y norma máxima de gradiente 0,5. El dataset, asterbraid/sedweave-data, contiene 30.600 filas (con 1.700 de validación) generadas por gramática a partir de 34 familias de tareas, y cada comando de referencia fue ejecutado con GNU sed sobre dos entradas para garantizar su validez.

La innovación técnica no reside en la arquitectura sino en el contrato de salida y la verificación por ejecución: el modelo aprende a emitir exactamente un comando `sed` sin Markdown ni pipelines, y el pipeline de evaluación comprueba que el comando se ejecuta (validez) y que produce la salida esperada en dos entradas distintas (corrección exacta). El repositorio incluye además un módulo de ejecución (`sedweave.execution.run_sed`) que restringe la ejecución a `sed` sobre stdin/stdout, rechazando nombres de fichero, ediciones in-place, comandos de fichero, pipes y ejecución de shell, con límites de CPU, memoria, tamaño de fichero y tiempo de reloj.

## Capacidades

- Generación de comandos `sed` a partir de una petición en inglés y una muestra de entrada representativa.
- Salida con contrato estricto: un único comando desnudo, sin nombre de fichero, sin pipeline, sin Markdown y sin explicación.
- Cobertura de 34 familias de tareas de edición de texto (sustitución global, borrado, inserción, transformaciones por línea, entre otras) según la gramática del dataset de entrenamiento.
- Verificación por ejecución: los comandos generados son ejecutables con GNU sed sobre las entradas de referencia.
- Inferencia local y offline sin clave de API, con CLI incluido y modo `--run` para ejecutar el comando con guarda de seguridad.
- Soporte de despliegue en Transformers, llama.cpp y Ollama mediante builds GGUF.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés; no se reporta soporte de otros idiomas.

## Casos de uso

- Automatización de limpieza de logs en servidores: el modelo traduce peticiones como "elimina las líneas que empiecen por DEBUG" a un comando `sed` ejecutable, integrándose en scripts de operaciones sin intervención manual.
- Generación de comandos en pipelines de CI/CD: dado un fragmento de fichero de configuración y una petición de normalización, el modelo produce el `sed` exacto que se aplica en un paso del pipeline, con la ventaja de que el comando es verificable antes de ejecutarse.
- Asistente para administradores de sistemas noveles: el CLI permite escribir la petición en lenguaje natural y obtener el comando `sed` correspondiente, reduciendo errores de sintaxis en tareas de edición repetitivas.
- Preprocesado de datasets de texto: para normalizar ficheros de entrenamiento (sustituciones de caracteres, eliminación de líneas vacías, cambios de delimitadores), el modelo genera comandos que se aplican en lote sobre corpus locales.
- Herramienta educativa sobre expresiones regulares y `sed`: al mostrar el comando generado junto con la entrada y la salida ejecutada, sirve para ilustrar cómo funciona la sustitución y el direccionamiento en `sed`.
- Despliegue en entornos con recursos mínimos: con 0,52 GiB de RSS pico en Q4_K_M y 0,35 s de mediana en caliente sobre 8 hilos de CPU, cabe en contenedores pequeños o dispositivos edge donde no es viable un modelo mayor.
- Integración en editores o IDE como acción rápida: el modelo puede invocarse localmente para convertir una selección de texto y una instrucción en un comando `sed` que el usuario revisa antes de aplicar.

## Benchmarks y rendimiento

Resultados reportados por el autor (generación greedy, una predicción por fila; "válido" significa que `sed` ejecuta el comando sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y la secundaria):

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0% (0/1700) | 0,0% (0/1700) |
| Sedweave 0.5B | 100,0% (1700/1700) | 100,0% (1700/1700) |

Generalización a preguntas reales (42 tareas revisadas manualmente, derivadas de preguntas únicas de Stack Overflow, sin solapamiento con los datos sintéticos):

| Modelo | Preguntas reales válidas | Preguntas reales correctas |
|---|---:|---:|
| Sedweave 0.5B | 71,4% (30/42) | 23,8% (10/42) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista; la medida en frío incluye la inicialización del modelo pero no las descargas de red; la mediana en caliente es la mediana de cinco generaciones tras la primera; la memoria pico es el RSS del proceso):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 16,82 s | 1,52 s | 3,67 GiB |
| Q4_K_M GGUF / llama.cpp | 17,30 s | 0,35 s | 0,52 GiB |

El autor advierte que el test sintético mide comportamiento en distribución, no competencia general en el mundo real, y que la muestra de 42 preguntas reales no es representativa de todo el uso de `sed`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño (494 M de parámetros), en BF16 requiere aproximadamente 1 GB de pesos más overhead, y en Q4_K_M alrededor de 0,3 GB de pesos.
- GPU recomendadas: no se especifican; cualquier GPU consumer con al menos 2-4 GB de VRAM libre es suficiente para el modelo completo en BF16 o en cuantización.
- Cabe en GPU consumer: sí, en cualquier tarjeta con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.); también funciona en CPU.
- Opciones de despliegue: Transformers (con el módulo `sedweave.model.generate_command`), llama.cpp (`llama-server -m sedweave-0.5b.Q8_0.gguf`), Ollama (`ollama create sedweave-0.5b -f Modelfile`) y text-generation-inference según los tags del repositorio.
- Latencia y throughput: en CPU con 8 hilos, mediana en caliente de 1,52 s con Transformers y 0,35 s con Q4_K_M en llama.cpp; el build Q4_K_M superó una prueba de humo real con `llama-completion`. No se reportan medidas en GPU ni throughput sostenido.
- Requisitos de software: Python 3.10+ y `sed` para el CLI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sedweave 0.5B | 494 M | 32.768 (entrenado a 1024) | Generación de comandos `sed` verificados por ejecución | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | 32.768 | Generación de código general e instrucciones | Apache-2.0 | Hugging Face |
| Sedweave 7B | no disponible en la información proporcionada | no disponible | Generación de comandos `sed` con evaluaciones separadas de desarrollo y congeladas | no disponible | Hugging Face |

La comparación directa con el modelo base es la más informativa: en el test sintético de 1700 filas, Qwen2.5-Coder-0.5B-Instruct obtiene 0,0% de validez porque envuelve cada predicción en Markdown y suele emitir un pipeline de shell en lugar de un comando desnudo, mientras que Sedweave 0.5B alcanza el 100%. La versión de 7B del mismo autor se presenta como la opción de mayor calidad, con evaluaciones de desarrollo y congeladas reportadas por separado, mientras que el 0.5B queda como alternativa de menor memoria.

## Limitaciones y advertencias

- Solo inglés: no se reporta soporte de otros idiomas, por lo que las peticiones en castellano no están cubiertas.
- Solo `sed` de entrada única: no genera nombres de fichero, ediciones in-place, comandos de fichero, pipelines externos ni ejecución de shell.
- El 100% del test sintético mide comportamiento en distribución sobre las mismas 34 familias de tareas del entrenamiento; no implica competencia general en edición de texto real.
- En preguntas reales de Stack Overflow, la corrección exacta cae al 23,8% (10/42), lo que indica una brecha considerable entre el rendimiento sintético y el uso real.
- Riesgo de alucinación: un comando puede ser válido y ejecutarse sin error pero implementar la petición equivocada; el propio autor recomienda revisar los comandos generados antes de usarlos.
- El modelo emite solo texto; la ejecución es responsabilidad de la capa externa, que debe aplicar las restricciones de `sedweave.execution.run_sed` (sin ficheros, sin in-place, sin pipes, con límites de CPU, memoria, tamaño y tiempo).
- No dispone de tool calling, agentes multi-paso, visión, audio ni modo thinking.
- La licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna sobre la corrección de los comandos generados en producción.
- El repositorio tiene 0 likes y 5421 descargas en el momento de la consulta, lo que sugiere una validación comunitaria aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/sedweave-so-data
- Versión 7B: https://huggingface.co/asterbraid/sedweave-7b
- Demo en Spaces: https://huggingface.co/spaces/asterbraid/sedweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
