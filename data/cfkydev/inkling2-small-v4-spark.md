# cfkydev/inkling2-small-v4-spark

## Resumen

Inkling-2-Small v4 Spark es un despliegue empaquetado del modelo base Inkling-2-Small, desarrollado originalmente por Thinking Machines y redistribuido por el usuario cfkydev. El repositorio no contiene un modelo nuevo entrenado desde cero, sino un artefacto de servicio completo: un motor de inferencia nativo en CUDA/RoCE, fuentes de compilación, tokenizador, unidades de systemd, arneses de benchmark y un empaquetador en dos etapas para un modelo de 594B parámetros. El objetivo es permitir la restauración reproducible de un par de servidores sobre dos sistemas NVIDIA DGX Spark (GB10) conectados por RoCE.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de despliegue multi-nodo de un modelo de gran tamaño (MoE, según los tags) sobre hardware de escritorio de NVIDIA, algo poco habitual. Por otro lado, expone una metodología de certificación poco frecuente en el ecosistema: huellas SHA-256 de pesos y binarios, informes de soak testing y verificación de límites de decodificación especulativa.

El tamaño del repositorio (238,8 GB) y el de cada shard (119.403.474.144 bytes, es decir, unos 119 GB por rango) confirman que se trata de pesos en formato binario propietario, no safetensors ni GGUF. La licencia es "other", lo que obliga a revisar el fichero NOTICE.md antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), según tags del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | 594B (según la model card: "the 594B model") |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (límite de petición configurado en las unidades de servicio) |
| Tipos de cuantizacion | no disponible (pesos en binario propietario `ink2_v4_rank*.bin`) |
| Idiomas soportados | no disponible |
| Licencia | other (ver NOTICE.md) |
| Formato de pesos | binario propietario por rango (`ink2_v4_rank0.bin`, `ink2_v4_rank1.bin`), tokenizer.json y chat_template.jinja en JSON/Jinja |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de la etiqueta "moe". No se especifican número de capas, dimensión oculta, número de expertos, mecanismo de atención ni estrategia de enrutamiento. Tampoco se detallan los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo fases de RLHF o DPO. El modelo base es thinkingmachines/Inkling-2-Small, y esta release es un fine-tune o empaquetado de servicio sobre él.

Lo que sí está documentado es la capa de inferencia. El motor nativo implementa decodificación especulativa con verificación forzada en fronteras de salida, manteniendo alineados los tokens emitidos, el estado KV y la gramática JSON. Incluye dos modos de decodificación: "target-only" (sin drafters) y "copy drafting" (con drafter de copia), además de un modo MTP (multi-token prediction) nativo que en la configuración de arranque se desactiva. La comunicación entre rangos usa RoCE sobre las interfaces `rocep1s0f0` y `roceP2p1s0f0`, con un nodo head en 192.168.100.11 y un worker en 192.168.100.10. El binario de servicio tiene SHA-256 `eec399703aabc9376613de5d236f58d28a760d7c42008c6858a944691991c660` en ambos rangos.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens por petición.
- Generación de código: 157/164 en HumanEval en el soak target-only.
- Razonamiento matemático: 99/100 en GSM8K en el mismo soak.
- Tool calling / function calling: 199 llamadas de herramienta en 50 conversaciones de SWE-bench Lite superaron las comprobaciones de JSON y campos requeridos.
- Razonamiento agéntico multi-paso: el CLI Pi 1.5.0 reparó un fixture de Python con dos tests y ejecutó las pruebas a través de sus propias herramientas.
- Modo de razonamiento con presupuesto de tokens ("thinking budget"), usado en la prueba de Pi con 204 tokens.
- Salida estructurada JSON: 20/20 casos JSON superados.
- Recuperación de sesiones compactadas: un cliente reabrió una sesión compactada, recuperó un marcador presente solo en el resumen y reutilizó 1.587 tokens de entrada.
- Manejo de contexto largo: ambas "needles" de contexto largo superadas.
- Cancelación y recuperación ante desconexiones intencionadas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de generación de código en producción: el modelo obtiene 157/164 en HumanEval y pasa las comprobaciones de tool calling en SWE-bench Lite, por lo que puede integrarse como backend de un asistente de código con llamadas a herramientas verificadas por JSON Schema.
- Reparación automática de tests y CI: el CLI Pi 1.5.0 reparó un fixture de Python con dos tests y los ejecutó mediante sus propias herramientas; este patrón encaja en pipelines de CI/CD que necesiten un agente capaz de leer, editar y ejecutar código.
- Agentes de larga duración con contexto extenso: la ventana de 262.144 tokens y la recuperación de sesiones compactadas permiten mantener conversaciones agénticas con historial amplio sin perder marcadores clave del resumen.
- Asistencia matemática y razonamiento estructurado: con 99/100 en GSM8K, es adecuado para tutores automáticos o validadores de problemas con solución verificable.
- Despliegue on-premise en clústeres pequeños: el par de DGX Spark con RoCE y systemd permite servir el modelo en infraestructura propia sin depender de la nube, con restauración reproducible vía SHA fijado.
- Evaluación y certificación de motores de inferencia: los arneses de benchmark incluidos (HumanEval, GSM8K, MT-Bench, SWE-bench Lite, pruebas de frontera especulativa) sirven como base para validar cambios en el motor antes de desplegarlos.
- Backend de chat multi-turno con salida JSON: los 80/80 conversaciones de MT-Bench con comprobaciones estructurales y los 20/20 casos JSON lo hacen apto para APIs que exijan formato estricto.

