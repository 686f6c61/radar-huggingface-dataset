# loom-draft/ggml-org-Qwen3.5-0.8B-loom

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de ejecución para AMD Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-0.8B-Q8_0.gguf` de `ggml-org/Qwen3.5-0.8B-GGUF`, sin modificar los pesos. Lo publica el usuario `loom-draft` mediante la herramienta `loom-port`, que traduce el grafo del modelo a programas ejecutables sobre el runtime ROCm/hrx-system.

Su relevancia es de infraestructura más que de modelado: permite servir Qwen3.5-0.8B en GPUs AMD Strix Halo con un backend alternativo a llama.cpp, con medidas publicadas de decodificación y prefill. El paquete se distribuye como borrador ("draft runtime"): requiere `hrx-loom` 0.3.0 o una compilación de `loom-serve` desde el commit exacto de `loom-port`, y ni la versión publicada de hrx-loom ni Lemonade pueden servirlo todavía.

El modelo subyacente es Qwen3.5-0.8B, un transformer denso de 0,8 mil millones de parámetros en cuantización Q8_0, con 40.960 tokens de contexto por petición según la tarjeta, licencia MIT y capacidades de visión en el modelo original que Loom no expone.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5); el paquete es un port a Loom del GGUF original |
| Parámetros totales | 0,8 mil millones (según el nombre del checkpoint) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantización | Q8_0 (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q8_0) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | Estilo OpenAI `/v1/chat/completions` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: parte del GGUF `Qwen3.5-0.8B-Q8_0.gguf` de `ggml-org/Qwen3.5-0.8B-GGUF` y lo compila a programas `.loom` con `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system `cffb8e5e85` con backports del runtime. La generación se hizo "solo con el generador, sin LLM en el bucle", es decir, una traducción automática del grafo computacional a kernels para el backend Loom, no una destilación ni un ajuste.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base en la información proporcionada. Tampoco se documentan innovaciones de arquitectura propias del modelo; la innovación del paquete es de ejecución: kernels generados para AMD Strix Halo, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificación especulativa está marcada como no aplicable.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, con rendimiento medido hasta 32k tokens de documento en prefill.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling / function calling: no determinado en la tarjeta ("not determined").
- Razonamiento / modo thinking: no determinado en la tarjeta.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada o salida de audio: no aplicable.
- Multilingüismo: no disponible en la información proporcionada.
- Concurrencia: 1 petición simultánea.
- Decodificación especulativa: no aplicable (sin cabecera MTP ni drafter).

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, por lo que un cliente compatible con OpenAI puede apuntar a `127.0.0.1:8080` sin cambios de código. Es adecuado cuando ya se dispone de hardware AMD y se quiere una alternativa medida a llama.cpp ROCm.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 11.992,8 tok/s en documentos de 2k y 6.000,9 tok/s en 32k, es viable resumir o extraer información de contratos, informes o transcripciones en una máquina de escritorio con GPU integrada.
- Evaluación de backend para ingeniería de inferencia: el repositorio publica comparativas frente a llama.cpp ROCm `b1412` con la misma GGUF, el mismo runner y los mismos prompts, lo que permite reproducir la metodología y medir el margen en un entorno propio.
- Prototipado de asistentes conversacionales de baja latencia: 200,9 tok/s de decodificación en prompt corto y 197,4 tok/s con 2k de contexto permiten respuestas interactivas en un modelo de 0,8B, útil para demos y pruebas de UX antes de escalar a modelos mayores.
- Generación de texto por lotes en un solo flujo: aunque la concurrencia es de 1 petición, el throughput de decodificación sostenido (137,7 tok/s a 32k de contexto) sirve para tareas de reescritura, clasificación o etiquetado ejecutadas secuencialmente en local.
- Integración en pipelines de CI para validar kernels: las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) están definidas en la tarjeta, de modo que un equipo puede usarlas como plantilla para verificar que los programas `.loom` generados coinciden con la referencia de llama.cpp antes de desplegar.
- Base para portar otros GGUF a Loom: el flujo `loom-port` + `loom-fetch` + `loom-serve` documentado aquí es replicable para otros checkpoints, por lo que sirve como referencia de empaquetado.

