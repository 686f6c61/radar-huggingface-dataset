# asterbraid/sedweave-1.5b

## Resumen

Sedweave 1.5B es un modelo especializado en traducción de lenguaje natural a comandos `sed`. Desarrollado por asterbraid, se construye como un fine-tune LoRA de Qwen2.5-Coder-1.5B-Instruct, con el adaptador fusionado en pesos estándar de Transformers para inferencia local y sin dependencia de APIs externas. El modelo recibe una petición en inglés junto con una entrada representativa y devuelve un único comando `sed` desnudo, sin nombre de fichero, tuberías, Markdown ni explicaciones.

La relevancia del modelo reside en su enfoque verificado por ejecución: cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas distintas, y la evaluación mide tanto validez sintáctica como corrección exacta de salida. Con 1.543.714.304 parámetros y una ventana de contexto heredada de Qwen2.5, ofrece una alternativa de bajo consumo (1,68 GiB en Q4_K_M) para tareas de procesamiento de texto en línea de comandos.

El modelo se distribuye en safetensors y GGUF (Q4_K_M y Q8_0), con soporte para llama.cpp, Ollama y Transformers, y una CLI incluida con guardas de seguridad para ejecución opcional. Su licencia Apache-2.0 facilita la integración comercial, aunque su alcance funcional está deliberadamente acotado a `sed` de una sola entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); BF16 en safetensors |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only con atención causal estándar. Sobre esta base se aplicó un fine-tune LoRA de rango 32, alpha 64 y dropout 0.05, dirigido a las proyecciones de atención y MLP. El adaptador se fusionó posteriormente en los pesos, de modo que la inferencia no requiere cargar el adaptador por separado.

El entrenamiento utilizó 30.600 filas sintéticas completas más 942 repeticiones de 157 ejemplos reales únicos, procedentes de preguntas de Stack Overflow disjuntas de las de evaluación. Se realizó una época con decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024. La optimización se hizo en FP32 por estabilidad numérica, con exportación en BF16, AdamW no fusionado y norma máxima de gradiente 0.5. Cada comando de referencia del dataset se verificó ejecutándolo con GNU sed sobre dos entradas.

## Capacidades

- Generación de comandos `sed` a partir de una petición en inglés y una entrada de ejemplo.
- Salida con contrato estricto: un único comando desnudo, sin nombre de fichero, tuberías, Markdown ni explicación.
- Verificación por ejecución: los comandos generados pueden validarse ejecutándolos sobre la entrada primaria.
- Procesamiento de texto por línea: impresión selectiva, sustitución, borrado, rangos y patrones.
- Inferencia local offline sin clave de API.
- Soporte de CLI con opción `--run` y guarda de seguridad para ejecución.
- Compatibilidad con llama.cpp, Ollama y Transformers.
- Capacidades multilingües: no disponibles (solo inglés).
- Tool calling, agentes, visión, audio o modo thinking: no disponibles.

## Casos de uso

- Automatización de limpieza de logs: el modelo traduce peticiones como "elimina las líneas que contengan DEBUG" a un comando `sed` que se aplica sobre ficheros de log antes de su ingesta en un pipeline de observabilidad.
- Generación de scripts de procesamiento en CI/CD: integrado en un paso de build que normaliza ficheros de configuración o elimina comentarios, el modelo produce comandos verificables y de bajo riesgo.
- Asistente para administradores de sistemas: un operador describe en inglés la transformación deseada y obtiene un comando `sed` listo para revisar, reduciendo errores de sintaxis en expresiones regulares.
- Enseñanza de expresiones regulares y `sed`: el modelo sirve como generador de ejemplos canónicos que el alumno puede ejecutar y comparar con la salida esperada.
- Preprocesado de datos para entrenamiento: eliminación de líneas vacías, recorte de columnas o sustitución de tokens en corpus de texto antes de tokenizar.
- Herramienta de bajo consumo en entornos embebidos: con Q4_K_M y 1,68 GiB de RSS pico, puede desplegarse en servidores modestos o contenedores sin GPU para tareas puntuales de transformación de texto.
- Normalización de ficheros de configuración en despliegues: sustitución de valores por entorno o eliminación de secciones comentadas antes de aplicar plantillas.

