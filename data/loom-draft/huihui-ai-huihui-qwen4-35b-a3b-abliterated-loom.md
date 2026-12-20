# loom-draft/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-loom

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-loom es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF`, en su variante de cuantización Unsloth `UD-Q4_K_XL`, dividida en dos ficheros. El paquete lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port`, sin intervención de un LLM en el proceso de generación. El modelo subyacente es un Qwen4 de 35 000 millones de parámetros totales con 3 000 millones activos (arquitectura MoE), en una versión "abliterated" que elimina los mecanismos de rechazo del modelo original.

Su relevancia es doble. Por un lado, permite ejecutar un MoE de 35B en hardware AMD Strix Halo (APU con memoria unificada) mediante el runtime Loom de ROCm/hrx-system, con un rendimiento de decodificación medido de 47-48 tok/s, entre un 9 % y un 16 % superior a llama.cpp ROCm en el mismo equipo. Por otro lado, es un artefacto en estado de borrador: el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavía no puede servirlo, y las pruebas de corrección del paquete no tienen evidencia registrada.

La ficha describe el paquete Loom y, a partir de él, las características inferidas del modelo base. Los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) tipo transformer; detalles de capas no disponibles |
| Parametros totales | 35 000 millones (35B) segun el nombre del modelo |
| Parametros activos | 3 000 millones (3B) segun el nombre del modelo |
| Longitud de contexto | 40 960 tokens por petición (preset Loom); el GGUF original puede soportar más |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, `UD-Q4_K_XL`), dos shards GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base) y paquete Loom (`.loom` + `model.json`) |
| Max tokens de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | Estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (amdgpu, ROCm) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4 con arquitectura de mezcla de expertos: 35B parámetros totales y 3B activos por token, lo que reduce el coste de cómputo por token frente a un modelo denso de tamaño equivalente. La variante "abliterated", producida por el usuario `huihui-ai`, elimina o neutraliza las direcciones de activación asociadas al rechazo, de modo que el modelo responde a peticiones que el original rechazaría. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original o en la versión abliterated.

El paquete Loom no modifica los pesos: `loom-port` genera programas `.loom` (kernels y grafo de ejecución) a partir del GGUF sin cambios, para el runtime `hrx-system` de ROCm. El paquete incluye ajustes de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria), que son los usados en las mediciones de rendimiento. El GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI.
- Razonamiento y matemáticas: presumibles por el modelo base Qwen4, pero no verificados en este paquete.
- Generación de código: presumible por el modelo base, no verificado en este paquete.
- Tool calling / function calling: estado "no determinado" en la tabla de características del paquete.
- Modo de razonamiento (thinking) y esfuerzo de razonamiento: estado "no determinado".
- Capacidades de agente y razonamiento multi-paso: no determinadas.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta.
- Entrada/salida de audio: no aplicable.
- Contexto de 40 960 tokens por petición y hasta 4 096 tokens de salida.
- Concurrencia limitada a una petición simultánea en el preset.
- Comportamiento "abliterated": sin mecanismos de rechazo del modelo original.

## Casos de uso

- Asistente conversacional local en un equipo Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que puede usarse como backend de un chat privado sin salida a la nube, con 40 960 tokens de contexto y ~48 tok/s de decodificación.
- Procesamiento de documentos largos de hasta ~32k tokens: el prefill medido se mantiene estable (~250 tok/s) entre 1k y 32k tokens, útil para resumir o extraer información de contratos, informes o expedientes en local.
- Investigación sobre modelos sin censura: la variante abliterated permite estudiar respuestas del modelo a peticiones que el original rechaza, en entornos controlados y con fines de evaluación de seguridad o de sesgos.
- Evaluación de runtimes AMD ROCm: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF, el mismo prompt y el mismo hardware, con métricas de decodificación y prefill ya publicadas.
- Prototipado de pipelines de IA generativa con API OpenAI-compatible: al exponer el mismo esquema de peticiones, se puede sustituir un endpoint en la nube por este servidor local sin cambiar el código cliente.
- Inferencia en entornos con memoria unificada y sin GPU dedicada de gran VRAM: el formato Q4_K_XL de dos shards cabe en la memoria unificada de una APU Strix Halo, lo que permite ejecutar un MoE de 35B en un equipo de escritorio.
- Pruebas de integración continua con `loom-fetch` y `loom-serve`: el flujo de descarga y arranque está documentado y automatizable, útil para validar regresiones del runtime.

