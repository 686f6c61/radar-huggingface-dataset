# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y un `model.json`) para el checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.i1-Q4_K_M.gguf`, generado con la herramienta `loom-port` a partir del repositorio de mradermacher. El modelo subyacente es un Qwen3-Coder-30B-A3B-Instruct de arquitectura MoE (30.000 millones de parametros totales, aproximadamente 3.000 millones activos) en una variante "abliterated" publicada por huihui-ai, orientada a eliminar rechazos en la generacion de codigo y contenido tecnico.

El paquete esta pensado para ejecutarse en GPUs AMD Strix Halo mediante el runtime `hrx-loom` (version 0.3.0 o superior) y el servidor `loom-serve`, exponiendo una API compatible con OpenAI en `/v1/chat/completions`. Su interes practico esta en las mediciones publicadas frente a llama.cpp ROCm: con 86,7 tok/s en decodificacion de prompt corto (+10 % respecto al mejor llama.cpp) y 75,8 tok/s con 2k de contexto, aunque pierde hasta un 28 % en decodificacion a 32k de contexto.

El repositorio es un "draft runtime": el README advierte explicitamente de que los programas generados dependen de un commit concreto de `loom-port` (`85a695125d`) y de `hrx-system` (`cffb8e5e85`), y de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos ficheros sin compilar `loom-serve` desde ese commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen3-Coder-30B-A3B) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 30.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura del checkpoint `Qwen3-Coder-30B-A3B-Instruct`. El checkpoint original proviene de Qwen3-Coder-Instruct y ha pasado por dos transformaciones: primero una variante "abliterated" de huihui-ai, que modifica los pesos para reducir el comportamiento de rechazo, y despues una cuantizacion `i1` (imatrix) a Q4_K_M publicada por mradermacher.

Este repositorio no aporta entrenamiento adicional: es un port de ese GGUF al formato Loom, generado por `loom-port` sin bucle de LLM. La ficha del autor no detalla datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) del modelo original, y no indica si la variante abliterated conserva las capacidades de razonamiento y tool calling del Qwen3-Coder original. El paquete tampoco incluye cabecera MTP ni drafter, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto y de codigo en el modelo base (Qwen3-Coder), segun el nombre del checkpoint.
- API compatible con OpenAI en `/v1/chat/completions` mediante `loom-serve`.
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Salida maxima de 4.096 tokens por peticion.
- Tool calling / function calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no aplicable segun la tabla de features del autor.
- Decodificacion especulativa: no aplicable (sin MTP ni drafter).
- Vision: no aplicable.
- Audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistencia de codigo en local sobre GPU AMD Strix Halo: el paquete permite servir el modelo Qwen3-Coder cuantizado a Q4_K_M con `loom-serve` y consumirlo desde un editor o CLI mediante la API OpenAI-compatible, sin depender de CUDA ni de servicios en la nube.
- Evaluacion comparativa de runtimes AMD: el repositorio incluye mediciones frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF y los mismos prompts, por lo que sirve como referencia reproducible para decidir entre Loom y llama.cpp en Strix Halo.
- Generacion de codigo con contenido tecnico sensible: la variante abliterated reduce los rechazos en consultas de seguridad, pentesting o analisis de malware, escenarios donde el modelo Instruct original suele negarse; conviene usarla con controles propios.
- Procesado de documentos largos (hasta ~32k tokens): el prefill medido es de 1.035,9 tok/s a 16k y 659,8 tok/s a 32k, suficiente para resumir o analizar ficheros de codigo extensos en un solo paso.
- Prototipado con Lemonade: el README documenta `lemonade pull` para integrar el paquete en el flujo de Lemonade, aunque advierte de que la version publicada de Lemonade todavia no puede servirlo.
- Benchmarking de infraestructura: los datos publicados (decode, prefill por tamanos de contexto, 4 streams) permiten validar configuraciones de memoria (`--pool_backing=fixed`) y espera activa (`completion_spin_ns=4294967295`) en runners AMD DevLab Dispatch.
- Despliegue experimental en produccion interna: con una sola peticion concurrente y 4.096 tokens de salida, es adecuado para uso individual o equipos pequenos, no para alta concurrencia.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en AMD Strix Halo (DevLab Dispatch, limite de 85 W), comparando Loom frente a llama.cpp ROCm `b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,7 | +10 % |
| Decode tok/s, contexto 2k | 75,8 | +5 % |
| Decode tok/s, contexto 32k | 26,6 | -28 % |
| Prefill tok/s, documento 1k | 1.711,7 | -1 % |
| Prefill tok/s, documento 2k | 1.713,3 | +4 % |
| Prefill tok/s, documento 8k | 1.480,9 | +1 % |
| Prefill tok/s, documento 16k | 1.035,9 | -9 % |
| Prefill tok/s, documento 32k | 659,8 | -19 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (4 muestras para decode_2k, una muestra para el resto), cliente cronometrando Loom y servidor cronometrando llama.cpp, sin ajuste fino de parametros en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-20 en el runner X2-LA03-S01-D01. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint es un Q4_K_M de un modelo de 30B, lo que en la practica requiere del orden de 18-20 GB, aunque el autor no publica cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun las mediciones en runners DevLab Dispatch a 85 W.
- No hay datos de compatibilidad con NVIDIA (A100, H100, RTX 4090) ni con consumer GPU de gama media; el runtime `hrx-loom` se describe como especifico para AMD (`amdgpu://`).
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `85a695125d` de `loom-port`) y Lemonade (`lemonade pull`), con la advertencia de que la version publicada de Lemonade todavia no sirve estos programas.
- Ajustes recomendados por el autor: `completion_spin_ns=4294967295` (espera activa, consume CPU mientras la GPU trabaja) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: 86,7 tok/s de decode en prompt corto, 26,6 tok/s a 32k de contexto, 1.711,7 tok/s de prefill a 1k y 659,8 tok/s a 32k (ver tabla de benchmarks).
- Concurrencia maxima: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este paquete (Qwen3-Coder-30B-A3B abliterated, Q4_K_M, Loom) | 30B totales / 3B activos | 40.960 tokens (preset) | MIT | Paquete Loom para AMD Strix Halo |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF | 30B totales / 3B activos | no disponible | MIT (segun este repo) | GGUF generico, sirve en llama.cpp |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B totales / 3B activos | no disponible | no disponible | Checkpoint oficial de Qwen, sin abliteration |
| llama.cpp ROCm `b1412` con el mismo GGUF | 30B totales / 3B activos | 65.536 tokens (`-c 65536`) | MIT (llama.cpp) | Runtime generico para AMD ROCm |

