# mhndayesh/mosv

## Resumen

MoSV v4 (Mixture of Steering Vectors) es una variante experimental del modelo Qwen3-4B-Instruct-2507 desarrollada por mhndayesh. La propuesta consiste en incorporar dentro del propio modelo una mezcla de "steering vectors" entrenados por refuerzo (RL) para tareas concretas, almacenados como capas de mezcla de expertos (MoE) que una compuerta lineal selecciona token a token. El objetivo es conseguir que un modelo base de 4.000 millones de parametros responda con un estilo y una estructura adaptados a tareas como depuracion, redaccion de correos profesionales o explicaciones didacticas, sin necesidad de prompts de sistema elaborados ni de modelos auxiliares.

El modelo conserva intacta la practica totalidad del Qwen original: solo se anaden, en las capas 9, 18 y 27, un experto compartido (el MLP original de Qwen, siempre activo), un experto cero (todo ceros, equivalente a "sin steering") y ocho pequenos expertos SwiGLU tematicos. La compuerta elige un unico experto por token. Se distribuye como un unico archivo GGUF de 8,1 GB en F16 con arquitectura `hy_v3`, cargable en compilaciones de llama.cpp que incluyan dicha arquitectura y en LM Studio.

Es un proyecto de investigacion, no un modelo listo para produccion: el propio autor advierte que solo se ha probado en hardware AMD (RX 9070 XT con Vulkan y ROCm), que NVIDIA no esta verificado y que la evaluacion se limita a 86 prompts en ingles juzgados por un unico modelo (Claude Haiku). Su relevancia actual radica en demostrar una via alternativa para especializar modelos pequenos mediante vectores de control empaquetados en la propia arquitectura, en lugar de mediante fine-tuning completo o adaptadores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con capas MoE de steering vectors en capas 9, 18 y 27; arquitectura GGUF `hy_v3` |
| Parametros totales | 4.049.079.296 |
| Parametros activos | No es MoE clasico; el MLP original actua como experto compartido y se activa un experto de steering por token |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Instruct-2507; el autor menciona un limite de 8.192 tokens en la generacion de prueba) |
| Tipos de cuantizacion | Solo se distribuye F16; el autor recomienda KV cache Q8_0 o Q4_0 (Q4_1 no tiene kernel de Flash Attention) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MoSV-Qwen3-4B-F16.gguf`, 8.104.645.440 bytes); vectores v3 como control vectors GGUF y router en `.pt` |

## Arquitectura y entrenamiento

MoSV v4 parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. La modificacion se concentra en tres capas (9, 18 y 27): junto al MLP original, que permanece como experto compartido siempre activo, se anaden un experto cero (salida nula) y ocho expertos SwiGLU tematicos de pequeno tamano (engineering, story, teaching, debugging, math solving, explanation, professional email, how-to guide). Una compuerta lineal con activacion sigmoide y seleccion top-1 con peso 1 escoge un experto por token. El resto de la red es Qwen sin cambios.

El entrenamiento de los expertos y compuertas se hizo por destilacion desde la version v3. En v3, tras las mismas capas se anaden vectores de steering entrenados por refuerzo, usando Claude Haiku como juez, con un router que selecciona el vector una vez por prompt. Los archivos v3 (vectores como control vectors de llama.cpp y la cabeza del router en PyTorch) se incluyen en el repositorio. Las versiones posteriores del proyecto (MoSV-Qwen3-4B, MoSV-Gemma-4-12B) abandonan el RL y usan entrenamiento supervisado directo sobre respuestas finales.

## Capacidades

- Generacion de texto conversacional en ingles sobre la base de Qwen3-4B-Instruct-2507.
- Steering tematico integrado para ocho dominios: ingenieria, narrativa, docencia, depuracion, resolucion de matematicas, explicacion, correo profesional y guias practicas.
- Enrutamiento por token mediante compuerta lineal; el autor reporta que entre turnos de una conversacion el 91-100% de los tokens de cada respuesta reciben el experto correcto.
- Capacidades heredadas del modelo base: razonamiento, codigo y matematicas basicas propias de Qwen3-4B-Instruct-2507.
- No incluye soporte explicito de tool calling ni de agentes multi-paso documentado en la informacion disponible.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode) documentado.
- No existe override por peticion: para obtener respuestas sin steering hay que usar el Qwen original.

## Casos de uso

- Depuracion asistida: el experto de debugging eleva la puntuacion media de 1,70 (Qwen normal) a 4,09 sobre 5 en el conjunto de prueba del autor; util para revisar trazas de error y proponer correcciones en entornos de desarrollo.
- Redaccion de correos profesionales: el experto de professional email mantiene una puntuacion de 4,03 frente a 3,22 del base, adecuado para borradores de comunicaciones formales en ingles.
- Material didactico: el experto de teaching (3,55 frente a 2,72) sirve para generar explicaciones escalonadas de conceptos tecnicos para audiencias no expertas.
- Generacion de documentacion tipo how-to: el experto de how-to guide (3,21 frente a 3,00) es util para guias paso a paso de instalacion o configuracion.
- Narracion y contenido creativo: el experto de story (3,66 frente a 2,55) permite generar relatos breves con estructura narrativa mas consistente que el modelo base.
- Explicaciones tecnicas de conceptos: el experto de explanation (3,49 frente a 2,90) resulta apropiado para glosarios y articulos divulgativos.
- Experimentacion en investigacion: al ser un proyecto abierto con pipeline de entrenamiento publicado, sirve como banco de pruebas para estudiar steering vectors y enrutamiento por token en modelos pequenos.

## Benchmarks y rendimiento

Evaluacion del autor sobre 86 prompts reservados (80 de tema mas 6 adicionales), respuestas completas, decodificacion greedy, juicio ciego de Claude Haiku con rubrica de 5 criterios por tema en escala 1-5, cada par evaluado dos veces con orden invertido.

| Tema | Qwen normal | v3 | MoSV (v4) |
|---|---|---|---|
| Debugging | 1,70 | 4,12 | 4,09 |
| Professional email | 3,22 | 4,01 | 4,03 |
| Story | 2,55 | 3,82 | 3,66 |
| Teaching | 2,72 | 3,43 | 3,55 |
| Explanation | 2,90 | 3,45 | 3,49 |
| How-to guide | 3,00 | 2,86 | 3,21 |
| Engineering | 2,48 | 2,18 | 2,41 |
| Math solving | 4,53 | 4,47 | 4,43 |
| Media de los 80 prompts de tema | 2,89 | 3,54 | 3,61 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo F16 ocupa 8,1 GB y el autor indica que cabe en una GPU de 16 GB. Con KV cache Q8_0 o Q4_0 el consumo adicional es moderado; Q4_1 no dispone de kernel de Flash Attention.
- GPU probadas: AMD RX 9070 XT con Vulkan y ROCm (runtime llama.cpp ROCm 2.80.1 de LM Studio). NVIDIA no ha sido probado y el codigo de entrenamiento podria requerir cambios.
- GPU consumer: si, en tarjetas de 16 GB o mas; no se documenta comportamiento en GPUs de 8-12 GB.
- Despliegue: llama.cpp (`llama-server`) con compilacion que incluya la arquitectura `hy_v3`, y LM Studio. No se menciona soporte en vLLM, TGI ni Ollama.
- Parametros de muestreo recomendados: temperatura 0,7, top_k 20, top_p 0,8, con el resto de samplers desactivados explicitamente (min_p 0, top-nsigma -1, xtc-probability 0, dry-multiplier 0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV v4 (este) | 4.049 M | No disponible | Qwen3-4B + steering vectors MoE | Apache 2.0 | GGUF en HF, llama.cpp y LM Studio |
| Qwen3-4B-Instruct-2507 | 4.000 M aprox. | No disponible en la informacion | Modelo denso generalista | Apache 2.0 | Multiples formatos en HF |
| MoSV-Qwen3-4B (version nueva del mismo autor) | 4.000 M aprox. | No disponible | Siete expertos con entrenamiento supervisado | Apache 2.0 | GGUF en HF |
| MoSV-Gemma-4-12B | 12.000 M aprox. | No disponible | Gemma 4 12B con expertos de depuracion, docencia y narrativa | No disponible | GGUF en HF |

La comparacion con modelos de proposito general de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto de investigacion: el autor indica explicitamente que no es apto para produccion.
- Solo ingles; no se documenta soporte multilingue.
- Los temas de engineering y math solving no mejoran respecto al modelo base (2,41 frente a 2,48 y 4,43 frente a 4,53).
- Cada tema dispone de solo 10 prompts de prueba, por lo que la significacion estadistica es limitada.
- En un mismo prompt que mezcla dos tareas, el experto de la segunda parpadea token a token.
- No hay override por peticion para desactivar el steering; hay que recurrir al Qwen original.
- No se ha evaluado la precision factual con los vectores activados, lo que aumenta el riesgo de alucinacion en datos verificables.
- Evaluacion con un unico juez (Claude Haiku), lo que introduce sesgo del evaluador.
- Hardware verificado solo en AMD; NVIDIA sin probar.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones tecnicas y la falta de validacion desaconsejan ese uso.
- Requiere compilaciones especificas de llama.cpp con la arquitectura `hy_v3`; no funciona en versiones estandar sin ese soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/mosv
- Repositorio GitHub del proyecto: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Paper v6.0.1 (archivado): https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors/blob/main/paper/archive/paper_v6_0_1.md
- Version mas reciente MoSV-Qwen3-4B: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Gemma-4-12B: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- MoSV-Qwen3-4B-Coder: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- MoSV-Qwen3-4B-v6.0.1: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-v6.0.1
- MoSV-Gemma-4-12B v6.0.1: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B-v6.0.1
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Referencia arXiv citada en los tags: arxiv:2611.26627 (no verificada en la informacion disponible)
