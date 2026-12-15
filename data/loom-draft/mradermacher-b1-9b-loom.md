# loom-draft/mradermacher-B1-9B-loom

## Resumen

`loom-draft/mradermacher-B1-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `mradermacher/B1-9B-GGUF`, concretamente el fichero `B1-9B.Q4_K_M.gguf`. El autor del paquete es `loom-draft`, y el modelo base procede de `mradermacher`, que a su vez deriva de un modelo de 9.000 millones de parametros (prefijo `B1-9B`, probablemente de Schneewolflabs, segun el identificador `schneewolflabs/B1-9B` usado en el ejemplo de peticion). La generacion del paquete se realizo con la herramienta `loom-port` (commit `40c6eb6cf9`), sin bucle de LLM en el proceso.

El interes de esta ficha no esta en el modelo en si (que es un GGUF cuantizado Q4_K_M de 9B, con capacidad de entrada de imagen segun la pipeline `image-text-to-text` declarada en Hugging Face), sino en el runtime: Loom es una pila de inferencia orientada a GPUs AMD (ROCm/hrx-system) pensada para Strix Halo, y este paquete incluye mediciones comparativas frente a llama.cpp ROCm en el mismo hardware. La licencia es MIT y el repositorio ocupa 0,0 GB en el momento de la consulta.

Conviene subrayar que se trata de un **runtime en borrador**: los programas se generaron contra una revision de `hrx-system` que no esta incluida en la version publicada `hrx-loom 0.3.0`, por lo que Lemonade y `loom-serve` de esa release no pueden servirlos todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF; modelo base de 9B, arquitectura no detallada en la informacion) |
| Parametros totales | 9.000 millones (segun el nombre `B1-9B`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete distribuye unicamente esa cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | `mradermacher/B1-9B-GGUF` |
| Maximo de tokens de salida | 4.096 (`max_tokens` del preset) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Tool calling | No determinado |
| Modo razonamiento | No determinado |
| Decodificacion especulativa | No aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO). Lo unico verificable es que el checkpoint original es un GGUF cuantizado en Q4_K_M de un modelo de 9B, y que la pipeline declarada en Hugging Face es `image-text-to-text`, lo que indica que el modelo upstream acepta imagenes como entrada, aunque el runtime Loom no las soporta en esta version.

La innovacion tecnica relevante de este paquete no es del modelo sino del runtime: Loom compila programas especificos para el checkpoint (generados por `loom-port`) y los ejecuta sobre ROCm/hrx-system en GPUs AMD. El paquete permite dos modos de espera de finalizacion en GPU: espera activa (`completion_spin_ns=4294967295`, que consume CPU mientras hay trabajo en vuelo) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`), que reserva la memoria del preset por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con hasta 4.096 tokens de salida.
- Capacidad multimodal (imagen) presente en el modelo upstream, pero **no expuesta** por Loom en esta version.
- Tool calling: no determinado en la informacion disponible.
- Razonamiento o modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter para este modelo).
- Concurrencia: limitada a 1 peticion simultanea en el preset.
- Idiomas: no disponible.

## Casos de uso

