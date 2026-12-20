# loom-draft/DavidAU-Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-loom

## Resumen

`loom-draft/DavidAU-Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M del modelo `DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF`. No es un modelo nuevo ni un reentrenamiento: el autor, `loom-draft`, genera los programas `.loom` y el `model.json` con la herramienta `loom-port` a partir del GGUF original, sin modificar los pesos. El objetivo es ejecutar ese checkpoint en hardware AMD Strix Halo (APUs con memoria unificada) mediante el servidor `loom-serve`, que expone una API compatible con OpenAI.

El modelo subyacente pertenece a la familia Qwen3.6 de 27B parametros, en una variante de fine-tuning comunitario de DavidAU orientada a eliminar filtros de contenido ("Uncensored", "Heretic") y con fusion de adaptadores ("Fable-Fusion-711"). El paquete es relevante ahora porque demuestra el estado incipiente del ecosistema Loom: un runtime alternativo a llama.cpp para GPUs AMD, con mediciones publicadas frente a llama.cpp ROCm y un aviso explicito de que el runtime es un "draft" que aun no sirven las versiones publicadas de hrx-loom 0.3.0 ni Lemonade.

La ficha describe tanto el paquete Loom como, en la medida en que la informacion disponible lo permite, el modelo GGUF subyacente. Muchos datos del modelo base (arquitectura exacta, dataset, benchmarks) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.6; el paquete no detalla la arquitectura) |
| Parametros totales | 27B (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete Loom sirve ese preset concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB segun la API de Hugging Face (el paquete referencia el GGUF externo) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El paquete no contiene informacion sobre la arquitectura del modelo subyacente ni sobre su entrenamiento. Por el nombre del checkpoint base (`Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP`) se infiere que se trata de un modelo Qwen3.6 de 27B parametros sometido a un proceso de fine-tuning y fusion de adaptadores por parte de DavidAU, con el objetivo declarado de reducir los rechazos ("uncensored") y combinar capacidades de varios adaptadores ("Fable-Fusion-711"). El sufijo "MTP" sugiere la presencia de una cabeza de prediccion multi-token en el modelo original, pero la model card del paquete Loom indica explicitamente que el GGUF servido no incluye cabeza MTP y que no existe un drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

La innovacion tecnica del paquete es de despliegue, no de modelado: `loom-port` (commit `85a695125d`) genera programas `.loom` y un `model.json` a partir del GGUF sin intervencion de un LLM en el bucle, dirigidos al runtime ROCm/hrx-system (commit `cffb8e5e85`). El preset de Loom fija contexto de 40.960 tokens, `max_tokens` de 4.096 y una sola peticion concurrente, con opciones de espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de prompts largos: el preset admite hasta 40.960 tokens por peticion, con prefill medido hasta 32k tokens.
- Tool calling: no determinado en la model card del paquete.
- Razonamiento / modo thinking: no determinado; la model card no confirma si el modelo base usa etiquetas think ni si estan activas.
- Vision: no soportada por Loom, aunque la model card indica que el modelo original si tiene capacidad de entrada de imagen.
- Audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Multilingue: no disponible (idiomas no declarados en la informacion proporcionada).
- Concurrencia: limitada a 1 peticion simultanea en el preset.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta disenado para ejecutar un modelo de 27B cuantizado en Q4_K_M sobre memoria unificada de Strix Halo mediante `loom-serve`, evitando depender de CUDA. Es adecuado si el objetivo es validar el runtime Loom en hardware AMD.
- Evaluacion comparativa de runtimes: sirve para reproducir el benchmark publicado frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) con el mismo GGUF y los mismos prompts, util para decidir que motor usar en produccion sobre AMD.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 268,6 tok/s a 32k tokens, permite resumir o extraer informacion de documentos extensos en una sola peticion, aunque el throughput de decodificacion (3,6-3,8 tok/s) limita la longitud de la respuesta.
- Prototipado de asistentes conversacionales sin filtros: la variante "Uncensored/Heretic" del modelo base esta orientada a casos donde se requiere menor tasa de rechazo en dominios creativos o de analisis de contenido sensible, siempre que se cumplan las politicas de uso del desplegador.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores existentes que esperen ese contrato, con la limitacion de una sola peticion concurrente.
- Investigacion sobre cuantizacion Q4_K_M en modelos de 27B: permite medir la degradacion de calidad y el rendimiento de Q4_K_M en un modelo de esa escala sobre hardware integrado AMD.
- Banco de pruebas de empaquetado `.loom`: util para desarrolladores que quieran validar `loom-port` y el formato de paquetes Loom con un checkpoint real de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm en AMD Strix Halo (DevLab Dispatch, limite de 85 W):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 3,8 | -69 % |
| Decode tok/s, contexto 2k | 3,8 | -68 % |
| Decode tok/s, contexto 32k | 3,6 | -66 % |
| Prefill tok/s, documento 1k | 362,3 | +8 % |
| Prefill tok/s, documento 2k | 402,1 | +17 % |
| Prefill tok/s, documento 8k | 405,7 | +17 % |
| Prefill tok/s, documento 16k | 365,1 | +9 % |
| Prefill tok/s, documento 32k | 268,6 | -13 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner y mismos prompts; Loom con espera activa; medianas de 3 sesiones; sin ajuste fino de parametros en ninguno de los dos motores; argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Medicion del 2026-12-19 en un runner AMD Strix Halo (X2-LA03-S01-D04), Linux, hrx-loom `loom-serve` desde loom-port `85a695125d`. El roofline no se calculo.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Un modelo de 27B en Q4_K_M ocupa aproximadamente 15-16 GB de pesos; el paquete esta pensado para memoria unificada de Strix Halo, por lo que el requisito real depende de la configuracion de la APU y del pool fijo de Loom.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el hardware de referencia medido. No hay datos para NVIDIA (A100, H100, RTX 4090) ni para otras GPUs AMD.
- Cabe en GPU de consumo: no confirmado; el paquete esta orientado a Strix Halo, no a GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (via `hrx-loom` 0.3.0 o build desde loom-port `85a695125d` con Bazel) y Lemonade (`lemonade pull`). El aviso de runtime draft indica que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado.
- Latencia y throughput: decode de 3,6-3,8 tok/s y prefill de 268,6-405,7 tok/s segun longitud de contexto, medidos en Strix Halo a 85 W. El decode es entre un 66 % y un 69 % mas lento que llama.cpp ROCm.
- Concurrencia: 1 peticion concurrente en el preset; el benchmark de 4 streams no tiene valor medido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base, por lo que la comparativa se limita a aspectos de despliegue y disponibilidad.

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm | Modelo base DavidAU (GGUF) |
|---|---|---|---|
| Parametros | 27B (segun nombre) | 27B (segun nombre) | 27B (segun nombre) |
| Contexto | 40.960 tokens (preset) | 65.536 tokens configurado (`-c 65536`) | no disponible |
| Cuantizacion | Q4_K_M | Q4_K_M | Q4_K_M y otras del repo base |
| Decode tok/s (Strix Halo) | 3,6-3,8 | ~11-12 (inferido del margen -66/-69 %) | no disponible |
| Prefill tok/s (Strix Halo) | 268,6-405,7 | inferior en 1k-16k, superior en 32k | no disponible |
| Licencia | MIT | MIT | MIT (segun este paquete) |
| Formato | `.loom` + `model.json` | GGUF | GGUF |
| Madurez del runtime | draft, requiere build especifico | estable (b1412) | n/a |

No hay informacion disponible sobre otros modelos comparables de la misma categoria (27B, cuantizacion Q4_K_M, orientados a inferencia local en AMD) en la busqueda proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con loom-port `85a695125d` contra hrx-system `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Rendimiento de decodificacion muy inferior a llama.cpp: entre un 66 % y un 69 % menos de tok/s en decode en Strix Halo, segun las mediciones del propio autor.
- Sin evidencia de correccion de kernels: la puerta `kernel_tests` figura como "no evidence"; no hay pruebas unitarias publicadas de los kernels generados frente a implementaciones de referencia.
- Capacidades no determinadas: tool calling, modo de razonamiento y muestreo figuran como "not determined" en la model card.
- Vision no soportada en Loom aunque el modelo original la tenga.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Concurrencia limitada a 1 peticion; el benchmark de 4 streams no tiene valor medido.
- Contexto efectivo limitado a 40.960 tokens por el preset, inferior a los 65.536 configurados en la comparacion con llama.cpp.
- Modelo "Uncensored/Heretic": el fine-tuning busca reducir rechazos, lo que aumenta el riesgo de generar contenido inapropiado o sesgado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay evaluaciones de calidad publicadas para el modelo base en la informacion disponible.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base es un fine-tuning comunitario de Qwen3.6 y conviene verificar las condiciones del modelo original antes de desplegar en produccion.
- Tamano del repo reportado como 0,0 GB: el paquete no incluye los pesos, solo referencias al GGUF externo; hay que descargar el checkpoint base por separado.
- Los resultados de busqueda web proporcionados no son relevantes (corresponden a Loom, la herramienta de grabacion de video, y a la marca de ropa Loom); no aportan informacion tecnica sobre este modelo.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50546039053
