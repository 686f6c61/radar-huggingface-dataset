# loom-draft/bartowski-Qwen_Qwen3-0.6B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-0.6B-loom` es un paquete de despliegue para AMD Loom (runtime GPU de ROCm/hrx-system) que empaqueta el checkpoint GGUF sin modificar `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de bartowski. No es un modelo nuevo ni un fine-tuning: es una conversion del GGUF a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (solo el generador, sin LLM en el bucle).

El modelo subyacente es Qwen3-0.6B, un transformer denso de la familia Qwen3 de Alibaba, cuantizado en Q4_K_M y orientado a inferencia local en GPUs AMD Strix Halo (APUs con memoria unificada). El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade.

Su relevancia es acotada y experimental: el propio autor lo marca como runtime en borrador (generado contra una revision concreta de hrx-system), con pruebas de correctitud aun sin evidencia y con un unico solicitante concurrente. Es util para quien quiera evaluar el ecosistema Loom sobre Strix Halo con un modelo pequeno y cuantizado, no como sustituto de un despliegue estandar de Qwen3-0.6B en llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), empaquetado como programas `.loom` para AMD Loom |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion (preset del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (programas generados) + `model.json`; GGUF Q4_K_M como origen |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros de la familia Qwen3. Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

El paquete en si no modifica los pesos: toma el GGUF `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de bartowski y lo traduce a programas `.loom` mediante `loom-port` (commit `c78994a957`), compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime. El resultado se sirve con `loom-serve` o Lemonade, con opciones de despliegue como `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU) y `--pool_backing=fixed` (pool de memoria preasignado). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- Contexto de hasta 32.768 tokens por peticion.
- Salida maxima de 4.096 tokens por peticion (preset).
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Razonamiento multi-paso y agentes: no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio y entrada de imagen: no aplicables.
- Decodificacion especulativa: no aplicable.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Evaluacion del runtime Loom en Strix Halo: usar este paquete para medir throughput de decodificacion y prefill frente a llama.cpp ROCm con el mismo GGUF, tal como hace el autor en su tabla de rendimiento (286,8 tok/s en decodificacion de prompt corto, 10.125 tok/s en prefill de 1k).
- Pruebas de integracion de API OpenAI: validar clientes que hablan `/v1/chat/completions` contra un servidor local en GPU AMD antes de migrar a un backend de produccion.
- Prototipado de asistentes conversacionales ligeros: con 0,6B y Q4_K_M cabe en memoria unificada de APU y sirve para iterar prompts y flujos de chat con contexto de hasta 32k tokens.
- Demostraciones en hardware AMD sin CUDA: escenario donde no hay GPU NVIDIA disponible y se quiere un endpoint local compatible con OpenAI sobre ROCm.
- Benchmarking comparativo de engines: el paquete incluye metodologia reproducible (mediana de 6 sesiones, mismas prompts, mismo runner) util para comparar Loom contra llama.cpp ROCm/Vulkan.
- Pruebas de regresion de kernels: aunque las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran sin evidencia, el paquete sirve como caso de prueba para desarrolladores del runtime que quieran ejecutar esas verificaciones.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD DevLab Dispatch Strix Halo (limite de 85 W), frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 286,8 | +6 % |
| Decode tok/s, contexto 2k | 230,3 | +12 % |
| Decode tok/s, contexto 32k | 44,6 | -11 % |
| Prefill tok/s, documento 1k | 10.125,4 | -19 % |
| Prefill tok/s, documento 2k | 10.293,4 | -14 % |
| Prefill tok/s, documento 8k | 6.551,5 | -16 % |
| Prefill tok/s, documento 16k | 4.850,9 | +3 % |
| Prefill tok/s, documento 32k | 3.318,6 | +16 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 6 sesiones por fila (mediana de muestras por sesion: 3 muestras para decode_32k y prefill_8k, 4 para decode_2k, 1 para el resto), sin barrido de ajuste en ninguno de los dos engines, sin drafting en ambos, medicion el 2026-12-17 en runner X2-LA03-S01-D03. Roofline no calculado. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el GGUF Q4_K_M de un modelo de 0,6B ocupa del orden de 0,4-0,5 GB de pesos; el pool de memoria del preset se preasigna con `--pool_backing=fixed`. Cifra exacta no disponible.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validado en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: cabe en cualquier GPU con memoria suficiente para el pool; no hay datos de compatibilidad con NVIDIA en la informacion proporcionada.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/bartowski-Qwen_Qwen3-0.6B-loom`). Requiere build de `loom-serve` desde el commit `c78994a957` de loom-port, ya que hrx-loom 0.3.0 publicado y Lemonade aun no sirven estos programas.
- Latencia y throughput: ver tabla de benchmarks (286,8 tok/s decode en prompt corto; 44,6 tok/s decode a 32k; 10.125 tok/s prefill a 1k).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/bartowski-Qwen_Qwen3-0.6B-loom | 0,6B | 32.768 | `.loom` + `model.json` | MIT | Runtime Loom en borrador, 1 concurrente, correctitud sin evidencia |
| bartowski/Qwen_Qwen3-0.6B-GGUF | 0,6B | 32.768 (segun Qwen3) | GGUF (Q4_K_M y otras) | MIT | Mismo checkpoint en formato estandar, sirve en llama.cpp, Ollama, LM Studio |
| Qwen/Qwen3-0.6B (original) | 0,6B | 32.768 (segun Qwen3) | safetensors | MIT | Pesos originales, sirve en vLLM, TGI, transformers |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit indicado.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence". No hay garantia de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion: no apto para cargas con multiples usuarios simultaneos.
- Tool calling, modo thinking y muestreo: estado no determinado en la model card.
- Modelo pequeno (0,6B): riesgo alto de alucinacion y menor calidad en tareas complejas de razonamiento o codigo frente a modelos mayores de la misma familia.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el aviso de runtime en borrador y la ausencia de pruebas de correctitud desaconsejan produccion sin validacion previa.
- Sin decodificacion especulativa disponible (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-0.6B-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50009916515