## Benchmarks y rendimiento

| Benchmark | Target-only | Copy drafting |
|---|---|---|
| HumanEval | 157/164 | 155/164 |
| GSM8K | 99/100 | 98/100 |
| MT-Bench (conversaciones con checks estructurales) | 79/80 | 80/80 |
| SWE-bench Lite (tool calls válidas) | 199/199 en 50 conversaciones | 199/199 en 50 conversaciones |
| Casos JSON | 20/20 | 20/20 |
| Needles de contexto largo | 2/2 | 2/2 |

Datos de soak: 647 peticiones en 4.593,9 s con target-only (cero errores HTTP) y 647 peticiones en 4.793,8 s con copy drafting (cero errores HTTP). Throughput medido en cuatro turnos de Pi: 35,68 tokens/s de salida con target-only y 34,71 tokens/s con copy drafting. En un turno de tool use con presupuesto de razonamiento de 204 tokens, target-only terminó en 289 tokens con llamadas `read` y `bash`, mientras que copy drafting terminó en 342 tokens con prosa y sin llamada a herramienta.

## Requisitos de hardware

- Dos sistemas NVIDIA DGX Spark con GPU GB10, uno como head y otro como worker.
- Runtime CUDA 13, cuBLAS y libibverbs.
- Interfaces RoCE configuradas: `rocep1s0f0` y `roceP2p1s0f0`.
- Almacenamiento: ~119 GB por shard, es decir, ~238 GB de pesos totales más el espacio del motor y tokenizador.
- Red: head en 192.168.100.11 y worker en 192.168.100.10, con SSH no interactivo configurado para la cuenta de servicio.
- Cuatro slots de servicio con límite de 262.144 tokens por petición.
- No cabe en una GPU de consumo convencional: requiere el par de GB10 y el sharding por rangos.
- Despliegue mediante unidades systemd (`inkling2-rank0.service` e `inkling2-rank1.service`), no mediante vLLM, llama.cpp, Ollama ni TGI.
- Endpoint HTTP en `http://127.0.0.1:8888` con `/health` y `/v1/models`; configuración en caliente vía `POST /v1/config`.
- Throughput observado: ~35 tokens/s de salida por turno en las pruebas de Pi.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| Inkling-2-Small v4 Spark (este) | 594B (MoE) | 262.144 | other | binario propietario | dos DGX Spark, motor nativo CUDA/RoCE |
| thinkingmachines/Inkling-2-Small (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 500B+ MoE abiertas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La licencia "other" exige revisar NOTICE.md y los términos del modelo base antes de cualquier uso comercial; no se garantiza permiso de redistribución ni de servicio.
- El formato de pesos es binario propietario y solo funciona con el motor incluido; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El despliegue requiere dos hosts GB10 con RoCE y una configuración de red y SSH muy específica; no es portable a otros clústeres sin adaptación.
- El soak original de MT-Bench con target-only marcó una subcadena repetida en una fila no identificada; una repetición de las filas 41–60 pasó sin flags, pero el caso original no quedó resuelto.
- El modo copy drafting produjo prosa en lugar de llamada a herramienta en el turno de tool use medido, lo que puede degradar flujos agénticos si se activa sin validación.
- El límite de razonamiento de un token mostró un comportamiento de frontera (seis tokens contados y seis emitidos, reutilización del prefijo de 124 tokens) que conviene probar en cada actualización del motor.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en noviembre de 2026; no hay evidencia de uso en producción por terceros.
- El modelo base es un fine-tune de thinkingmachines/Inkling-2-Small; los benchmarks reportados corresponden al empaquetado de servicio, no a una evaluación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cfkydev/inkling2-small-v4-spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Huellas de pesos: quant/WEIGHTS.sha256 (referenciado en la model card, dentro del repositorio)
- Licencias y atribución de código fuente: NOTICE.md (referenciado en la model card, dentro del repositorio)
- Regresión y controles de frontera especulativa: engine/bench/spec-boundary/README.md (dentro del repositorio)
- Informe de soak target-only: certification/2026-11-30-target-only.json (dentro del repositorio)
- Recibo de Pi target-only: certification/2026-11-30-target-only-pi.json (dentro del repositorio)
- Informe de soak con binario exacto: certification/2026-11-30.json (dentro del repositorio)
