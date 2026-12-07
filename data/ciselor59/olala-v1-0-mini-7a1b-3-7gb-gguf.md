# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo base conversacional desarrollado por OVHai LLM (la división de IA de OVHcloud), distribuido bajo licencia Apache 2.0 y con un total de 6.775.272.608 parámetros reales (aproximadamente 6,8 mil millones). La ficha que nos ocupa no es el modelo original, sino una cuantización GGUF independiente publicada por el usuario ciselor59 bajo la marca "Ciselor", que reduce el peso de 13,59 GB en bf16 a 3,72 GB manteniendo, según sus mediciones, una fidelidad del 88,8 % en el token top-1 respecto al bf16.

La relevancia de esta publicación reside en su estrategia de cuantización: en lugar de aplicar un formato uniforme, emplea una receta mixta (un formato por tensor) construida con `llama-quantize` del fork oficial de OVHcloud, lo que permite reconstruir el archivo y verificar las cifras. Además, incluye una plantilla de chat revisada (v4) que reduce el "esfuerzo de razonamiento" por defecto a `low`, acortando las respuestas un 44 % en tokens sin incrementar los errores en su benchmark interno de 40 preguntas.

El punto crítico es la compatibilidad: el modelo usa una arquitectura propietaria denominada `olala` que el llama.cpp estándar, LM Studio y Ollama no pueden cargar todavía (a fecha de diciembre de 2026). Es necesario el fork de OVHcloud, y el autor proporciona un adaptador propio ("Ciselor Adapter") para integrarlo en LM Studio y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `olala` (arquitectura propia de OVHai LLM, requiere fork de llama.cpp; no compatible con llama.cpp estándar) |
| Parametros totales | 6.775.272.608 (≈6,8 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta por tensor (imatrix); el repo incluye variantes v4 y plantilla original; existen también Q5_K_M, Q6_K, Q8_0 y bf16 oficiales de OVHcloud |
| Idiomas soportados | no disponible (el benchmark interno incluye preguntas en francés, lo que sugiere competencia multilingüe, pero no se declara un listado oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3,72 GB); el modelo base en safetensors bf16 pesa 13,59 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá del identificador `olala`, una arquitectura propia de OVHai LLM que exige un fork específico de llama.cpp (`github.com/OVHai-LLM/llama.cpp`) y que el ecosistema estándar aún no reconoce. No se especifican en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: ciselor59 aplicó una receta mixta (un formato de cuantización distinto por tensor, con imatrix) sobre los pesos bf16 originales, usando la herramienta `llama-quantize` del propio fork de OVHcloud. La innovación destacable no está en el entrenamiento sino en la plantilla de chat v4, que introduce un parámetro `reasoning_effort` configurable (`low`, `medium`, `high`; se desaconseja `none` por provocar bucles) y una línea de sistema abreviada. Los pesos son idénticos byte a byte entre la variante v4 y la original; solo cambia la plantilla embebida en la cabecera GGUF.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con el formato de OVHcloud.
- Razonamiento con esfuerzo configurable mediante `reasoning_effort` (`low` por defecto en v4, `medium` y `high` disponibles), lo que permite ajustar profundidad frente a latencia.
- Resolución de problemas de matemáticas, lógica, instrucciones y código, según el conjunto de 40 preguntas del benchmark interno (que incluye matemáticas, lógica, hechos, instrucciones, código y francés).
- Capacidad de rechazar inventar información: una de las categorías evaluadas es explícitamente "refusing to invent".
- Competencia en francés demostrada en el benchmark (preguntas en francés con corrección automática).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en CPU: con 3,72 GB y 23,3 tokens/s en un Intel i7-9750H de 6 hilos, el modelo es viable para chatbots de escritorio en equipos sin GPU dedicada, usando el fork de OVHcloud o el adaptador de Ciselor para LM Studio.
- Despliegue en portátiles con recursos limitados: el tamaño reducido (38 % menos que el Q5_K_M oficial de 5,99 GB) permite mantener el modelo en memoria junto a otras aplicaciones, algo relevante para entornos de desarrollo en local.
- Evaluación y prototipado rápido de la familia Olala: al ser una cuantización fiel (88,8 % de coincidencia top-1 con bf16), sirve para probar el comportamiento del modelo antes de comprometerse con los pesos completos de 13,59 GB.
- Generación de respuestas breves en producción: la plantilla v4 reduce un 44 % los tokens generados sin aumentar errores, lo que abarata el coste por consulta en escenarios de atención al usuario donde se prefieren respuestas concisas.
- Tareas de razonamiento con presupuesto de latencia ajustado: el parámetro `reasoning_effort` permite bajar a `low` para consultas simples y subir a `high` solo cuando la tarea lo exige, optimizando el tiempo de respuesta.
- Procesamiento de texto en francés: el benchmark incluye preguntas en francés con corrección verificada, por lo que es adecuado para tareas de redacción o corrección en ese idioma, aunque no se declara un listado oficial de idiomas.
- Reproducibilidad y auditoría de cuantizaciones: al haberse construido con la herramienta oficial y publicarse la receta, sirve como caso de referencia para equipos que quieran replicar el proceso de cuantización mixta sobre otros modelos.

## Benchmarks y rendimiento

Los datos provienen del benchmark interno del autor (40 preguntas con respuesta verificable, temperatura 0, una ejecución por pregunta, máximo 2.000 tokens, `llama-cli` del fork de OVHcloud, CPU Intel i7-9750H con 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`). El propio autor advierte que son indicaciones, no estadísticas.

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Métricas adicionales declaradas por el autor:

| Metrica | Ciselor 3.7G v4 | Referencia |
|---|---|---|
| Tamano | 3,72 GB | 38 % menor que Q5_K_M oficial (5,99 GB); 35 % menor que un Q4_K_M de terceros (5,69 GB) |
| Fidelidad top-1 vs bf16 | 88,8 % | Q4_K_M de terceros 85,2 %; receta compacta oficial 85,2 % |
| Velocidad de generacion | 23,26 ± 0,06 tokens/s | Q5_K_M oficial 22,34 ± 0,14 tokens/s (+4 %) |
| Procesamiento de prompt | igual | igual que Q5_K_M |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser una cuantización de 3,72 GB, cabe en GPUs con 4 GB o más de VRAM; con offload parcial puede ejecutarse en GPUs de 2-3 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) puede alojar el modelo completo; en A100/H100 la ganancia vendrá del throughput, no de la capacidad.
- CPU: funciona en CPU pura; el benchmark del autor se ejecutó en un Intel i7-9750H de 6 hilos a 23,3 tokens/s, lo que lo hace viable en portátiles.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más.
- Opciones de despliegue: exclusivamente el fork de OVHcloud (`github.com/OVHai-LLM/llama.cpp`) con `llama-cli` o `llama-bench`; LM Studio y Ollama solo a través del Ciselor Adapter. Los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- Latencia y throughput: 23,3 tokens/s en CPU de 6 hilos; el tiempo para 40 preguntas fue de 18 minutos con la plantilla v4, frente a 23 minutos con Q5_K_M y 53 minutos con bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano GGUF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciselor 3.7G (esta ficha) | 6,78 B | no disponible | 3,72 GB | Apache 2.0 | HF; requiere fork de OVHcloud o adaptador |
| OVHcloud Olala Q5_K_M v4 | 6,78 B | no disponible | 5,99 GB | Apache 2.0 | HF; requiere fork de OVHcloud |
| OVHcloud Olala bf16 | 6,78 B | no disponible | 13,59 GB | Apache 2.0 | HF; requiere fork de OVHcloud |
| Q4_K_M de terceros | 6,78 B | no disponible | 5,69 GB | Apache 2.0 | HF; fidelidad top-1 85,2 % |

La comparación con modelos de otros fabricantes (por ejemplo, Llama 3.1 8B o Qwen2.5 7B) no está disponible en la información proporcionada, y no sería homogénea porque la arquitectura `olala` no es compatible con el ecosistema estándar de llama.cpp.

## Limitaciones y advertencias

- Compatibilidad restringida: el modelo no carga en llama.cpp estándar, LM Studio ni Ollama sin el fork de OVHcloud o el Ciselor Adapter; los botones de descarga automática de Hugging Face no funcionan.
- Bucles de repetición con decodificación greedy: el propio autor documenta que el modelo se repite hasta el límite de 2.000 tokens a temperatura 0, y que esto ocurre también con el bf16 original, por lo que es un comportamiento del modelo y no de la cuantización.
- Pérdida de fidelidad: un 11,2 % de tokens top-1 difieren respecto al bf16; errores documentados como "je irai" en lugar de "j'irai" en francés.
- El parámetro `reasoning_effort: none` provoca bucles según las pruebas del autor; debe evitarse.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado más allá de la categoría "refusing to invent" del benchmark interno; no hay datos de evaluaciones de alucinación a escala.
- Idiomas: no se declara un listado oficial; la evidencia de francés es anecdótica (preguntas del benchmark), no una evaluación multilingüe sistemática.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no está afiliado a OVHcloud y no ofrece garantías sobre los pesos derivados.
- Los benchmarks son de una sola ejecución por pregunta y con 40 preguntas: no son estadísticamente representativos.
- Fecha de creación del repositorio (2026-11-23) y actualización (2026-12-05): verificar que la información sobre compatibilidad siga vigente, ya que el ecosistema puede haber añadido soporte para la arquitectura `olala`.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Variante Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Ciselor Adapter para LM Studio y Ollama: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga directa del adaptador (zip): https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHcloud (requerido): https://github.com/OVHai-LLM/llama.cpp
