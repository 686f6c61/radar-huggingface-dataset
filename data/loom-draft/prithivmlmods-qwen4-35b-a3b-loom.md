# loom-draft/prithivMLmods-Qwen4-35B-A3B-loom

## Resumen

`loom-draft/prithivMLmods-Qwen4-35B-A3B-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `prithivMLmods/Qwen4-35B-A3B-GGUF`, en su variante de cuantizacion `Q5_K_S`. No es un modelo entrenado desde cero ni un fine-tune: es una adaptacion de runtime orientada a GPUs AMD Strix Halo (APU con memoria unificada) que traduce el grafo del GGUF a programas Loom ejecutables sobre ROCm/hrx-system.

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que explica su nombre A3B. El paquete esta pensado para servir el modelo con `loom-serve` o mediante Lemonade con una API compatible con OpenAI (`/v1/chat/completions`).

Su relevancia es acotada pero clara: es un artefacto experimental ("draft runtime") que demuestra una via alternativa a llama.cpp para inferencia local de un MoE grande en hardware AMD integrado, con mejoras medidas de hasta el 16-25 % en decodificacion, aunque con un prefill mucho mas lento. La publicacion es de diciembre de 2026 y tiene un uso muy reducido (56 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base declara contexto mayor, no disponible en la informacion |
| Tipos de cuantizacion | Q5_K_S (GGUF); otras variantes disponibles en el repo base, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura Mixture of Experts: 35B parametros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. El paquete Loom no modifica los pesos: `loom-port` (commit `85a695125d`) compila el GGUF `Qwen4-35B-A3B.Q5_K_S.gguf` a programas Loom y genera una tarjeta `model.json` con el preset de ejecucion. El proceso de generacion es puramente estatico ("the generator alone, no LLM in the loop").

No hay informacion en la documentacion proporcionada sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base Qwen4-35B-A3B empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas del modelo original (atencion lineal, decodificacion especulativa, cabezas MTP). Si se indica que el GGUF no incluye cabeza MTP y que no existe drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica en las mediciones.

La innovacion del paquete reside en el runtime: ejecucion sobre ROCm/hrx-system con espera activa de completions GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), optimizaciones orientadas a APUs Strix Halo con memoria unificada.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y matematicas: capacidad esperable del modelo base Qwen4-35B-A3B, aunque no se documenta explicitamente en la informacion disponible.
- Generacion de codigo: capacidad esperable del modelo base, no verificada en esta ficha.
- Tool calling / function calling: estado "not determined" en la tabla de features del paquete.
- Modo de razonamiento o thinking: estado "not determined"; no se confirma soporte de etiquetas think ni de control de esfuerzo de razonamiento.
- Entrada de imagen: el modelo base la soporta, pero Loom no la implementa en este paquete (marcado como no soportado).
- Audio: no aplica.
- Multilingue: no disponible; no se declaran idiomas en los metadatos.
- Concurrencia: 1 peticion concurrente.
- Limite de salida: 4.096 tokens (`max_tokens` del preset).
- Contexto por peticion: 40.960 tokens.

## Casos de uso

- Asistente conversacional local en un PC con APU AMD Strix Halo: servir el modelo con `loom-serve` o Lemonade y exponer una API compatible con OpenAI para un chat de uso personal o de equipo pequeno, aprovechando que el MoE de 3B activos cabe en memoria unificada con cuantizacion Q5_K_S.
- Procesamiento de documentos largos hasta 40k tokens: resumen, extraccion de entidades o preguntas y respuestas sobre contratos o informes, aunque el prefill lento (175-180 tok/s) penaliza documentos extensos frente a llama.cpp.
- Prototipado de agentes con tool calling: el modelo base es candidato razonable, pero el soporte de function calling en este paquete esta sin determinar, por lo que requiere validacion previa antes de usarlo en produccion.
- Evaluacion comparativa de runtimes en hardware AMD: el paquete incluye mediciones frente a llama.cpp ROCm y sirve como banco de pruebas para medir decodificacion en Strix Halo con cargas de 2k y 32k de contexto.
- Generacion de codigo en local para desarrolladores con GPU AMD integrada: uso interactivo con respuestas de hasta 4.096 tokens, adecuado para autocompletado y explicacion de fragmentos, no para tareas de contexto masivo.
- Investigacion sobre compilacion de GGUF a programas nativos: el repositorio `loom-port` y este paquete permiten estudiar como se traduce un grafo MoE cuantizado a kernels ROCm sin pasar por llama.cpp.
- Despliegue en entornos sin GPU NVIDIA: alternativa para equipos con APU AMD que no pueden usar CUDA, con la salvedad de que el runtime esta en estado draft.

## Benchmarks y rendimiento

Mediciones publicadas en la model card, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts (mediana de 3 sesiones, 2026-12-20):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,9 | +16 % |
| Decode tok/s, contexto 2k | 59,2 | +16 % |
| Decode tok/s, contexto 32k | 59,7 | +25 % |
| Prefill tok/s, documento 1k | 180,2 | -82 % |
| Prefill tok/s, documento 2k | 179,1 | -83 % |
| Prefill tok/s, documento 8k | 178,1 | -85 % |
| Prefill tok/s, documento 16k | 176,7 | -84 % |
| Prefill tok/s, documento 32k | 175,1 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, es decir, sin evidencia registrada de equivalencia numerica frente a la referencia de llama.cpp.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Con 35B parametros en Q5_K_S (aproximadamente 5,5-6 bits por peso) el peso ronda los 24-26 GB, mas overhead de contexto; en Strix Halo se usa memoria unificada, no VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado y el hardware de las mediciones. No hay soporte documentado para NVIDIA ni para GPUs AMD discretas.
- GPU de consumo: cabe en equipos con APU Strix Halo de 128 GB de memoria unificada; no cabe en GPUs de consumo con 24 GB o menos en esta cuantizacion.
- Opciones de despliegue: `loom-serve` (instalacion via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la version publicada 0.3.0 no sirve estos programas y hay que compilar desde el commit `85a695125d` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/prithivMLmods-Qwen4-35B-A3B-loom`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 59-61 tok/s y prefill de 175-180 tok/s segun las mediciones anteriores, con 1 peticion concurrente.
- Concurrencia: 1 peticion simultanea; el rendimiento con 4 streams no se midio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `loom-draft/prithivMLmods-Qwen4-35B-A3B-loom` | 35B totales / 3B activos | 40.960 tokens (preset Loom) | MIT | Paquete Loom para Strix Halo |
| `prithivMLmods/Qwen4-35B-A3B-GGUF` (base) | 35B totales / 3B activos | no disponible | MIT | GGUF para llama.cpp y otros runtimes |
| Qwen4-35B-A3B original (Qwen) | 35B totales / 3B activos | no disponible en esta informacion | no disponible en esta informacion | Pesos originales del modelo base |

