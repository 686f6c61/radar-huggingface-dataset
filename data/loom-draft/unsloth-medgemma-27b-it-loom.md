# loom-draft/unsloth-medgemma-27b-it-loom

## Resumen

`loom-draft/unsloth-medgemma-27b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `medgemma-27b-it-Q4_K_M.gguf` del repositorio `unsloth/medgemma-27b-it-GGUF`. No se trata de un modelo nuevo ni de un fine-tune: es una distribucion preparada para ejecutar MedGemma 27B instruct (el modelo medico multimodal de Google derivado de Gemma) sobre GPUs AMD concretas, el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la AMD Radeon AI PRO R9700 (gfx1201, 32 GB).

El paquete lo genera `loom-port` de forma automatica, sin intervencion de un LLM en el bucle, y se sirve con `loom-serve` (version `hrx-loom[hf]==0.2.0`), que expone una API compatible con OpenAI en `/v1/chat/completions`. El interes practico esta en que permite ejecutar un modelo medico de 27B en cuantizacion Q4_K_M sobre hardware AMD de consumo y workstation mediante un stack propio (ROCm/hrx-system), sin depender de llama.cpp ni de CUDA.

La relevancia es doble: por un lado valida el ecosistema Loom como via de despliegue para modelos medicos abiertos; por otro, la propia model card advierte de que las mediciones de rendimiento y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, etc.) **aun no se han vuelto a medir** para este paquete, por lo que la evidencia de calidad es, de momento, inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Gemma/MedGemma; detalles del backbone no disponibles en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint `medgemma-27b-it`) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 113.664 tokens por peticion (limite configurado en el preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`medgemma-27b-it-Q4_K_M.gguf`) empaquetado como programas `.loom` + `weights.loom` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo subyacente: la model card solo describe el proceso de generacion del paquete Loom, no el preentrenamiento ni el ajuste de MedGemma 27B. Lo que si se documenta es la arquitectura de despliegue: `loom-port` genera kernels y programas `.loom` a partir de `llm_config.json`, y `loom-serve` los ejecuta con un pool de memoria fijo (`--pool_backing=fixed`), precarga de parametros en host (`--parameter_mode=preload`) y espera activa de completaciones GPU (`completion_spin_ns=4294967295`). El tokenizador se incluye como `tokenizer.json` y los ficheros fuente quedan fijados por hash sha256 en `model.json.lock`, que `loom-fetch` verifica.

La innovacion tecnica destacable no esta en el modelo sino en el stack: generacion automatica de kernels para dos targets AMD distintos (gfx1151 y gfx1201) a partir del mismo checkpoint GGUF, con verificacion de correctitud por puertas (`golden`, `compare`, `logits`, `sampling`, `agent`, `vision`, `spec`, `consistency`, `decision`) que comparan token a token contra una referencia de llama.cpp registrada sobre el mismo GGUF. En esta version, todas esas puertas figuran como "not yet re-measured".

## Capacidades

- Generacion de texto conversacional (instruct) en el dominio medico, heredada de MedGemma 27B.
- Razonamiento clinico y respuesta a preguntas medicas, siempre que el modelo base lo soporte (no verificado en este paquete).
- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve`.
- Concurrencia de hasta 4 peticiones simultaneas.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Contexto de hasta 113.664 tokens por peticion.
- Tool calling: no aplicable segun la model card.
- Modo razonamiento / thinking: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: **no soportada por Loom**, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no determinado.
- Muestreo (temperature, top_k, seed): no determinado.

## Casos de uso

