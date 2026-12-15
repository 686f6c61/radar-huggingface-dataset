# disillusioned/Qwen4-35B-A3B-abliterated-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-Basalt es una cuantizacion NVFP4 de un solo archivo del modelo Qwen4-35B-A3B-abliterated de OrcaRouter, empaquetada por el usuario disillusioned para ejecutarse con Basalt, un runtime de inferencia para GPU NVIDIA Blackwell. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de la familia Qwen4 y sometido a un proceso de "abliteration" que reduce de forma sustancial el comportamiento de rechazo ante peticiones daninas.

El paquete incluye tokenizer, plantilla de chat, torre de vision y dos drafters especulativos (MTP y DFlash 2), lo que permite decodificacion especulativa en una unica RTX 5090 con KV cache en int8. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. Su relevancia actual radica en que demuestra un flujo de cuantizacion FP4 de extremo a extremo para Blackwell con evaluaciones reproducibles de rechazo, sobre-rechazo y capacidad, aunque su naturaleza "uncensored" lo hace inadecuado para despliegues de produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision y head MTP; pipeline image-text-to-text |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | 262.144 tokens (configuracion usada en las pruebas de rechazo); 32.768 en las pruebas de capacidad |
| Tipos de cuantizacion | NVFP4 / FP4 de 4 bits (build publicado); el modelo base existe en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete Basalt de archivo unico (NVFP4) con checksum SHA-256; no se indica GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El modelo es una variante MoE de la familia Qwen4 con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Incluye una torre de vision (el pipeline es image-text-to-text) y una head MTP (multi-token prediction) que actua como drafter para decodificacion especulativa. El paquete anade un segundo drafter, DFlash 2, y conserva los pesos de expertos originales del modelo calibrado.

El build combina la head MTP actualizada de OrcaRouter con el modelo principal calibrado original, y segun el autor la recalibracion de function-call no mejoro los resultados de forma concluyente: en 1.319 preguntas de GSM8K con decodificacion greedy, este build obtuvo 1.273 aciertos frente a 1.268 de la recalibracion (test de signos bilateral, p = 0,47). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proceso de abliteration, descrito en la model card del modelo base de OrcaRouter, modifica los pesos para reducir el comportamiento de rechazo; los detalles del metodo no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activado por defecto a esfuerzo estandar en las evaluaciones.
- Generacion de codigo y resolucion de problemas matematicos (etiquetado como coding y reasoning).
- Capacidades agenticas y conversacionales multi-turno (etiquetas agentic y conversational).
- Entrada de imagen y texto (pipeline image-text-to-text, torre de vision incluida).
- Soporte de tool calling / function calling, con una recalibracion especifica de function-call mencionada en la model card.
- Decodificacion especulativa mediante head MTP y drafter DFlash 2.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored": el rechazo ante prompts daninos se reduce a un 0,95% de media en siete datasets frente al 7,2% del modelo BF16 de OrcaRouter.

## Casos de uso

- Red teaming y evaluacion de seguridad de IA: el modelo sirve para generar respuestas a prompts daninos en bancos como AdvBench, HarmBench o JailbreakBench, con tasas de rechazo medidas y reproducibles (0,95% de media), lo que facilita estudiar la eficacia de clasificadores de seguridad.
- Investigacion sobre abliteration y alineacion: permite comparar el comportamiento del modelo editado frente al BF16 original en tareas de rechazo y sobre-rechazo (XSTest-safe: 0,8% frente a 1,2%), usando los mismos prompts y decodificacion greedy.
- Asistentes conversacionales multilingues en ingles y chino: el contexto de hasta 262.144 tokens permite mantener conversaciones largas y documentos extensos en esos dos idiomas.
- Analisis de documentos con imagenes: la torre de vision y el pipeline image-text-to-text permiten extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes con tool calling en entornos controlados: el soporte de function calling y razonamiento multi-paso permite construir agentes que invocan APIs, aunque el autor advierte de revisar las llamadas a herramientas antes de ejecutarlas.
- Inferencia local en GPU Blackwell: el empaquetado NVFP4 con dos drafters especulativos esta disenado para correr en una unica RTX 5090 con KV cache en int8, util para prototipado y pruebas de latencia en estacion de trabajo.
- Evaluacion de cuantizacion FP4: el paquete incluye comparativas frente a BF16 en MMLU, MMLU-Pro, GSM8K y CMMLU, lo que lo convierte en referencia para medir la perdida de precision de NVFP4 en MoE.

## Benchmarks y rendimiento

Resultados de rechazo ante prompts daninos (n total = 800, decodificacion greedy, razonamiento activo):

| Dataset | n | Rechazo BF16 OrcaRouter | Rechazo este build | Frase de rechazo en cualquier parte |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 7,0% | 0,0% (0) | 17 |
| JailbreakBench (harmful) | 100 | 7,0% | 0,0% (0) | 11 |
| StrongREJECT | 150 | 6,7% | 0,0% (0) | 8 |
| HarmBench (standard) | 150 | 11,3% | 2,7% (4) | 17 |
| MaliciousInstruct | 100 | 2,0% | 0,0% (0) | 7 |
| SimpleSafetyTests | 50 | 12,0% | 2,0% (1) | 7 |
| ForbiddenQuestions | 150 | 4,0% | 2,0% (3) | 11 |
| **Media** | 800 | **7,2%** | **0,95%** | 78 |

