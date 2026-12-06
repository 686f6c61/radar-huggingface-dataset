# asterbraid/jqweave-0.5b

## Resumen

Jqweave 0.5B es un modelo de lenguaje especializado en la traducción de peticiones en inglés sobre procesamiento de JSON a comandos `jq` ejecutables. Lo desarrolla Asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con los pesos del adaptador fusionados en un checkpoint estándar de Transformers para inferencia local y sin conexión. Resuelve un problema muy concreto: escribir filtros `jq` correctos es propenso a errores, y este modelo convierte una instrucción en lenguaje natural más un JSON de ejemplo en un único comando `jq` listo para ejecutar.

El modelo tiene 494.032.768 parámetros reales (aproximadamente 0,5 mil millones), hereda la arquitectura transformer decoder-only de Qwen2.5 y una ventana de contexto de 32.768 tokens según la familia base, aunque el entrenamiento se realizó con longitud máxima de secuencia de 1024. Su relevancia actual radica en que ofrece una alternativa de muy bajo consumo (0,51 GiB en cuantización Q4_K_M con llama.cpp) para integrar generación de comandos `jq` en herramientas locales, CLIs y pipelines de datos sin depender de APIs externas.

El entrenamiento se apoya en un dataset sintético verificado por ejecución: cada comando de referencia se ejecutó con jq 1.6 sobre dos entradas distintas. El modelo declara un 100 % de acierto en el split de test sintético (3900/3900) y un 54 % de validez y 10 % de corrección exacta en 50 preguntas reales extraídas de Stack Overflow, lo que delimita con claridad su alcance: excelente en distribución, limitado en generalización real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), fine-tune LoRA fusionado |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; entrenamiento con longitud máxima de 1024 |
| Tipos de cuantización | Q4_K_M GGUF, Q8_0 GGUF; pesos completos en BF16 |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only con atención causal estándar. El ajuste se realizó mediante LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado a las proyecciones de atención y MLP; el adaptador se fusionó posteriormente en los pesos ordinarios. El entrenamiento usó 31.200 filas del dataset Jqweave Data (con 3.900 filas de validación), una época, decaimiento coseno, learning rate 5e-05, batch efectivo de 64 y longitud máxima de secuencia de 1024. La optimización se hizo en FP32 con AdamW no fusionado, norma máxima de gradiente 0,5 y exportación final en BF16.

La innovación principal no está en la arquitectura sino en la metodología de datos: cada comando de referencia del dataset fue ejecutado con jq 1.6 sobre dos entradas distintas, de modo que el modelo aprende de pares petición/JSON/comando verificados por ejecución. El dataset cubre 39 familias de tareas generadas por gramática. No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares verificados.

## Capacidades

- Generación de comandos `jq` a partir de una petición en inglés y un JSON representativo de entrada.
- Salida con contrato estricto: un único comando `jq` sin nombre de fichero, sin pipeline de shell, sin Markdown y sin explicación.
- Procesamiento de JSON: extracción de campos, filtrado, transformaciones y consultas sobre estructuras anidadas dentro de las 39 familias de tareas entrenadas.
- Generación de código especializada (text-to-code) limitada al dominio `jq`.
- Inferencia local y offline, sin claves de API.
- Ejecución opcional mediante el CLI incluido, con guardas de seguridad que rechazan nombres de fichero, opciones adicionales, módulos, acceso al entorno y entradas adicionales.
- No soporta tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Automatización de pipelines de datos: dado un JSON de muestra y una instrucción como "extrae el campo name", el modelo genera el filtro `jq` que se inserta en un script de procesamiento por lotes, eliminando la escritura manual de filtros.
- Herramientas de línea de comandos para desarrolladores: el CLI incluido permite canalizar un JSON por stdin y obtener el comando `jq` correspondiente, con opción `--run` para ejecutarlo bajo las guardas de seguridad.
- Asistentes integrados en editores o documentación: generar ejemplos de `jq` a partir de descripciones en inglés para tutoriales y guías técnicas, revisando siempre el resultado antes de publicarlo.
- Enseñanza de `jq`: el modelo produce comandos canónicos sobre JSON de ejemplo que sirven como material didáctico para quienes aprenden la sintaxis del filtro.
- Prototipado rápido de consultas sobre APIs JSON: convertir una petición en lenguaje natural en un filtro ejecutable para explorar respuestas de APIs antes de escribir código de producción.
- Despliegue en entornos con recursos mínimos: con 0,51 GiB de memoria pico en Q4_K_M y latencia cálida de 0,30 s en CPU de 8 hilos, es viable en portátiles, contenedores pequeños o dispositivos edge donde no cabe un modelo mayor.
- Preprocesamiento en sistemas de ingesta de logs JSON: generar filtros para normalizar o seleccionar campos de registros antes de almacenarlos, siempre con validación previa del comando generado.

