# loom-draft/HuggingFaceBio-Carbon-3B-loom

## Resumen

HuggingFaceBio-Carbon-3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `HuggingFaceBio/Carbon-3B-GGUF` (`carbon-3b-q4_k_m.gguf`). Lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port` (solo el generador, sin LLM en el bucle), apuntando a la pila de ejecucion ROCm `hrx-system` y al hardware AMD "Strix Halo" (gfx1151). No es un modelo nuevo ni un fine-tune de pesos: es un artefacto de portabilidad que traduce un GGUF existente a programas ejecutables por `loom-serve` y expone una API compatible con OpenAI.

Su relevancia es acotada pero tecnica: demuestra el flujo de portar checkpoints GGUF a un runtime alternativo a llama.cpp sobre GPUs AMD integradas de memoria unificada, con puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) pensadas para validar paridad numerica frente a llama.cpp. No obstante, la propia tarjeta advierte de que es un "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y todas las mediciones de rendimiento y correccion aparecen como "no re-measured" (sin evidencia registrada).

El modelo subyacente es Carbon-3B, un modelo de 3B de parametros en cuantizacion Q4_K_M, con contexto de 32.768 tokens por peticion y un maximo de 4.096 tokens de salida segun el preset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `HuggingFaceBio/Carbon-3B-GGUF`) |
| Parametros totales | 3B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |
| Runtime | hrx-loom / loom-serve (build concreto de loom-port `c78994a957`) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente no se detalla en la informacion disponible: la tarjeta solo identifica el checkpoint base `HuggingFaceBio/Carbon-3B-GGUF` (commit `9afa5fb`, fichero `carbon-3b-q4_k_m.gguf`) y el tamano de 3B parametros. No hay datos sobre tipo de transformer, numero de capas, dimensiones, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Lo que si describe la tarjeta es la capa de portabilidad: `loom-port` genera programas `.loom` y `weights.loom` a partir del GGUF sin modificarlo, junto con `llm_config.json` y `tokenizer.json`. El paquete se ejecuta con `loom-serve` sobre `amdgpu://` con dos opciones relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). La decodificacion especulativa figura como "not applicable".

## Capacidades

- Generacion de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 32.768 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" (no determinado en la tarjeta).
- Razonamiento / thinking: estado "not determined"; no se especifica si soporta etiquetas think ni esfuerzo de razonamiento.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Vision: no aplicable.
- Audio: no aplicable.
- Multilingue: no disponible.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- **Validacion de paridad numerica frente a llama.cpp**: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `logits`, `sampling`) disenadas para comparar token a token y distribuciones de siguiente palabra contra una ejecucion de referencia en llama.cpp sobre el mismo GGUF. Uso realista: banco de pruebas para quien desarrolla o evalua el runtime `hrx-system`.
- **Inferencia local en AMD Strix Halo**: con un Ryzen AI Max+ 395 y memoria unificada, `loom-serve` sirve el modelo en `amdgpu://` con hasta 32k de contexto, adecuado para asistentes locales de un solo usuario (concurrencia 1).
- **Integracion con Lemonade**: la tarjeta documenta `lemonade pull loom-draft/HuggingFaceBio-Carbon-3B-loom`, pensado para desplegar el modelo desde el gestor de Lemonade; util para prototipos de chat local con API OpenAI.
- **Chat multi-turno de contexto medio-largo**: 32.768 tokens permiten resumir documentos de decenas de paginas o mantener historiales largos en una unica conversacion, con salida limitada a 4.096 tokens.
- **Evaluacion de kernels generados**: las puertas `kernel_tests` comparan los kernels generados contra implementaciones de referencia; util para ingenieros que auditan la correccion del codegen de `loom-port`.
- **Pruebas de bucle de tool calling y agentes**: las puertas `agent` y `agent_think_off` verifican renderizado exacto de prompt, reutilizacion de historial y validez de llamadas a herramientas frente a llama.cpp, aunque el soporte de tool calling del modelo figura como no determinado.
- **Referencia de cuantizacion Q4_K_M**: permite medir como se comporta una cuantizacion de 4 bits de un modelo de 3B en hardware AMD integrado, comparando calidad y latencia con la misma cuantizacion en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para Strix Halo "are not yet re-measured", y todas las puertas de correccion aparecen con el estado "not yet re-measured" (sin evidencia registrada).

