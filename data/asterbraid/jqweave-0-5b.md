# asterbraid/jqweave-0.5b

## Resumen

Jqweave 0.5B es un modelo de lenguaje especializado en la traducción de peticiones en inglés sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla Asterbraid como un ajuste fino mediante LoRA sobre Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local y offline sin dependencia de APIs externas. El modelo resuelve un problema muy acotado: dado un enunciado en lenguaje natural más un JSON representativo de entrada, devuelve un único comando `jq` desnudo, sin nombre de fichero, sin tuberías de shell y sin explicaciones.

Arquitectónicamente hereda el transformer decoder-only de Qwen2.5-Coder-0.5B, con 494.032.768 parámetros totales y una ventana de contexto derivada del modelo base. Su relevancia actual radica en que demuestra que un modelo de menos de 500 millones de parámetros, entrenado con datos verificados por ejecución, puede alcanzar una precisión perfecta en distribución (100% de validez y corrección sobre 3900 filas de test) manteniendo un coste de despliegue mínimo: 0,51 GiB de memoria pico en formato Q4_K_M GGUF y 0,30 s de mediana en caliente sobre CPU.

El modelo se distribuye bajo licencia Apache-2.0, con builds GGUF Q4_K_M y Q8_0 listos para llama.cpp y Ollama, lo que lo convierte en una pieza viable para integrarse en herramientas de línea de comandos, asistentes de terminal o pipelines de transformación de datos donde no se quiera enviar información a servicios remotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B-Instruct, ajuste LoRA fusionado) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0; pesos completos en BF16 (safetensors) |
| Idiomas soportados | en (solo inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste se realizó con LoRA de rango 32, alpha 64 y dropout 0,05, apuntando a las proyecciones de atención y MLP; el adaptador se fusionó después del entrenamiento en pesos ordinarios de Transformers. El entrenamiento usó 31.200 filas del dataset Jqweave Data (con 3.900 filas de validación), una época, decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024 tokens. Se optimizó en FP32 por estabilidad numérica y se exportó en BF16, con AdamW no fusionado y norma máxima de gradiente de 0,5.

La innovación técnica principal no está en la arquitectura sino en el pipeline de datos: cada comando de referencia del dataset fue ejecutado sobre dos entradas distintas con jq 1.6, de modo que las etiquetas están verificadas por ejecución real. El modelo emite únicamente texto; la ejecución opcional la realiza `jqweave.execution.run_jq`, que acepta solo `jq` sobre stdin/stdout y rechaza nombres de fichero, opciones adicionales, módulos, acceso al entorno y entradas extra, aplicando límites de CPU, memoria, tamaño de fichero y tiempo de reloj.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON de entrada representativo.
- Contrato de salida estricto: un único comando `jq` desnudo, sin Markdown, sin nombre de fichero, sin tubería de shell y sin explicación.
- Transformaciones de JSON de una sola entrada: selección de campos, filtrado, mapeo, agregación y otras operaciones cubiertas por las 39 familias de tareas del dataset.
- Inferencia local y offline sin clave de API.
- Soporte de despliegue en Transformers, llama.cpp y Ollama.
- CLI incluida en el repositorio con modo `--run` para ejecutar el comando generado bajo guardas de seguridad.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de terminal para transformar JSON: el usuario describe la operación en inglés y pega un JSON de muestra; el modelo devuelve el comando `jq` listo para ejecutar, con 0,30 s de mediana en caliente sobre CPU en Q4_K_M.
- Automatización de pipelines de datos: en scripts de CI/CD o ETL donde se generan transformaciones `jq` a partir de especificaciones en lenguaje natural, el modelo produce comandos válidos sin salir del entorno local.
- Herramienta educativa de `jq`: dado un JSON y una petición, el modelo muestra el comando equivalente, útil para aprender la sintaxis del filtro.
- Procesamiento de logs y respuestas de API en local: al no requerir API key ni conexión, encaja en entornos con requisitos de privacidad donde los JSON no pueden salir de la máquina.
- Integración en editores y plugins: el tamaño de 0,5B y el consumo de 0,51 GiB en Q4_K_M permiten embeberlo en extensiones de editor para generar filtros `jq` sobre el buffer actual.
- Prototipado rápido de consultas sobre JSON: para explorar estructuras de datos desconocidas generando filtros candidatos que luego se revisan y ajustan manualmente.
- Despliegue en dispositivos con recursos limitados: el build Q4_K_M cabe en CPU con 8 hilos y 0,51 GiB de RSS pico, sin necesidad de GPU.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Valid" significa que `jq` ejecuta el comando sobre la entrada primaria; "Correct" exige igualdad exacta de salida en la entrada primaria y en la secundaria.

| Modelo | Test valid | Test correct |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0% (0/3900) | 0,0% (0/3900) |
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |

El split de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución, no competencia real amplia.

Generalización sobre preguntas reales (Jqweave Real Questions, 50 tareas derivadas de preguntas únicas de Stack Overflow, sin solapamiento con los datos sintéticos):

| Modelo | Real-question valid | Real-question correct |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista; memoria pico = RSS del proceso):

| Formato | Cold total | Warm median | Peak memory |
|---|---:|---:|---:|
| Transformers | 16,46 s | 1,16 s | 3,67 GiB |
| Q4_K_M GGUF / llama.cpp | 7,37 s | 0,30 s | 0,51 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño (0,5B) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la información proporcionada; el modelo está pensado para CPU y despliegue local.
- Cabe en GPU consumer: sí, con cualquier GPU con al menos 1-2 GB de memoria libre en BF16; en Q4_K_M el consumo es de 0,51 GiB de RSS en CPU.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m jqweave-0.5b.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-0.5b -f Modelfile`), text-generation-inference (según tags).
- Latencia y throughput: 0,30 s de mediana en caliente y 7,37 s en frío con Q4_K_M sobre 8 hilos de CPU; 1,16 s en caliente y 16,46 s en frío con Transformers. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Test correct (in-dist) | Real-question correct | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Jqweave 0.5B | 494 M | no disponible | 100,0% (3900/3900) | 10,0% (5/50) | Apache-2.0 | HF, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | no disponible | 0,0% (0/3900) | no evaluado | Apache-2.0 | HF |
| Modelos generalistas de 0,5B (p. ej. Qwen2.5-0.5B) | ~494 M | no disponible | no evaluado en jq | no evaluado | Apache-2.0 | HF |

La comparación directa solo está disponible frente al modelo base, que falla por completo en la tarea. No se han publicado en la información proporcionada resultados de otros modelos especializados en generación de `jq` para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Solo inglés y solo `jq` de una única entrada; no admite nombres de fichero, módulos, acceso al entorno ni entradas adicionales.
- El test sintético es en distribución y no establece precisión real amplia: en preguntas reales de Stack Overflow la corrección exacta cae al 10,0% (5/50) y la validez al 54,0% (27/50).
- Las salidas son sensibles a la formulación de la petición; conviene usar operaciones, campos y valores explícitos.
- Riesgo de alucinación: un comando puede ser válido sintácticamente y ejecutarse sin error pero implementar la petición equivocada; hay que revisar los comandos generados antes de usarlos.
- La ejecución opcional aplica guardas (límites de CPU, memoria, tamaño de fichero y tiempo), pero el modelo en sí solo emite texto y no valida semánticamente el resultado.
- Licencia Apache-2.0 para código y pesos fusionados; los datos de entrenamiento son CC-BY-4.0 y requieren atribución a Asterbraid al redistribuirlos.
- No hay datos publicados de sesgos específicos ni de rendimiento en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
