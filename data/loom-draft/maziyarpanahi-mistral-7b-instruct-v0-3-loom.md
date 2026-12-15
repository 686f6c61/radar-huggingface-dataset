# loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom

## Resumen

`loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom` es un paquete de despliegue para la plataforma Loom (runtime de AMD basado en ROCm/hrx-system) que empaqueta el checkpoint GGUF `Mistral-7B-Instruct-v0.3.Q4_K_M.gguf` de MaziyarPanahi, derivado a su vez de Mistral-7B-Instruct-v0.3 de Mistral AI. No es un modelo entrenado desde cero: es una conversión de formato que genera programas `.loom` y una tarjeta `model.json` mediante la herramienta `loom-port`, sin intervención de un LLM en el proceso.

El objetivo es ejecutar Mistral-7B-Instruct-v0.3 cuantizado en Q4_K_M sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través de un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete se publica como borrador ("draft runtime"): requiere una revisión concreta de `loom-port` y no funciona con la versión publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`.

La relevancia es acotada: sirve como prueba de concepto de la cadena de herramientas Loom para llevar modelos GGUF populares a hardware AMD con aceleración ROCm. El modelo subyacente, Mistral-7B-Instruct-v0.3, es un transformer denso de 7.000 millones de parámetros con 32.768 tokens de contexto, licencia MIT y capacidades de instruct/chat, ampliamente conocido y desplegable en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-Instruct-v0.3); empaquetado como programas Loom generados desde GGUF |
| Parametros totales | 7.000 millones (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa ese checkpoint |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Mistral-7B-Instruct-v0.3.Q4_K_M.gguf`); empaquetado en `program/*.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7.000 millones de parámetros desarrollado por Mistral AI, afinado para instrucciones a partir de Mistral-7B-v0.3. La versión v0.3 amplía la ventana de contexto a 32.768 tokens y añade soporte de tokenizador v3 con vocabulario ampliado. Los detalles concretos de datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

Este paquete concreto no entrena ni modifica los pesos: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF Q4_K_M de MaziyarPanahi, compilados contra ROCm/hrx-system (`4804a0259e`). La model card indica que la generación se hizo con la herramienta sola, sin LLM en el bucle. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición. No se declaran innovaciones técnicas propias más allá del propio runtime Loom (decodificación especulativa, tool calling, razonamiento y visión figuran como "not applicable" en la tabla de características).

## Capacidades

- Generación de texto conversacional en formato instruct/chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por petición, adecuada para documentos largos y conversaciones multi-turno.
- Límite de 4.096 tokens de salida por petición (preset `max_tokens`).
- Tool calling / function calling: no aplicable según la model card del paquete.
- Razonamiento / thinking mode: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultánea.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta varios idiomas, pero la ficha del paquete no lo detalla).

## Casos de uso

- Evaluación del runtime Loom en hardware AMD: el paquete sirve para probar la cadena `loom-fetch` + `loom-serve` sobre un Strix Halo y comparar la salida con llama.cpp mediante las puertas de corrección (`golden`, `compare`, `kl`). Es el caso de uso principal declarado, dado que el paquete es un borrador.
- Chat conversacional local en un APU AMD: con 32.768 tokens de contexto y API compatible con OpenAI, se puede usar como asistente local en un Ryzen AI Max+ 395 para resúmenes de documentos largos o conversaciones multi-turno, siempre que se acepte la concurrencia de 1 petición.
- Integración en Lemonade: el paquete se puede traer con `lemonade pull loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom`, lo que facilita probarlo dentro del ecosistema Lemonade una vez que la versión de hrx-loom incluya la revisión necesaria.
- Servidor local compatible con OpenAI para prototipos: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente OpenAI-compatible a `http://127.0.0.1:8080` para pruebas de integración sin cambiar código.
- Referencia de portabilidad GGUF a Loom: desarrolladores que quieran portar otros checkpoints GGUF pueden usar este paquete como ejemplo de estructura (`model.json`, `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`).
- Validación de cuantización Q4_K_M en ROCm: útil para medir calidad y rendimiento de Q4_K_M en gfx1151 frente a llama.cpp, aunque las mediciones de rendimiento de este paquete aún no se han re-medido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El checkpoint es Q4_K_M de un modelo de 7.000 millones de parámetros; el paquete está pensado para ejecutarse en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que comparte memoria entre CPU y GPU.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado. No se mencionan otras GPUs AMD ni NVIDIA.
- Cabe en GPU de consumo: no disponible; el único hardware referenciado es el APU Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull`). La versión publicada de hrx-loom 0.3.0 y Lemonade no pueden servir este paquete todavía.
- Latencia y throughput estimados: no disponibles; las mediciones frente a llama.cpp no se han re-medido.
- Ajustes de ejecución relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usada en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom` | 7.000 M | 32.768 | MIT | Paquete Loom (`.loom` + `model.json`), borrador |
| `MaziyarPanahi/Mistral-7B-Instruct-v0.3-GGUF` | 7.000 M | 32.768 | MIT | GGUF (Q4_K_M y otras), disponible |
| Mistral-7B-Instruct-v0.3 (Mistral AI) | 7.000 M | 32.768 | Apache 2.0 (según el modelo original; no verificado en la información proporcionada) | Safetensors, disponible |

No se dispone de datos de rendimiento comparado en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `40c6eb6cf9` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Concurrencia limitada a 1 petición simultánea, lo que descarta cargas de producción con múltiples usuarios.
- Sin tool calling, sin razonamiento/thinking, sin decodificación especulativa, sin visión y sin audio: la tabla de características los marca como "not applicable".
- Muestreo (`sampling`) sin determinar en la model card.
- Todas las puertas de corrección y las mediciones de rendimiento figuran como "not yet re-measured": no hay evidencia registrada de que la salida coincida con llama.cpp en este hardware.
- Sesgos conocidos: no disponibles en la información proporcionada (heredados del modelo base Mistral-7B-Instruct-v0.3).
- Riesgo de alucinación: no disponible en la información proporcionada; es un riesgo general de los modelos de 7.000 millones de parámetros.
- Idiomas soportados: no disponibles en la información proporcionada.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del modelo base original antes de uso comercial.
- El paquete tiene 0 descargas y 0 likes, y fue creado y actualizado el 2026-12-15: es un artefacto de borrador sin validación comunitaria.
- La búsqueda web no devolvió resultados relevantes sobre este paquete (los resultados corresponden a la herramienta de grabación de vídeo Loom y a la marca de ropa Loom, sin relación con el runtime).

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom
- Checkpoint GGUF base: https://huggingface.co/MaziyarPanahi/Mistral-7B-Instruct-v0.3-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
