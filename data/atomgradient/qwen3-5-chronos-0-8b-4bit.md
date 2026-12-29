# AtomGradient/Qwen3.5-Chronos-0.8B-4bit

## Resumen

Qwen3.5-Chronos-0.8B-4bit es un paquete de modelo cuantizado a 4 bits publicado por AtomGradient sobre la base de Qwen3.5 (etiqueta `qwen3_5`), empaquetado dentro del ecosistema Chronos v0.8.0 para ejecucion on-device. Se distribuye como pesos en formato safetensors (0,5 GB en el repositorio) junto con artefactos propietarios denominados "puentes de manifold" (`.v9rk` / `.v9pp`, con una representacion "role-manifold" de 256 dimensiones) y una capa de arbitraje en texto cero (`VSP1`) que, segun el autor, ofrece enrutado `AUTO` por debajo de 2 ms entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD.

El modelo se orienta a inferencia local en el dispositivo con actualizacion continua ("continual-learning"), un caso de uso en el que un LLM pequeno cuantizado en 4 bits sirve como motor de bajo consumo en portatiles, moviles o sistemas embebidos. No obstante, la documentacion publicada es arquetipica de un proyecto experimental: la model card describe la infraestructura Chronos y la licencia, pero no detalla arquitectura interna, corpus de entrenamiento, idiomas ni resultados de evaluacion.