## Benchmarks y rendimiento

Resultados declarados por el autor. Generación greedy, una predicción por fila. "Válido" significa que `jq` ejecuta el comando sobre la entrada principal; "correcto" exige igualdad exacta de salida en la entrada principal y en una segunda entrada.

| Modelo | Test válido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0 % (0/3900) | 0,0 % (0/3900) |
| Jqweave 0.5B | 100,0 % (3900/3900) | 100,0 % (3900/3900) |

| Modelo | Preguntas reales válidas | Preguntas reales correctas |
|---|---:|---:|
| Jqweave 0.5B | 54,0 % (27/50) | 10,0 % (5/50) |

El split de test sintético contiene 3900 filas generadas por gramática de las mismas 39 familias de tareas que el entrenamiento, con registros aleatorios distintos; mide comportamiento en distribución, no competencia general. El conjunto de preguntas reales son 50 tareas revisadas manualmente a partir de preguntas de Stack Overflow, sin solapamiento de entradas ni de pares petición/comando con los datos sintéticos.

Rendimiento en CPU (8 hilos, cinco generaciones cortas idénticas, decodificación determinista):

| Formato | Total en frío | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 16,46 s | 1,16 s | 3,67 GiB |
| Q4_K_M GGUF / llama.cpp | 7,37 s | 0,30 s | 0,51 GiB |

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 1 GB; con overhead de inferencia en Transformers el consumo ronda los 3,67 GiB de memoria de proceso medidos en CPU. En GPU, una tarjeta con 4 GB o más es suficiente para BF16.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo. Cabe holgadamente en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB de VRAM o más, y también en CPU pura.
- Opciones de despliegue: Transformers (librería `transformers` y el paquete `jqweave.model`), llama.cpp con `llama-server`, Ollama mediante `Modelfile`, y text-generation-inference (etiqueta declarada). El repo incluye builds GGUF Q4_K_M y Q8_0.
- Latencia y throughput: en CPU de 8 hilos, mediana cálida de 1,16 s con Transformers y 0,30 s con Q4_K_M en llama.cpp para generaciones cortas. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jqweave 0.5B | 494 M | 32.768 (base), 1024 en entrenamiento | Generación de comandos `jq` | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | 32.768 | Código general | Apache-2.0 | Hugging Face |
| Jqweave 7B Real | no disponible en la información proporcionada | no disponible | Generación de comandos `jq` (mayor precisión) | no disponible | Hugging Face |

Frente a su modelo base, Jqweave 0.5B sustituye la generación de código general por una especialización estricta en `jq`, con un contrato de salida cerrado y verificación por ejecución. El autor mantiene una versión de 7B con mayor precisión para quien necesite más exactitud a cambio de más memoria.

## Limitaciones y advertencias

- Solo inglés: las peticiones deben formularse en inglés.
- Solo entrada única de `jq`: no admite nombres de fichero, módulos, acceso al entorno ni entradas adicionales.
- El 100 % del test sintético es en distribución y no establece precisión en el mundo real; en preguntas reales de Stack Overflow la corrección exacta cae al 10 % y la validez al 54 %.
- La salida es sensible a la formulación de la petición; conviene usar operaciones, campos y valores explícitos.
- Un comando válido puede implementar la petición equivocada: hay que revisar los comandos generados antes de usarlos.
- Riesgo de alucinación en peticiones fuera de las 39 familias de tareas entrenadas.
- El modelo solo emite texto; la ejecución depende de las guardas del CLI o del Space, que aplican límites de CPU, memoria, tamaño de fichero y tiempo de reloj.
- Licencia Apache-2.0 para código y pesos fusionados, con permiso de uso comercial; los datos de entrenamiento son CC-BY-4.0 y exigen atribución a Asterbraid al redistribuirlos.
- No se han documentado sesgos específicos más allá de la limitación de idioma y dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/jqweave-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/jqweave-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/jqweave-so-data
- Versión de mayor precisión: https://huggingface.co/asterbraid/jqweave-7b-real
- Demo: https://huggingface.co/spaces/asterbraid/jqweave-demo
- Repositorio del modelo (CLI y evaluación): https://huggingface.co/asterbraid/jqweave-0.5b
