# loom-draft/XHToken-Spark-X2.5-4B-loom

## Resumen

XHToken-Spark-X2.5-4B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el proyecto loom-draft a partir del checkpoint GGUF sin modificar XHToken/Spark-X2.5-4B-GGUF, concretamente la cuantizacion Q4_K_M. No es un modelo nuevo: es un artefacto de portabilidad que traduce el GGUF original a un runtime especifico de AMD (hrx-system/ROCm) para ejecutarlo sobre GPUs gfx1151, como el Ryzen AI Max+ 395 "Strix Halo".

El modelo base tiene 4B de parametros segun el nombre del checkpoint, y el paquete declara un contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion. La generacion se realizo con loom-port (sin LLM en el bucle) y las mediciones de rendimiento y correctitud frente a llama.cpp no estan todavia re-medidas para esta GPU.

Su relevancia ahora es de nicho pero tecnica: documenta una via alternativa de inferencia para hardware AMD Strix Halo fuera de llama.cpp, con una bateria de gates de correctitud definidos (kernel_tests, golden, compare, kl, agent, sampling, logits, decision). Es un draft runtime: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin compilar loom-serve desde el commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF; no se detalla en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD gfx1151 (Strix Halo, p. ej. Ryzen AI Max+ 395) |
| Version de runtime | hrx-loom 0.3.0 (requiere build desde commit de loom-port `c78994a957`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Spark-X2.5-4B (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, uso de RLHF/DPO o innovaciones como decodificacion especulativa). La model card del paquete no la describe; solo indica que el checkpoint GGUF se usa sin modificar y que los programas Loom se generaron con loom-port de forma automatica.

Lo que si se documenta es la arquitectura del artefacto de despliegue: un conjunto de programas `.loom` generados contra ROCm/hrx-system, con un `llm_config.json` como fuente de configuracion, un `tokenizer.json`, un `model.json` con hashes sha256 de los ficheros fuente verificados por `loom-fetch`, y un `info.json` con las mediciones y evidencias de gates. El paquete usa un pool de memoria fijo (`--pool_backing=fixed`) y permite espera activa de completions en GPU (`completion_spin_ns=4294967295`), que es la configuracion empleada en las mediciones declaradas.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Tool calling: estado no determinado en la model card.
- Razonamiento / thinking: estado no determinado.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Concurrencia: limitada a una peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse sobre gfx1151 (Ryzen AI Max+ 395) con `loom-serve`, ofreciendo una alternativa a llama.cpp en ese hardware concreto cuando se necesita un runtime nativo de ROCm.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes que caben en una sola ventana sin troceado.
- Asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion encaja en escenarios de escritorio o estacion de trabajo personal, donde no se requiere servir a multiples clientes simultaneos.
- Evaluacion de runtimes alternativos: los gates de correctitud (golden, compare, kl, sampling, logits, decision) permiten comparar token a token la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que validan portes de inferencia.
- Prototipado de agentes con tool calling: aunque el soporte de tool calling no esta determinado, la API OpenAI-style permite integrar el modelo en frameworks de agentes y medir su comportamiento real antes de decidir su adopcion.
- Integracion en pipelines de desarrollo con Lemonade: el paquete se puede traer con `lemonade pull loom-draft/XHToken-Spark-X2.5-4B-loom` (sujeto a la limitacion de version del runtime), lo que facilita su uso en entornos de desarrollo que ya gestionan modelos con Lemonade.
- Experimentacion con cuantizacion Q4_K_M en GPUs integradas: util para medir el equilibrio entre calidad y memoria en un modelo de 4B cuantizado a 4 bits sobre memoria unificada de APU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todos los gates de correctitud aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

| Gate | Estado en Strix Halo |
|---|---|
| `kernel_tests` | no re-medido |
| `golden` | no re-medido |
| `compare` | no re-medido |
| `kl` | no re-medido |
| `vision` | no re-medido |
| `consistency` | no re-medido |
| `spec` | no re-medido |
| `agent` | no re-medido |
| `agent_think_off` | no re-medido |
| `sampling` | no re-medido |
| `logits` | no re-medido |
| `decision` | no re-medido |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un modelo de 4B en Q4_K_M ocupa del orden de 2,5-3 GB de pesos, pero la model card no publica cifras de memoria del paquete Loom.
- GPU objetivo declarada: AMD gfx1151 (Strix Halo, Ryzen AI Max+ 395). No se mencionan otras GPU compatibles.
- GPU consumer: el hardware objetivo es una APU con memoria unificada, no una GPU discreta; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque requiere compilar desde el commit `c78994a957` de loom-port para esta revision) y Lemonade (`lemonade pull loom-draft/XHToken-Spark-X2.5-4B-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo base Spark-X2.5-4B con alternativas, ya que la informacion proporcionada no incluye arquitectura, benchmarks ni descripcion del modelo original. La comparativa relevante es la del runtime:

| Aspecto | Paquete Loom (este) | GGUF + llama.cpp | GGUF + Lemonade |
|---|---|---|---|
| Modelo base | Spark-X2.5-4B Q4_K_M | Spark-X2.5-4B Q4_K_M | Spark-X2.5-4B Q4_K_M |
| Runtime | hrx-loom / loom-serve (ROCm) | llama.cpp | Lemonade (backend segun version) |
| Hardware objetivo | AMD gfx1151 (Strix Halo) | CPU, CUDA, ROCm, Metal | Multiples backends |
| Estado de soporte | Draft; requiere build desde commit | Estable | No puede servir este paquete todavia |
| Mediciones frente a llama.cpp | Pendientes de re-medir | Referencia | No disponible |
| Licencia | MIT | MIT (llama.cpp) | No disponible |

## Limitaciones y advertencias

- Runtime en estado draft: el paquete se genero con loom-port `c78994a957` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud en esta GPU: todos los gates aparecen como "not yet re-measured", por lo que no hay prueba publicada de que la salida coincida con llama.cpp en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp en el hardware objetivo.
- Concurrencia limitada a una peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Maximo de 4.096 tokens de salida por peticion, aunque el contexto de entrada sea de 40.960.
- Tool calling, razonamiento y muestreo figuran como "not determined": no se puede asumir su funcionamiento en produccion.
- Idiomas soportados no disponibles; no hay garantia de calidad multilingue.
- Hardware restringido: solo se documenta compatibilidad con AMD gfx1151; no hay informacion sobre otras GPU.
- Sesgos y riesgo de alucinacion: no disponibles en la informacion proporcionada; al ser un modelo de 4B cuantizado a Q4_K_M, cabe esperar las limitaciones tipicas de ese tamano y precision, pero no hay datos publicados que las cuantifiquen.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del checkpoint base XHToken/Spark-X2.5-4B-GGUF, que no se detalla en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/XHToken-Spark-X2.5-4B-loom
- Checkpoint base: https://huggingface.co/XHToken/Spark-X2.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
