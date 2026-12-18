# loom-draft/unsloth-gemma-4-31B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-31B-it-loom` es un paquete de despliegue para la plataforma Loom (runtime de ROCm/hrx-system) que empaqueta el checkpoint GGUF `gemma-4-31B-it-UD-Q4_K_XL.gguf` de `unsloth/gemma-4-31B-it-GGUF`. No es un modelo nuevo: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` sin intervención de un LLM en el proceso. El modelo subyacente es Gemma 4 31B en variante instruct, derivado de la familia Gemma de Google, con cuantización dinámica UD-Q4_K_XL de Unsloth.

Su relevancia es acotada y muy específica: permite ejecutar Gemma 4 31B cuantizado sobre aceleradores AMD (en concreto Strix Halo, gfx1151) mediante el stack Loom/Lemonade, ofreciendo una API compatible con OpenAI (`/v1/chat/completions`). El paquete está marcado explícitamente como *draft runtime*: requiere una revisión concreta de `loom-port` (`c78994a957`) y no funciona con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin compilar `loom-serve` desde ese commit. El repositorio ocupa 0,1 GB y tiene 99 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; el paquete Loom no detalla la arquitectura interna) |
| Parametros totales | 31B (según el nombre del checkpoint base `gemma-4-31B-it`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantización dinámica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |

Otros datos del paquete: tamaño del repositorio 0,1 GB; salida máxima 4.096 tokens (preset `max_tokens`); concurrencia de 1 petición simultánea; esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`; checkpoint fuente `unsloth/gemma-4-31B-it-GGUF` en el commit `c1ac76e`.

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento: la model card del paquete Loom se centra exclusivamente en el empaquetado y la ejecución. Se sabe que el checkpoint de partida es `gemma-4-31B-it-UD-Q4_K_XL.gguf`, una cuantización dinámica Q4_K_XL producida por Unsloth a partir de Gemma 4 31B instruct. No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas del modelo base.

Lo que sí documenta la tarjeta es la capa de ejecución: `loom-port` genera kernels y programas Loom a partir del GGUF sin modificar los pesos, y el runtime expone una API estilo OpenAI. El paquete incluye `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. La tarjeta menciona una batería de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a referencias de llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- Concurrencia limitada a 1 petición simultánea.
- Tool calling: estado "not determined" (no determinado).
- Razonamiento / modo thinking: estado "not determined".
- Razonamiento con esfuerzo configurable: no aplicable en este paquete.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Entrada/salida de audio: no soportada por Loom, aunque el modelo upstream sí la soporta.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Capacidades multilingües: no disponibles en la información del paquete.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete está diseñado para ejecutar Gemma 4 31B cuantizado en Q4_K_XL sobre APU Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve` o Lemonade, aprovechando la memoria unificada del sistema.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales, con un máximo de 4.096 tokens de respuesta.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer información o responder preguntas sobre documentos de decenas de miles de tokens en una sola petición.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Entornos de desarrollo y pruebas de runtime: al ser un paquete *draft* con instrucciones para compilar `loom-serve` desde un commit concreto, sirve para validar versiones preliminares del runtime ROCm/hrx-system antes de su publicación.
- Despliegue de un asistente de código o texto en una estación de trabajo única: con concurrencia de 1 petición y 31B en Q4, encaja en escenarios de uso individual más que en servicio multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada. Un modelo de 31B en Q4_K_XL ocupa aproximadamente entre 18 y 20 GB de pesos, pero la tarjeta no publica cifras de consumo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las referencias de la tarjeta.
- Compatibilidad con GPU de consumo: no disponible; el paquete está orientado a AMD con el runtime Loom/ROCm, no a CUDA.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/unsloth-gemma-4-31B-it-loom`) y descarga con `loom-fetch`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de ejecución recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes de repetir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-31B-it-loom` | 31B | 40.960 tokens (preset Loom) | Loom (`.loom`) desde GGUF UD-Q4_K_XL | MIT | Paquete *draft* para AMD Strix Halo; sin benchmarks publicados |
| `unsloth/gemma-4-31B-it-GGUF` | 31B | no disponible | GGUF | no disponible | Checkpoint fuente; ejecutable con llama.cpp y otros runtimes GGUF |
| Gemma 4 31B-it (modelo original) | 31B | no disponible | safetensors (presumible) | no disponible | Modelo upstream; soporta imagen y audio según la tarjeta, capacidades que Loom no cubre |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Paquete *draft runtime*: no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade sin compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como no re-medidas en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Concurrencia de 1 petición: no apto para servicio multiusuario sin cambios en el runtime.
- Capacidades sin determinar: tool calling, modo thinking y parámetros de muestreo aparecen como "not determined".
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream sí los soporta.
- Contexto efectivo limitado a 40.960 tokens por petición y salida máxima de 4.096 tokens según el preset.
- Idiomas soportados no documentados en el paquete.
- Licencia MIT declarada en el paquete; no se detalla la licencia del modelo base Gemma 4 en la información disponible, por lo que conviene verificar las condiciones de uso comercial del modelo upstream antes de producción.
- Sesgos y riesgo de alucinación: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-31B-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port requerido: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