La diferencia frente a las alternativas no esta en el modelo sino en el runtime: Loom gana un 10 % en decode corto y un 4 % en prefill de 2k, pero pierde un 28 % en decode a 32k y un 19 % en prefill de 32k frente a llama.cpp. El contexto configurado en Loom (40.960 tokens) es inferior al que permite llama.cpp en la comparativa (65.536).

## Limitaciones y advertencias

- Runtime en estado draft: los programas dependen de `loom-port` `85a695125d` y `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin compilar `loom-serve` desde ese commit.
- La variante abliterated elimina o reduce los rechazos del modelo Instruct original, lo que implica un mayor riesgo de generar contenido inapropiado o inseguro; no es apta para despliegues publicos sin filtros propios.
- Riesgo de alucinacion: no hay datos de evaluacion de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; la cuantizacion Q4_K_M y la modificacion abliterated pueden degradar el rendimiento respecto al modelo original.
- El autor no publica evidencia de correccion: la puerta `kernel_tests` figura como "no evidence" y la puerta `golden` (comparacion de tokens greedy y top-5 log-probs frente a llama.cpp) aparece truncada en el README.
- Tool calling y muestreo figuran como "not determined" en la tabla de features; no hay garantia de que el servidor exponga correctamente estas capacidades.
- Contexto limitado a 40.960 tokens por peticion y concurrencia de una sola peticion, insuficiente para cargas de produccion multi-usuario.
- Rendimiento degradado en contextos largos (26,6 tok/s a 32k, -28 % frente a llama.cpp).
- Compatibilidad limitada a AMD Strix Halo con ROCm; no hay datos de otros aceleradores.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- La licencia MIT figura en los metadatos del paquete, pero la licencia del modelo base Qwen3-Coder no se detalla en la informacion proporcionada; conviene verificar las condiciones del checkpoint original antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50597439497
