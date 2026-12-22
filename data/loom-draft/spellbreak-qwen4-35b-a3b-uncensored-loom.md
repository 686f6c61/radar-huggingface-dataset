# loom-draft/spellbreak-Qwen4-35B-A3B-uncensored-loom

## Resumen

`loom-draft/spellbreak-Qwen4-35B-A3B-uncensored-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `spellbreak/Qwen4-35B-A3B-uncensored-GGUF` (concretamente la cuantización `Qwen4-35B-A3B-uncensored-Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tune adicional: es un artefacto de portabilidad que traduce los pesos GGUF a kernels ejecutables sobre el runtime `hrx-loom` de ROCm, orientado a GPU AMD Strix Halo (APU con memoria unificada).

El modelo subyacente es un Qwen de la serie 4 con arquitectura Mixture-of-Experts de 35.000 millones de parámetros totales y unos 3.000 millones activos por token (de ahí el sufijo `A3B`), en una variante "uncensored" publicada por el usuario `spellbreak`. El paquete Loom añade una capa de servicio con API compatible con OpenAI (`/v1/chat/completions`), ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada pero concreta: demuestra que un GGUF de un MoE de 35B puede servirse en hardware AMD Strix Halo con un runtime alternativo a llama.cpp, con una decodificación entre un 9 % y un 14 % más rápida que el mejor backend de llama.cpp ROCm/Vulkan en las pruebas del autor, aunque con un prefill entre un 77 % y un 79 % más lento. Es un artefacto en estado de borrador (3 descargas, 0 likes, publicado el 22 de diciembre de 2026) y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun el nombre del checkpoint) |
| Parametros activos | 3B (aproximado, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base: no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `http://127.0.0.1:8080` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

El modelo subyacente, `Qwen4-35B-A3B-uncensored`, emplea una arquitectura Mixture-of-Experts: de los 35.000 millones de parametros totales solo se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El checkpoint esta cuantizado a Q4_K_M, un formato de cuantizacion de 4 bits con mezcla de precisiones por tensor, lo que reduce la huella de memoria a un rango compatible con la memoria unificada de un Strix Halo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o similar en el modelo base. La variante "uncensored" sugiere un ajuste fino para eliminar o relajar las capas de rechazo del modelo original, pero el autor no documenta el procedimiento en la model card disponible.

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` a partir del GGUF (sin LLM en el bucle, segun indica el autor) que ejecutan los kernels sobre `hrx-loom` de ROCm. El paquete usa espera activa para las finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`). El autor advierte de que el runtime esta en estado de borrador y que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con una ventana de salida maxima de 4.096 tokens.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque el autor no las documenta ni las verifica en esta ficha.
- Tool calling / function calling: estado "no determinado" segun la tabla de caracteristicas del autor.
- Modo de razonamiento / thinking: estado "no determinado". El autor no confirma si el modelo base usa etiquetas think ni si el runtime las procesa.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Multilingue: no disponible; no se documentan los idiomas soportados.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea (sin batching paralelo).
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Casos de uso

- Servicio local de chat en un equipo con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, por lo que cualquier cliente que hable el protocolo de OpenAI puede conectarse sin cambios. Es adecuado para entornos de desarrollo donde se quiere un asistente local sin GPU dedicada de NVIDIA.
- Prototipado de agentes conversacionales con contexto medio: la ventana de 40.960 tokens permite mantener conversaciones multi-turno con historial extenso, aunque la concurrencia limitada a 1 peticion restringe el uso a un unico usuario o a un flujo secuencial.
- Evaluacion comparativa de runtimes de inferencia: el paquete incluye un benchmark frente a llama.cpp ROCm con metodologia documentada (mediana de 3 sesiones, mismo GGUF, mismo runner), lo que lo convierte en un material util para quien quiera reproducir o auditar la comparativa Loom frente a llama.cpp en Strix Halo.
- Generacion de codigo asistida en local: si el modelo base Qwen4-35B-A3B mantiene las capacidades de codigo de la familia Qwen, el paquete permite usar un asistente de codigo local sobre hardware AMD, siempre que se verifique previamente el soporte de tool calling (no determinado en la ficha).
- Investigacion sobre modelos "uncensored": la variante sin censura del checkpoint permite estudiar el comportamiento de modelos con las capas de rechazo relajadas, con la advertencia de que el paquete no incluye evaluaciones de seguridad ni de sesgos.
- Integracion en pipelines de CI/CD para pruebas de regresion de inferencia: el author documenta gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) que, aunque marcados como "sin evidencia" en esta publicacion, sirven como plantilla para validar que los kernels generados producen las mismas salidas que la referencia de llama.cpp.
- Despliegue en entornos con requisitos de memoria estrictos: la cuantizacion Q4_K_M y la arquitectura MoE con 3B activos reducen la huella frente a un modelo denso de 35B, lo que facilita ejecutarlo en una APU con memoria unificada.

## Benchmarks y rendimiento