La comparativa de rendimiento frente a llama.cpp ROCm se detalla en la seccion de benchmarks: Loom gana en decodificacion (+16 % a +25 %) y pierde claramente en prefill (-82 % a -85 %). No hay datos de comparacion con otros modelos MoE de tamano similar (por ejemplo, familias Mixtral o DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Estado draft: los programas se generaron con `loom-port` commit `85a695125d` contra `hrx-system` `cffb8e5e85`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia. Requiere compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence"; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill muy lento: entre el 82 % y el 85 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos o documentos extensos.
- Concurrencia limitada a 1 peticion; no apto para servidores multiusuario.
- Sin soporte de imagen aunque el modelo base la tenga; sin soporte de audio.
- Tool calling, modo de razonamiento y muestreo sin determinar.
- Contexto efectivo limitado a 40.960 tokens por el preset, aunque el modelo base pueda soportar mas.
- Licencia MIT en el paquete; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial, ya que no se detalla en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la model card; son los habituales de un modelo de lenguaje de este tipo y deben evaluarse por caso de uso.
- Idiomas soportados no declarados; no hay garantia de calidad multilingue.
- Hardware muy especifico: solo AMD Strix Halo con ROCm; no hay soporte para CUDA ni para GPUs AMD discretas documentado.
- Uso muy reducido y reciente (56 descargas, 0 likes, publicado en diciembre de 2026): poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/prithivMLmods-Qwen4-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/prithivMLmods/Qwen4-35B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch run): https://github.com/loom-fun/loom-port/actions/runs/50627583359
