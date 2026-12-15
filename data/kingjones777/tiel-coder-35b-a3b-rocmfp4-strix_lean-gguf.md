# kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF es una cuantización GGUF de 4 bits en formato ROCmFP4 del modelo Tiel-Coder-35B-A3B, un fine-tune orientado a programación agéntica construido sobre la base ornith-ai/Ornith-1.5-35B-A3B. El autor de esta ficha de cuantización es kingjones777, que la publica como su nivel por defecto ("STRIX_LEAN") para GPU integradas AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151). La cuantización se realizó a partir del GGUF UD-Q8_K_XL de peculiar-ragdoll, no de pesos BF16, por lo que acumula una pérdida adicional de precisión.

El modelo es un MoE de 35B de parámetros totales con 3B activos (según la nomenclatura A3B), lo que permite un rendimiento computacional bajo con una capacidad de representación propia de un modelo mucho mayor. El objetivo de esta build es ofrecer una alternativa de ~17,5 GiB que quepa en la memoria unificada de un Strix Halo y que supere en velocidad al Q8 del que deriva, sacrificando fidelidad numérica.

Es relevante porque demuestra el ecosistema emergente de cuantizaciones específicas para hardware AMD integrado, con tipos de tensor ROCmFP4 que requieren forks de llama.cpp (ROCmFPX) y no funcionan en el llama.cpp upstream. El contexto declarado en los comandos de ejemplo es de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (familia qwen35moe en llama.cpp) |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (según nomenclatura A3B; no se detalla en la información) |
| Longitud de contexto | 131.072 tokens (valor usado en los ejemplos) |
| Tipos de cuantizacion | ROCmFP4 (TYPE_100/TYPE_101, 4,251 bpw), Q5_K (embeddings), Q6_K (lm head), F32 (normas y sesgos); file_type 106 = Q4_0_ROCMFP4_STRIX_LEAN |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (17,46 GiB el archivo; 18,7 GB el repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE), identificado en el runtime como `qwen35moe`. Los pesos de los expertos se almacenan en ROCmFP4 (4,251 bits por peso), la atención usa una mezcla de TYPE_100 y TYPE_101, los embeddings de tokens en Q5_K y la cabeza de salida (lm head) en Q6_K, con normas y sesgos en F32. El autor justifica explícitamente no bajar el lm head a 4 bits porque cada token muestreado pasa por él y su error impacta directamente en el argmax.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. Sí se detalla el proceso de cuantización: se partió del GGUF `UD-Q8_K_XL` (35,81 GiB) de peculiar-ragdoll y se aplicó una segunda cuantización con `--allow-requantize`, lo que el propio autor advierte como más pérdida que cuantizar desde BF16/F32. Se usó un imatrix (etiqueta `imatrix` en el repo). El modelo soporta un modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`.

## Capacidades

- Generación de texto y código, con orientación a programación agéntica (`agentic-coding` en las etiquetas).
- Soporte de tool calling / function calling: el autor reporta 7/8 llamadas correctas en modo obligatorio y 7/8 en modo automático.
- Razonamiento multi-paso y modo thinking opcional (desactivado por defecto en el comando de ejemplo, activable por petición).
- Conversación multi-turno con caché de prompt (se reporta 6.962 de 6.986 tokens en caché en el segundo turno).
- Contexto largo de hasta 131.072 tokens.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistente de programación local en un Ryzen AI Max+ 395: con 17,46 GiB de huella y 58,75-73,72 tok/s de generación, el modelo cabe en la memoria unificada de 128 GB y permite trabajar con contexto de 131.072 tokens sin GPU dedicada.
- Automatización de agentes de código con tool calling: la tasa de 7/8 llamadas correctas lo hace viable para pipelines donde el modelo invoca herramientas (ejecutar tests, leer ficheros, aplicar parches) en un bucle multi-paso.
- Revisión y refactorización de código en repositorios grandes: el contexto de 131k tokens permite cargar varios ficheros o un módulo completo en una sola petición.
- Chat multi-turno con caché de prompt: la reutilización de 6.962/6.986 tokens en el segundo turno reduce el coste de conversaciones largas, útil en asistentes interactivos.
- Despliegue en entornos sin GPU discreta: al usar memoria unificada (GTT) y un motor específico para gfx1151 (Super Roc o ROCmFPX), sirve para equipos de desarrollo con APU AMD de gama alta.
- Integración en Lemonade: el autor documenta `lemonade pull` y `lemonade chat` para usar el modelo desde esa interfaz, lo que facilita pruebas rápidas por desarrolladores.
- Evaluación de cuantizaciones ROCmFP4: el repo sirve como referencia para comparar el impacto de la doble cuantización frente al Q8 original en tareas de generación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que "Quality was not benchmarked".

Sí hay métricas de rendimiento medidas en Ryzen AI Max+ 395 (128 GB, gfx1151, ROCm 7.2.4, offload completo):

| Metrica | Este build (STRIX_LEAN) | UD-Q8_K_XL origen |
|---|---|---|
| Tamano | 17,46 GiB | 35,81 GiB |
| GTT residente | 18,0 GiB | 36,9 GiB |
| Prompt processing | 1156 tok/s | 794 tok/s |
| Generacion | 58,75 tok/s | 46,5 tok/s |

Con Super Roc 0.20.0 el autor reporta además: prompt processing 1825,7 tok/s (p1k) y 1898,6 tok/s (p8k); generación 73,72 tok/s (p1k) y 67,46 tok/s (p8k); generación de código 74,0 tok/s; tiempo de carga 2 s; contexto cargado 131.072 tokens.

## Requisitos de hardware

- VRAM/memoria: 17,46 GiB de pesos; 18,0 GiB residentes en GTT medidos en Strix Halo. En GPU discreta habría que sumar KV cache para el contexto elegido (no cuantificada en la información).
- GPU objetivo: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151) con memoria unificada; el autor mide ~215 GB/s de ancho de banda efectivo.
- No cabe en GPUs consumer con VRAM discreta de 24 GB o menos si se usa el contexto completo de 131k; con contextos cortos podría caber en una RTX 4090 de 24 GB, pero los tipos ROCmFP4 no están soportados por llama.cpp upstream.
- Motores de despliegue: Super Roc (motor del autor), fork ROCmFPX de llama.cpp (commit d3ca537, compilado con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`), Lemonade. El llama.cpp upstream no funciona porque no tiene los tipos de tensor ROCmFP4.
- Latencia/throughput: 58,75 tok/s de generación y 1156 tok/s de prompt processing con ROCmFPX; 73,72 tok/s y 1825,7 tok/s con Super Roc 0.20.0 (una petición a la vez).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (STRIX_LEAN) | ~34,7B MoE (3B activos) | 131.072 | 58,75 tok/s gen, 1156 tok/s prompt (Strix Halo) | apache-2.0 | GGUF, requiere ROCmFPX/Super Roc |
| peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF (UD-Q8_K_XL) | ~34,7B MoE | 131.072 | 46,5 tok/s gen, 794 tok/s prompt (mismo equipo) | no disponible en la información | GGUF, llama.cpp estándar |
| ornith-ai/Ornith-1.5-35B-A3B (base) | ~34,7B MoE | no disponible | no disponible | no disponible | pesos base del fine-tune |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento real frente a alternativas, por lo que la comparativa se limita a tamaño, velocidad medida y requisitos de runtime.

## Limitaciones y advertencias

- Doble cuantización: se partió de un Q8_K_XL, no de BF16/F32, por lo que la pérdida de calidad es mayor que en una cuantización desde precisión completa. El autor lo advierte explícitamente.
- No hay evaluación de calidad publicada; no se puede garantizar el rendimiento en tareas de código frente al Q8 original.
- Requiere un runtime específico: llama.cpp upstream no carga los tipos ROCmFP4; es necesario el fork ROCmFPX o Super Roc.
- Hardware objetivo muy concreto (gfx1151, Ryzen AI Max+ 395); las métricas no son comparables con GPU discretas.
- Idiomas soportados no disponibles en el Hub; no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.
- Licencia apache-2.0 declarada, pero el modelo base y el fine-tune intermedio tienen licencias no detalladas en la información; conviene verificar antes de uso comercial.
- El repo tiene 552 descargas y 0 likes; es un proyecto de autor individual sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Tiel-Coder-35B-A3B-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base GGUF (fine-tune): https://huggingface.co/peculiar-ragdoll/Tiel-Coder-35B-A3B-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
