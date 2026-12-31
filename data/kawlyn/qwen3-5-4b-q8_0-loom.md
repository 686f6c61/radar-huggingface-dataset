# Kawlyn/qwen3.5-4b-q8_0-loom

## Resumen
`Kawlyn/qwen3.5-4b-q8_0-loom` es un paquete de inferencia (no un modelo entrenado desde cero) publicado por el usuario Kawlyn sobre el modelo base `unsloth/Qwen3.5-4B-GGUF`, concretamente sobre el archivo cuantizado `Qwen3.5-4B-Q8_0.gguf` (4,48 GB). El repositorio aporta presets y configuracion para el runtime AMD Loom (`hrx-loom v0.3.0`), orientados a tarjetas RDNA4 (RX 9070 XT de 16 GB y RX 9060 de 8 GB) e integrables con Lemonade Server o el binario `loom-serve`.

El modelo subyacente es Qwen3.5 4B, un transformer hibrido con capas Gated DeltaNet segun las etiquetas del repositorio, con cuantizacion Q8_0. El interes practico del paquete es de rendimiento de despliegue: el autor reporta 112,4 tok/s de decodificacion, 10,6K tok/s de prefill y 16,5 ms de TTFT en una RX 9070 XT, cifras que superan las que atribuye a `llama.cpp` ROCm `b12973` en el mismo equipo. Con 41 descargas y 0 likes, se trata de una publicacion reciente (creada el 24 de diciembre de 2026) y de nicho.

No se dispone de informacion sobre el entrenamiento, la longitud de contexto nativa del modelo base, los idiomas soportados ni benchmarks estandar de calidad (MMLU, HumanEval, etc.) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Gated DeltaNet (etiqueta `hybrid`, `gated-deltanet`) |
| Parametros totales | ~4B (modelo base Qwen3.5-4B; no se publica desglose exacto) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens en preset `chat-16gb`; 32K tokens en preset `chat-8gb` |
| Tipos de cuantizacion | Q8_0 (unico peso incluido, 4,48 GB, GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-Q8_0.gguf`), referenciado desde `unsloth/Qwen3.5-4B-GGUF` |

## Arquitectura y entrenamiento
El repositorio no entrena pesos: distribuye configuracion (presets `chat-16gb` y `chat-8gb`, parametros de memoria y slabs) para ejecutar el GGUF Q8_0 de `unsloth/Qwen3.5-4B-GGUF` fijado a la revision `e87f176479d0855a907a41277aca2f8ee7a09523` (SHA-256 `10cc391b403021dd11c614679d2fd92f611c3681d29e29651b717316965d61e1`). El modelo base pertenece a la familia Qwen3.5 y, segun las etiquetas (`hybrid`, `gated-deltanet`), combina mecanismos de atencion con capas Gated DeltaNet, una arquitectura de estado lineal habitualmente empleada para reducir coste de prefill y memoria de estado en contextos largos.

El autor no documenta datos de entrenamiento (tokens, composicion del dataset, fases de RLHF/DPO) ni innovaciones adicionales del modelo base. La aportacion tecnica destacable del paquete es el tuning de ejecucion en `loom-serve`: prefill de 1024 con `rows=4` en el preset de 16 GB y prefill de 512 con `rows=1` en el de 8 GB, mas `memory_bytes` de 15.000.000.000 y 7.500.000.000 respectivamente, `state_slab_bytes=4mib`, `weight_slab_bytes=64mib` y `workers=8`.

## Capacidades
- Generacion de texto en ingles y otros idiomas (idiomas exactos no disponibles) mediante pipeline `text-generation`.
- Razonamiento y generacion asistida de texto; el model card no detalla modos de razonamiento extendido ni etiquetas think.
- Contexto largo: 64K tokens en el preset de 16 GB y 32K en el de 8 GB.
- Inferencia con cuantizacion Q8_0 en GPUs AMD RDNA4 (gfx1201) mediante el runtime Loom.
- Integracion con Lemonade Server mediante `lemonade pull`.
- Servidor HTTP local con `loom-serve --listen=127.0.0.1:8080`.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso
- Asistente local en estacion de trabajo con GPU RDNA4: desplegar `loom-serve` con el preset `chat-16gb` para un chatbot de 64K tokens de contexto, con TTFT de ~16 ms en RX 9070 XT, apto para uso interactivo sin depender de la nube.
- Resumen y analisis de documentos largos: la ventana de 64K (o 32K en 8 GB) permite procesar informes, contratos o transcripciones completos en una sola pasada; el prefill de ~10.000 tok/s reduce el tiempo de espera inicial en entradas de 8K tokens a ~0,76 s segun las cifras medidas.
- Generacion de codigo en entornos sin acceso a API externa: con decodificacion de ~111 tok/s en el caso `code`, es viable autocompletado y generacion de funciones en un IDE local.
- Procesamiento por lotes en servidor propio: el preset `chat-16gb` con `workers=8` y throughput de prefill de ~9.000-10.000 tok/s permite indexar y clasificar corpus sobre hardware AMD de gama de consumo.
- Evaluacion rapida de GGUF en RDNA4: util como banco de pruebas para comparar runtimes (Loom frente a `llama.cpp` ROCm) antes de comprometer infraestructura de produccion.
- Despliegue en equipos con 8 GB de VRAM: el preset `chat-8gb` (32K de contexto, `rows=1`, `pf=512`) encaja en RX 9060 y cubre tareas de chat, preguntas y respuestas y resumen de documentos medianos.
- Prototipado con Lemonade Server: `lemonade pull Kawlyn/qwen3.5-4b-q8_0-loom` sirve para incorporar el modelo a aplicaciones que ya usan el cliente Lemonade sin gestionar rutas de pesos manualmente.

## Benchmarks y rendimiento
El autor publica comparativas de infraestructura (no de calidad) en RX 9070 XT frente a `llama.cpp` ROCm `b12973`:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom prefill (tok/s) | llama.cpp prefill (tok/s) |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `short` | 16,5 | 91,5 | 113,1 | 60,4 | 1458,2 | 262,2 |
| `essay` | 15,5 | 92,4 | 112,4 | 81,8 | 1995,1 | 335,6 |
| `code` | 18,3 | 87,5 | 111,5 | 85,2 | 2020,4 | 423,0 |
| `1k_pp` | 104,1 | 228,4 | 111,1 | 83,9 | 9834,8 | 4484,3 |
| `2k_dec` | 202,3 | 372,6 | 109,3 | 84,1 | 10066,0 | 5463,6 |
| `8k_pp` | 865,2 | 1251,1 | 105,1 | 80,5 | 9273,8 | 6413,4 |
| `8k_dec` | 760,4 | 1205,7 | 104,4 | 81,5 | 10570,5 | 6666,5 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K o equivalentes) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el GGUF Q8_0 ocupa 4,48 GB; el preset `chat-16gb` reserva 15.000.000.000 bytes (~14 GB) y el `chat-8gb` 7.500.000.000 bytes (~7 GB).
- GPU probadas: AMD RX 9070 XT (16 GB, gfx1201/RDNA4) y RX 9060 (8 GB).
- Cabe en GPU de gama de consumo AMD de 8 GB y 16 GB; no se documenta soporte para NVIDIA ni para GPUs AMD de arquitecturas anteriores.
- Plataforma: AMD ROCm/Loom en `amdgpu://` con `completion_spin_ns=4294967295`.
- Opciones de despliegue: `loom-serve` (paquete `hrx-loom v0.3.0`) o Lemonade Server. La comparativa con `llama.cpp` ROCm `b12973` se usa solo como referencia de rendimiento, no como opcion recomendada del paquete.
- Throughput medido en RX 9070 XT: decodificacion de 104-113 tok/s y prefill de 1.458-10.570 tok/s segun el caso.
- No hay estimaciones para CPU ni para otros aceleradores.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3.5 4B Q8_0 + Loom) | Qwen3.5 4B Q8_0 en llama.cpp ROCm b12973 | Qwen3.5 4B sin cuantizar (referencia) |
|---|---|---|---|
| Parametros | ~4B | ~4B | ~4B |
| Contexto | 64K (16 GB) / 32K (8 GB) | no disponible | no disponible |
| Decodificacion (RX 9070 XT) | 104-113 tok/s | 60-85 tok/s | no disponible |
| Prefill (RX 9070 XT) | 1.458-10.570 tok/s | 262-6.667 tok/s | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (base) | Apache 2.0 (base) |
| Disponibilidad | 41 descargas, runtime Loom especifico | Runtime `llama.cpp` ampliamente extendido | GGUF y safetensors en repositorios upstream |

