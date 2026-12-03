# asterbraid/awkweave-1.5b

## Resumen

Awkweave 1.5B es un modelo de generación de código especializado en traducir peticiones de procesamiento de texto en inglés, junto con una muestra representativa de entrada, a un programa `awk` ejecutable. Lo desarrolla el usuario asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, fusionado en pesos estándar de Transformers para inferencia local y offline sin necesidad de claves de API. Resuelve un nicho muy concreto: la síntesis automática de utilidades de procesamiento de flujo de texto en la línea de comandos, un dominio donde los modelos generalistas fallan por formato (envuelven la salida en Markdown o emiten comandos de shell completos).

El modelo tiene 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), hereda la arquitectura transformer de Qwen2.5 y se distribuye bajo licencia Apache-2.0. Su relevancia actual radica en el enfoque de verificación por ejecución: cada programa de referencia del dataset se ejecutó sobre dos entradas distintas, y el contrato de salida exige un único programa `awk` sin ejecutable, nombre de fichero, Markdown ni explicación.

La ficha se basa en la información publicada en la model card; los datos no presentes se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 incluidas; BF16 en pesos originales |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) y GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B-Instruct |
| Metodo de ajuste | LoRA rank 32, alpha 64, dropout 0.05, fusionado tras entrenamiento |
| Tamano del repositorio | 5,7 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de aproximadamente 1,5 mil millones de parámetros, construido sobre Qwen2.5-Coder-1.5B-Instruct. El ajuste se realizó mediante LoRA de rango 32 y alpha 64 con dropout 0,05, aplicado a las proyecciones de atención y MLP, y posteriormente fusionado en pesos estándar de Transformers. El entrenamiento se hizo en BF16 con gradient checkpointing, AdamW no fusionado, norma máxima de gradiente 0,5, programación coseno, batch efectivo de 64 y longitud máxima de secuencia de 1024 tokens.

El entrenamiento tuvo dos etapas. La primera usó 107.994 filas originales durante una época con tasa de aprendizaje 5e-05. La segunda partió del modelo fusionado de la primera etapa y combinó 40.000 filas realistas con 20.000 filas de replay, con tasa 2e-05, sumando 60.000 filas en la etapa final e incluyendo peticiones originales y paráfrasis con guardas. La innovación metodológica clave es la verificación por ejecución: cada programa de referencia del dataset se ejecutó sobre dos entradas, y las paráfrasis solo modificaron la redacción de la petición, nunca el programa, las entradas ni las salidas esperadas. El fichero `training_config.json` recoge los ajustes resueltos y las métricas.

## Capacidades

- Generación de programas `awk` a partir de una petición en inglés y una entrada representativa.
- Cumplimiento estricto de contrato de salida: un único programa, sin ejecutable `awk`, sin nombre de fichero, sin Markdown y sin explicación.
- Procesamiento de flujo de texto: selección de columnas, sumas acumuladas, agregaciones, formateo y transformaciones por registro.
- Inferencia local y offline sin claves de API.
- Integración con Transformers mediante API de alto nivel (`generate_program`) y de bajo nivel (`AutoModelForCausalLM`).
- Despliegue en runtimes compatibles con llama.cpp mediante GGUF, incluido Ollama.
- CLI con ejecución opcional (`--run`) protegida por una guarda de seguridad que solo permite stdin/stdout y rechaza operaciones de fichero, entorno, subproceso, tubería y redirección.
- Capacidades multilingües: solo inglés.
- No se documentan tool calling, function calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Automatización de procesamiento de logs: dado un extracto de syslog y una petición como "imprime la marca temporal y el nivel de severidad", el modelo genera el programa `awk` correspondiente, adecuado por su entrenamiento específico en tareas de flujo de texto.
- Transformación de ficheros tabulares en pipelines de datos: extracción y agregación de columnas sobre CSV o TSV sin escribir código manual, aprovechando la verificación por ejecución del dataset.
- Herramientas de línea de comandos para desarrolladores: integración del CLI con `--run` para generar y ejecutar utilidades de filtrado sobre stdin en entornos de shell.
- Enseñanza de `awk`: el modelo produce programas mínimos y correctos que sirven como referencia didáctica para aprender la sintaxis y los patrones de la herramienta.
- Procesamiento de inventarios y flujos de red: la model card cita tareas de inventario y flujo de red entre las incluidas en el conjunto congelado de evaluación, lo que respalda su uso en estos dominios.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B con builds GGUF Q4_K_M y Q8_0, puede ejecutarse en portátiles y estaciones de trabajo sin GPU dedicada mediante llama.cpp u Ollama.
- Preprocesamiento en scripts de CI/CD: generación de filtros `awk` para normalizar salidas de herramientas antes de compararlas o publicarlas.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las puntuaciones son greedy, una generación por fila. "Válido" significa que `awk` ejecuta la predicción sobre la entrada primaria; "correcto" exige igualdad exacta de salida en la entrada primaria y en la secundaria.

