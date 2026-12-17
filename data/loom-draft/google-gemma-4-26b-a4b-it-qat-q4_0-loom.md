# loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom

## Resumen

`loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` de Google. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el checkpoint QAT (quantization-aware training) de Gemma 4 a un runtime propio de Loom orientado a GPUs AMD, en concreto a los iGPU Strix Halo (gfx1151) mediante ROCm/hrx-system.

El modelo subyacente es un Gemma 4 de 26 000 millones de parametros totales con arquitectura Mixture-of-Experts y 4 000 millones de parametros activos (de ahi la nomenclatura `26B-A4B`), en variante instruct (`-it`) y cuantizado a Q4_0 mediante QAT. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta 40 960 tokens de contexto por peticion y 4 096 tokens de salida maxima, con una sola peticion concurrente.

Su relevancia es acotada pero tecnica: demuestra la portabilidad de un GGUF de Google a un runtime alternativo sobre hardware AMD integrado, algo poco comun frente al ecosistema dominante de llama.cpp/Vulkan o CUDA. No obstante, la propia model card advierte de que se trata de un runtime en borrador (`Draft runtime`): las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas, y todas las mediciones de rendimiento y de correccion estan sin re-medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) del modelo base Gemma 4; empaquetado como programas Loom `.loom` |
| Parametros totales | 26B (segun nomenclatura `26B-A4B` del checkpoint base) |
| Parametros activos | 4B (segun nomenclatura `A4B` del checkpoint base) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_0 (checkpoint QAT original); el paquete Loom se distribuye sin cuantizar adicionalmente (`unquantized`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (declarada en el paquete Loom); la del modelo base no se detalla en la informacion proporcionada |
| Formato de pesos | GGUF de origen (`gemma-4-26B_q4_0-it.gguf`), empaquetado como `weights.loom` + programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB reportado en Hugging Face (posiblemente no medido o vacio) |
| Salida maxima | 4 096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Generador | loom-port `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 en su variante `26B-A4B-it-qat-q4_0`: un transformer con capas Mixture-of-Experts que activa aproximadamente 4B de sus 26B parametros por token, afinado para instrucciones (`-it`) y cuantizado con quantization-aware training a Q4_0. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion.

El paquete Loom en si no reentrena ni modifica los pesos: `loom-port` genera programas `.loom` (kernels y grafos de ejecucion) a partir del GGUF original y los empaqueta junto a un `model.json`, un `tokenizer.json`, un `llm_config.json` y un `info.json` con las mediciones. El runtime se ejecuta sobre ROCm/hrx-system con `loom-serve`, y la tarjeta recomienda dos ajustes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se mencionan innovaciones como decodificacion especulativa (marcada como "not applicable") ni atencion lineal.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40 960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4 096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; el modelo base lo soporta presumiblemente, pero el empaquetado Loom no lo confirma.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Sampling (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea; la puerta de consistencia (`consistency`) esta sin re-medir.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de runtimes alternativos sobre AMD Strix Halo: desarrolladores que quieran comparar `loom-serve` frente a llama.cpp en un Ryzen AI Max+ 395 pueden usar este paquete como banco de pruebas, aunque las mediciones de rendimiento aun no estan re-medidas.
- Prototipado de asistentes conversacionales en local sobre iGPU AMD: la API compatible con OpenAI permite sustituir un endpoint remoto por uno local sin cambiar el codigo cliente, con 40 960 tokens de contexto para conversaciones largas.
- Procesamiento de documentos de hasta 32k tokens en entornos sin GPU NVIDIA: el checkpoint QAT Q4_0 reduce el peso en memoria y el contexto de 40k permite resumir o extraer informacion de contratos, informes o articulos.
- Integracion en Lemonade como backend experimental: `lemonade pull loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom` permite desplegar el paquete desde el gestor de modelos, si bien la tarjeta advierte de que la version 0.3.0 publicada todavia no puede servirlo.
- Investigacion sobre cuantizacion QAT en MoE: el paquete permite estudiar como se comporta un Gemma 4 Q4_0 con 4B parametros activos en hardware de consumo, comparando logits y tokens codiciosos frente a la referencia de llama.cpp (puertas `golden`, `compare`, `kl`, todas pendientes).
- Desarrollo de kernels y grafos Loom: los archivos `program/*.loom` y `weights.loom` sirven como ejemplo reproducible para quienes quieran portar otros GGUF a Loom con `loom-port`.
- Benchmarking de latencia en single-request: con concurrencia 1 y salida maxima 4 096 tokens, es un escenario controlado para medir tiempo por token en gfx1151 una vez se publiquen las cifras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones para Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint Q4_0 de 26B con 4B activos requiere en torno a 14-16 GB de pesos en Q4_0 mas overhead de KV cache para 40 960 tokens, pero no se da una cifra oficial en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) via ROCm/hrx-system; es el unico hardware mencionado.
- Compatibilidad con GPU de consumo: no confirmada; el paquete esta orientado a iGPU AMD con memoria unificada.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), `loom-fetch` para descarga, y Lemonade (aunque la version 0.3.0 publicada aun no sirve estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` con Bazel).
- Latencia y throughput: no disponibles; las cifras de rendimiento frente a llama.cpp estan pendientes de re-medir.
- Concurrencia maxima: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Estado |
|---|---|---|---|---|---|
| `loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom` | 26B (4B activos, MoE) | 40 960 | MIT (paquete) | Loom `.loom` + GGUF de origen; `loom-serve` | Borrador, gates sin re-medir |
| `google/gemma-4-26B-A4B-it-qat-q4_0-gguf` | 26B (4B activos, MoE) | no disponible | no disponible en la informacion | GGUF; llama.cpp y derivados | Checkpoint upstream |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de alternativas comparables (por ejemplo, otros MoE cuantizados de tamano similar), por lo que la comparativa se limita al propio checkpoint upstream.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `c78994a957` con backports sobre ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 y Lemonade no pueden servir el paquete hasta que se publique una release con esa revision.
- Todas las puertas de correccion estan sin re-medir: no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp en tokens codiciosos, logits, tool calling, sampling ni consistencia concurrente.
- Capacidades del modelo upstream no disponibles en Loom: vision y audio estan explicitamente marcadas como no soportadas.
- Tool calling y modo thinking: estado "not determined", por lo que no deben asumirse en produccion.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Salida maxima de 4 096 tokens por respuesta: insuficiente para generaciones muy largas.
- Repo de 0.0 GB reportado: puede indicar que los archivos aun no estan subidos o que el tamano no se ha medido; conviene verificar antes de descargar.
- Licencia MIT declarada por el empaquetador, pero la licencia del modelo base Gemma 4 no se detalla en la informacion proporcionada; verificar los terminos de uso comercial de Google antes de desplegar.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Idiomas soportados: no disponibles.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; en entornos compartidos puede afectar al rendimiento de otros procesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/google-gemma-4-26B-A4B-it-qat-q4_0-loom
- Checkpoint base en Hugging Face: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