## Benchmarks y rendimiento

Generación greedy, una predicción por fila. "Valid" indica que `sed` ejecuta el comando sobre la entrada primaria; "Correct" exige igualdad exacta de salida en la entrada primaria y la secundaria.

| Modelo | Synthetic valid | Synthetic correct | Real dev valid | Real dev correct | Frozen real valid | Frozen real correct |
|---|---:|---:|---:|---:|---:|---:|
| Sedweave 0.5B | 100,0% (1700/1700) | 100,0% (1700/1700) | 71,4% (30/42) | 23,8% (10/42) | 89,2% (33/37) | 18,9% (7/37) |
| **Sedweave 1.5B** | **100,0% (1700/1700)** | **100,0% (1700/1700)** | **90,5% (38/42)** | **52,4% (22/42)** | **97,3% (36/37)** | **35,1% (13/37)** |

Rendimiento en CPU con 8 hilos, cinco generaciones cortas idénticas y decodificación determinista:

| Formato | Cold total | Warm median | Peak memory |
|---|---:|---:|---:|
| Transformers | 41,73 s | 3,95 s | 9,54 GiB |
| Q4_K_M GGUF / llama.cpp | 3,65 s | 0,74 s | 1,68 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp `57577675aaefbc37119e7246f526843af2f44836`. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; el modelo es de 1,5B y cabe en GPUs de consumo con cuantización.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas.
- Consumer GPU: sí, en RTX 3060/4060 en adelante con Q4_K_M o Q8_0; también en CPU.
- Despliegue: llama.cpp (`llama-server`), Ollama (`ollama create`), Transformers, text-generation-inference (compatible con endpoints).
- Memoria en CPU: 9,54 GiB RSS pico con Transformers; 1,68 GiB con Q4_K_M en llama.cpp.
- Latencia en CPU (8 hilos): mediana en caliente de 3,95 s con Transformers y 0,74 s con Q4_K_M.
- Throughput: no disponible (las medidas son de peticiones cortas, no de throughput).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sedweave 1.5B | 1,54B | no disponible | Texto a `sed` verificado por ejecución | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Sedweave 0.5B | no disponible | no disponible | Texto a `sed` (variante menor) | no disponible | Hugging Face |
| Sedweave 7B | 7B (aproximado) | no disponible | Texto a `sed` con evaluaciones separadas | no disponible | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | no disponible | Generación de código general | Apache-2.0 | Hugging Face |

La comparación con modelos de propósito general no es directa: Sedweave está especializado en una única tarea y su métrica principal es la corrección exacta de salida de `sed`, no benchmarks generales como MMLU o HumanEval.

## Limitaciones y advertencias

- Solo inglés: no soporta peticiones en otros idiomas.
- Solo `sed` de una entrada: no genera nombres de fichero, ediciones in-place, comandos de fichero, tuberías ni ejecución de shell.
- Los conjuntos de evaluación reales son pequeños (42 y 37 tareas) y de alta votación, por lo que no establecen precisión amplia en el mundo real.
- La salida puede ser sensible a la formulación de la petición; se recomienda usar operaciones y patrones explícitos.
- Un comando válido puede implementar la petición equivocada: revisar siempre los comandos generados antes de usarlos.
- Riesgo de alucinación en comandos `sed` con expresiones regulares complejas o entradas ambiguas.
- La ejecución opcional (`--run`) aplica guardas de seguridad con límites de CPU, memoria, tamaño de fichero y tiempo, pero no sustituye la revisión humana.
- Licencia Apache-2.0 para código y pesos fusionados; los datos sintéticos son CC-BY-4.0 y los derivados de Stack Overflow son CC-BY-SA-4.0 con atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-1.5b
- Dataset sintético: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset real: https://huggingface.co/datasets/asterbraid/sedweave-real-data
- Variante 0.5B: https://huggingface.co/asterbraid/sedweave-0.5b
- Versión 7B: https://huggingface.co/asterbraid/sedweave-7b
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
