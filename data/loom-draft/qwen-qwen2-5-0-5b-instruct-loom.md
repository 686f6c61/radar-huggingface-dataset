# loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen2.5-0.5B-Instruct-GGUF` en su variante `qwen2.5-0.5b-instruct-q4_k_m.gguf`. Lo publica el usuario `loom-draft` y se produce con la herramienta `loom-port`, un generador que traduce el grafo del modelo a programas Loom ejecutables sobre el runtime `ROCm/hrx-system`, sin intervención de un LLM en el bucle de generación.

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer denso de 0,5 mil millones de parámetros de la familia Qwen2.5 de Alibaba, ajustado para instrucciones. Este paquete no modifica pesos ni arquitectura: su interés está en el formato de ejecución, orientado a GPUs AMD (en concreto Strix Halo, gfx1151) mediante `loom-serve` y una API compatible con OpenAI. Es relevante ahora porque permite ejecutar un modelo pequeño de chat en hardware AMD con un stack alternativo a llama.cpp, aunque el propio autor lo marca como runtime en borrador.

La ficha se publica como borrador (`loom-draft`) con fecha de creación 2026-12-15, cero descargas y cero likes, y con las mediciones de rendimiento y las puertas de corrección aún sin volver a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), empaquetado como programas Loom generados por loom-port |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por petición (según la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); no se documentan otras variantes en este paquete |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`qwen2.5-0.5b-instruct-q4_k_m.gguf`) convertido a programas `.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete envuelve el checkpoint Qwen2.5-0.5B-Instruct en Q4_K_M, un transformer denso con atención por ventana deslizante y RoPE, típico de la familia Qwen2.5. La capa de despliegue es Loom: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. No hay reentrenamiento ni ajuste fino: los pesos son los del GGUF original fijado en el commit `9217f5d`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la ficha oficial de Qwen2.5-0.5B-Instruct, no incluida aquí. Tampoco se documentan innovaciones de decodificación especulativa: la tabla de características del paquete marca "speculative decoding" como no aplicable, y "reasoning / thinking" y "reasoning effort" también como no aplicables.

## Capacidades

- Generación de texto conversacional en formato chat mediante `/v1/chat/completions`.
- Contexto de hasta 32.768 tokens por petición, con salida máxima de 4.096 tokens.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento o modo thinking: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución sobre GPU AMD vía `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.

## Casos de uso

- Chat local en hardware AMD Strix Halo: el paquete se sirve con `loom-serve --device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed` y expone una API OpenAI, lo que permite sustituir un servidor llama.cpp por Loom en un mismo cliente.
- Prototipado de aplicaciones con API OpenAI: al aceptar el esquema `/v1/chat/completions`, se puede apuntar cualquier SDK compatible a `http://127.0.0.1:8080` sin reescribir el cliente.
- Evaluación de la cadena de herramientas Loom: útil para probar `loom-port`, `loom-fetch` y `loom-serve` con un modelo pequeño antes de portar checkpoints mayores.
- Pruebas de regresión de kernels: el paquete incluye puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`) pensadas para comparar la salida frente a llama.cpp sobre el mismo GGUF.
- Asistentes de texto corto con contexto largo: con 32.768 tokens de ventana y 4.096 de salida, encaja en resúmenes de documentos de hasta decenas de miles de tokens en un solo turno.
- Despliegue con Lemonade: se instala con `lemonade pull loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom`, aunque el autor advierte que la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint de origen es Q4_K_M de 0,5B, lo que en la práctica es un peso de pocos cientos de MB, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo documentada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el runtime es específico de AMD (`amdgpu://`).
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull`), con la advertencia de que la versión publicada de hrx-loom 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecución documentados: `completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; el autor indica que las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom` | 0,5B denso | 32.768 tokens | Programas `.loom` sobre `loom-serve` (AMD) | MIT | Borrador, 0 descargas, puertas sin medir |
| `Qwen/Qwen2.5-0.5B-Instruct-GGUF` (modelo base) | 0,5B denso | 32.768 tokens (según Qwen2.5) | GGUF Q4_K_M, ejecutable con llama.cpp | MIT (según el paquete) | Publicado, checkpoint de referencia |
| Qwen2.5-1.5B-Instruct | 1,5B denso | 32.768 tokens (según Qwen2.5) | GGUF / safetensors | MIT (según Qwen2.5) | No disponible en la información proporcionada |

La comparativa se limita al modelo base y a la familia Qwen2.5; no se han encontrado en la búsqueda web otros paquetes Loom comparables.

## Limitaciones y advertencias

- Runtime en borrador: el propio autor advierte que los programas se generaron contra una revisión de `ROCm/hrx-system` que no está incluida en hrx-loom 0.3.0 ni en Lemonade; hay que compilar `loom-serve` desde el commit indicado.
- Todas las puertas de corrección y las mediciones de rendimiento en Strix Halo están "not yet re-measured": no hay evidencia registrada de que la salida coincida con llama.cpp.
- Tool calling y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en producción.
- Concurrencia limitada a 1 petición simultánea, lo que descarta escenarios de servidor con carga paralela.
- Sin soporte de visión, audio, razonamiento ni decodificación especulativa en este paquete.
- Modelo de 0,5B: capacidad limitada de razonamiento y código frente a modelos de mayor tamaño; riesgo de alucinación inherente a modelos pequeños.
- Idiomas soportados no documentados en la información disponible.
- Licencia MIT declarada en el paquete y en el modelo base según la tarjeta; conviene verificar la licencia del checkpoint Qwen2.5-0.5B-Instruct-GGUF en su ficha original antes de uso comercial.
- Paquete con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-15): no hay evidencia de uso en comunidad.
- La búsqueda web devolvió resultados sobre Loom (la herramienta de grabación de vídeo) y la marca textil Loom, no relacionados con este runtime; no hay información externa adicional.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Qwen-Qwen2.5-0.5B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
