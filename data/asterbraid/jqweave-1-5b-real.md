# asterbraid/jqweave-1.5b-real

## Resumen

Jqweave 1.5B Real es un modelo de generación de texto especializado en traducir peticiones en inglés sobre procesamiento de JSON, junto con un ejemplo de entrada representativo, a un comando `jq` ejecutable. Lo desarrolla el usuario independiente asterbraid como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para permitir inferencia local y sin conexión. El modelo no requiere clave de API y está pensado para ejecutarse en hardware modesto, incluso en CPU.

La relevancia del modelo reside en su enfoque de verificación por ejecución: cada comando de referencia del dataset se ejecutó con jq 1.6 sobre dos entradas distintas, y las métricas publicadas distinguen entre comandos válidos (que jq ejecuta) y comandos correctos (que producen exactamente la salida esperada). Con 1.543.714.304 parámetros totales y una ventana de contexto heredada del modelo base, se posiciona como una herramienta de nicho para automatizar la escritura de filtros `jq` en pipelines de datos, scripts y asistentes locales.

El modelo se distribuye bajo licencia Apache-2.0, con pesos en safetensors y cuantizaciones GGUF (Q4_K_M y Q8_0), y soporta despliegue mediante Transformers, llama.cpp y Ollama. Su contrato de salida es estricto: un único comando `jq` sin nombre de fichero, sin tubería de shell, sin Markdown y sin explicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct con fine-tune LoRA fusionado) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso longitud maxima de secuencia 1024) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros aproximadamente, y se obtiene mediante un fine-tune LoRA de rango 32, alpha 64 y dropout 0.05, aplicado sobre las proyecciones de atención y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos ordinarios de Transformers, de modo que la inferencia no requiere cargar un adaptador separado. El entrenamiento usó una época con decaimiento coseno, tasa de aprendizaje 5e-05, tamaño de lote efectivo 64 y longitud máxima de secuencia 1024, con optimización en FP32 por estabilidad numérica, exportación en BF16, AdamW no fusionado y norma máxima de gradiente 0.5.

Los datos de entrenamiento combinan las 31.200 filas sintéticas del dataset jqweave-data con 996 repeticiones de 83 ejemplos reales del dataset jqweave-real-train-data, procedentes de preguntas de Stack Overflow disjuntas de las de evaluación. Cada comando de referencia del dataset se ejecutó sobre dos entradas con jq 1.6, lo que introduce una señal de verificación por ejecución en el proceso de entrenamiento. No se documenta en la información disponible el uso de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON de ejemplo representativo.
- Generación de código especializado en transformación y consulta de JSON.
- Contrato de salida estricto: un único comando `jq` sin nombre de fichero, sin tubería de shell, sin Markdown y sin explicación.
- Ejecución verificada: el CLI y el Space opcionales ejecutan el comando con un guardián de seguridad que rechaza nombres de fichero, opciones adicionales, módulos, acceso al entorno y entradas adicionales, con límites de CPU, memoria, tamaño de fichero y tiempo de reloj.
- Capacidad conversacional heredada del modelo base, aunque el fine-tune está orientado a la tarea de traducción a `jq`.
- Soporte de inferencia local y sin conexión, sin clave de API.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de pipelines de datos: el modelo traduce una petición en lenguaje natural a un filtro `jq` que se puede insertar en scripts de procesamiento de JSON, reduciendo el tiempo de escritura manual de filtros complejos.
- Asistentes de línea de comandos: integrado en un CLI que recibe un JSON por entrada estándar y una petición, genera el comando y, con la opción `--run`, lo ejecuta con el guardián de seguridad incluido.
- Documentación y formación: sirve para generar ejemplos de comandos `jq` a partir de descripciones, útil en tutoriales y materiales de aprendizaje sobre procesamiento de JSON.
- Enriquecimiento de herramientas de desarrollo: puede incorporarse como componente de un editor o IDE que sugiera comandos `jq` a partir de una descripción y una muestra del JSON del usuario.
- Procesamiento por lotes en local: al caber en CPU con la cuantización Q4_K_M (1,68 GiB de memoria pico medida), permite generar comandos en entornos sin GPU y sin conexión a servicios externos.
- Evaluación de calidad de filtros: dado que el modelo emite comandos ejecutables, se puede usar para generar candidatos que luego se validan automáticamente contra entradas de prueba en un pipeline de CI.
- Prototipado rápido de transformaciones JSON: para equipos que trabajan con APIs y registros JSON, el modelo acelera la creación de filtros de extracción y transformación antes de integrarlos en producción.

## Benchmarks y rendimiento

Resultados publicados en la model card (generación greedy, una predicción por fila; válido significa que jq ejecuta el comando sobre la entrada principal; correcto exige igualdad exacta de salida en la entrada principal y en la segunda):

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Jqweave 0.5B | 100,0% (3900/3900) | 100,0% (3900/3900) |
| Jqweave 1.5B Real | 100,0% (3900/3900) | 100,0% (3900/3900) |

El conjunto de test contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas del entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución, no competencia general en el mundo real.

