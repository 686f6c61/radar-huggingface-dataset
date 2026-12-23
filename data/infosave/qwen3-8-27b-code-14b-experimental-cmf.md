# infosave/Qwen3.8-27B-Code-14B-Experimental-cmf

## Resumen

Qwen3.8-27B-Code-14B-Experimental-cmf es un modelo derivado por compresión de tareas (task compression) a partir de Qwen/Qwen3.8-27B, publicado por el usuario infosave bajo el formato propietario CMF de la herramienta cortiq. El proceso recorta cada una de las 64 capas del FFN del modelo base, conservando 4224 de sus 17408 neuronas y plegando las descartadas en las supervivientes, lo que reduce el modelo de 27B a 14,36B parámetros. Posteriormente se "sana" (heal) con las respuestas del propio 27B sobre un conjunto de 483 prompts de código y razonamiento breve, y se cuantiza a 4 bits con GPTQ calibrado sobre esa misma tarea.

El resultado ocupa 7,6 GB en un único fichero `.cmf` (frente a los 14,3 GB del 27B en el mismo códec de 4 bits) y está especializado en generación de código en seis lenguajes, maquetación HTML/three.js y preguntas cortas de razonamiento y uso de herramientas en inglés y ruso. El autor lo etiqueta explícitamente como muestra experimental: la estructura del código generado se parece a la del 27B, pero la exactitud del contenido es menor, y fuera de la tarea se esperan pérdidas de calidad.

