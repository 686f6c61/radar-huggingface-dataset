# loom-fun-staging/Qwen-Qwen4-35B-A3B-loom

## Resumen

Qwen4-35B-A3B-loom es un paquete de despliegue para AMD Loom (formato `.loom`) generado a partir del checkpoint GGUF sin modificar `ggml-org/Qwen4-35B-A3B-GGUF`, en su cuantizacion Q4_K_M. Lo publica la organizacion `loom-fun-staging` mediante el flujo de trabajo loom-skills, y su objetivo no es entrenar un modelo nuevo, sino empaquetar los programas Loom y una tarjeta `model.json` que permiten ejecutar Qwen4-35B-A3B sobre GPUs AMD concretas: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B), con una ventana de contexto nativa de 1.048.576 tokens y capacidad de entrada de imagen mediante un proyector multimodal separado (`mmproj-Qwen4-35B-A3B-BF16.gguf`). El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporte de tool calling, razonamiento con etiquetas think siempre activo y decodificacion especulativa MTP de profundidad 3 activada por defecto.

La relevancia de esta ficha es doble: documenta un modelo de la familia Qwen4 en su variante MoE eficiente y, sobre todo, describe un artefacto de despliegue especifico para hardware AMD que no depende de CUDA ni de llama.cpp en tiempo de ejecucion, sino de kernels Loom generados. La licencia es MIT y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens nativos; 131.072 tokens por peticion en el preset del paquete; hasta 32.768 tokens por peticion en Radeon AI PRO R9700 |
| Tipos de cuantizacion | Q4_K_M (GGUF) en este paquete; otras cuantizaciones del modelo base no disponibles en la informacion proporcionada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base), empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones concurrentes |
| Proyector multimodal | `mmproj-Qwen4-35B-A3B-BF16.gguf` |
| Decodificacion especulativa | MTP, profundidad 3, activada por defecto |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: reutiliza el checkpoint GGUF de Qwen4-35B-A3B, un modelo MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token a la vez que mantiene la capacidad de representacion de un modelo de mayor tamano. La ventana de contexto nativa alcanza 1.048.576 tokens, si bien el preset del paquete limita cada peticion a 131.072 tokens (y a 32.768 en la R9700 por restricciones de memoria). La multimodalidad se resuelve con un proyector separado en BF16 que traduce representaciones de imagen al espacio del modelo de lenguaje.

La innovacion tecnica del artefacto no esta en el entrenamiento, sino en la generacion de kernels: el flujo loom-skills produce programas `.loom` especificos para gfx1151 y gfx1201 a partir de la configuracion del modelo (`llm_config.json`), con un pool de memoria de tamano fijo (`--pool_backing=fixed`) y espera activa de completados de GPU (`completion_spin_ns=4294967295`). El paquete incorpora decodificacion especulativa basada en MTP con profundidad 3, activa por defecto, y una bateria de puertas de correccion (kernel_tests, golden, compare, vision, consistency, spec, agent, sampling, logits, decision) que en esta publicacion figuran como "not yet re-measured". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking siempre activo (etiquetas think); el paquete no admite ajuste de esfuerzo de razonamiento.
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- Entrada de imagen mediante partes `image_url` al estilo OpenAI, procesadas por el proyector multimodal BF16.
- Decodificacion especulativa MTP de profundidad 3 para acelerar la generacion sin alterar la salida (segun la puerta `spec` del autor).
- Servicio concurrente de hasta 4 peticiones simultaneas.
- API HTTP compatible con OpenAI en `/v1/chat/completions`, consumible con clientes estandar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio de entrada o salida: no determinado segun la model card.
- Muestreo (temperature, top_k, semilla): no determinado en la informacion del paquete.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo sostiene dialogos largos gracias a los 131.072 tokens por peticion del preset, adecuado para entornos donde los datos no deben salir del equipo.
- Automatizacion de agentes con herramientas: el soporte de tool calling y el bucle de agente validado por la puerta `agent` permiten encadenar llamadas a APIs, consultas a bases de datos y ejecucion de comandos en flujos de varios pasos.
- Analisis de documentos extensos con imagen: la combinacion de contexto largo y proyector multimodal permite procesar informes con graficos, capturas o diagramas junto al texto en una sola peticion.
- Generacion de codigo asistida en estaciones de trabajo AMD: el modelo puede integrarse en editores o pipelines locales mediante la API compatible con OpenAI, sin depender de GPUs NVIDIA.
- Despliegue en hardware de escritorio con GPU integrada: Strix Halo (gfx1151) permite ejecutar el modelo en un equipo compacto con memoria unificada, util para prototipado y demos.
- Servicio de inferencia en estaciones Radeon AI PRO R9700: con 32 GB de VRAM y contexto de hasta 32.768 tokens por peticion, encaja en entornos de desarrollo y validacion con hasta 4 peticiones concurrentes.
- Evaluacion comparativa de kernels: las puertas de correccion (`golden`, `compare`, `vision`, `logits`) permiten verificar que la implementacion Loom reproduce fielmente la referencia de llama.cpp sobre el mismo GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp para ambas GPUs "are not yet re-measured", y todas las puertas de correccion figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 35B parametros, y el preset de la R9700 (32 GB) limita el contexto a 32.768 tokens por peticion por restricciones de memoria.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se documenta soporte para otras GPU AMD, NVIDIA o Apple.
- GPU de consumo: no disponible; las dos plataformas documentadas son hardware AMD especifico, no tarjetas de consumo genericas.
- Despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-fun-staging/Qwen-Qwen4-35B-A3B-loom`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI para este paquete.
- Parametros de ejecucion recomendados por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han re-medido las mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loom (este paquete) | 35B totales / 3B activos | 1.048.576 nativo; 131.072 por peticion (32.768 en R9700) | MIT | loom-serve, Lemonade; solo AMD gfx1151 y gfx1201 | Paquete Loom con MTP depth 3 y vision |
| ggml-org/Qwen4-35B-A3B-GGUF (modelo base) | 35B totales / 3B activos | 1.048.576 | no disponible | llama.cpp y derivados | Checkpoint GGUF sin modificar del que deriva este paquete |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de la misma categoria con la que comparar parametros, rendimiento o disponibilidad mas alla del propio checkpoint base.

## Limitaciones y advertencias

- El paquete no ha re-medido ninguna de sus puertas de correccion ni sus resultados de rendimiento; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp en esta version.
- El contexto por peticion esta limitado a 131.072 tokens (32.768 en la R9700) pese a que el modelo nativo soporta 1.048.576; las cargas que requieran contextos mayores no son viables con este preset.
- Solo se documenta soporte para dos plataformas AMD concretas (gfx1151 y gfx1201); no hay garantia de funcionamiento en otras GPU.
- El razonamiento con etiquetas think esta siempre activo y no se puede desactivar ni ajustar su esfuerzo, lo que incrementa el consumo de tokens de salida.
- El muestreo y el comportamiento de audio figuran como "not determined"; no se debe asumir un comportamiento estandar en produccion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; son los inherentes al modelo base Qwen4-35B-A3B, sobre el que no se aportan datos.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas sin evaluacion propia.
- La licencia MIT del paquete no exime de verificar la licencia y condiciones del checkpoint base y del proyector multimodal.
- El identificador de la organizacion (`loom-fun-staging`) sugiere un estado de preproduccion; conviene tratar el artefacto como no estable para despliegues criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen-Qwen4-35B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
