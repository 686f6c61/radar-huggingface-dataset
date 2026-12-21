# loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom

## Resumen

`loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom` no es un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ccore/Qwen3.5-4B-3D-Coder`, en cuantizacion `Q4_K_M`. Lo publica el usuario `loom-draft` y su proposito es servir ese GGUF concreto sobre GPUs AMD, en particular el acelerador Strix Halo, mediante el runtime `hrx-loom` y su servidor `loom-serve`. La generacion se hizo con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle.

El modelo subyacente es un Qwen3.5 de 4.000 millones de parametros afinado para tareas de codigo ("3D-Coder" segun el nombre del checkpoint base), con una ventana de contexto declarada de 40.960 tokens por peticion en este paquete. La relevancia de esta ficha radica en que documenta un caso de portabilidad de inferencia a hardware AMD consumer/workstation: el paquete expone una API compatible con OpenAI (`/v1/chat/completions`) y publica mediciones de throughput frente a llama.cpp ROCm sobre el mismo GGUF y el mismo equipo.

Se trata, sin embargo, de un runtime en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, y de que las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) no tienen evidencia registrada. Es, por tanto, material de evaluacion tecnica, no una opcion lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 4B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); no se publican safetensors en este repo |
| Modelo base | ccore/Qwen3.5-4B-3D-Coder |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 182 / 0 |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente corresponde a la familia Qwen3.5, un transformer decoder-only de 4.000 millones de parametros afinado por `ccore` para generacion de codigo. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o con variantes de atencion lineal), ni sobre el proceso de entrenamiento: no hay datos publicados en la informacion disponible acerca de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento.

Lo diferencial de este repositorio no es el modelo sino el runtime. `loom-port` compila el grafo del GGUF a programas `.loom` especificos para el backend AMD, y `loom-serve` los ejecuta con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete no incluye cabezal MTP ni drafter, por lo que la decodificacion especulativa queda marcada como no aplicable. Tampoco hay evidencia de que el runtime exponga modo de razonamiento o tool calling: ambas filas aparecen como "not determined".

## Capacidades

- Generacion de texto y codigo en un modelo de 4B afinado para programacion (capacidad heredada del checkpoint base `ccore/Qwen3.5-4B-3D-Coder`).
- Servidor HTTP con API compatible con OpenAI en `/v1/chat/completions`, consumible con `curl` o cualquier cliente OpenAI.
- Contexto de hasta 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Concurrencia limitada a una unica peticion simultanea.
- Tool calling / function calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream la soporta segun la propia model card.
- Entrada o salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter publicado para este modelo exacto).
- Muestreo: no determinado.

## Casos de uso

- Asistente de codigo integrado en la GPU de un equipo AMD Strix Halo: el paquete permite levantar un servidor compatible con OpenAI en local y consultarlo desde un IDE o un script, sin depender de CUDA ni de servicios en la nube.
- Evaluacion comparativa de runtimes de inferencia: al usar exactamente el mismo GGUF que las pruebas de llama.cpp ROCm, sirve para medir de forma controlada el rendimiento de Loom frente a llama.cpp en tareas de prefill y decode.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 2.875,8 tok/s en documentos de 2k tokens, es adecuado para resumir o analizar ficheros de codigo y documentacion extensos en una estacion de trabajo.
- Prototipado de pipelines de generacion de codigo en entornos con GPU AMD: la API compatible con OpenAI permite sustituir un cliente cloud por uno local sin reescribir la capa de integracion.
- Banco de pruebas de cuantizacion Q4_K_M: util para estudiar la perdida de calidad de la cuantizacion de 4 bits en un modelo de codigo de 4B sobre hardware AMD.
- Investigacion sobre portabilidad de kernels: el paquete y sus puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) son el material de partida para validar la fidelidad numerica de los kernels generados frente a las referencias de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se publican mediciones de throughput del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 69,7 | +4 % |
| Decode tok/s, contexto 2k | 67,0 | +3 % |
| Decode tok/s, contexto 32k | 49,8 | +1 % |
| Prefill tok/s, documento 1k | 2823,1 | +63 % |
| Prefill tok/s, documento 2k | 2875,8 | +57 % |
| Prefill tok/s, documento 8k | 2611,2 | +41 % |
| Prefill tok/s, documento 16k | 2047,3 | +19 % |
| Prefill tok/s, documento 32k | 1380,8 | -7 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia declarada: misma GGUF, mismo runner y mismas prompts; Loom con espera activa; mediana de 3 sesiones; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`; ruido de la misma ejecucion estimado en +-3 %, por lo que los margenes de +1 % a +4 % en decode deben considerarse empates. Medicion del 2026-12-19 en un runner X2-LA03-S02-D04. El techo roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del checkpoint (4B en Q4_K_M, aproximadamente 2,5-3 GB de pesos) mas la cache KV para 40.960 tokens, el consumo previsible se situa en el rango de 4-8 GB, aunque la cifra exacta no esta publicada.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), validada en runners AMD DevLab Dispatch a 85 W.
- Otras GPU: no se han publicado mediciones en A100, H100 ni RTX 4090; el backend es AMD (`amdgpu://`) y no hay evidencia de soporte CUDA.
- Cabe en GPU consumer: si, en APUs AMD Strix Halo; no hay datos para GPUs consumer NVIDIA.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom`) y `loom-fetch`. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven todavia estos programas: hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Latencia y throughput: 69,7 tok/s de decode en prompt corto, 49,8 tok/s con 32k de contexto y hasta 2.875,8 tok/s de prefill en documentos de 2k tokens, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom | 4B | 40.960 tokens (preset) | MIT | Paquete Loom en HF, runtime en borrador | Solo backend AMD; sin benchmarks de calidad publicados |
| ccore/Qwen3.5-4B-3D-Coder | 4B | no disponible | no disponible | Checkpoint base en HF | Es el modelo upstream; el paquete Loom no lo modifica |
| Qwen3.5-4B (familia general) | 4B | no disponible | no disponible | HF | Referencia de la familia; no se dispone de datos de esta version concreta |
| llama.cpp ROCm b1412 sobre el mismo GGUF | 4B | 65.536 configurado en la comparativa | MIT (runtime) | Publico | Alternativa de ejecucion: pierde hasta un 63 % en prefill de 1k frente a Loom, pero gana un 7 % en prefill de 32k |

No se dispone de comparativas de calidad (benchmarks de codigo) frente a otros modelos de 4B, por lo que la comparacion se limita a parametros, contexto, licencia y rendimiento del runtime.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", de modo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia de una sola peticion: no apto para cargas con multiples usuarios simultaneos sin escalado horizontal.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la soporta.
- Tool calling, modo de razonamiento y muestreo sin determinar; no deben asumirse en produccion.
- Decodificacion especulativa no disponible para este modelo exacto (sin cabezal MTP ni drafter).
- El margen de rendimiento frente a llama.cpp en decode (+1 % a +4 %) esta dentro del ruido declarado de +-3 %, y en prefill de 32k Loom es un 7 % mas lento.
- Hardware restringido a AMD (`amdgpu://`); sin datos de funcionamiento en NVIDIA.
- Sesgos y riesgo de alucinacion del modelo base: no documentados en la informacion disponible; al ser un modelo de 4B afinado para codigo, cabe esperar mayor propension a errores en tareas fuera de dominio.
- Licencia MIT declarada en la model card, pero la licencia del checkpoint base `ccore/Qwen3.5-4B-3D-Coder` no se detalla en la informacion disponible; conviene verificarla antes de uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta verificado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom
- Modelo base: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50542835641
- Fichero info.json del paquete: https://huggingface.co/loom-draft/ccore-Qwen3.5-4B-3D-Coder-loom/blob/main/info.json