El autor publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1414` sobre AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF, el mismo runner y los mismos prompts. Los valores son la mediana de 3 sesiones; el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 45,5 | +9 % |
| Decode tok/s, contexto de 2k | 44,7 | +9 % |
| Decode tok/s, contexto de 32k | 44,4 | +14 % |
| Prefill tok/s, documento de 1k | 241,7 | -77 % |
| Prefill tok/s, documento de 2k | 242,1 | -77 % |
| Prefill tok/s, documento de 8k | 240,3 | -79 % |
| Prefill tok/s, documento de 16k | 244,5 | -78 % |
| Prefill tok/s, documento de 32k | 244,1 | -77 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia relevantes: la comparativa se midio el 22 de diciembre de 2026 en el runner X2-LA03-S01-D02; Loom se cronometro desde el cliente y llama.cpp desde su servidor; llama.cpp uso los argumentos `-ngl 99 -cram 0 -c 65536 -np 1`; no se hizo barrido de ajustes en ninguno de los dos motores; el roofline no se calculo. Los margenes dentro de ±3 % se consideran empate. Los datos brutos estan en `info.json` del repositorio y la ejecucion de referencia en la accion `50975825570` de `loom-fun/loom-port`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la ficha del autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la ficha. Con cuantizacion Q4_K_M y 35B parametros totales, la huella de pesos ronda los 18-20 GB, mas el overhead del pool de memoria fijo que reserva `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun el benchmark del autor en AMD DevLab Dispatch Strix Halo a 85 W. No se documenta soporte para NVIDIA ni para otras GPU AMD.
- Cabe en GPU de consumo: no disponible; el paquete esta disenado para el ecosistema Loom/ROCm sobre Strix Halo, no para tarjetas NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/spellbreak-Qwen4-35B-A3B-uncensored-loom`). El autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia, y que hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: decode de 44,4-45,5 tok/s y prefill de 240-245 tok/s en Strix Halo a 85 W, segun el benchmark del autor. No se reportan latencias de primer token.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput agregado en cargas multi-usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/spellbreak-Qwen4-35B-A3B-uncensored-loom` | 35B totales / 3B activos (MoE) | 40.960 tokens por peticion (preset Loom) | MIT | `.loom` + `model.json`, runtime `hrx-loom` / Loom | 3 descargas, 0 likes, estado borrador |
| `spellbreak/Qwen4-35B-A3B-uncensored-GGUF` (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible en la informacion proporcionada | GGUF (Q4_K_M entre otras) | modelo base del que deriva este paquete |
| Modelo Qwen4-35B-A3B estandar (no uncensored) | 35B totales / 3B activos (MoE) | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (otros MoE de ~35B con ~3B activos, como los de la familia Qwen o Mixtral) no se puede completar con datos verificados en la informacion proporcionada. El unico punto de comparacion medido es llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- Estado de borrador: el runtime `loom-serve` necesario no esta en ninguna release publicada de `hrx-loom` (0.3.0) ni en Lemonade; hay que compilarlo desde un commit concreto de `loom-port`. Esto invalida el uso en produccion sin trabajo previo de compilacion y validacion.
- Correctitud no verificada: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia" en la ficha del autor, por lo que no hay garantia publicada de que los kernels generados reproduzcan fielmente las salidas del modelo de referencia.
- Prefill mucho mas lento que llama.cpp: entre un 77 % y un 79 % por debajo del mejor backend de llama.cpp en documentos de 1k a 32k tokens. Esto penaliza cargas con prompts largos (RAG, analisis de documentos, resumenes extensos).
- Concurrencia limitada a 1 peticion: no apta para servidores multi-usuario sin encolar peticiones.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que no se puede acelerar la decodificacion con drafting.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream la tenga: se pierden las capacidades multimodales del modelo base.
- Tool calling y modo de razonamiento "no determinados": no hay confirmacion de que el runtime procese correctamente llamadas a herramientas ni etiquetas think, lo que bloquea su uso en agentes y pipelines que dependan de function calling.
- Modelo "uncensored": la variante sin censura relaja las capas de rechazo del modelo original. No se publican evaluaciones de seguridad, sesgos ni tasas de alucinacion. El uso en produccion con usuarios finales requiere controles propios de moderacion.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo base ni si la cuantizacion Q4_K_M degrada el rendimiento multilingue.
- Licencia MIT: permisiva para uso comercial, pero el autor no documenta las obligaciones de atribucion ni si el modelo base impone restricciones adicionales que prevalezcan sobre la licencia del paquete.
- Hardware muy especifico: el paquete esta orientado a AMD Strix Halo con ROCm; no hay evidencia de funcionamiento en NVIDIA, Apple Silicon ni CPU.
- Datos de rendimiento limitados: el benchmark se midio en un unico tipo de runner (X2-LA03-S01-D02) y los runners varian entre sesiones, segun el propio autor; no se calculo el roofline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/spellbreak-Qwen4-35B-A3B-uncensored-loom
- Modelo base (GGUF): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ejecucion de benchmark en GitHub Actions: https://github.com/loom-fun/loom-port/actions/runs/50975825570
- Ecosistema Loom (sitio de desarrollo): https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