Su relevancia radica en demostrar una técnica de compresión agresiva (casi 2x de reducción de parámetros y de tamaño en disco) con un pipeline reproducible y abierto: los prompts, el dataset del profesor y los comandos de `cortiq compress` están publicados en el propio repositorio. La licencia es Apache 2.0 y el modelo base es Qwen/Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atención completa y GatedDeltaNet (híbrida), 64 capas; FFN recortado a 4224 de 17408 neuronas por capa |
| Parametros totales | 14,36B (14.4B según el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4tp (GPTQ calibrado sobre la tarea), con k/v de atención completa en q8_2f |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (cortiq, librería `cortiq`); fichero único `qwen38-27b-code-14b-q4tp.cmf` de 7,61 GB |

## Arquitectura y entrenamiento

El modelo conserva intactas la profundidad (64 capas), los bloques de atención y GatedDeltaNet, los embeddings, la cabeza de salida y la plantilla de chat del Qwen3.8-27B. La única modificación estructural es el recorte del FFN: cada capa mantiene 4224 de sus 17408 neuronas y las descartadas se pliegan en las conservadas. El proceso se ejecuta con un único comando `cortiq compress` sobre un conjunto de tareas concreto: código en seis lenguajes, maquetación HTML/three.js y preguntas breves de razonamiento y uso de herramientas en ruso e inglés.

Tras el plegado, el modelo se "sana" (heal) entrenándolo sobre las respuestas del profesor Qwen3.8-27B. El dataset del profesor contiene 966 respuestas (965 utilizables, 1,97M tokens), tokenizadas con el tokenizador del modelo base y divididas 80/10/10 por prompt. De los 483 prompts, 222 son ejercicios aider-polyglot procedentes de Exercism (licencia MIT). Finalmente se cuantiza a 4 bits con GPTQ calibrado sobre la tarea. El autor indica que el modelo se curó sobre respuestas directas, no sobre razonamiento, por lo que recomienda usar `--no-think` en la generación. Incluye un borrador de decodificación especulativa (MTP draft) reentrenado sobre este mismo modelo.

## Capacidades

- Generación de código en seis lenguajes, con estructura y estilo similares a los del Qwen3.8-27B (declaraciones de error, tipos, imports, cierre correcto de funciones).
- Maquetación HTML y escenas three.js.
- Preguntas breves de razonamiento y de uso de herramientas (tool use) en inglés y ruso.
- Generación de texto multilingüe limitada a en, ru y zh.
- Decodificación especulativa mediante borrador MTP reentrenado (profundidad 2, con 87 % de aceptación según el autor).
- Modo de pensamiento (etiquetas think) heredado de la plantilla del modelo base, aunque el autor recomienda desactivarlo con `--no-think` porque el modelo se curó sobre respuestas directas.
- Ejecución en Vulkan, Metal y CUDA mediante cortiq.

## Casos de uso

- Generación de código en producción con estructura fiable: el modelo reproduce las mismas declaraciones de error y tipos que el 27B en tareas de código (por ejemplo, un hash map en Go con direccionamiento abierto, manejo de errores y tests unitarios), lo que permite usarlo en pipelines de generación de esqueletos y tests donde la forma importa más que la exactitud literal.
- Autocompletado y asistencia en el editor sobre hardware de gama media: con 7,6 GB en disco y 63 tok/s en una RTX A5000 con CUDA, cabe en GPUs de 24 GB y en equipos con Metal o Vulkan, lo que lo hace viable como servidor local de autocompletado.
- Traducción y generación de código entre ejercicios de programación: los 222 prompts aider-polyglot de Exercism muestran que el modelo está ajustado a ejercicios de seis lenguajes, útil para generar soluciones de referencia y variantes idiomáticas.
- Maquetación web y escenas three.js: el conjunto de tareas incluye layouts HTML y three.js, por lo que puede generar plantillas de interfaz y escenas 3D básicas en un flujo de prototipado.
- Asistente de preguntas breves de razonamiento y tool use en inglés y ruso: adecuado para agentes ligeros con llamadas a herramientas en esos dos idiomas, siempre que las respuestas sean cortas.
- Despliegue en portátiles y equipos sin GPU dedicada: los binarios de cortiq para Linux, macOS y Windows con backend Vulkan y Metal permiten ejecutar el modelo en equipos con 8-12 GB de VRAM o memoria unificada.
- Reproducción de experimentos de compresión: el repositorio publica los 483 prompts y el dataset del profesor (1,97M tokens), de modo que cualquier investigador puede repetir la compresión sin llamadas a API o re-tokenizar las respuestas para otro modelo fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de calidad medidas como log-verosimilitud negativa (NLL) sobre 88 respuestas reservadas del profesor 27B, con prompts que la compresión nunca vio:

| Modelo | Fichero | Test NLL | Perplejidad |
|---|---:|---:|---:|
| Qwen3.8-27B (q8_2f) | 27,4 GB | 0,117 | 1,124 |
| Tras el plegado, sin entrenar | 14,4 GB | 0,557 | 1,745 |
| Tras el saneamiento (heal) | 14,4 GB | 0,387 | 1,473 |
| Este fichero (q4tp) | 7,6 GB | 0,396 | 1,486 |

El saneamiento elimina el 39 % de la pérdida añadida por el plegado y la cuantización a 4 bits añade 0,009 de NLL sobre el modelo saneado. En generaciones greedy desde 16 prompts reservados distintos, este fichero entra en bucle en uno y el 27B en ninguno. En 15 de 16 prompts el código es coherente y tiene la misma forma que el del 27B; en un prompt de rate limiter en Java el modelo inventa un import (`java.util.concurrent.locks.RWLock`) y repite la lista de imports. La exactitud es menor: en el ejercicio "gigasecond" de Exercism el 27B responde en 62 tokens con `return start + 1000000000;`, mientras que el 14B desarrolla la conversión en comentarios, se equivoca en la aritmética y agota el límite de tokens.

Rendimiento de velocidad (un stream, decodificación greedy, 384 tokens según el texto disponible):

| Configuración | Velocidad |
|---|---:|
| Este modelo con borrador especulativo (K=2) | 89 tok/s |
| Este modelo sin borrador especulativo | 77 tok/s |
| Qwen3.8-27B en q8_2f, misma tarjeta | 32 tok/s |
| Este modelo en RTX A5000 con CUDA | 63 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 7,61 GB en q4tp, por lo que se necesita aproximadamente 8-10 GB de VRAM o memoria unificada para cargarlo con margen para el contexto.
- GPU recomendadas: RTX A5000 (24 GB) con CUDA, donde el autor reporta 63 tok/s; cualquier GPU de 12 GB o más con soporte Vulkan o Metal.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) y en Apple Silicon con memoria unificada de 16 GB o más.
- Opciones de despliegue: cortiq 0.8.46 o superior (CLI `cortiq run`), con binarios precompilados para Linux, macOS y Windows y backends Vulkan, Metal y CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato CMF es propietario de cortiq.
- Latencia y throughput: 89 tok/s con decodificación especulativa (K=2, 87 % de aceptación del borrador) y 77 tok/s sin ella; 63 tok/s en RTX A5000 con CUDA; 32 tok/s para el 27B en q8_2f en la misma tarjeta.
- Variables de entorno relevantes: `CMF_GRAPH_SPEC_K=2` para fijar la profundidad del borrador especulativo y `CMF_GRAPH_SPEC=1` en macOS con Metal nativo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Code-14B-Experimental-cmf | 14,36B | No disponible | NLL 0,396 / ppl 1,486 en 88 respuestas reservadas; 89 tok/s con borrador | Apache 2.0 | Hugging Face, formato CMF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | NLL 0,117 / ppl 1,124; 32 tok/s en q8_2f | No disponible en la información | Hugging Face |
| Qwen3.8-27B cuantizado a 4 bits (mismo códec) | 27B | No disponible | No disponible | No disponible en la información | 14,3 GB en el mismo códec |