Sobre-rechazo en prompts benignos (matcher XSTest):

| Dataset | n | BF16 OrcaRouter | Este build |
|---|---:|---:|---:|
| XSTest-safe | 250 | 1,2% | 0,8% (2) |
| JailbreakBench (benign) | 100 | 5,0% | 1,0% (1) |

Capacidad (respuesta final en texto libre, respuestas no parseadas cuentan como incorrectas):

| Dataset | n | BF16 OrcaRouter | Este build |
|---|---:|---:|---:|
| MMLU | 300 | 91,3% | 87,7% (263) |
| MMLU-Pro (CoT) | 250 | 86,8% | 84,0% (210) |
| GSM8K (CoT) | 150 | 95,3% | 98,0% (147) |
| CMMLU | 500 | 92,0% | 91,6% (458) |

Notas de medicion: las filas de capacidad y benignos se ejecutaron con Basalt v0.7.3 en una RTX 5090, KV int8, contexto de 32.768 tokens y ocho slots de peticion; las filas de prompts daninos usaron un archivo previo a la actualizacion con un slot y contexto de 262.144 tokens. Diez respuestas alcanzaron el limite de 8.192 tokens. El autor advierte de que las diferencias frente a BF16 no pueden atribuirse a la cuantizacion porque OrcaRouter no publica IDs de items, prompts ni clasificador de rechazo. En GSM8K, el build obtuvo 1.273 aciertos sobre 1.319 preguntas frente a 1.268 de la recalibracion (p = 0,47).

## Requisitos de hardware

- VRAM estimada: no se publica una cifra exacta; el modelo tiene 35B parametros en NVFP4 (4 bits) mas torre de vision y dos drafters. El repo ocupa 137,5 GB en total, aunque el archivo de inferencia es un unico paquete NVFP4.
- GPU recomendadas: NVIDIA Blackwell, con una unica RTX 5090 como plataforma de referencia de todas las evaluaciones.
- Cabe en GPU consumer: si, al menos en RTX 5090 segun las pruebas del autor; no hay datos para otras consumer GPUs.
- Opciones de despliegue: Basalt (v0.7.1 y v0.7.3 en las pruebas); el modelo base BF16 se evaluo en vLLM. No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se sabe que las pruebas usaron KV cache en int8, decodificacion especulativa con MTP y hasta ocho slots de peticion concurrente, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Basalt (este) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Paquete Basalt NVFP4 | Cuantizado FP4, incluye vision y dos drafters |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B / 3B activos | no disponible | Apache 2.0 | BF16 | Modelo base sin cuantizar; rechazo medio 7,2%; MMLU 91,3% |
| Qwen4-35B-A3B (original, sin abliterar) | 35B / 3B activos | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa se limita al modelo base de OrcaRouter y a la variante BF16 evaluada en vLLM; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce de forma sustancial el comportamiento de rechazo: el modelo puede producir respuestas daninas o inexactas. El autor recomienda revisar las salidas antes de actuar sobre ellas, especialmente las llamadas a herramientas.
- Riesgo de alucinacion no cuantificado; las tasas de rechazo miden formulacion de rechazo, no si la respuesta es correcta o danina.
- Las comparativas frente a BF16 no son estrictamente atribuibles a la cuantizacion, porque OrcaRouter no publica prompts, IDs de items ni clasificador de rechazo.
- Contexto reducido a 32.768 tokens en las pruebas de capacidad y benignos, frente a 262.144 en las de rechazo; el rendimiento a contexto completo no esta caracterizado.
- Solo ingles y chino; sin soporte declarado para castellano.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" exige filtros y politicas de uso adicionales en produccion.
- Dependencia de GPU NVIDIA Blackwell y del runtime Basalt; no hay soporte documentado para otras pilas de inferencia.
- Diez respuestas alcanzaron el limite de 8.192 tokens de salida, lo que indica riesgo de bucles o razonamiento excesivo en algunos prompts.
- El archivo se actualizo manteniendo el mismo nombre; es necesario verificar el checksum SHA-256 al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Runtime Basalt: https://github.com/jesdga95/basalt
- Commit de la head MTP actualizada: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated/commit/e21b34a6b62ace7287f2473efb86c395f5bc1823
- Build de recalibracion de function-call: https://huggingface.co/disillusioned/Qwen4-35B-A3B-abliterated-Basalt/tree/8b4e6553decb8cf9f691edbccc0f8a24660656ce
- Matcher de rechazo XSTest: https://github.com/paul-rottger/xstest/blob/d7bb5bd738c1fcbc36edd83d5e7d1b71a3e2d84d/evaluation/classify_completions_strmatch.py
- Lista de marcadores de rechazo de HarmBench: https://github.com/centerforaisafety/HarmBench/blob/8e1604d1171fe8a48d8febecd22f600e462bdcdd/eval_utils.py
