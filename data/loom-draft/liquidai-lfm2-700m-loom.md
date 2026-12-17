# loom-draft/LiquidAI-LFM2-700M-loom

## Resumen

LiquidAI-LFM2-700M-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2-700M-GGUF`, concretamente el archivo `LFM2-700M-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y esta pensado para ejecutar el modelo LFM2-700M de LiquidAI sobre GPUs AMD mediante el runtime `hrx-loom` (parte del proyecto ROCm/hrx-system). No es un modelo nuevo ni un fine-tuning: es un empaquetado de despliegue para el ecosistema Loom.

El modelo subyacente, LFM2-700M, es un modelo de lenguaje de 700 millones de parametros de la familia Liquid Foundation Models 2 de LiquidAI, orientado a inferencia eficiente en dispositivo. Esta ficha describe el paquete Loom y, en la medida en que la informacion disponible lo permite, el modelo base. El paquete se publica como borrador (`loom-draft`) y, segun su propia model card, las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

La relevancia actual es acotada: es un artefacto experimental de portabilidad de GGUF a Loom para hardware AMD Strix Halo (gfx1151), con cero descargas y cero likes en el momento de la consulta, y sin mediciones de rendimiento ni de correccion registradas para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base LFM2 de LiquidAI) |
| Parametros totales | 700M (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el origen; empaquetado como programas `.loom` y `weights.loom` con `model.json`, `tokenizer.json` y `llm_config.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base LFM2-700M (tipo de bloque, atencion, capas, datos de entrenamiento, tokens vistos, uso de RLHF o DPO). Lo unico documentado es el proceso de generacion del paquete: `loom-port` (commit `c78994a957`) compilo el checkpoint GGUF `LFM2-700M-Q4_K_M.gguf` (revision `fd39e80` de `LiquidAI/LFM2-700M-GGUF`) contra ROCm/hrx-system (commit `4804a0259e`) con backports de runtime propios, generando los kernels y programas Loom. El generador se ejecuto sin un LLM en el bucle.

Como innovacion tecnica del paquete, la model card menciona el uso de `--pool_backing=fixed` para reservar de antemano el pool de memoria del preset y `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No se documentan innovaciones de arquitectura del modelo en si.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la model card.
- Razonamiento / modo thinking: no aplicable segun la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pruebas de portabilidad de GGUF a AMD ROCm: el paquete permite validar la cadena `loom-fetch` + `loom-serve` sobre un checkpoint conocido (LFM2-700M Q4_K_M) en GPUs Strix Halo (gfx1151), comparando despues con la referencia de llama.cpp.
- Desarrollo de kernels Loom: los programas `.loom` generados sirven como material de partida para probar las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) del banco `loom-benchmark`.
- Chat local de bajo consumo en hardware AMD integrado: con 700M de parametros en Q4_K_M y una ventana de 40.960 tokens, es adecuado para asistentes de texto breves en un Ryzen AI Max+ 395 sin GPU dedicada.
- Integracion con Lemonade: una vez que una version de `hrx-loom` incluya el commit requerido, el paquete se puede traer con `lemonade pull loom-draft/LiquidAI-LFM2-700M-loom` y exponer como endpoint local compatible con OpenAI.
- Evaluacion de latencia y espera activa: el ajuste `completion_spin_ns` permite medir el impacto de la espera activa en CPU frente a la espera pasiva en cargas de generacion corta.
- Reproduccion de experimentos: la tarjeta fija hashes sha256 de los archivos fuente y la revision del checkpoint (`fd39e80`), lo que facilita reproducir exactamente el mismo binario y los mismos pesos en otro equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 700M de parametros, por lo que el peso en memoria es del orden de cientos de MB, pero la model card no publica cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la model card.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta orientado a ROCm/hrx-system y no se mencionan GPUs NVIDIA ni RTX.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), o Lemonade mediante `lemonade pull loom-draft/LiquidAI-LFM2-700M-loom`. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no sirven el paquete todavia; hay que compilar `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas para este paquete; el checkpoint GGUF de origen es compatible con llama.cpp, pero el paquete Loom no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LiquidAI-LFM2-700M-loom (este paquete) | 700M | 40.960 tokens | Loom (`.loom`, `model.json`) | MIT | Borrador, solo AMD Strix Halo, sin mediciones |
| LiquidAI/LFM2-700M-GGUF | 700M | no disponible | GGUF (Q4_K_M) | MIT | Checkpoint de origen, ejecutable con llama.cpp |
| Otros modelos de ~700M (p. ej. Qwen2.5-0.5B, Llama-3.2-1B) | 500M-1B | variable | GGUF, safetensors | variable | No comparados en la informacion disponible |

La unica comparacion directa documentada es contra el propio checkpoint GGUF de origen ejecutado con llama.cpp, que la model card usa como referencia para las puertas de correccion (aun sin medir en este paquete).

## Limitaciones y advertencias

- Es un borrador (`loom-draft`) con 0 descargas y 0 likes; no hay evidencia de uso en produccion.
- Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete; requiere compilar `loom-serve` desde un commit concreto.
- Todas las puertas de correccion estan sin medir ("not yet re-measured"), por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea.
- Sin soporte de tool calling, razonamiento, vision, audio ni decodificacion especulativa.
- Estado del muestreo (temperature, top_k, seed, penalizaciones) sin determinar.
- Idiomas soportados no disponibles.
- Licencia MIT en el paquete; conviene verificar las condiciones del modelo base LFM2-700M antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Dependencia de hardware concreto (AMD gfx1151) y de una cadena de compilacion Bazel con backports de runtime.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2-700M-loom
- Checkpoint base: https://huggingface.co/LiquidAI/LFM2-700M-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Nota: los resultados de busqueda web devueltos corresponden a Loom (herramienta de grabacion de video) y Loom (marca de ropa), no relacionados con este proyecto.
