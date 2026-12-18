# loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen2.5-VL-7B-Instruct-UD-Q4_K_XL.gguf` publicado por Unsloth, que a su vez deriva del modelo Qwen2.5-VL-7B-Instruct de Alibaba. No es un modelo nuevo ni un fine-tune: es una conversión de formato pensada para ejecutar el modelo sobre GPUs AMD mediante el stack ROCm/hrx-system y el runtime `loom-serve` (o el servidor Lemonade).

El objetivo del paquete es ofrecer una ruta de inferencia nativa en el ecosistema Loom para hardware AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Se generó con la herramienta `loom-port` (commit `c78994a957`) sin intervención de un LLM en el bucle, a partir de los pesos cuantizados en Q4_K_XL de Unsloth.

Es relevante ahora porque demuestra la portabilidad de checkpoints GGUF populares a un runtime alternativo a llama.cpp en GPUs AMD, aunque se trata de un borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y que las mediciones de rendimiento y las puertas de corrección aún no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-language) según el modelo base; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 7B (según el nombre del checkpoint base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantización dinámica de Unsloth) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: hereda la arquitectura Qwen2.5-VL-7B-Instruct (transformer multimodal con codificador visual y proyector) y los pesos del GGUF `Qwen2.5-VL-7B-Instruct-UD-Q4_K_XL.gguf` de Unsloth, fijado en el commit `68bb8bc`. La conversión la realiza `loom-port`, que genera kernels y programas Loom a partir de `llm_config.json` y del tokenizador, empaquetados junto a `weights.loom` y verificados por hash sha256 mediante `loom-fetch`.

La innovación técnica del paquete no está en el modelo sino en el runtime: compilación de kernels para ROCm/hrx-system con backports de loom-port, gestión de memoria con `--pool_backing=fixed` (reserva fija del pool en lugar de crecimiento elástico) y espera activa de finalizaciones de GPU con `completion_spin_ns=4294967295`. No hay datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Capacidad multimodal de imagen en el modelo base, pero **no soportada por Loom** según la tabla de características del paquete (entrada de imagen marcada como no soportada).
- Tool calling: no aplicable en esta conversión.
- Razonamiento / modo thinking: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`): estado no determinado.
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia limitada a una petición simultánea.

## Casos de uso

- Evaluación de runtimes alternativos en AMD: servir el modelo con `loom-serve` sobre Strix Halo para comparar latencia y corrección frente a llama.cpp con el mismo GGUF, usando las puertas `golden`, `compare` y `kl` de loom-benchmark.
- Asistente conversacional local en un APU Ryzen AI Max+ 395: con 40.960 tokens de contexto y una sola petición concurrente, es adecuado para uso interactivo de un único usuario en un equipo de sobremesa o portátil con gráfica integrada AMD.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer información de documentos extensos sin salir del equipo, siempre que no se requiera visión.
- Integración en Lemonade: `lemonade pull loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom` permite incorporar el modelo a un servidor local con API OpenAI para prototipos de aplicaciones de chat.
- Pruebas de portabilidad GGUF a Loom: usar este paquete como referencia para validar la generación de programas `.loom` con `loom-port` sobre otros checkpoints cuantizados.
- Desarrollo de pipelines de CI para runtimes AMD: ejecutar las puertas de corrección (`kernel_tests`, `consistency`, `sampling`, `logits`) en hardware gfx1151 para detectar regresiones en hrx-loom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen sin medición registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el checkpoint es de 7B en cuantización Q4_K_XL, lo que típicamente sitúa los pesos en torno a 4-5 GB, pero el paquete no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está construido contra ROCm/hrx-system.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete Loom está orientado a `amdgpu://`.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull`).
- Advertencia de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo aún no se han repetido.
- Opciones de memoria: `--pool_backing=fixed` reserva el pool al inicio; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom | 7B | 40.960 tokens | Loom (`.loom`, GGUF Q4_K_XL de origen) | MIT | Solo texto en Loom; runtime AMD; borrador sin mediciones |
| unsloth/Qwen2.5-VL-7B-Instruct-GGUF | 7B | Según runtime GGUF | GGUF | MIT | Modelo base del paquete; soporta imagen según el modelo original |
| Qwen2.5-VL-7B-Instruct (original) | 7B | No disponible en la información | Safetensors (original) | MIT | Modelo multimodal completo con visión |

## Limitaciones y advertencias

- Estado de borrador: el paquete se generó con un commit de loom-port (`c78994a957`) cuyos backports no están en hrx-loom 0.3.0 publicado; Lemonade y hrx-loom 0.3.0 no pueden servirlo sin compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas de loom-benchmark aparecen sin medición registrada; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento en Strix Halo.
- La entrada de imagen no está soportada por Loom aunque el modelo base sí la tiene: el paquete solo sirve texto.
- Tool calling, razonamiento y decodificación especulativa no aplicables en esta conversión.
- Concurrencia de una sola petición y salida máxima de 4.096 tokens: limita escenarios de servidor multiusuario.
- Idiomas soportados no disponibles en la información proporcionada.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; aplican los del modelo base Qwen2.5-VL-7B-Instruct.
- Licencia MIT según la tarjeta, lo que permite uso comercial, pero el runtime y las herramientas asociadas (hrx-loom, loom-port) tienen sus propias condiciones no detalladas aquí.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen2.5-VL-7B-Instruct-loom
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
