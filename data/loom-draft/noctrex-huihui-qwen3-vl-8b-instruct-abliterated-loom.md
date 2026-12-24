# loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom

## Resumen

`loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom` es un paquete de pesos en formato Loom (`.loom`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-GGUF` (cuantización Q4_K_M). Su propósito no es entrenar un modelo nuevo, sino portar una variante "abliterated" del modelo multimodal Qwen3-VL-8B-Instruct de 8.000 millones de parámetros para que pueda ejecutarse en hardware AMD, en particular en la APU Strix Halo (gfx1151), mediante el runtime ROCm/hrx-system.

El repo pertenece al usuario `loom-draft`, tiene licencia MIT y 0 descargas en el momento de la consulta. El propio autor lo etiqueta como "draft runtime": los programas generados corresponden al commit `85a695125d` de loom-port, compilado contra ROCm/hrx-system `cffb8e5e85`, y las versiones públicas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos.

La relevancia actual es acotada pero específica: ofrece un flujo reproducible para ejecutar un modelo de visión-lenguaje de 8B en aceleradores AMD integrados, con API compatible con OpenAI (`/v1/chat/completions`) y un contexto declarado de 40.960 tokens. No obstante, la imagen no está soportada en Loom para este paquete y las mediciones de rendimiento y corrección en Strix Halo están marcadas como "not yet re-measured", por lo que debe considerarse un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (derivada de Qwen3-VL-8B-Instruct); detalles internos no disponibles |
| Parametros totales | ~8.000 millones (según el nombre del modelo base); cifra exacta no disponible |
| Parametros activos | no disponible (el modelo base no indica si es MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom no documenta otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`) generados a partir de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `REPORT.md` |

## Arquitectura y entrenamiento

El modelo de partida es Qwen3-VL-8B-Instruct, un transformer de 8.000 millones de parámetros con capacidades de visión-lenguaje. La variante concreta es una versión "abliterated" producida por `noctrex` a partir del modelo original de `huihui-ai`, técnica que suele consistir en eliminar o "abstraer" las direcciones de rechazo en los pesos para reducir las negativas a responder. No hay información en la model card sobre el dataset de entrenamiento, el número de tokens, el proceso de alineación (RLHF/DPO) ni innovaciones de arquitectura específicas del modelo base.

El paquete Loom en sí no entrena: `loom-port` (commit `85a695125d`, sin bucle de LLM) genera programas `.loom` y un `model.json` a partir del GGUF sin modificar. El runtime objetivo es ROCm/hrx-system `cffb8e5e85`, con soporte para `completion_spin_ns` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se documenta decodificación especulativa, ni modos de razonamiento, ni uso de audio en este paquete.

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición.
- Límite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia declarada de 1 petición simultánea.
- Entrada de imagen: no soportada por Loom en este paquete, aunque el modelo upstream sí la tiene.
- Tool calling / function calling: estado "not determined" (sin verificar).
- Razón de razonamiento y esfuerzo de razonamiento: no aplicable.
- Decodificación especulativa: no aplicable.
- Audio de entrada/salida: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".

## Casos de uso

- Asistente conversacional generalista en local sobre hardware AMD: el modelo puede servir chat multi-turno a través de la API `/v1/chat/completions` con contexto de 40.960 tokens, útil para prototipos en una estación de trabajo con Strix Halo.
- Investigación en alineación y "abliteration": como artefacto abierto bajo licencia MIT, permite estudiar cómo se comporta una variante sin rechazo direccional comparándola con el modelo base, aunque las métricas de corrección de Loom aún no estén re-medidas.
- Generación de texto técnico o código en entornos sin GPU NVIDIA: el empaquetado para ROCm/hrx-system habilita ejecución en APU AMD mediante `loom-serve` o Lemonade, siempre que se compile el runtime desde el commit indicado.
- Integración en pipelines locales con cliente compatible OpenAI: cualquier librería que hable con `/v1/chat/completions` (SDK de OpenAI, LangChain, clientes HTTP) puede apuntar a `127.0.0.1:8080` sin cambios de código.
- Pruebas de portabilidad de runtimes: el paquete sirve como banco de pruebas para las gates de corrección de `loom-benchmark` (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) en Strix Halo.
- Base para tareas multimodales futuras: aunque la entrada de imagen no está soportada por Loom en esta versión, el mismo checkpoint upstream puede cargarse con llama.cpp para experimentar con visión en entornos GGUF, y migrar a Loom cuando se añada soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las medidas de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las gates de corrección aparecen también como no medidas. Tampoco hay resultados de MMLU, HumanEval o GSM8K para la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el checkpoint es Q4_K_M de 8B, lo que en GGUF suele situarse en torno a 5-6 GB, pero el paquete Loom usa un pool de memoria (`--pool_backing=fixed`) cuyo tamaño no se especifica.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No hay datos para otras GPUs AMD o NVIDIA en esta documentación.
- GPU de consumo: no se confirma compatibilidad con GPU consumer NVIDIA ni otras APUs; el backend es ROCm/hrx-system, orientado a AMD.
- Opciones de despliegue: `lemonade pull loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom` (Lemonade no puede servirlo en 0.3.0), `loom-serve` con `hrx-loom[hf]==0.3.0` o compilado desde el commit `85a695125d` de loom-port con bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y `loom-fetch` para descargar el modelo.
- Latencia y throughput estimados: no disponibles; las mediciones en Strix Halo no se han re-medido. El autor recomienda `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-loom (este) | 8B | 40.960 | Loom / hrx-system (AMD) | MIT | Repo público, 0 descargas, runtime draft |
| noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-GGUF | 8B | no disponible en esta ficha | GGUF / llama.cpp | MIT (según modelo base) | Público |
| Qwen3-VL-8B-Instruct (modelo base original) | 8B | no disponible en esta ficha | safetensors/GGUF según repo | Licencia Qwen (no confirmada) | Público |
| huihui-ai/Huihui-Qwen3-VL-8B-Instruct-abliterated | 8B | no disponible en esta ficha | safetensors/GGUF | según repositorio | Público |

La comparativa cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` y hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde el commit de loom-port.
- Sin evidencia de corrección: todas las gates (`golden`, `compare`, `kl`, `vision`, `consistency`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo.
- Sin métricas de rendimiento frente a llama.cpp en el hardware objetivo.
- La entrada de imagen no está soportada por Loom en este paquete, pese a que el modelo upstream es multimodal.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling y muestreo marcados como "not determined": no conviene asumir soporte en producción.
- Variante "abliterated": elimina mecanismos de rechazo, por lo que puede generar contenido sensible que el modelo original rechazaría; se recomienda moderación propia.
- Riesgo de alucinación no cuantificado; el modelo base es de 8B y de propósito general.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Repositorio con 0 descargas y tamaño 0.0 GB (sin pesos en el repo, solo generadores); el modelo real se descarga con `loom-fetch` del checkpoint GGUF.
- Licencia MIT declarada en la model card, pero no se detallan las condiciones de la licencia del modelo Qwen3-VL original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/noctrex-Huihui-Qwen3-VL-8B-Instruct-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/noctrex/Huihui-Qwen3-VL-8B-Instruct-abliterated-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
