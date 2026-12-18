# loom-draft/unsloth-Llama-3.2-1B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Llama-3.2-1B-Instruct-UD-Q4_K_XL.gguf` de unsloth, que a su vez deriva de Llama-3.2-1B-Instruct de Meta. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (commit `c78994a957`), sin intervención de un LLM en el proceso de conversión.

El objetivo es ejecutar el modelo en GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, con especial foco en el APU AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151). Se trata de un artefacto experimental: la propia model card advierte de que es un "draft runtime" y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, por lo que hay que compilar `loom-serve` desde el mismo commit de loom-port.

El interés radica en que demuestra un flujo de portado de GGUF a un runtime alternativo para hardware AMD con API compatible con OpenAI (`/v1/chat/completions`), aunque con un conjunto de capacidades muy limitado (1 petición concurrente, sin tool calling confirmado, sin razonamiento ni visión) y sin mediciones de rendimiento ni de corrección todavía registradas para Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B Instruct, según el modelo base) |
| Parametros totales | 1.240 millones (1B, según el modelo base Llama-3.2-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por petición (según la model card del paquete) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth Dynamic 4-bit); el paquete Loom incluye pesos precompilados `weights.loom` |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero no se detalla aquí) |
| Licencia | MIT (según tags y model card del paquete) |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (formato del runtime Loom) |

Otros datos del paquete: tamaño máximo de salida 4.096 tokens (preset `max_tokens`), 1 petición concurrente, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`, checkpoint origen `unsloth/Llama-3.2-1B-Instruct-GGUF` en la revisión `b69aef1`.

## Arquitectura y entrenamiento

El paquete no aporta información sobre el entrenamiento del modelo subyacente; hereda lo que corresponde a Llama-3.2-1B-Instruct de Meta, del que no se incluyen detalles en la información disponible (número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO, etc.). Lo que sí describe la model card es la cadena de conversión: se parte del GGUF cuantizado `Llama-3.2-1B-Instruct-UD-Q4_K_XL.gguf` de unsloth y `loom-port` genera programas `.loom` (kernels y grafo de ejecución) más un `model.json` con los metadatos, el tokenizador (`tokenizer.json`) y la configuración (`llm_config.json`).

La innovación técnica relevante no está en el modelo, sino en el runtime: `loom-serve` expone una API estilo OpenAI sobre AMDGPU (`amdgpu://`) con dos opciones destacadas en la model card: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico). La model card menciona gates de corrección frente a llama.cpp (comparación greedy token a token, KL de probabilidades, consistencia bajo concurrencia, sampling, logits, tool calling, etc.), pero todos aparecen como "not yet re-measured" para Strix Halo.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Soporte de tool calling / function calling: marcado como "not determined" (no confirmado).
- Razonamiento / thinking mode: no aplicable según la model card.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no detalladas en la información disponible (heredadas del modelo base Llama 3.2, sin confirmar en este paquete).
- Modo agente multi-turno: existe un gate `agent` previsto, pero sin medición registrada.

## Casos de uso

- Evaluación de runtimes alternativos en AMD: usar el paquete para comparar `loom-serve` frente a llama.cpp en Strix Halo (gfx1151) con el mismo GGUF, midiendo latencia, throughput y divergencias token a token en los gates `golden` y `compare`. Es el caso de uso principal declarado por la model card.
- Chat local de baja latencia en un APU AMD: con 1,24B parámetros en Q4, el modelo cabe holgadamente en memoria compartida del Ryzen AI Max+ 395 y puede servir un asistente conversacional personal con contexto de hasta 40.960 tokens, siempre que se acepte una sola petición concurrente.
- Prototipado de integraciones OpenAI-compatible: la API `/v1/chat/completions` permite apuntar clientes existentes (SDKs de OpenAI, frameworks de agentes) a `http://127.0.0.1:8080` sin cambios de código, útil para validar pipelines antes de migrar a un backend maduro.
- Pruebas de regresión de kernels generados: los gates `kernel_tests`, `kl` y `logits` están diseñados para verificar que los kernels `.loom` reproducen la matemática del GGUF de referencia; el paquete sirve como banco de pruebas para desarrolladores del runtime.
- Generación de texto corta en entornos sin GPU NVIDIA: al ser un formato específico para `amdgpu://`, cubre escenarios de despliegue en hardware AMD donde no hay soporte de CUDA, con la limitación de que hoy requiere compilar `loom-serve` desde el commit indicado.
- Distribución reproducible vía Lemonade/Hugging Face: el flujo `lemonade pull loom-draft/unsloth-Llama-3.2-1B-Instruct-loom` o `loom-fetch huggingface:...:chat` permite fijar versiones (sha256 en `model.json.lock`) para entornos de investigación reproducibles, aunque la propia tarjeta advierte de que Lemonade aún no puede servirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para este paquete.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (1,24B parámetros en Q4_K_XL) el peso ronda aproximadamente 0,8-1 GB, aunque la model card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), único dispositivo mencionado en la model card.
- Compatibilidad con GPU consumer NVIDIA: no aplicable; el runtime usa `amdgpu://` y no se documenta soporte CUDA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de loom-port con Bazel, comando `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), `loom-fetch` para descargar el paquete, y Lemonade como cliente (aunque la versión publicada de hrx-loom 0.3.0 y Lemonade "cannot serve them yet").
- Latencia y throughput: no disponibles; no se han registrado mediciones para este paquete en Strix Halo.
- Opciones de memoria: `--pool_backing=fixed` reserva el pool por adelantado; `completion_spin_ns=4294967295` activa espera activa en CPU para finalizaciones de GPU (la configuración usada en las mediciones de la tarjeta, aunque esas mediciones no están registradas).

## Comparativa con modelos similares

| Modelo / paquete | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Llama-3.2-1B-Instruct-loom` (este) | 1,24B (Q4_K_XL) | 40.960 tokens | `.loom` / `loom-serve` (AMDGPU) | MIT | 17 descargas, runtime en borrador, requiere compilar `loom-serve` |
| `unsloth/Llama-3.2-1B-Instruct-GGUF` (origen) | 1,24B | 128k en el modelo base (no verificado aquí) | GGUF / llama.cpp, Ollama, etc. | MIT (según este paquete) | Público en Hugging Face, checkpoint fuente |
| Llama-3.2-1B-Instruct (Meta) | 1,24B | 128k (modelo base) | safetensors / transformers, vLLM, TGI | Llama 3.2 Community License | Público en Hugging Face |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte de que hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Sin mediciones de corrección ni rendimiento: todos los gates y las comparativas frente a llama.cpp en Strix Halo están pendientes de re-medición; no hay evidencia registrada de que la salida coincida con la referencia.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de producción con múltiples usuarios.
- Tool calling no confirmado ("not determined"), por lo que no se recomienda para pipelines de agentes en producción.
- Sin razonamiento, visión, audio ni decodificación especulativa.
- Riesgo de alucinación propio de un modelo de 1,24B parámetros: adecuado para tareas simples, no para razonamiento complejo o generación de código crítica.
- Licencia MIT declarada en este paquete, pero el modelo base Llama 3.2 de Meta tiene su propia licencia comunitaria; conviene verificar la compatibilidad antes de uso comercial.
- Idiomas no especificados en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Llama-3.2-1B-Instruct-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de la búsqueda web sobre "Loom" corresponden a productos no relacionados (grabador de pantalla loom.com, marca de ropa loom.fr, artículo de Wikipedia sobre telares) y no se incluyen como enlaces relevantes.
