# loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom

## Resumen

`loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF` en cuantizacion Q4_K_M. No es un modelo entrenado desde cero ni un fine-tune propio: es un artefacto de portabilidad que traduce un GGUF existente a un runtime alternativo (hrx-loom) orientado a GPUs AMD, en concreto a la arquitectura gfx1151 de los Ryzen AI Max+ 395 "Strix Halo". El autor del paquete es `loom-draft` y la generacion se realizo con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle.

El modelo subyacente, segun su nombre, corresponde a una familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos (esquema Mixture-of-Experts), destilada sobre trazas de razonamiento de Claude Opus. Es relevante porque demuestra un flujo de trabajo nuevo para ejecutar modelos grandes en hardware AMD de consumo mediante un runtime propio que expone una API compatible con OpenAI (`/v1/chat/completions`). Hay que subrayar que el paquete se publica como **borrador de runtime**: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia, y las mediciones de rendimiento y las puertas de correccion estan marcadas como "not yet re-measured" en la propia tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferido del nombre del checkpoint; no detallado en la tarjeta) |
| Parametros totales | 35B (segun el identificador del checkpoint) |
| Parametros activos | 3B (segun el identificador del checkpoint, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano de salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Runtime | hrx-loom (build desde loom-port `c78994a957` sobre ROCm/hrx-system `4804a0259e`) |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo base ni su proceso de entrenamiento; solo documenta el empaquetado. Por el identificador se deduce una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, típica de la familia Qwen, y el sufijo "Claude-Opus-Reasoning-Distilled" indica un proceso de destilacion de capacidades de razonamiento a partir de salidas de Claude Opus. No hay datos disponibles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original.

En lo relativo al paquete, la innovacion es de infraestructura: `loom-port` genera programas `.loom` que reproducen la ejecucion del GGUF en el runtime hrx-loom, con `llm_config.json` como configuracion de origen y `tokenizer.json` como tokenizador. El paquete fija `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria) como ajustes de rendimiento. La decodificacion especulativa no aplica en este paquete.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": la tarjeta marca el soporte como "not determined", aunque el nombre del checkpoint sugiere capacidades de razonamiento destilado.
- Tool calling / function calling: no determinado ("not determined") en la tarjeta; existe una puerta de correccion `agent` para bucles multi-turno de tool calling, pendiente de re-medicion.
- Entrada de imagen: no soportada en Loom, pese a que el modelo original si la admite.
- Entrada/salida de audio: no aplica.
- Multilingue: no disponible.
- Ajuste de esfuerzo de razonamiento: no determinado.
- Muestreo (temperature, top_k, seed, penalizaciones): no determinado; pendiente de validacion en la puerta `sampling`.
- Contexto de hasta 40.960 tokens por peticion, con 1 peticion concurrente y 4.096 tokens de salida maxima.

## Casos de uso

- Evaluacion de runtimes alternativos en AMD: el paquete sirve para validar hrx-loom frente a llama.cpp sobre el mismo GGUF, comparando tokens codiciosos y log-probabilidades top-5 mediante las puertas `golden` y `compare`.
- Prototipado de asistentes conversacionales locales: la API OpenAI permite conectar clientes existentes a un modelo de 35B con 40.960 tokens de contexto en un Ryzen AI Max+ 395 sin GPU dedicada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto se pueden resumir o analizar contratos, informes o transcripciones de hasta unas decenas de miles de palabras en un solo paso.
- Investigacion sobre destilacion de razonamiento: el checkpoint destilado de Claude Opus permite estudiar la transferencia de trazas de razonamiento a modelos MoE abiertos.
- Banco de pruebas de portabilidad GGUF: util para desarrolladores que quieran generar y comparar paquetes `.loom` de otros checkpoints con `loom-port`.
- Despliegue en estaciones de trabajo con memoria unificada: Strix Halo comparte memoria entre CPU y GPU, lo que permite cargar un modelo de 35B en Q4_K_M sin VRAM dedicada.
- Integracion en pipelines de CI para regresion de inferencia: las puertas `kernel_tests`, `golden`, `kl` y `consistency` estan disenadas para detectar divergencias numericas entre builds del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un modelo de 35B en Q4_K_M cabe esperar del orden de 20-22 GB de pesos, mas overhead de contexto y pool de memoria; la cifra exacta no esta publicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. No hay datos para GPUs NVIDIA ni para otras AMD.
- GPU de consumo: el paquete esta pensado para Strix Halo; no se documenta compatibilidad con RTX 4090, A100, H100 ni similares.
- Despliegue: `loom-serve` (build desde el commit `c78994a957` de loom-port con Bazel) o Lemonade (`lemonade pull loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom`). La version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavia.
- Ajustes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no re-medidos).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparativa cuantitativa. A nivel estructural:

| Modelo | Parametros | Contexto | Runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom` | 35B totales / 3B activos | 40.960 tokens | hrx-loom (borrador) | MIT | Borrador, sin re-medir |
| `rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF` | 35B totales / 3B activos | No disponible | llama.cpp y compatibles GGUF | MIT (heredada) | Checkpoint de origen |
| Modelos Qwen MoE de 30B-35B de la familia anterior | ~30B totales / ~3B activos | 32k-128k segun version | llama.cpp, vLLM, Ollama | Apache 2.0 / Qwen license segun version | Publicados y medidos |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- **Borrador de runtime**: el paquete no funciona con hrx-loom 0.3.0 publicado ni con Lemonade; requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- **Sin evidencia de correccion**: todas las puertas de calidad estan sin re-medir; no hay garantia verificada de que la salida coincida con la referencia de llama.cpp.
- **Sin datos de rendimiento**: no hay cifras de throughput ni latencia en Strix Halo.
- **Vision no soportada**: Loom no admite entrada de imagen aunque el modelo original si la tenga.
- **Tool calling y razonamiento sin determinar**: el soporte de function calling, modo thinking y esfuerzo de razonamiento esta marcado como "not determined".
- **Concurrencia limitada a 1 peticion**: no apto para cargas de produccion con multiples usuarios simultaneos.
- **Salida maxima de 4.096 tokens**: puede truncar respuestas largas o cadenas de razonamiento extensas.
- **Riesgo de alucinacion**: no evaluado; no hay benchmarks publicados.
- **Sesgos**: no documentados en la tarjeta.
- **Idiomas**: no disponibles; no se confirma soporte multilingue.
- **Licencia MIT**: permisiva para uso comercial, pero conviene verificar la licencia del checkpoint base y de los modelos Qwen subyacentes, ya que la tarjeta solo declara MIT para el paquete.
- **Hardware restringido**: disenado para gfx1151; no hay soporte documentado para otras GPUs.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/rico03-Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-loom
- Checkpoint GGUF de origen: https://huggingface.co/rico03/Qwen4-35B-A3B-Claude-Opus-Reasoning-Distilled-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (plataforma de grabacion de video) y a la marca de ropa Loom, sin relacion con este proyecto; no se han incluido como enlaces relevantes.