| Puerta | Descripcion | Strix Halo |
|---|---|---|
| `kernel_tests` | Tests unitarios de kernels generados vs referencia | no re-measured |
| `golden` | Tokens greedy y top-5 log-probs vs llama.cpp (prompts cortos y documentos de 1k-32k) | no re-measured |
| `compare` | Salida greedy vs llama.cpp token a token | no re-measured |
| `kl` | Distancia de probabilidades de siguiente palabra vs matematica exacta (f32) | no re-measured |
| `vision` | Entrada de imagen vs llama.cpp | no re-measured |
| `consistency` | Peticiones concurrentes vs ejecucion aislada | no re-measured |
| `spec` | Decodificacion especulativa on/off | no re-measured |
| `agent` | Bucle multi-turno de tool calling vs llama.cpp | no re-measured |
| `agent_think_off` | Bucle de tool calling con thinking off | no re-measured |
| `sampling` | temperature, top_k, seed, min_p y penalizaciones | no re-measured |
| `logits` | Lectura de logits en host (`llm.logits on`) | no re-measured |
| `decision` | Respuestas de decision (choice, score, noul probabilities) | no re-measured |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; al tratarse de un modelo de 3B en Q4_K_M, la huella de pesos ronda los 2 GB, pero la tarjeta no publica cifras de memoria del pool.
- **GPU objetivo**: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el backend es `amdgpu://` sobre ROCm (`hrx-system`).
- **GPU consumer**: el paquete esta orientado a APU AMD con memoria unificada; no se documenta soporte en GPUs NVIDIA ni en RTX 4090.
- **Opciones de despliegue**: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull loom-draft/HuggingFaceBio-Carbon-3B-loom`). Requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no exista una release de `hrx-loom` con esa revision.
- **Latencia y throughput**: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.
- **Concurrencia**: 1 peticion concurrente, lo que limita el despliegue en produccion multi-usuario.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de 3B, y las puertas de correccion frente a llama.cpp estan sin medir. Como referencia estructural, el propio paquete se compara contra llama.cpp ejecutando el mismo GGUF `carbon-3b-q4_k_m.gguf`, pero no hay numeros publicados.

| Aspecto | Carbon-3B-loom | llama.cpp (mismo GGUF) | Otros 3B |
|---|---|---|---|
| Parametros | 3B | 3B | no disponible |
| Contexto | 32.768 tokens | no disponible | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M | no disponible |
| Licencia | MIT | MIT (heredada) | no disponible |
| Rendimiento | no re-measured | referencia | no disponible |

## Limitaciones y advertencias

- **Runtime en borrador**: los programas provienen de `loom-port` `c78994a957`, construido contra `ROCm/hrx-system` `4804a0259e` con backports de runtime. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia; hay que compilar `loom-serve` desde ese commit concreto.
- **Sin evidencia de correccion**: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, `decision`, etc.) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no aporta evidencia.
- **Sin mediciones de rendimiento**: la seccion de rendimiento frente a llama.cpp en Strix Halo no se ha vuelto a medir.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo aparecen como "not determined".
- **Concurrencia limitada a 1**: no apto para servir a varios usuarios simultaneos sin escalado externo.
- **Sin vision ni audio**: no aplicables en este paquete.
- **Idiomas no disponibles**: la tarjeta no declara idiomas soportados; no se puede asumir multilingue.
- **Sesgos y alucinacion**: no hay informacion sobre sesgos, calidad del checkpoint base ni tasas de alucinacion. Al ser un artefacto de portabilidad, la calidad del texto depende enteramente de `HuggingFaceBio/Carbon-3B-GGUF`, cuyas caracteristicas no se detallan aqui.
- **Licencia MIT**: permite uso comercial, pero conviene verificar la licencia y condiciones del checkpoint base `HuggingFaceBio/Carbon-3B-GGUF` (commit `9afa5fb`) antes de produccion.
- **Hardware restringido**: orientado a AMD Strix Halo (gfx1151); no se documenta funcionamiento en otras GPUs.
- **Consumo de CPU con espera activa**: `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo de GPU en vuelo; es la configuracion usada en las mediciones de la tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/HuggingFaceBio-Carbon-3B-loom
- Checkpoint base: https://huggingface.co/HuggingFaceBio/Carbon-3B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