## Benchmarks y rendimiento

Mediciones publicadas en la tarjeta, en AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, frente a llama.cpp ROCm `b1412` con la misma GGUF, el mismo runner y los mismos prompts. Mediana de 6 sesiones; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 200,9 | +9 % |
| Decode tok/s, contexto 2k | 197,4 | +6 % |
| Decode tok/s, contexto 32k | 137,7 | -1 % |
| Prefill tok/s, documento 1k | 11.773,2 | +48 % |
| Prefill tok/s, documento 2k | 11.992,8 | +40 % |
| Prefill tok/s, documento 8k | 10.664,2 | +26 % |
| Prefill tok/s, documento 16k | 8.761,4 | +32 % |
| Prefill tok/s, documento 32k | 6.000,9 | +12 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la tarjeta, por lo que no hay verificación publicada de equivalencia numérica frente a llama.cpp.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un checkpoint de 0,8B en Q8_0 ocupa del orden de 1 GB de pesos; el pool de memoria se reserva por adelantado con `--pool_backing=fixed`.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), dispositivo usado en las mediciones (runner X2-LA03-S04-D05, Linux, límite de 85 W).
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete está generado contra ROCm/hrx-system y no se documenta soporte para otras plataformas.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, o compilado desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/ggml-org-Qwen3.5-0.8B-loom`). No se menciona soporte de vLLM, TGI, Ollama ni llama.cpp para este paquete concreto.
- Latencia y throughput: 200,9 tok/s de decode en prompt corto y 11.992,8 tok/s de prefill en documento de 2k, con espera activa de finalizaciones de GPU y 1 petición concurrente. Con 4 flujos no hay dato publicado.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3.5-0.8B en Loom) | Qwen3.5-0.8B GGUF (llama.cpp) | Checkpoint original Qwen3.5-0.8B |
|---|---|---|---|
| Parámetros | 0,8B | 0,8B | 0,8B |
| Contexto | 40.960 tokens por petición | hasta 65.536 configurado en la comparativa (`-c 65536`) | no disponible |
| Formato | programas `.loom` + `model.json` | GGUF Q8_0 | pesos originales (no disponible) |
| Licencia | MIT | MIT (heredada) | MIT |
| Hardware | AMD Strix Halo (ROCm/hrx-system) | ROCm y Vulkan en AMD; también CPU y NVIDIA | según runtime |
| Rendimiento | +6 % a +9 % en decode, +12 % a +48 % en prefill frente a llama.cpp ROCm | referencia de comparación | no disponible |
| Madurez | borrador; requiere compilación específica | estable, ampliamente desplegado | no disponible |
| Visión | no soportada por Loom | no disponible | soportada según la tarjeta |

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `85a695125d`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos sin compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", de modo que no está verificado que la salida codiciosa coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición, lo que descarta escenarios de servidor multiusuario sin replicar instancias.
- Límite de 4.096 tokens de salida por respuesta según el preset.
- Sin decodificación especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling y modo de razonamiento sin determinar; no deben asumirse en producción.
- La entrada de imagen del modelo original no está disponible en Loom.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Sesgos y riesgo de alucinación: no hay información específica en la tarjeta; son los habituales de un modelo de 0,8B y deben evaluarse antes de uso en producción.
- Las mediciones se tomaron en runners de AMD DevLab que varían entre sesiones, con límite de 85 W y sin barrido de ajustes en ninguno de los dos motores; los márgenes de ±3 % se consideran empate.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar las condiciones del modelo base y de las dependencias del runtime (ROCm/hrx-system, loom-port).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.5-0.8B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50558928559): https://github.com/loom-fun/loom-port/actions/runs/50558928559
- `info.json` con throughput bruto y techos roofline: https://huggingface.co/loom-draft/ggml-org-Qwen3.5-0.8B-loom/blob/main/info.json