- **Evaluacion de la pila Loom en GPUs AMD Strix Halo**: el paquete sirve para medir el rendimiento real de Loom frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con margenes documentados de +2 % en decodificacion con prompt corto y +10 % en prefill de 1k tokens.
- **Desarrollo de kernels y portabilidad de runtimes**: util para desarrolladores que trabajan en `loom-port` o `hrx-system`, ya que permite reproducir los tests de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) contra una referencia de llama.cpp.
- **Inferencia local en equipos con GPU AMD**: el modelo Q4_K_M de 9B es de tamano moderado y puede ejecutarse en un equipo de escritorio con GPU AMD integrada de gama alta (Strix Halo), sin depender de CUDA.
- **Asistentes conversacionales de contexto medio**: con 40.960 tokens de ventana y 4.096 de salida, encaja en tareas de resumen de documentos largos o chat sobre ficheros extensos, siempre que no se requiera concurrencia.
- **Prototipado de APIs compatibles con OpenAI**: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que ya hablan ese protocolo sin adaptadores adicionales.
- **Punto de partida para empaquetar otros GGUF en Loom**: el flujo `loom-port` documentado aqui es replicable para otros checkpoints cuantizados, lo que lo convierte en una referencia practica para quien quiera portar modelos a esta pila.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S01-D08), limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1408` con los mismos prompts y el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +2 % |
| Decode tok/s, contexto 2k | 39,0 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1146,6 | +10 % |
| Prefill tok/s, documento 2k | 1150,2 | +7 % |
| Prefill tok/s, documento 8k | 1100,0 | +1 % |
| Prefill tok/s, documento 16k | 1036,2 | -2 % |
| Prefill tok/s, documento 32k | 920,7 | -5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones (mediana de 4 muestras para decode_2k, una muestra para el resto); sin barrido de ajustes en ninguno de los dos motores; argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion realizada el 2026-12-15. Roofline no calculado.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; un GGUF Q4_K_M de 9B ocupa aproximadamente 5-6 GB de pesos, mas la memoria del pool de contexto configurado (`--pool_backing=fixed` reserva el preset completo por adelantado).
- **GPU recomendadas**: el paquete esta orientado a AMD Strix Halo (ROCm/hrx-system); las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- **Consumer GPU**: no se documenta compatibilidad con GPUs NVIDIA/CUDA; el runtime es especifico de AMD.
- **Opciones de despliegue**: `loom-serve` (con `hrx-loom[hf]==0.3.0` y `loom-fetch`), Lemonade (`lemonade pull loom-draft/mradermacher-B1-9B-loom`), o compilando `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- **Latencia y throughput**: 39,8 tok/s de decodificacion con prompt corto y 1146,6 tok/s de prefill con documento de 1k tokens en Strix Halo a 85 W.
- **Advertencia de despliegue**: la release publicada `hrx-loom 0.3.0` y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-B1-9B-loom` | 9B | 40.960 tokens | `.loom` + GGUF Q4_K_M | MIT | Runtime Loom para AMD Strix Halo; sin tool calling ni vision confirmados |
| `mradermacher/B1-9B-GGUF` | 9B | no disponible | GGUF | MIT (heredada) | Checkpoint base sin empaquetar; ejecutable en llama.cpp y derivados |
| `schneewolflabs/B1-9B` | 9B | no disponible | no disponible | no disponible | Modelo upstream referenciado en el ejemplo de peticion; con capacidad de imagen |

No se dispone de datos de rendimiento de calidad (benchmarks) para ninguno de los tres, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- **Runtime en borrador**: los programas `.loom` se generaron contra una revision de `hrx-system` no incluida en `hrx-loom 0.3.0`; Lemonade y la release publicada no pueden servirlos. Hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- **Sin evidencia de correctitud**: los cuatro tests de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card. No hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- **Concurrencia limitada a 1 peticion**: no es adecuado para cargas con varios usuarios simultaneos sin escalar instancias.
- **Sin vision en Loom**: aunque el modelo upstream acepta imagenes, el runtime no las soporta.
- **Tool calling y modo razonamiento no determinados**: no se puede asumir su funcionamiento en produccion sin verificacion previa.
- **Especifico de hardware AMD**: no hay soporte documentado para CUDA; el despliegue en NVIDIA no esta cubierto.
- **Sesgos y alucinacion**: no hay informacion publicada sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base.
- **Idiomas**: no disponible; no se puede garantizar cobertura multilingue.
- **Licencia MIT**: permite uso comercial, pero el modelo base y el checkpoint GGUF de `mradermacher` pueden tener condiciones adicionales no detalladas aqui.
- **Repositorio vacio en apariencia**: el tamano del repo figura como 0,0 GB, lo que sugiere que los pesos no estan alojados directamente en este repositorio y se obtienen via `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/mradermacher-B1-9B-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/B1-9B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/49553390094
- Fichero info.json con throughput y fuentes de medicion: https://huggingface.co/loom-draft/mradermacher-B1-9B-loom/blob/main/info.json