| Modelo | Test válido | Test correcto | Dev válido | Dev correcto | Frozen válido | Frozen correcto |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-Coder base | 0,0 % (0/3000) | 0,0 % (0/3000) | 0,0 % (0/33) | 0,0 % (0/33) | 0,0 % (0/37) | 0,0 % (0/37) |
| Awkweave etapa 1 | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 78,8 % (26/33) | 15,2 % (5/33) | 83,8 % (31/37) | 18,9 % (7/37) |
| Awkweave final | 100,0 % (3000/3000) | 100,0 % (3000/3000) | 97,0 % (32/33) | 78,8 % (26/33) | 94,6 % (35/37) | 29,7 % (11/37) |

El conjunto de test contiene 3000 filas generadas por gramática de las 39 familias originales y mide solo comportamiento en distribución; las entradas son disjuntas, pero los pares petición/programa pueden repetirse. Dev contiene 33 tareas redactadas usadas para guiar la expansión realista, por lo que es dato de desarrollo y no un test intacto. Frozen contiene 37 tareas redactadas por separado sobre flujo de red, inventario, syslog, grupos, sensores y formateo, excluidas de todo entrenamiento y ajuste. Las predicciones completas están en `evaluation/`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 para los pesos de 1,5B, más overhead de activaciones y KV cache; el build Q8_0 ocupa alrededor de 1,6 GB y el Q4_K_M alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090) para BF16; A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), llama-completion, Ollama (mediante `Modelfile` incluido) y text-generation-inference (según los tags del repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo confirma que el build Q4_K_M pasó una comprobación real de generación en `llama-completion`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Awkweave 1.5B | 1,54B | no disponible | Generación de `awk` verificada por ejecución | Apache-2.0 | Hugging Face, GGUF, demo |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible | Generación de código generalista | Apache-2.0 | Hugging Face |
| Modelos generalistas de código de 1-3B | 1-3B | variable | Código multilingüe | variable | Hugging Face |

La comparación directa con el modelo base está documentada: Qwen2.5-Coder base obtuvo 0,0 % de validez en los tres conjuntos porque envolvía cada predicción en Markdown y solía emitir un comando de shell completo, lo que incumple el contrato de programa desnudo. No se dispone de datos de benchmarks de otros modelos especializados en `awk` para una comparativa más amplia.

## Limitaciones y advertencias

- El modelo solo soporta inglés; las peticiones en otros idiomas no están cubiertas por el entrenamiento.
- El rendimiento en tareas fuera de distribución es notablemente inferior: 29,7 % de corrección en el conjunto Frozen frente al 100 % en test, lo que indica sobreajuste a las familias gramaticales del dataset.
- El conjunto de test mide solo comportamiento en distribución y puede contener pares petición/programa recurrentes, por lo que el 100 % no debe interpretarse como generalización real.
- El modelo genera texto y no ejecuta nada por sí mismo; la ejecución depende de la CLI o del Space, que aplican una guarda de seguridad. Cualquier ejecución fuera de esa guarda debe revisarse manualmente.
- Riesgo de alucinación en peticiones ambiguas o en lenguajes de procesamiento distintos de `awk`.
- No se documentan sesgos específicos, pero al derivar de un modelo base entrenado con datos web puede heredar sesgos de ese corpus.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado.
- La longitud máxima de secuencia en entrenamiento es de 1024 tokens, lo que limita la complejidad de las peticiones y entradas manejables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/awkweave-1.5b
- Dataset principal: https://huggingface.co/datasets/asterbraid/awkweave-data
- Dataset de expansión realista: https://huggingface.co/datasets/asterbraid/awkweave-realistic-data
- Demo interactiva: https://huggingface.co/spaces/asterbraid/awkweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
