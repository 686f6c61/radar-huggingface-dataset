# frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-l

## Resumen

Swift-1.5-Qwen3.8-Flash-Next radiance2-tier-l es una cuantizacion GPTQ de seis bits de los expertos enrutados del modelo base `ukisai/Swift1.5-Qwen3.8-Flash-Next`, publicada por el usuario frank8465. El checkpoint original en BF16 ocupa 335,3 GiB y esta version lo reduce a 146,13 GiB (0,44x) manteniendo en BF16 la columna vertebral, el delta-net, los mixers, la cabeza de lenguaje y la torre de vision.

La cuantizacion se distribuye en el formato propietario `.rad` (radiance 2.x), pensado exclusivamente para motores radiance 2.3.0 sobre GPU AMD RDNA4 (`gfx1201`) con ROCm. No es compatible con GGUF ni safetensors, lo que restringe su uso a entornos de inferencia AMD muy concretos: dos R9700 en tensor-parallel 2, con placement `expert_tiered` y cache KV en bf16.

Su relevancia reside en que demuestra una via practica para servir modelos MoE de mas de 300 GiB en hardware consumer/prosumer AMD mediante cuantizacion selectiva de expertos (w6nl64 con rotacion Hadamard), decodificacion especulativa con un draft head de 2 bits y una tabla n-gram en fp8. La evidencia de precision reportada (KL medio de 0,007070 y ratio de perplejidad de 1,00911 frente a la referencia BF16) permite evaluar el compromiso precision/tamano con datos reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con delta-net, mixers, torre de vision y cabeza de lenguaje) |
| Parametros totales | no disponible (checkpoint BF16 de 335,3 GiB; 51 488 pesos en el contenedor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo; la configuracion de servicio usa `max-model-len: 16384` |
| Tipos de cuantizacion | GPTQ w6nl64 (6 bits, grupo 64) en expertos enrutados; BF16 en el resto; fp8 de escala fija en tabla n-gram; u2 en draft head |
| Idiomas soportados | en |
| Licencia | swift-open-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.rad` (contenedor radiance 2.x; no compatible con GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo base es un MoE con modulos `ffn_gate_up_exps` y `ffn_down_exps` por bloque, ademas de una delta-net, mixers, cabeza de lenguaje y torre de vision. La cuantizacion conserva en BF16 todos los tensores excepto los expertos enrutados: 50 176 pesos de experto se codifican como `w6nl64` (6 bits con codebook no lineal, grupo de 64 columnas, escala FP8 E4M3 por grupo y segundo nivel en f32, con rotacion Hadamard de 128 puntos y transformada FWHT). Los otros 1 308 pesos permanecen en BF16, hay una tabla n-gram en fp8 de escala fija y un draft head en `u2` para decodificacion especulativa.

La receta GPTQ consta de 19 reglas ordenadas y se calibro con `calib.jsonl` (10 030 535 tokens, 1 294 prompts, fragmentos de 8 192 tokens), con mezcla code 0.45 / prose 0.30 / tool-calls 0.25, semilla 20261006 y plantilla Froggeric v22.5. La grabacion de gramaticas produjo 24 768 ficheros RADGRAM2 (41 GiB) sobre 2x R9700 con `tp: 2` y `expert_tiered`. En este build no hay expertos protegidos: todos los expertos enrutados estan a seis bits.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Razonamiento y codigo: la mezcla de calibracion dedicada a codigo (0.45) sugiere soporte para tareas de programacion, aunque no se publican benchmarks.
- Tool calling / function calling: la mezcla de calibracion incluye un 25% de tool-calls, lo que indica que el checkpoint se ajusto pensando en ese caso de uso.
- Capacidades multimodales: la torre de vision se mantiene en BF16, por lo que el modelo conserva la rama visual del checkpoint base.
- Decodificacion especulativa: incluye un draft head en 2 bits y una tabla n-gram (opcionalmente en disco) que aceleran la generacion.
- Modo de evaluacion KL integrado en el motor (modo KL de radiance) para medir deriva frente a BF16.
- No hay informacion sobre modo "thinking", audio ni capacidades de agentes multi-paso mas alla de lo que implica el tool calling.

## Casos de uso

- Servicio de generacion de texto en ingles sobre GPU AMD RDNA4: el contenedor `.rad` se carga en radiance 2.3.0 con `tp: 2` sobre dos R9700, aprovechando el `expert_tiered` y el `weights-disk-tier` para servir un MoE de 146 GiB sin linea de A100/H100.
- Asistentes de programacion en herramientas internas: la mezcla de calibracion con 0,45 de codigo y 0,25 de tool-calls hace que el checkpoint sea adecuado para autocompletado y generacion de funciones en editores o CLIs.
- Pipelines de function calling en produccion: el soporte de tool-calls del modelo, junto con la plantilla de chat usada (Froggeric v22.5), permite integrarlo en agentes que invocan APIs.
- Analisis de imagenes en tareas internas: la torre de vision en BF16 permite seguir usando entradas visuales si el motor expone la ruta multimodal.
- Prototipado de investigacion sobre cuantizacion MoE: la receta, los ficheros `artifacts/kld-*.json` y los scripts permiten reproducir la medicion de KL y experimentar con otras combinaciones de bits y grupos.
- Benchmarking de inferencia AMD vs. NVIDIA: al ser un contenedor especifico para RDNA4, sirve para comparar rendimiento de radiance con vLLM o llama.cpp sobre el mismo modelo base.
- Generacion de texto con decodificacion especulativa en entornos con poca VRAM: el draft head de 2 bits y la tabla n-gram en disco reducen la latencia sin aumentar la huella de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La unica evidencia de calidad es la medicion KL del motor frente a la referencia BF16 sobre 50 235 posiciones de un corpus de 197 documentos:

| Metrica | Valor |
|---|---|
| KL medio | 0,007070 |
| KL mediana | 0,000501 |
| KL p90 | 0,0185 |
| KL p99 | 0,1014 |
| KL p99.9 | 0,5000 |
| KL max | 2,896 |
| Top-1 | 98,642 % |
| Ratio de perplejidad | 1,00911 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo pesa 156,9 GB (146,13 GiB de pesos) y la configuracion de servicio usa `host-pool-mib: 110000` con `weights-disk-tier: true`, por lo que parte de los pesos se descargan a disco y el pool de host reserva unos 110 GiB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`), en configuracion `tp: 2` segun la receta del autor. No es compatible con NVIDIA en radiance 2.3.0.
- Cabe en consumer GPU: solo en GPUs RDNA4 con suficiente VRAM combinada; en R9700 individuales no es viable sin offload a disco.
- Opciones de despliegue: radiance 2.3.0 (`docker.io/stilldeadcode/radiance:2.3.0`, digest `sha256:7d18847e...`) con `tp: 2`, `tp-wire: exact`, `placement: expert_tiered`, `max-model-len: 16384`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 0`. No compatible con vLLM, llama.cpp, Ollama ni TGI (formato `.rad` propio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-Flash-Next radiance2-tier-l | 51 488 pesos (146,13 GiB en `.rad`) | no disponible (servicio a 16 384) | `.rad` (radiance 2.x) | swift-open-license-1.0 | AMD RDNA4 (gfx1201) | 56 descargas, 0 likes |
| `ukisai/Swift1.5-Qwen3.8-Flash-Next` (BF16) | no disponible (335,3 GiB) | no disponible | safetensors | swift-open-license-1.0 | multiples GPU | base cuantizado |
| Otros MoE cuantizados en GPTQ w6 | no disponible | no disponible | GGUF / safetensors | variable | NVIDIA/x86 | no disponible |

Alternativas cercanas no se documentan en la informacion proporcionada. El modelo base BF16 es la unica referencia comparable directa.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo radiance 2.3.0 sobre AMD RDNA4 (`gfx1201`). No funciona en NVIDIA, Apple Silicon ni CPU.
- Idioma: solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Formato no estandar: `.rad` no es interoperable con GGUF ni safetensors, lo que dificulta su integracion en stacks habituales.
- Licencia: swift-open-license-1.0 con etiqueta `other`; revisar los terminos exactos antes de uso comercial.
- Riesgo de alucinacion: es un modelo de texto base; no se proporcionan evaluaciones de factualidad.
- Precision: la cuantizacion de expertos a 6 bits introduce una deriva medible (KL medio 0,007070, p99 0,1014, max 2,896), aceptable para la mayoria de tareas pero no equivalente a BF16 en tareas sensibles.
- Decodificacion especulativa: el draft head de 2 bits no debe interpretarse como parte del modelo de salida; afecta al ratio de aceptacion, no a la distribucion final.
- Requisitos de memoria: 146,13 GiB de pesos mas cache KV BF16; necesita configuracion `expert_tiered` y offload a disco, lo que penaliza la latencia.
- No hay benchmark publico del propio checkpoint; la unica evidencia es la medicion KL del autor, sin validacion independiente.
- Recuento de descargas y likes muy bajo (56/0), sin comunidad que valide el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Swift-1.5-Qwen3.8-Flash-Next-radiance2-tier-l
- Modelo base: https://huggingface.co/ukisai/Swift1.5-Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/ukisai/Swift-Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen de contenedor: `docker.io/stilldeadcode/radiance:2.3.0` (digest `sha256:7d18847e2ea028de3d9e6306191e05e113c7c5258e3f12026aa14fba91ff2cd7`)
- Evidencia y scripts: `artifacts/summary.md`, `artifacts/kld-tier-l.json`, `artifacts/kld-tier-l-protected.json`, `artifacts/rad-info.txt`, `artifacts/dtype-census.txt`, `scripts/*.recipe`, `scripts/*.yaml`, `scripts/*.sh` en el repositorio del modelo.