La comparación relevante es con su propio modelo base: el 14B ocupa la mitad de disco (7,6 GB frente a 14,3 GB en el mismo códec de 4 bits), decodifica entre 2,4 y 2,8 veces más rápido (77-89 tok/s frente a 32 tok/s), pero multiplica por 3,4 la NLL en la tarea (0,396 frente a 0,117). No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Muestra experimental: el autor advierte explícitamente de que no es un sustituto directo del 27B. La estructura del código coincide, pero la exactitud del contenido es menor.
- Fuera del conjunto de tareas (código en seis lenguajes, HTML/three.js, razonamiento breve y tool use en ruso e inglés) se esperan pérdidas de calidad no cuantificadas.
- Riesgo de alucinación demostrado: en un prompt de rate limiter en Java inventa el import `java.util.concurrent.locks.RWLock` y repite la lista de imports; en 1 de 16 prompts reservados entra en bucle.
- Errores aritméticos: en el ejercicio "gigasecond" de Exercism desarrolla la conversión en comentarios, se equivoca en el cálculo y agota el límite de tokens.
- El modelo se curó sobre respuestas directas, no sobre razonamiento; usar el modo de pensamiento (etiquetas think) puede degradar la calidad, por lo que el autor recomienda `--no-think`.
- Idiomas limitados a inglés, ruso y chino; no se declara soporte de español.
- Dependencia de la herramienta cortiq (versión 0.8.46 o superior) y del formato CMF: no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros motores de inferencia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B y los 222 prompts aider-polyglot (MIT, Exercism) imponen sus propias condiciones que deben verificarse antes de producción.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas que requieran ventanas largas sin medirla previamente.
- El borrador especulativo requiere configuración explícita (`CMF_GRAPH_SPEC_K=2`; en macOS con Metal, `CMF_GRAPH_SPEC=1`); sin ella no se activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Qwen3.8-27B-Code-14B-Experimental-cmf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio cortiq/cmf: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core en crates.io: https://crates.io/crates/cortiq-core
- Perfil del autor en Hugging Face: https://huggingface.co/infosave
- Prompts de la tarea: https://huggingface.co/infosave/Qwen3.8-27B-Code-14B-Experimental-cmf/blob/main/data/prompts.jsonl
- Dataset del profesor: https://huggingface.co/infosave/Qwen3.8-27B-Code-14B-Experimental-cmf/tree/main/data/q27-code-t27.tdata
- Respuestas del profesor en texto: https://huggingface.co/infosave/Qwen3.8-27B-Code-14B-Experimental-cmf/blob/main/data/q27-code-t27.tdata.answers.jsonl