No se dispone de datos de calidad frente a modelos alternativos de tamano similar (por ejemplo otros modelos de 4B) en la informacion proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos: descarga el GGUF de `unsloth/Qwen3.5-4B-GGUF` en una revision concreta; sin red o con esa revision eliminada, el paquete no funciona.
- Dependencia fuerte de un runtime de nicho (`hrx-loom v0.3.0`) y de hardware AMD RDNA4; no hay instrucciones para NVIDIA, Apple Silicon ni CPU.
- Las cifras de rendimiento proceden de un unico equipo (RX 9070 XT) y no se acompanan de desviacion estadistica ni de repeticiones documentadas.
- Licencia Apache 2.0 permite uso comercial, pero el model card no incluye avisos sobre los pesos del modelo base ni sobre la disponibilidad de idiomas.
- No hay evaluacion de sesgos, alucinacion, seguridad ni calidad multilingue; en produccion conviene medir el modelo base por separado.
- Repositorio con muy poca validacion de la comunidad (0 likes, 41 descargas) y creado apenas unos dias antes de la ultima actualizacion.
- Los parametros de memoria (`memory_bytes=15000000000`) implican ademas del GGUF el estado y los slabs del runtime; en tarjetas de 16 GB el margen para otros procesos es limitado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Kawlyn/qwen3.5-4b-q8_0-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Revision fijada del base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF/tree/e87f176479d0855a907a41277aca2f8ee7a09523
- Benchmarks interactivos: https://lemoncream.paniclab.org/