- Triaje clinico asistido en entornos con GPU AMD: desplegar `loom-serve` en un servidor con Radeon AI PRO R9700 y exponer el endpoint OpenAI a una aplicacion de triaje que envie historiales largos (hasta 113k tokens) para resumen y clasificacion de prioridad.
- Resumen de documentacion clinica extensa: gracias al contexto de 113.664 tokens, procesar informes, notas de evolucion y resultados de laboratorio en una sola peticion sin trocear, en un equipo Strix Halo de sobremesa.
- Asistencia a la codificacion medica (CIE-10/SNOMED): usar el modelo como motor de sugerencia de codigos a partir de texto libre de alta, integrado via API en el flujo de facturacion.
- Chatbot de informacion sanitaria para personal: desplegar el paquete en una estacion de trabajo con R9700 y servir hasta 4 conversaciones concurrentes para consultas de profesionales sobre guias clinicas.
- Evaluacion de ecosistemas AMD para IA medica: usar este paquete como banco de pruebas para comparar latencia y fidelidad frente a llama.cpp en el mismo GGUF, aprovechando las puertas `golden` y `compare` (cuando se midan).
- Prototipado de agentes medicos sin tool calling: aunque la card marca tool calling como no aplicable, el contexto largo y la API OpenAI permiten construir pipelines de recuperacion aumentada que inyecten fragmentos de guias en el prompt.
- Docencia e investigacion: ejecutar un modelo medico de 27B en hardware AMD asequible para experimentos de evaluacion de sesgos o de calidad de respuestas, sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp para Strix Halo y R9700 "are not yet re-measured", y que todas las puertas de correctitud figuran como "not yet re-measured". Tampoco se aportan datos de MMLU, HumanEval, GSM8K ni de evaluaciones medicas (MedQA, MedMCQA, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 27B, lo que en la practica ronda los 16-17 GB de pesos, mas overhead de contexto y pool de memoria. La R9700 dispone de 32 GB y Strix Halo comparte memoria unificada, por lo que ambos targets encajan.
- GPUs soportadas oficialmente por el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no consta soporte para GPUs de consumo AMD o NVIDIA en este paquete; el stack es especifico de los dos targets AMD anteriores.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, seguido de `loom-fetch` y `loom-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como vias de despliegue de este paquete (llama.cpp aparece solo como referencia de correctitud).
- Latencia y throughput: no disponibles; la card indica que las cifras de rendimiento aun no se han vuelto a medir.
- Concurrencia: 4 peticiones simultaneas; salida maxima de 4.096 tokens por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-medgemma-27b-it-loom` | 27B | 113.664 tokens/peticion | MIT | Loom sobre AMD gfx1151 / gfx1201 | Paquete de despliegue, sin benchmarks ni puertas medidas |
| `unsloth/medgemma-27b-it-GGUF` (modelo base) | 27B | no disponible | MIT (heredada) | llama.cpp y otros runners GGUF | Checkpoint GGUF original; soporta vision en el runner adecuado |
| MedGemma 27B instruct (upstream Google) | 27B | no disponible | no disponible en la informacion | ecosistema Gemma | Modelo medico multimodal original; referencia de capacidades |

No se dispone de datos de rendimiento comparativo (MMLU, MedQA, etc.) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card declara que las mediciones de rendimiento y todas las puertas de correctitud estan "not yet re-measured": no hay evidencia publicada de fidelidad frente a llama.cpp en esta version.
- La entrada de imagen no esta soportada por Loom, aunque el modelo upstream es multimodal; se pierde la capacidad de vision al usar este paquete.
- Tool calling, modo thinking, reasoning effort y decodificacion especulativa figuran como "not applicable" en el paquete.
- Muestreo (temperature, top_k, seed) y audio aparecen como "not determined".
- El paquete esta atado a dos GPUs AMD concretas (gfx1151 y gfx1201); no es portable a otros aceleradores sin regenerar los programas.
- Riesgo de alucinacion inherente a un modelo de lenguaje medico: no debe usarse como sustituto del juicio clinico ni para decisiones diagnosticas sin supervision humana.
- Sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento en castellano.
- Licencia MIT declarada en el paquete, pero conviene verificar las condiciones del checkpoint base (`unsloth/medgemma-27b-it-GGUF`) y del modelo original de Google antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB en el momento de la consulta: no hay evidencia de uso en produccion.
- La fecha de creacion (2026-11-30) y el ecosistema Loom deben tratarse con cautela: verificar versiones y hashes antes de desplegar.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/loom-draft/unsloth-medgemma-27b-it-loom
- Modelo base en Hugging Face: https://huggingface.co/unsloth/medgemma-27b-it-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
