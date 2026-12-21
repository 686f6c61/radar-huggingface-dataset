# loom-draft/unsloth-LFM2.5-24B-A2B-loom

## Resumen

LFM2.5-24B-A2B es un modelo de lenguaje de la familia LFM2.5 de Liquid AI, distribuido en formato GGUF por Unsloth. El identificador indica una arquitectura MoE (Mixture of Experts) con 24.000 millones de parametros totales y aproximadamente 2.000 millones de parametros activos por token (A2B). El checkpoint de referencia es `unsloth/LFM2.5-24B-A2B-GGUF`, en cuantizacion `UD-Q4_K_XL`.

Este repositorio concreto, `loom-draft/unsloth-LFM2.5-24B-A2B-loom`, no es un modelo nuevo sino un paquete de despliegue para el runtime Loom de AMD (ROCm/hrx-system), orientado a GPUs Strix Halo. Contiene programas `.loom` y una tarjeta `model.json` generados automaticamente con la herramienta `loom-port` a partir del GGUF sin modificar. Su relevancia radica en que permite servir el modelo con un runtime alternativo a llama.cpp sobre hardware AMD integrado, con mediciones de rendimiento publicadas frente a llama.cpp ROCm.

El paquete esta marcado como runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia sin compilar `loom-serve` desde el commit concreto de loom-port indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el identificador A2B; detalles de la arquitectura base no disponibles) |
| Parametros totales | 24B (segun el identificador del modelo) |
| Parametros activos | ~2B (segun el identificador A2B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json` para el runtime Loom) |

## Arquitectura y entrenamiento

El identificador del modelo indica una arquitectura de mezcla de expertos (MoE) con 24.000 millones de parametros totales y unos 2.000 millones activos por token. La model card del paquete Loom no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card original de Liquid AI, que no esta incluida en la informacion disponible.

El paquete Loom en si no modifica los pesos: genera programas `.loom` y una tarjeta `model.json` para el checkpoint GGUF `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf` mediante `loom-port` (generador automatico, sin LLM en el bucle). El runtime expone una API compatible con OpenAI en `/v1/chat/completions`, con 1 peticion concurrente y un limite de 4.096 tokens de salida por defecto (preset `max_tokens`). La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Tool calling: estado "no determinado" en la model card del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Razonamiento con esfuerzo configurable: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter publicado).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion concurrente.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete esta disenado para `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed`, lo que permite servir el modelo en equipos con memoria unificada AMD sin depender de CUDA.
- Evaluacion de runtimes alternativos a llama.cpp: el paquete incluye mediciones comparativas frente a llama.cpp ROCm b1413 con el mismo GGUF y las mismas prompts, util para decidir que motor usar en produccion sobre Strix Halo.
- Procesamiento de documentos largos de hasta ~32k tokens: los benchmarks de prefill muestran 1.743 tok/s a 32k tokens y 2.136 tok/s a 16k, adecuado para resumir o extraer informacion de documentos extensos en una sola peticion.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/unsloth-LFM2.5-24B-A2B-loom` como via rapida de despliegue (sujeto al aviso de runtime en borrador).
- Pruebas de conformidad numerica: el paquete define gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) para validar que la salida codiciosa coincide con la referencia de llama.cpp, util en pipelines de validacion de runtimes.
- Despliegue con limite de salida controlado: el preset fija `max_tokens` a 4.096, adecuado para respuestas acotadas en entornos con presupuesto de latencia fijo.

## Benchmarks y rendimiento

Mediciones del paquete Loom frente a llama.cpp ROCm b1413, sobre AMD DevLab Dispatch Strix Halo a 85 W, mismo GGUF y mismas prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 101,2 | +9 % |
| Decode tok/s, contexto 2k | 99,2 | +9 % |
| Decode tok/s, contexto 32k | 64,8 | -5 % |
| Prefill tok/s, documento 1k | 1.945,8 | -20 % |
| Prefill tok/s, documento 2k | 2.242,7 | -4 % |
| Prefill tok/s, documento 8k | 2.492,3 | -3 % |
| Prefill tok/s, documento 16k | 2.136,0 | -7 % |
| Prefill tok/s, documento 32k | 1.743,3 | -15 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es un GGUF de 24B en cuantizacion UD-Q4_K_XL, que en la practica ronda los 13-14 GB de pesos, pero la model card no publica cifra de memoria.
- GPU objetivo: AMD Strix Halo (memoria unificada), medido en runners AMD DevLab Dispatch con limite de potencia de 85 W.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado especificamente para el runtime Loom sobre ROCm (`amdgpu://`).
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port) y Lemonade (`lemonade pull loom-draft/unsloth-LFM2.5-24B-A2B-loom`).
- Throughput medido: 101,2 tok/s en decode con prompt corto, 99,2 tok/s a 2k de contexto y 64,8 tok/s a 32k; prefill entre 1.743 y 2.492 tok/s segun longitud del documento.
- Latencia: no disponible de forma explicita.
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa) y `--pool_backing=fixed` (pool de memoria fijo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B (este paquete Loom) | 24B totales, ~2B activos | 40.960 tokens | MIT | Hugging Face, runtime Loom (borrador) | Paquete de despliegue para AMD Strix Halo |
| LFM2.5-24B-A2B GGUF (Unsloth) | 24B totales, ~2B activos | no disponible | MIT | Hugging Face | Checkpoint base sin empaquetar; sirve con llama.cpp |
| llama.cpp ROCm b1413 (motor, no modelo) | n/a | 65.536 configurado en el benchmark | MIT (llama.cpp) | GitHub | Referencia de rendimiento en las mediciones del paquete |

No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Correctitud sin evidencia: los cuatro gates (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card; no hay validacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con multiples usuarios.
- Limite de salida de 4.096 tokens por defecto (preset `max_tokens`).
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no se debe asumir su funcionamiento en produccion sin validacion previa.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Sin datos de sesgos ni de riesgo de alucinacion en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la ausencia de gates de correctitud son caveats operativos importantes.
- Mediciones realizadas en runners AMD DevLab Dispatch que difieren entre sesiones; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-LFM2.5-24B-A2B-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (GitHub Actions): https://github.com/loom-fun/loom-port/actions/runs/50664492354