Su relevancia actual radica en el nicho de modelos sub-1B cuantizados para entornos con recursos limitados, aunque la ausencia de datos tecnicos y de benchmarks publicados limita seriamente cualquier evaluacion rigurosa. La licencia `mitnc-1.1-no-claude` es source-available, no OSI, y restringe explicitamente el uso por parte de Anthropic/Claude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`; presumiblemente transformer derivado de Qwen3.5, sin detalle en la model card) |
| Parametros totales | no disponible (el nombre del repo sugiere 0.8B; el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato del checkpoint publicado); no se detalla el esquema exacto (p. ej. GPTQ, AWQ o bitsandbytes) |
| Idiomas soportados | no disponible |
| Licencia | `mitnc-1.1-no-claude` (MITNC-1.1 + Addendum "No Claude"), source-available, no OSI |
| Formato de pesos | safetensors (0,5 GB en el repo) mas artefactos propietarios `.v9rk` / `.v9pp` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base ni del procedimiento de cuantizacion. Las etiquetas del repositorio (`qwen3_5`, `chronos`, `continual-learning`, `on-device`) apuntan a una variante de Qwen3.5 empaquetada dentro del runtime Chronos v0.8.0, que anade una capa de enrutado de backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con seleccion automatica por debajo de 2 ms, un mecanismo de arbitraje `VSP1` ("zero-text Tier-2") y un "Path B relay" para comunicacion entre componentes.

El autor menciona un "puente de manifold de roles continuo de 256 dimensiones firmado" y un puerto de polaridad de capa media `.v9pp`, asi que da a entender que el modelo se expone a traves de una capa de abstraccion propietaria tipo manifold de roles/agentes en lugar de una API de chat convencional. No se publica informacion sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO, ni innovaciones tecnicas del modelo base. Cualquier dato de arquitectura mas alla de esto requeriria consultar Qwen3.5 upstream, que la ficha referencia solo por etiqueta.

## Capacidades

- Generacion de texto en un modelo sub-1B cuantizado a 4 bits, orientado a ejecucion on-device.
- Enrutado automatico de backend (`AUTO`) entre Apple Metal, CUDA, OpenVINO, Vulkan y CPU SIMD, segun declara el autor, con latencia de routing inferior a 2 ms.
- Soporte de "continual-learning" como etiqueta del proyecto (sin procedimiento publicado).
- Arbitraje "zero-text" Tier-2 `VSP1` y "Path B relay" para coordinacion entre componentes del runtime Chronos.
- Puente de manifold de roles continuo de 256 dimensiones firmado (`.v9rk` / `.v9pp`), presumiblemente para seleccion de rol o estilo en un pipeline agente.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible en la informacion publicada.
- Razonamiento multi-paso, math, codigo: no disponible (no se documenta ningun benchmark ni capacidad concreta).

## Casos de uso

- Asistente local en portatil o estacion de trabajo sin GPU dedicada: el checkpoint de 4 bits ocupa 0,5 GB en disco y el runtime enruta a `CPU_SIMD` o `APPLE_METAL`, lo que encaja en entornos donde no hay acceso a un servidor de inferencia.
- Motor de texto en aplicaciones de escritorio con requisitos de privacidad: al ejecutarse on-device, los prompts no salen del dispositivo, lo que resulta adecuado para asistentes de notas o autocompletado sobre documentos sensibles.
- Prototipado de pipelines de agentes con manifold de roles: el "puente de manifold de roles continuo de 256 dimensiones" y `VSP1` sugieren un caso de uso orientado a coordinar varios roles o agentes dentro de un mismo proceso, aunque no hay documentacion de API que garantice el flujo.
- Experimentacion en "continual-learning": la etiqueta sugiere que el paquete esta pensado para escenarios de actualizacion incremental de pesos o adaptadores, util en investigacion de modelos que evolucionan con uso local.
- Inferencia de bajo consumo en dispositivos embebidos con backend Vulkan o OpenVINO: el enrutado `AUTO` declara compatibilidad con CPU SIMD y Vulkan, lo que abre la puerta a dispositivos tipo mini-PC, Raspberry Pi 5 o equipos industriales.
- Evaluacion comparativa de cuantizaciones: al tratarse de un checkpoint 4-bit con artefactos firmados, sirve como referencia para reproducir experimentos de cuantizacion a 4 bits frente a versiones en fp16/bf16 si estas existieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no aporta MMLU, HumanEval, GSM8K, IFEval, ni ninguna otra metrica de calidad, ni tampoco comparaciones con modelos de referencia. El unico numero tecnico publicado es la latencia de routing `< 2 ms` del runtime Chronos v0.8.0, que no mide calidad de generacion sino seleccion de backend.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion publicada. Como referencia puramente dimensional, un peso safetensors de 0,5 GB en 4 bits + overhead de runtime y cache KV encaja en tarjetas con 4 GB de VRAM o menos, pero el fabricante no confirma cifras.
- GPU recomendadas: el autor declara soporte para `CUDA`, `APPLE_METAL`, `OPENVINO` y `VULKAN` mediante enrutado automatico, sin listar modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: plausible por tamano (0,5 GB), pero no verificada ni documentada; en CPU SIMD deberia poder ejecutarse sin GPU.
- Opciones de despliegue: el flujo oficial es `pip install chronos-learn==0.8.0 chronos-infer==0.8.0` y `hf download AtomGradient/Qwen3.5-Chronos-0.8B-4bit --local-dir`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la presencia de artefactos propietarios `.v9rk`/`.v9pp` sugiere que estos motores genericos no cargaran el paquete completo.
- Latencia y throughput: no disponibles, salvo el `< 2 ms` de routing del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-0.8B-4bit (AtomGradient) | 0,8B presuntos (no verificado) | no disponible | safetensors 4-bit + `.v9rk`/`.v9pp` | `mitnc-1.1-no-claude` (source-available) | Requiere runtime `chronos-infer`; 95 descargas, 0 likes |
| Qwen3.5 (base, Alibaba) | no disponible en esta ficha | no disponible | safetensors | no disponible | Modelo base referenciado por etiqueta `qwen3_5` |
| Modelos sub-1B tipo Llama 3.2 1B, Gemma 2 2B, Qwen2.5 0.5B/1.5B | ~0,5B–2B | 4K–128K segun familia | GGUF, safetensors, MLX | Apache 2.0 / Llama Community / Gemma Terms | Ecosistema amplio (vLLM, llama.cpp, Ollama); no aplica comparativa de benchmarks porque el modelo de AtomGradient no publica metricas |

No disponible: no hay datos de rendimiento de Qwen3.5-Chronos que permitan una comparativa cuantitativa. La comparativa solo puede hacerse por atributos de distribucion (licencia, formato, runtime requerido).

## Limitaciones y advertencias

- Model card muy escasa: no detalla arquitectura interna, corpus de entrenamiento, idiomas, ni procedimiento de cuantizacion; el nombre `0.8B` no esta verificado como recuento de parametros.
- Sin benchmarks publicados: no existe evidencia cuantitativa de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que no es posible comparar con alternativas.
- Licencia no OSI: `mitnc-1.1-no-claude` es source-available y proscribye explicitamente el uso por Anthropic, Claude, Claude Code, ClaudeBot y "AI labs que practiquen restriccion asimetrica de investigacion o gating VIP". Esto puede impedir su adopcion en entornos corporativos o de investigacion que requieran licencias OSI estandar.
- Acoplamiento a runtime propietario: el paquete incluye artefactos `.v9rk` / `.v9pp` y los comandos `chronos-learn`/`chronos-infer`; no se documenta si los pesos son utilizables con motores genericos como llama.cpp, vLLM u Ollama.
- Riesgo de alucinacion: no evaluado; los modelos sub-1B suelen tener tasas de alucinacion altas en tareas abiertas.
- Idiomas: no se confirma ni siquiera soporte de castellano; la etiqueta de idioma aparece como "no disponible".
- Popularidad minima: 95 descargas y 0 likes en el momento de la ficha; verificacion independiente de calidad practicamente nula.
- Advertencia de alcance: el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM; las cifras de VRAM de esta ficha son orientativas y no confirmadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit
- Licencia (referenciada en el repo): `LICENSE` dentro de https://huggingface.co/AtomGradient/Qwen3.5-Chronos-0.8B-4bit
- Atribucion y terminos del modelo base: `NOTICE.md` y `LICENSE-weights.txt` dentro del mismo repositorio
- Paquetes runtime: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` (instalables via pip; no se proporcionan URLs de repositorio en la informacion disponible)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
