# loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom

## Resumen

`loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado en Q4_K_M `DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF`. El autor del paquete es `loom-draft`, que lo ha generado con la herramienta `loom-port` (sin LLM en el bucle) contra el runtime ROCm `hrx-system`. No es un modelo nuevo: es un artefacto de empaquetado y portabilidad para AMD Loom.

El interés practico reside en que permite servir un modelo de 27B (etiquetado Qwen3.8) sobre GPU AMD Strix Halo mediante el stack Loom, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete declara un contexto de 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida definido en el preset.

La relevancia es acotada y experimental: el propio autor advierte de que se trata de un runtime en borrador (draft), que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo, y que las mediciones de rendimiento muestran una decodificacion entre un 66 % y un 68 % inferior a llama.cpp ROCm en el mismo hardware, aunque el prefill es hasta un 22 % superior en documentos de 2k a 8k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado Qwen3.8-27B; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Peticiones concurrentes | 1 |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Descargas / likes | 208 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-20 |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura del modelo base. El checkpoint de origen se identifica como `Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF`, un fine-tune publicado por DavidAU sobre un modelo etiquetado como Qwen 3.8 de 27B, en formato GGUF cuantizado Q4_K_M. El sufijo `MTP` del nombre sugiere multi-token prediction, pero la model card del paquete Loom indica explicitamente que el GGUF no incluye cabeza MTP y que no hay drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no es aplicable en las mediciones.

No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del fine-tune. El paquete Loom en si no modifica el checkpoint ("unmodified GGUF checkpoint"): solo aporta los programas de ejecucion generados por `loom-port` (commit `85a695125d`) contra `ROCm/hrx-system` (commit `cffb8e5e85`), con backports de runtime.

## Capacidades

- Generacion de texto conversacional a traves de API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con prefill medido hasta 32k tokens de documento.
- Concurrencia limitada a 1 peticion simultanea (segun la tabla de features).
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "not determined" en la model card.
- Razonamiento / thinking mode: estado "not determined" en la model card.
- Reasoning effort: estado "not determined" en la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Muestreo: estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local sobre AMD Strix Halo: el paquete esta disenado para servir el modelo en GPU AMD Strix Halo mediante `loom-serve` o Lemonade, con un preset ya configurado (`completion_spin_ns=4294967295`, `--pool_backing=fixed`). Es adecuado cuando el objetivo es evaluar el stack Loom frente a llama.cpp en el mismo hardware.
- Procesamiento de documentos largos con prefill intensivo: el prefill de Loom supera a llama.cpp entre un 8 % y un 22 % en documentos de 1k a 16k tokens (385,0 tok/s en 1k; 422,5 tok/s en 8k), lo que lo hace interesante para cargas donde el coste dominante es la ingestion de prompts largos y no la generacion.
- Integracion en pipelines existentes con cliente OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente compatible con OpenAI sin adaptadores propios, aunque con concurrencia de 1 peticion.
- Prototipado de agentes conversacionales de un solo hilo: el contexto de 40.960 tokens permite mantener conversaciones multi-turno largas en un unico flujo, siempre que no se necesite paralelismo.
- Evaluacion comparativa de runtimes: el paquete incluye una metodologia de benchmark reproducible (mediana de 3 sesiones, mismo runner DevLab, mismos prompts) util para comparar Loom frente a llama.cpp ROCm en tareas de decode y prefill.
- Banco de pruebas de portabilidad GGUF a Loom: sirve para validar el generador `loom-port` sobre un checkpoint de 27B cuantizado en Q4_K_M y detectar regresiones del runtime antes de que se publique una version estable de `hrx-loom`.

## Benchmarks y rendimiento

Mediciones publicadas en la model card del paquete Loom. Entorno: AMD DevLab Dispatch Strix Halo runners a 85 W de limite de potencia; comparacion contra llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF, mismo runner, mismos prompts y sin ajuste fino de parametros en ninguno de los dos motores. Valores: mediana de 3 sesiones. Margen frente al mejor llama.cpp calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 3,9 | -68 % |
| Decode tok/s, contexto 2k | 3,8 | -68 % |
| Decode tok/s, contexto 32k | 3,6 | -66 % |
| Prefill tok/s, documento 1k | 385,0 | +15 % |
| Prefill tok/s, documento 2k | 406,9 | +18 % |
| Prefill tok/s, documento 8k | 422,5 | +22 % |
| Prefill tok/s, documento 16k | 363,8 | +8 % |
| Prefill tok/s, documento 32k | 268,4 | -14 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia relevantes: no hubo drafting en ningun motor (sin cabeza MTP en el GGUF ni drafter publicado); cada motor se cargo una sola vez para las filas de un solo flujo; argumentos de llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`; Loom servido con espera activa (`completion_spin_ns=4294967295`); roofline no calculado. Medicion realizada el 2026-12-20 sobre AMD Strix Halo (runner DevLab Dispatch X2-LA03-S04-D08), Linux, `hrx-loom` `loom-serve` desde `loom-port` `85a695125d` (`hrx-system` `cffb8e5`).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La seccion de correctitud de la model card no reporta evidencia para `kernel_tests` ni para `golden` (comparacion de tokens greedy y top-5 log-probs contra llama.cpp sobre el mismo GGUF).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El checkpoint es de 27B en cuantizacion Q4_K_M, y las mediciones se han hecho sobre AMD Strix Halo (memoria unificada), no sobre GPU discreta con VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (unico hardware con mediciones publicadas en la model card, en runners DevLab Dispatch a 85 W). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el unico entorno validado es Strix Halo con memoria unificada.
- Opciones de despliegue:
  - `loom-serve` desde `hrx-loom[hf]==0.3.0`, con la advertencia de que las versiones publicadas no sirven estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
  - Lemonade (`lemonade pull loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom`), sujeta a la misma limitacion de version de runtime.
  - No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (llama.cpp aparece solo como referencia de comparacion sobre el GGUF de origen).
