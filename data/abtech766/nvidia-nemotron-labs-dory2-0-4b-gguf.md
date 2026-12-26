# abtech766/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la conversion a formato GGUF para llama.cpp del modelo Dory2.0-4B de NVIDIA, un modelo de lenguaje de 4.116.202.816 parametros (4B) disenado para razonamiento general con un coste de inferencia ajustable. Desarrollado por NVIDIA Labs (linea Nemotron), su rasgo diferencial es una arquitectura hibrida "looped" basada en Gated Delta Product (GDP) y atencion: un bloque compartido de capas se aplica repetidamente (de 1 a 4 veces por peticion), lo que permite escalar el computo de inferencia sin incrementar el numero de parametros.

El modelo soporta hasta 256.000 tokens de contexto, esta entrenado y orientado al ingles, y se publica bajo licencia OpenMDW 1.1, que permite uso comercial y no comercial. Su relevancia actual radica en que combina una huella pequena (4B parametros, ~8,2 GB en el repositorio GGUF) con un mecanismo de "recurrencia latente elastica" que, segun la model card, le permite competir con modelos considerablemente mayores en tareas de razonamiento, matematicas y agentes.

Esta ficha corresponde al repositorio de terceros `abtech766/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF` (0 descargas, 0 likes en el momento de la consulta), que empaqueta el checkpoint BF16 de NVIDIA en GGUF para su uso con llama.cpp. El checkpoint original es `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion; bloques: 14 capas de entrada, bloque compartido de 24 capas ejecutado k veces (k=1..4), 14 capas de salida y LM head |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | No aplica (no es MoE); el bloque compartido se reaplica k veces en lugar de activar subconjuntos distintos |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (version GGUF del modelo card); el modelo original esta disponible en BF16 y NVFP4; no se detallan otros niveles de cuantizacion GGUF en la informacion disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (license: other; license_name: openmdw-1.1) |
| Formato de pesos | GGUF (este repositorio, para llama.cpp); BF16 y NVFP4 en los repositorios originales |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura hibrida que combina capas Gated Delta Product (un tipo de mecanismo de estado lineal/gateado) con atencion, organizada en un diseno "looped": un bloque de 14 capas de entrada, un bloque recurrente compartido de 24 capas que se ejecuta k veces (de 1 a 4, seleccionable por peticion), un bloque de 14 capas de salida y la cabeza de lenguaje. En cada bucle se suma de nuevo la salida `h_in` del bloque de entrada y se inyecta una condicion de bucle `c_i` que codifica la posicion del bucle y el presupuesto de bucles. El modelo fue entrenado con lo que NVIDIA denomina Elastic Latent Recurrence, descrito en el paper "One Model to Loop Them All: Elastic Latent Recurrence for Language Models" (arXiv:2610.12582).

Los datos de entrenamiento se apoyan en los conjuntos `nvidia/nemotron-pre-training-datasets` y `nvidia/nemotron-post-training-v3`, aunque la model card no publica el numero total de tokens ni la composicion detallada del dataset, ni detalla si se aplicaron tecnicas concretas de RLHF o DPO. Si se documentan innovaciones tecnicas relevantes: cache KV solo del ultimo bucle (last-loop KV caching), que mantiene la memoria de atencion al nivel de un solo bucle independientemente de k; decodificacion auto-especulativa, en la que el mismo checkpoint genera borradores con un bucle y los verifica con mas bucles sin modelo borrador separado; y un ajuste del numero de bucles por peticion para adaptar el computo al presupuesto disponible.

## Capacidades

- Generacion de texto en ingles y razonamiento general de proposito general con huella de 4B parametros.
- Razonamiento matematico y de competicion (AIME25, AIME26, IMO-AnswerBench en la evaluacion del autor).
- Razonamiento de codigo y tareas de ingenieria de software (SWE-bench Verified).
- Tareas agenticas y de herramientas, evaluadas con tau3-Banking en la model card.
- Razonamiento con "presupuesto de computo" ajustable: 1 a 4 bucles por peticion sobre el mismo checkpoint.
- Modo de razonamiento mas eficiente en tokens: segun el autor, mas bucles reducen el numero de tokens generados en tareas de razonamiento.
- Decodificacion auto-especulativa integrada.
- Cache KV de ultimo bucle para limitar el uso de memoria de atencion.
- Soporte multilingue: limitado a ingles.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Razonamiento matematico y cientifico en produccion: usar k=3 o k=4 bucles para problemas complejos y k=1 para consultas simples, ajustando el coste por peticion con un solo checkpoint desplegado.
- Agentes de banca y finanzas: el modelo se evalua en tau3-Banking y puede gestionar interacciones con tool use estructurado, con la ventaja de poder subir la precision aumentando bucles en operaciones criticas.
- Asistencia de programacion y revision de codigo: con resultados en SWE-bench Verified (hasta 65,5 con 4 bucles segun el autor), es util en tareas de parcheo y resolucion de issues en repositorios, integrandose en flujos tipo CI o agentes de codigo.
- Despliegue en GPU de consumo: al ser un GGUF de ~8,2 GB en BF16 y soportar llama.cpp, cabe en tarjetas consumer (por confirmar segun cuantizacion) para prototipado local de razonamiento.
- Servicio con presupuesto variable por cliente: la misma instancia sirve peticiones con 1 bucle (bajo coste) o 4 bucles (alta precision) segun plan contratado, gracias al ajuste de k en inferencia.
- Generacion eficiente en tokens para tareas de razonamiento: el modelo reduce tokens generados al aumentar bucles, lo que ayuda a controlar costes de salida en APIs de razonamiento.
- Cache KV reducida en servidores de alta concurrencia: el last-loop KV caching mantiene la memoria de atencion a nivel de un bucle aunque se ejecuten varios, permitiendo mas peticiones simultaneas por GPU.

## Benchmarks y rendimiento

La model card publica la siguiente informacion sobre Dory2.0-4B (los resultados detallados aparecen en una imagen/tabla incompleta en la informacion disponible):

| Benchmark | Dory2.0-4B K=1 | Dory2.0-4B K=4 | Notas |
|---|---|---|---|
| AIME25 | 74,8 | 94,6 | Datos proporcionados en la seccion Highlights |
| SWE-bench Verified | 47,1 | 65,5 | Datos proporcionados en la seccion Highlights |
| tau3-Banking, AIME26, IMO-AnswerBench, AA-LCR | No disponible en texto | No disponible en texto | El autor indica que obtiene la puntuacion mas alta en K=4 frente a los modelos comparados |

Comparacion con modelos similares (segun la model card, que menciona la tabla comparativa): Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B. Los valores numericos por modelo no estan disponibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF pesa 8,2 GB en total; la version BF16 requiere aproximadamente 8-9 GB de VRAM para pesos mas cache KV y overhead. Con cuantizaciones GGUF adicionales el consumo seria menor, pero no se detallan niveles concretos en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano, caben en GPU consumer de 12-24 GB (RTX 4090, 4080, etc.) en BF16, y es probable que quepa en GPU de 8-10 GB con cuantizacion (no confirmado).
- Opciones de despliegue: llama.cpp (libreria declarada del repositorio), y por compatibilidad con GGUF normalmente Ollama o LM Studio; no se confirma soporte de vLLM/TGI en la informacion dada.
- Memoria de atencion: con last-loop KV caching el footprint de cache KV se mantiene al nivel de k=1, reduciendo requisitos de memoria en contexto largo.
- Contexto: soporta hasta 256K tokens, lo que en la practica puede exigir cuantizaciones de cache o hardware con mucha VRAM para contexto maximo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dory2.0-4B | 4B | 256K | OpenMDW 1.1 | GGUF (terceros), BF16 y NVFP4 (NVIDIA) |
| Qwen3.5 4B | 4B (segun la model card) | No disponible | No disponible | Comparado en benchmarks del autor |
| Qwen3.5 9B | 9B | No disponible | No disponible | Comparado en benchmarks del autor |
| Gemma4 12B | 12B | No disponible | No disponible | Comparado en benchmarks del autor |
| Gemma4 26B-A4B | 26B (MoE) | No disponible | No disponible | Comparado en benchmarks del autor |
| Qwen3.6 35B-A3B | 35B (MoE) | No disponible | No disponible | Comparado en benchmarks del autor |

Los datos de rendimiento por modelo no estan disponibles en el texto extraido; la model card afirma que Dory2.0-4B con K=4 obtiene la puntuacion mas alta en tau3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR dentro de esa comparativa.

## Limitaciones y advertencias

- Solo soporta ingles oficialmente: mismas capacidades multilingues no estan documentadas; no usar para produccion en castellano u otros idiomas sin evaluacion previa.
- Riesgo de alucinacion esperable en un modelo de 4B, especialmente en razonamiento complejo; el aumento de bucles mejora la precision segun el autor, pero no elimina el riesgo.
- La licencia OpenMDW 1.1 debe verificarse para uso comercial; la model card indica que el modelo esta listo para uso comercial o no comercial, pero existen obligaciones concretas del acuerdo que deben revisarse en el enlace oficial.
- Este repositorio es de terceros (abtech766), no oficial de NVIDIA: hay que verificar integridad y fidelidad respecto al checkpoint original `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`.
- El repositorio tiene 0 descargas y 0 likes y fecha de creacion reciente; no hay evidencia de uso o validacion comunitaria.
- El contexto de 256K puede degradar la calidad en ventanas muy largas y exige gran cantidad de VRAM con cache KV completa (mitigado parcialmente por last-loop KV caching).
- Los datos de corte de los datasets de preentrenamiento y postentrenamiento aparecen como "TODO" en la model card: no se conoce la fecha de corte.
- Los benchmarks detallados y comparativas numericas completas no estan disponibles en el texto: parte de los datos estan en imagenes.
- El repositorio no detalla las cuantizaciones GGUF disponibles (por ejemplo Q4_K_M, Q8_0); solo indica BF16 en la informacion proporcionada.

## Enlaces

- Repositorio GGUF (terceros): https://huggingface.co/abtech766/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Checkpoint original BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Pagina de desarrolladores Nemotron: https://developer.nvidia.com/nemotron
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Paper: https://arxiv.org/abs/2610.12582
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia en GitHub: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Datasets de entrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets y https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