Generalización a preguntas reales (50 tareas revisadas manualmente, derivadas de preguntas únicas de Stack Overflow, sin solapamiento de entrada ni de pares petición/comando con los datos sintéticos):

| Modelo | Preguntas reales válidas | Preguntas reales correctas |
|---|---:|---:|
| Jqweave 0.5B | 54,0% (27/50) | 10,0% (5/50) |
| Jqweave 1.5B | 62,0% (31/50) | 12,0% (6/50) |
| Jqweave 1.5B Real | 72,0% (36/50) | 24,0% (12/50) |

Validación congelada independiente (49 tareas de preguntas fuente nuevas, disjuntas del entrenamiento y del benchmark de desarrollo):

| Modelo | Frozen válido | Frozen correcto |
|---|---:|---:|
| Jqweave 1.5B | 44,9% (22/49) | 6,1% (3/49) |
| Jqweave 1.5B Real | 46,9% (23/49) | 20,4% (10/49) |

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista; el total en frío incluye la inicialización del modelo pero no las descargas de red; la mediana en caliente es la mediana de las cinco generaciones tras la primera; la memoria pico es el RSS del proceso):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 50,90 s | 4,70 s | 9,53 GiB |
| Q4_K_M GGUF / llama.cpp | 9,99 s | 0,62 s | 1,68 GiB |

Entorno de medida: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos completos en BF16 el modelo ocupa aproximadamente 3 GB, y la medición en CPU con Transformers reporta 9,53 GiB de RSS pico.
- La cuantización Q4_K_M GGUF reduce la memoria pico a 1,68 GiB en CPU, lo que permite ejecución en máquinas sin GPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar los pesos cuantizados, aunque no hay mediciones publicadas en GPU.
- Cabe en GPU consumer: sí, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores con la cuantización Q4_K_M; no hay datos verificados en la información proporcionada.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server -m jqweave-1.5b-real.Q4_K_M.gguf --host 127.0.0.1 --port 8080`), Ollama (`ollama create jqweave-1.5b-real -f Modelfile`), y la librería de inferencia `text-generation-inference` según los tags del repositorio.
- Latencia y throughput: en CPU con 8 hilos y Q4_K_M, mediana en caliente de 0,62 s por generación corta y 9,99 s en frío; con Transformers, 4,70 s en caliente y 50,90 s en frío. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 1.5B Real | 1.543.714.304 | no disponible | Traducción a `jq` con verificación por ejecución | apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-Coder-1.5B-Instruct | ~1.500 millones | no disponible en la información proporcionada | Generación de código general | apache-2.0 | Hugging Face |
| Jqweave 0.5B | no disponible | no disponible | Traducción a `jq` (modelo hermano de menor tamaño) | no disponible | Hugging Face |

La comparación con modelos de propósito general no es directa: Jqweave 1.5B Real está especializado en una única tarea y su contrato de salida es más restrictivo que el de un modelo de código general. Frente a su modelo base, el fine-tune mejora la corrección en preguntas reales del 12,0% al 24,0% y en el conjunto congelado del 6,1% al 20,4%. No se dispone de comparaciones con otros modelos especializados en `jq`.

## Limitaciones y advertencias

- El conjunto de test sintético mide comportamiento en distribución: las 3900 filas provienen de las mismas 39 familias de tareas del entrenamiento, por lo que el 100% de acierto no implica competencia general en el mundo real.
- En preguntas reales de Stack Overflow, la corrección exacta es del 24,0% (12/50) y en el conjunto congelado del 20,4% (10/49); la validez de ejecución es del 72,0% y 46,9% respectivamente. El propio autor advierte que la muestra es pequeña y no representativa de todo el uso de `jq`.
- Riesgo de alucinación en comandos: un comando puede ser sintácticamente válido y ejecutable pero producir una salida incorrecta, por lo que se recomienda validar contra entradas de prueba antes de usarlo en producción.
- El modelo solo soporta inglés según la model card; las peticiones en otros idiomas no están cubiertas.
- El contrato de salida es estricto (un único comando `jq` sin nombre de fichero, sin tubería, sin Markdown ni explicación); usos que requieran pipelines de shell o ficheros quedan fuera del alcance.
- La ejecución opcional con `--run` aplica un guardián de seguridad que rechaza nombres de fichero, opciones adicionales, módulos, acceso al entorno y entradas adicionales, con límites de CPU, memoria, tamaño de fichero y tiempo; aun así, se recomienda revisar los comandos generados antes de ejecutarlos en entornos sensibles.
- No se documentan sesgos conocidos en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente.
- El repositorio tiene 5,7 GB de tamaño y 2771 descargas en el momento de la consulta; no hay un historial de mantenimiento documentado más allá de la actualización del 1 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-1.5b-real
- Dataset sintético: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de entrenamiento real: https://huggingface.co/datasets/asterbraid/jqweave-real-train-data
- Dataset de preguntas reales (Stack Overflow): https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Dataset de preguntas congeladas: https://huggingface.co/datasets/asterbraid/jqweave-frozen-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/jqweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
