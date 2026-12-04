# loom-draft/ggml-org-gemma-3-4b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-4b-it-loom` es un paquete de despliegue para AMD Loom, no un modelo nuevo. Empaqueta el checkpoint GGUF sin modificar `gemma-3-4b-it-Q4_K_M.gguf` (procedente de `ggml-org/gemma-3-4b-it-GGUF`) en forma de programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` (sin intervencion de un LLM en el proceso). El objetivo es ejecutar Gemma 3 4B Instruct en GPUs AMD concretas: la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es Gemma 3 4B Instruct, un transformer denso de Google con capacidades multimodales de entrada de imagen y una ventana de contexto de 131.072 tokens segun la tarjeta. El paquete, sin embargo, expone solo texto: el soporte de imagen esta marcado como no disponible en Loom aunque el modelo original lo tenga. La relevancia de esta ficha es acotada: sirve para quien quiera servir Gemma 3 4B en hardware AMD mediante el runtime Loom con una API compatible con OpenAI, no para evaluar el modelo en si.

El repositorio tiene 0 descargas y 0 likes, tamano de 0.0 GB y las mediciones de rendimiento y las puertas de correccion estan sin re-medir en ambas GPUs objetivo. La licencia declarada del paquete es MIT; el modelo base conserva su propia licencia (Gemma), que conviene verificar por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 4B Instruct), empaquetado como programas `.loom` para runtime AMD Loom |
| Parametros totales | no disponible (el modelo base es Gemma 3 4B, ~4 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF `gemma-3-4b-it-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete); licencia del modelo base Gemma no verificada en la informacion disponible |
| Formato de pesos | GGUF de origen, convertido a programas `.loom` y `weights.loom`; incluye `tokenizer.json`, `llm_config.json` e `info.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica pesos: parte del GGUF `gemma-3-4b-it-Q4_K_M.gguf` publicado por `ggml-org` y genera, mediante `loom-port`, kernels y programas `.loom` especificos para las arquitecturas AMD gfx1151 (Strix Halo) y gfx1201 (R9700). La generacion es puramente mecanica, sin LLM en el bucle, y el resultado se sirve con `loom-serve` exponiendo un endpoint compatible con OpenAI en `/v1/chat/completions`.

Del modelo base se conoce lo que figura en la tarjeta: transformer denso de ~4B parametros con entrada de imagen en el original, contexto de 131.072 tokens y cuantizacion Q4_K_M. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO. Tampoco se describe ninguna innovacion de decodificacion: la decodificacion especulativa figura como no aplicable.

## Capacidades

- Generacion de texto conversacional via API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 131.072 tokens por peticion.
- Hasta 4 peticiones concurrentes.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling: no aplicable en este paquete.
- Razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla): sin determinar en la tarjeta.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio local de chat en Strix Halo: desplegar `loom-serve` en la APU Ryzen AI Max+ 395 y consumir el endpoint compatible con OpenAI desde una aplicacion interna, sin depender de la nube.
- Despliegue en Radeon AI PRO R9700: usar los 32 GB de VRAM de la R9700 para servir el modelo Q4_K_M con contexto largo y 4 peticiones concurrentes en un nodo de inferencia dedicado.
- Procesamiento de documentos largos: aprovechar la ventana de 131.072 tokens para resumir o extraer informacion de contratos, informes o transcripciones que no caben en modelos de contexto corto.
- Prototipado de aplicaciones sobre AMD: validar pipelines que luego se migraran a otras GPUs, usando el paquete como referencia de compatibilidad en el ecosistema Loom.
- Evaluacion de runtime: comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF mediante las puertas de correccion (golden, compare, consistency), aunque en esta version estan sin re-medir.
- Asistencia conversacional multi-turno: mantener historiales largos en un chatbot interno gracias al contexto de 131k tokens, con limite de 4.096 tokens por respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp no se han re-medido ni en Strix Halo (gfx1151) ni en Radeon AI PRO R9700 (gfx1201), y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No se dispone de cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de ~4B parametros y el paquete esta pensado para GPUs de 32 GB (R9700) y para la memoria unificada de Strix Halo.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se documenta soporte para GPUs consumer en la informacion disponible.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para descargar el paquete y `loom-serve` para servirlo. Opciones recomendadas en la tarjeta: `--device=amdgpu://?completion_spin_ns=4294967295`, `--pool_backing=fixed`, `--parameter_mode=preload`.
- Concurrencia: 4 peticiones simultaneas.
- Latencia y throughput: no disponibles (sin mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Gemma 3 4B Q4_K_M para Loom) | ~4B | 131.072 | `.loom` / GGUF | MIT (paquete) | Solo GPU AMD gfx1151 y gfx1201; sin tool calling ni vision en Loom |
| `ggml-org/gemma-3-4b-it-GGUF` (modelo base) | ~4B | 131.072 | GGUF | Gemma | Runtime generico (llama.cpp); incluye entrada de imagen |
| Gemma 3 4B Instruct original | ~4B | 131.072 | safetensors | Gemma | Referencia multimodal completa |
| Otros modelos de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El paquete no aporta mejoras de modelo: es un artefacto de despliegue para hardware AMD concreto.
- Sin evidencia de correccion: todas las puertas de la tarjeta estan sin re-medir, por lo que no hay garantia publicada de equivalencia con llama.cpp.
- Sin datos de rendimiento: no hay cifras de latencia ni throughput frente a llama.cpp en ninguna de las dos GPUs.
- Funcionalidad recortada: sin tool calling, sin thinking, sin decodificacion especulativa y sin entrada de imagen, aunque el modelo base si soporta vision.
- Muestreo no determinado: el comportamiento de temperatura, top_k y semilla figura como "?" en la tarjeta.
- Idiomas no declarados: no se especifica cobertura linguistica.
- Licencia: el paquete declara MIT, pero el modelo base Gemma tiene su propia licencia; conviene revisar los terminos de uso comercial del modelo original antes de produccion.
- Madurez: 0 descargas, 0 likes y repositorio de 0.0 GB; sin senales de uso en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican los sesgos y limitaciones propios de Gemma 3 4B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