## Benchmarks y rendimiento

Rendimiento del paquete Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF, en AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 48,4 | +9 % |
| Decodificacion tok/s, contexto 2k | 47,8 | +10 % |
| Decodificacion tok/s, contexto 32k | 47,4 | +16 % |
| Prefill tok/s, documento 1k | 250,6 | -75 % |
| Prefill tok/s, documento 2k | 251,8 | -76 % |
| Prefill tok/s, documento 8k | 249,5 | -78 % |
| Prefill tok/s, documento 16k | 255,1 | -77 % |
| Prefill tok/s, documento 32k | 254,9 | -76 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin ajuste fino de parámetros en ninguno de los dos motores; sin drafting en ambos (no hay cabeza MTP en el GGUF ni drafter publicado); medición del 2026-12-20 en el runner X2-LA03-S03-D05. El margen se calcula como (Loom / max(ROCm, Vulkan) - 1) × 100 %. Un margen dentro de ±3 % se considera empate. El techo roofline no se ha calculado.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (APU con memoria unificada), vía ROCm/amdgpu.
- VRAM/memoria estimada: no disponible de forma explícita; el GGUF Q4_K_XL de 35B en dos shards requiere aproximadamente 20-22 GB de memoria, más overhead del runtime, aunque esta cifra no está confirmada en la información proporcionada.
- GPU recomendadas: Strix Halo (DevLab Dispatch runner); otras GPU AMD con ROCm no verificadas.
- GPU de consumo NVIDIA (RTX 4090, etc.): no soportadas por el runtime Loom, que es específico de ROCm; el GGUF original sí podría ejecutarse con llama.cpp en esas GPU.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 con backports del commit `85a695125d` de loom-port), Lemonade (`lemonade pull`), y llama.cpp ROCm con el GGUF original como alternativa.
- Latencia y throughput medidos: 48,4 tok/s de decodificación en prompt corto, 47,4 tok/s a 32k de contexto, ~250 tok/s de prefill en documentos de 1k a 32k.
- Concurrencia: 1 petición simultánea en el preset; el rendimiento con 4 streams no se midió.
- Estado del runtime: borrador; hrx-loom 0.3.0 publicado y Lemonade no pueden servir el paquete todavía. Hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-loom | 35B totales / 3B activos | 40 960 (preset Loom) | 48,4 tok/s decod., ~250 tok/s prefill en Strix Halo | MIT | Paquete Loom en HF; runtime en borrador |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / 3B activos | no disponible | Referencia llama.cpp: ~44 tok/s decod., ~1 000 tok/s prefill (inferido de los márgenes) | MIT | GGUF en HF; ejecutable con llama.cpp |
| Qwen4-35B-A3B (original, no abliterated) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

La comparativa con modelos de otros fabricantes del mismo tamaño (por ejemplo, MoE de ~30-40B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere `loom-serve` compilado desde el commit `85a695125d` de loom-port; hrx-loom 0.3.0 publicado y Lemonade no lo sirven. No es apto para producción sin validar el runtime.
- Corrección sin evidencia: las pruebas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia". No hay garantía de que la salida coincida token a token con la referencia de llama.cpp.
- Modelo "abliterated": la eliminación de mecanismos de rechazo implica que el modelo puede generar contenido dañino, ilegal o sesgado que el original rechazaría. Requiere filtros y supervisión en cualquier despliegue.
- Riesgo de alucinación: no evaluado en este paquete; ningún benchmark de calidad está publicado.
- Tool calling, modo de razonamiento, esfuerzo de razonamiento y muestreo: estado "no determinado". No asumir su funcionamiento.
- Idiomas: no declarados; el soporte multilingüe no está verificado.
- Entrada de imagen: no soportada por Loom aunque el modelo original sí la soporta.
- Concurrencia de 1 petición y máximo de 4 096 tokens de salida en el preset: limita cargas de producción con múltiples usuarios.
- Prefill más lento que llama.cpp (entre un 75 % y un 78 % menos): el paquete es adecuado para generación interactiva, no para procesar documentos masivos en lotes.
- Licencia MIT: permite uso comercial, pero el modelo base y el paquete deben verificarse por separado; la licencia MIT no exime de responsabilidad por el contenido generado.
- Sin decodificación especulativa: no hay cabeza MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificación con drafting.
- Hardware limitado a AMD ROCm (Strix Halo); no hay soporte para NVIDIA en este runtime.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Qwen4-35B-A3B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Repositorio de Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50566059860
