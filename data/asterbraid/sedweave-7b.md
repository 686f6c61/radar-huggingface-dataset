# asterbraid/sedweave-7b

## Resumen

Sedweave 7B es un modelo de lenguaje especializado en la traducción de peticiones en inglés de procesamiento de texto a comandos `sed`. Lo desarrolla el autor independiente asterbraid y se distribuye como un fine-tune LoRA de Qwen2.5-Coder-7B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local y offline. Resuelve un problema muy acotado: convertir una instrucción en lenguaje natural más un ejemplo de entrada en un único comando `sed` ejecutable, sin explicaciones ni Markdown.

Técnicamente es un transformer denso de 7.615.616.512 parámetros (unos 7,6 mil millones), heredado del modelo base Qwen2.5-Coder-7B-Instruct, con licencia Apache-2.0 y soporte exclusivo de inglés. Su relevancia radica en el contrato de salida estricto (un comando `sed` desnudo) y en que el autor reporta verificación de ejecución de cada comando de referencia del dataset, además de builds cuantizados GGUF para despliegue en CPU.

El modelo se publica con 1.286 descargas y un único "like", una adopción todavía muy limitada, y con conjuntos de evaluación reales pequeños (42 y 37 tareas) que el propio autor advierte que no constituyen benchmarks representativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B-Instruct), fine-tune LoRA fusionado |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (longitud máxima de secuencia en entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos completos en safetensors (BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer denso decoder-only, y aplica un fine-tune LoRA con rango 32, alpha 64 y dropout 0.05 sobre las proyecciones de atención y MLP. El adaptador se fusiona posteriormente en pesos ordinarios de Transformers, de modo que la inferencia no requiere cargar el adaptador por separado. El entrenamiento usa una época con decaimiento coseno, learning rate 5e-05, tamaño de batch efectivo 64, longitud máxima de secuencia de 1024 y optimización en FP32 con exportación a BF16, AdamW no fusionado y norma máxima de gradiente 0.5.

Los datos de entrenamiento combinan 30.600 filas sintéticas generadas por gramática (pertenecientes a 34 familias de tareas) más 942 repeticiones de 157 ejemplos reales únicos provenientes de preguntas de Stack Overflow disjuntas de las de evaluación. Cada comando de referencia del dataset se ejecutó sobre dos entradas con GNU sed, lo que constituye la principal innovación del proyecto: verificación por ejecución en lugar de simple coincidencia textual. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares petición/entrada/comando.

## Capacidades

- Generación de comandos `sed` a partir de una petición en inglés y una entrada representativa.
- Contrato de salida estricto: un único comando `sed` desnudo, sin nombre de fichero, pipeline, Markdown ni explicación.
- Cobertura de 34 familias de tareas gramaticales en el conjunto sintético (sustituciones, selección de líneas, borrado, impresión, etc., según la composición del dataset).
- Ejecución verificada: los comandos de referencia se validaron con GNU sed sobre dos entradas.
- Inferencia local y offline, sin necesidad de API key.
- Integración con Ollama y llama.cpp mediante builds GGUF (Q4_K_M y Q8_0).
- CLI incluida con guarda de seguridad que rechaza nombres de fichero, ediciones in-place, comandos de fichero, pipes y ejecución de shell.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni modo thinking; su alcance es exclusivamente text-to-`sed`.

## Casos de uso

- Automatización de pipelines de transformación de texto: dado un requisito como "reemplaza cada aparición de amber por delta" y una muestra de entrada, el modelo emite el `sed` correspondiente que puede insertarse en un script de CI/CD o en un job de procesamiento por lotes.
- Asistencia a administradores de sistemas: traducción rápida de una intención de edición de flujo a un comando `sed` verificable, útil cuando no se recuerda la sintaxis exacta de las expresiones regulares o de las banderas de direccionamiento.
- Herramienta educativa sobre `sed` y expresiones regulares: el modelo produce comandos concisos que sirven como referencia para aprender construcciones de direccionamiento y sustitución.
- Preprocesado de logs y datos tabulares en local: con el build Q4_K_M (7,54 GiB de pico de memoria y mediana en caliente de 1,85 s en CPU de 8 hilos) puede ejecutarse en portátiles sin GPU para generar comandos de filtrado de líneas.
- Integración en asistentes de código autoalojados: al ser Apache-2.0 y funcionar offline, encaja en entornos con requisitos de privacidad donde no se permite enviar texto a APIs externas.
- Generación de comandos para revisión humana en flujos de operaciones: la CLI con `--run` imprime el comando en stderr y lo ejecuta bajo una guarda que limita CPU, memoria, tamaño de fichero y tiempo de reloj, lo que permite un paso de aprobación antes de aplicar cambios.

## Benchmarks y rendimiento

Resultados reportados por el autor (generación greedy, una predicción por fila; "válido" significa que el comando se ejecuta y "correcto" exige igualdad exacta de salida en la entrada primaria y la secundaria):

| Modelo | Sintético válido | Sintético correcto | Real dev válido | Real dev correcto | Real congelado válido | Real congelado correcto |
|---|---:|---:|---:|---:|---:|---:|
| Sedweave 0.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 71,4% (30/42) | 23,8% (10/42) | 89,2% (33/37) | 18,9% (7/37) |
| Sedweave 1.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 90,5% (38/42) | 52,4% (22/42) | 97,3% (36/37) | 35,1% (13/37) |
| Qwen2.5-Coder-7B-Instruct (base) | — | — | 0,0% (0/42) | 0,0% (0/42) | 0,0% (0/37) | 0,0% (0/37) |
| **Sedweave 7B** | **100,0% (1700/1700)** | **100,0% (1700/1700)** | **92,9% (39/42)** | **59,5% (25/42)** | **97,3% (36/37)** | **64,9% (24/37)** |

El conjunto sintético consta de 1.700 filas generadas por gramática de las mismas 34 familias que el entrenamiento. Los conjuntos reales (42 y 37 tareas revisadas manualmente, derivadas de preguntas únicas de Stack Overflow) son pequeños y de alta votación, según advierte el propio autor.

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 210,07 s | 13,84 s | 43,46 GiB |
| Q4_K_M GGUF / llama.cpp | 9,08 s | 1,85 s | 7,54 GiB |

Entorno medido: Transformers 5.17.0, torch 2.14.0+cu130 y llama.cpp en el commit `08dc1cea9e96f2f6fab5ba0dcb29d5f2b802090d`. Son mediciones de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- Pesos completos en Transformers: el proceso alcanza 43,46 GiB de RSS en CPU, lo que exige al menos 48 GB de RAM o VRAM; en GPU cabe en una A100 80 GB o H100, y con dificultad en una RTX 4090 de 24 GB solo mediante cuantización.
- GGUF Q4_K_M: 7,54 GiB de memoria pico, apto para GPUs de consumo con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) o incluso CPU con 8 hilos.
- GGUF Q8_0: disponible, con requisitos intermedios entre los dos anteriores (no se publica medición concreta).
- Despliegue: vLLM no está verificado en la información disponible; sí están documentados llama.cpp (`llama-server -m sedweave-7b.Q4_K_M.gguf`), Ollama (`ollama create` con el Modelfile incluido) y Transformers con el paquete `sedweave` (Python 3.10+ y `sed` en el sistema).
- Latencia en CPU: mediana en caliente de 1,85 s con Q4_K_M frente a 13,84 s con Transformers para generaciones cortas idénticas. No se publican cifras de throughput ni de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento real (correcto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 7B | 7,62 B | no disponible | 59,5% dev / 64,9% congelado | Apache-2.0 | HF, GGUF, Ollama, CLI |
| Sedweave 1.5B | no disponible | no disponible | 52,4% dev / 35,1% congelado | no disponible en la información | HF |
| Sedweave 0.5B | no disponible | no disponible | 23,8% dev / 18,9% congelado | no disponible en la información | HF |
| Qwen2.5-Coder-7B-Instruct (base) | 7,62 B | no disponible | 0,0% en ambos conjuntos reales | Apache-2.0 | HF |

La comparación con el modelo base es la más ilustrativa: sin el fine-tune, Qwen2.5-Coder-7B-Instruct no produce comandos `sed` válidos bajo el contrato de salida exigido (0/42 y 0/37). No se dispone de datos de otros modelos especializados en text-to-`sed` en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta peticiones en castellano ni en otros idiomas.
- Un único `sed` de una sola entrada: no admite nombres de fichero, ediciones in-place (`-i`), comandos de fichero, pipelines externos ni ejecución de shell.
- Los conjuntos de evaluación reales son pequeños (42 y 37 tareas) y de alta votación en Stack Overflow, por lo que no establecen una precisión realista generalizable.
- Sensibilidad a la formulación: la salida puede variar según cómo se redacte la petición, por lo que se recomienda usar operaciones y patrones explícitos.
- Riesgo de comando válido pero semánticamente incorrecto: el propio autor advierte que un comando puede ejecutarse sin error y no implementar la petición; es imprescindible revisar la salida antes de usarla.
- Riesgo de alucinación en la sintaxis de `sed` o en las expresiones regulares, especialmente fuera de las 34 familias de tareas vistas en entrenamiento.
- La guarda de seguridad de la CLI y del Space aplica límites de CPU, memoria, tamaño de fichero y tiempo de reloj, pero no sustituye a una revisión humana.
- Uso comercial permitido por la licencia Apache-2.0 de código y pesos; los datos sintéticos son CC-BY-4.0 y los reales derivados de Stack Overflow son CC-BY-SA-4.0 con atribución, lo que conviene revisar si se redistribuye el modelo junto con los datos.
- Adopción muy baja (1.286 descargas, 1 like) y fecha de creación reciente; no hay evidencia de uso en producción a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-7b
- Dataset sintético: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset real: https://huggingface.co/datasets/asterbraid/sedweave-real-data
- Variante pequeña: https://huggingface.co/asterbraid/sedweave-0.5b
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-7b-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
