# Asystemoffields/Qwen4-35B-A3B-StrataMoE

## Resumen

Qwen4-35B-A3B-StrataMoE es una cuantización experimental de Qwen/Qwen4-35B-A3B, el modelo MoE insignia de Alibaba, publicada por el usuario Asystemoffields. No es un modelo nuevo ni un fine-tune: es un fork de llama.cpp denominado StrataMoE v4 que redistribuye los pesos del GGUF oficial `Q4_K_M` en dos ficheros (`.spine.gguf` y `.v2.stmoe`) para poder ejecutar un MoE de 35B en un portátil con 8 GB de RAM y sin GPU dedicada.

La innovación clave es el offload a NVMe de dos componentes que normalmente residen en RAM: los 120 tensores de expertos enrutados (16,88 GiB) y la tabla `per_layer_token_embd.weight` o PLE/Engram (160.003.584 filas × 128 elementos, 10,73 GiB en IQ4_NL). Según la model card, el "spine" residente baja de 13,75 GiB a 3,03 GiB y el modelo completo ocupa 32,90 GB en disco, manteniendo reconstrucción sin pérdida bit a bit sobre `Q4_K` + `IQ4_NL`.

Es relevante porque demuestra una vía práctica de inferencia MoE de gran tamaño en hardware muy limitado (Ryzen 5 7530U, 8 GiB LPDDR4X, NVMe Gen3 x4) con 15,31 tok/s de prefill y 3,75 tok/s de decode en modo adaptativo, sin crecimiento de swap. El soporte de idiomas declarado es inglés y chino, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido recurrente/atención (según la model card: "hybrid recurrent/attention layers"), 40 capas MoE, 256 expertos por capa, top-8, más expertos compartidos |
| Parametros totales | 55,52B (incluyendo la tabla PLE/Engram de 160M filas); el nombre del repo indica 35B-A3B |
| Parametros activos | ~3B (según la model card: "3B active") |
| Longitud de contexto | No disponible en la model card (los ejemplos usan `--ctx 2048` y `--ctx 4096`) |
| Tipos de cuantizacion | Q4_K_M (spine), MSB-Q4_K en bitplanes progresivos para expertos (Base 2,5 bpw / P1 +1,0 bpw / P0 +1,0 bpw), IQ4_NL para la tabla PLE; cuantización de caché KV q8_0 en los benchmarks |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3) + contenedor propietario `.v2.stmoe`; par de ficheros `.spine.gguf` (3,034 GiB) y `.v2.stmoe` (27,604 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen4-35B-A3B: un modelo MoE con capas híbridas de atención y recurrencia, 40 capas MoE con 256 expertos enrutados por capa y top-8, expertos compartidos, routers y una tabla PLE/Engram de embedding por capa de 160.003.584 filas × 128 elementos. La model card no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO; esos datos pertenecen al modelo base Qwen/Qwen4-35B-A3B y no aparecen en la información disponible.

La aportación técnica de StrataMoE v4 es exclusivamente de sistema y cuantización. Separa los pesos en un "spine" residente en RAM (761 tensores: atención/recurrencia, normas, routers, expertos compartidos y embeddings de tokens, 3,03 GiB) y un contenedor `.v2.stmoe` en NVMe con dos zonas: Zona 1 con los 120 tensores de expertos enrutados (40 × 256 expertos, 16,88 GiB) troceados en bitplanes MSB-Q4_K sin pérdida, y Zona 3 con la tabla PLE completa alineada a 4 KiB (10,73 GiB). Las lecturas PLE usan `O_DIRECT` + `io_uring` con una caché de páginas de 64 MiB, asociativa por conjuntos de 4 vías, y reconstrucción exacta de fronteras entre dos páginas cuando una fila cae a caballo. El resultado declarado es un spine reducido de 13,75 GiB a 3,03 GiB, 0 MiB de page cache del sistema operativo, 0 MiB de crecimiento de swap y una espera total de E/S PLE de solo 103,5 ms en 8.322 búsquedas de página (unos 0,35 ms por token durante decode real).

## Capacidades

- Generación de texto en inglés y chino con 55,52B parámetros totales y ~3B activos.
- Razonamiento explícito: la model card documenta salidas coherentes con "etiquetas think" antes de la respuesta, en prompts de código y de conocimiento factual.
- Generación de código: se cita un ejemplo funcional de árbol binario en Python.
- Ejecución de modelos MoE de gran tamaño en hardware de consumo mediante offload selectivo a NVMe.
- Reconstrucción sin pérdida bit a bit de los pesos `Q4_K` + `IQ4_NL` en el modo `exact`, con modos `adaptive` y `bitaudit` como variantes progresivas.
- Control de huella de memoria: spine residente de 3,03 GiB, caché PLE de 64 MiB y contadores de `GovShrinks` y delta de swap para verificar estabilidad.
- Soporte de cuantización de caché KV (`-ctk q8_0 -ctv q8_0` en los benchmarks).
- Tool calling, function calling, soporte de agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Uso local en portátiles de 8 GB sin GPU: es el escenario para el que se diseñó el repositorio. Cierra pestañas del navegador, lanza `llama-cli` con `--ctx 2048 --reserve 900` y obtén 3,3-3,75 tok/s de decode con un MoE de ~3B activos que no cabría en RAM con un GGUF estándar.
- Asistencia de código offline: generar fragmentos cortos de Python o scripts de utilidad en máquinas sin conexión ni acelerador, aceptando la latencia de 2,6-3,3 tok/s a cambio de no enviar prompts a la nube.
- Prototipado de pipelines de texto en inglés y chino: pruebas de clasificación, extracción o resumen sobre prompts de hasta 2048-4096 tokens con un modelo de capacidad muy superior a los modelos de 7B locales, a costa del thrulpuput de generación.
- Evaluación de arquitecturas de offload NVMe: banco de pruebas para medir el impacto real de `io_uring`/`O_DIRECT`, caché de páginas de 64 MiB y bitplanes progresivos frente a mantener expertos en RAM.
- Investigación sobre cuantización sin pérdida de MoE: los tres modos (`adaptive`, `bitaudit`, `exact`) permiten medir la curva de calidad/latencia entre 2,63 bpw y 4,00 bpw sobre el mismo modelo, con métricas públicas de bits medios y tasa de acierto de la base.
- Inferencia en servidor sin GPU para tareas por lotes: prefill de 15,31 tok/s combinado con arranque en frío de 0 MiB de swap reduce la exigencia de RAM del host y permite co-locar el modelo con otros servicios.
- Análisis de viabilidad de MoE en hardware legacy: el bundle reproduce exactamente el reparto de un GGUF `Q4_K_M` de tres shards, por lo que sirve para decidir si un despliegue de Qwen4-35B-A3B es posible antes de comprar memoria o GPUs.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor en la model card, medidos en un Dell Inspiron 14 7435 2-in-1 (AMD Ryzen 5 7530U, 6c/12t Zen 3 AVX2, 8 GiB LPDDR4X / 7,03 GiB usables, sin dGPU, KIOXIA BG5 DRAM-less Gen3 x4 NVMe, Linux) con `llama-bench` (`pp128` + `tg64`, `r=2`), `-t 6 -ctk q8_0 -ctv q8_0 --reserve 900`:

| Modo | Prefill (tok/s) | Decode (tok/s) | Bits medios | Acierto base | NVMe/tok | E/S PLE (8.322 búsquedas) | GovShrinks | Swap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `adaptive` (recomendado, 0 expertos omitidos) | 15,31 ± 0,79 | 3,75 ± 0,05 | 2,66 | 38,4% | 208,3 MiB | 104,0 ms | 0 | 0 MiB |
| `bitaudit` | 15,25 ± 0,75 | 3,63 ± 0,03 | 2,63 | 35,1% | 219,7 MiB | 103,5 ms | 0 | 0 MiB |
| `exact` (sin pérdida, 4,00 bpw) | 14,85 ± 0,88 | 2,84 ± 0,03 | 4,00 | 26,7% | 393,6 MiB | 103,5 ms | 0 | 0 MiB |

Generación interactiva con `llama-cli` (`--ctx 2048 --temp 0 --seed 1`):

- Prompt de código, modo `adaptive`, 128 tokens: 5,8 tok/s de prefill, 3,3 tok/s de decode, E/S PLE de 47,2 ms en 135 tokens (0,35 ms/tok), tasa de acierto de página PLE del 13,0%, 0 GovShrinks y 0 MiB de swap.
- Prompt factual, modo `exact`, sin pérdida: 5,6 tok/s de prefill, 2,6 tok/s de decode, E/S PLE de 45,9 ms en 71 tokens.

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM no aplica: StrataMoE v4 está pensado para CPU con offload a NVMe, no requiere GPU.
- RAM mínima: 3,03 GiB para el spine residente más las cachés de expertos y PLE (64 MiB) y la reserva configurada con `--reserve 900`; la model card cita 8 GiB totales, de los que 7,03 GiB son usables.
- Almacenamiento: 32,90 GB para el par `.spine.gguf` + `.v2.stmoe` en el mismo directorio; se recomienda NVMe (probado con KIOXIA BG5 DRAM-less Gen3 x4).
- CPU recomenada: x86_64 Linux con AVX2 (las instrucciones de compilación requieren `CPU_STRATAMOE` en llama.cpp); 6 hilos (`-t 6`) es la configuración medida.
- No cabe en consumible tipo tarjeta gráfica como opción: no hay ruta CUDA descrita; en máquinas de 16 GB o más el autor afirma que la caché de expertos calientes se amplía automáticamente con `--cache auto`.
- Despliegue: exclusivamente StrataMoE v4 o superior (runtime parcheado de llama.cpp del propio autor); un llama.cpp estándar sin `CPU_STRATAMOE` no puede cargar `.spine.gguf`.
- Latencia y throughput medidos: prefill 14,85-15,31 tok/s, decode 2,84-3,75 tok/s en el portátil de referencia; en interactivo, 2,6-3,3 tok/s de decode con ~0,35 ms/tok de E/S PLE.
- Nota de memoria: el autor recomienda cerrar pestañas pesadas del navegador o usar ventanas de contexto de 2048-4096 con `--reserve 900` para dejar margen a la caché de expertos calientes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad que permitan comparar el modelo en tareas estándar. La comparación siguiente se limita a características técnicas conocidas:

| Modelo | Parámetros | Activos | Contexto | Formato / offload | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-StrataMoE | 55,52B (nombre: 35B-A3B) | ~3B | No disponible | GGUF spine + `.v2.stmoe` en NVMe; offload de expertos y PLE | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 55,52B | ~3B | No disponible | Safetensors / GGUF estándar en RAM | Apache-2.0 | Hugging Face oficial |
| Qwen4-35B-A3B-GGUF (ggml-org) | 55,52B | ~3B | No disponible | GGUF `Q4_K_M` en 3 shards (~32,9 GB) | Apache-2.0 | Hugging Face |
| Qwen3 MoE (referencia citada en la model card) | No disponible | No disponible | No disponible | GGUF, spine residente de ~1,5 GiB | No disponible en esta ficha | No disponible |

## Limitaciones y advertencias

- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el aviso de licencia del modelo base Qwen/Qwen4-35B-A3B antes de producción.
- Dependencia dura de un fork: `.spine.gguf` no carga en llama.cpp estándar ni en Ollama, vLLM, TGI u otros runtimes habituales; hace falta StrataMoE v4+ compilado para Linux x86_64 AVX2.
- Aviso de la model card sobre la etiqueta `lossless`: el modo `exact` es sin pérdida bit a bit (4,00 bpw), pero los modos `adaptive` (2,66 bpw) y `bitaudit` (2,63 bpw) trabajan por debajo y no garantizan la misma fidelidad; la propia tabla muestra la caída de la "tasa de acierto base" del 38,4% al 26,7% entre `adaptive` y `exact`.
- Rendimiento muy bajo para uso interactivo: 2,6-3,75 tok/s de decode y ~5,6-5,8 tok/s de prefill superan la velocidad de lectura humana, pero quedan lejos de un servicio de baja latencia.
- Dependencia crítica del NVMe: el throughput depende del almacenamiento; la model card solo documenta una unidad Gen3 x4 concreta en un equipo concreto.
- Consumo de RAM ajustado en 8 GiB: con 7,03 GiB usables y un spine de 3,03 GiB, el margen para sistema operativo, navegador y cachés es estrecho; se documenta error de memoria al cargar con otros runtimes u offloaders.
- Idiomas limitados a inglés y chino; el comportamiento en español no está documentado.
- Riesgo de alucinación: no hay evaluación de calidad ni de tasas de alucinación; en el ejemplo interactivo de conocimiento factual el autor solo describe cualitativamente que la respuesta es exacta.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad o seguridad.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la captura, y el README aparece truncado en la sección de instalación; el soporte comunitario es nulo y el autor es un único contribuidor.
- El nombre del repositorio (35B-A3B) no coincide con los 55,52B totales declarados en la model card, lo que puede confundir en cálculos de presupuesto de hardware.
- Requiere `--reserve 900` y, según los ejemplos, ventanas de contexto de 2048-4096; no hay datos de contexto máximo real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Asystemoffields/Qwen4-35B-A3B-StrataMoE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos fuente GGUF (ggml-org): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime y código fuente StrataMoE v4: https://github.com/asystemoffields/stratamoe