- Latencia y throughput: decode de 3,6 a 3,9 tok/s segun longitud de contexto; prefill de 268,4 a 422,5 tok/s segun tamano del documento. Con espera activa del GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

## Comparativa con modelos similares

La informacion disponible solo permite comparar el runtime Loom frente a llama.cpp ROCm ejecutando el mismo GGUF. No hay datos de otros modelos de la misma categoria.

| Criterio | Paquete Loom (este repo) | llama.cpp ROCm `b1412` sobre el mismo GGUF |
|---|---|---|
| Modelo | Qwen3.8-27B Cold-Fusion GAIN V1.1 (Q4_K_M) | Identico |
| Hardware de medida | AMD Strix Halo, 85 W | AMD Strix Halo, 85 W |
| Decode, prompt corto | 3,9 tok/s | ~68 % superior (segun margen publicado) |
| Decode, contexto 32k | 3,6 tok/s | ~66 % superior |
| Prefill, documento 8k | 422,5 tok/s | ~22 % inferior |
| Prefill, documento 32k | 268,4 tok/s | ~14 % superior |
| API | OpenAI-style `/v1/chat/completions` | Servidor propio de llama.cpp |
| Concurrencia | 1 peticion | Configurable via `-np` |
| Estado | Runtime en borrador | Version estable publicada |
| Licencia | MIT | No aplica (motor) |

Alternativas de modelo de tamano similar (27B, cuantizacion Q4_K_M): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` y requieren un `loom-serve` compilado desde ese mismo commit. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Rendimiento de decodificacion muy inferior a llama.cpp ROCm en el mismo hardware: entre un 66 % y un 68 % menos de tokens por segundo en todas las longitudes de contexto medidas.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de produccion con varios usuarios en paralelo.
- Salida maxima de 4.096 tokens por peticion segun el preset, aunque el contexto de entrada sea de 40.960 tokens.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.
- Sin evidencia de correctitud: la model card no reporta resultados para `kernel_tests` ni para la comparacion `golden` contra llama.cpp (tokens greedy y top-5 log-probs). No hay garantia publicada de que las salidas coincidan con las de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo figuran como "not determined".
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue sin verificacion.
- Licencia MIT: permite uso comercial, pero el modelo base es un fine-tune de terceros (DavidAU) sobre un modelo etiquetado Qwen 3.8; conviene revisar las condiciones del checkpoint de origen antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card.
- El repositorio figura con 0.0 GB de tamano en los metadatos de Hugging Face, lo que no refleja el peso real de un modelo de 27B; hay que verificar la descarga completa antes de desplegar.
- Las mediciones se han hecho en runners DevLab que varian entre sesiones y con un unico backend valido en algunas filas, lo que reduce la comparabilidad fina de los margenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-loom
- Checkpoint GGUF de origen: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1-NM-DAU-NEO-MAX-MTP-GGUF
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm `hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50546042622
