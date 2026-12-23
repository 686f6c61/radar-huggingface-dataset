# loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom

## Resumen

`loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF`, concretamente la variante `DeepSeek-R1-0528-Qwen3-8B-UD-Q4_K_XL.gguf`. El modelo subyacente es DeepSeek-R1-0528-Qwen3-8B, un modelo de 8.000 millones de parametros derivado de Qwen3-8B y destilado con datos de razonamiento de DeepSeek-R1-0528. La conversion la ha realizado el autor `loom-draft` mediante la herramienta `loom-port` (sin LLM en el bucle), apuntando al runtime Loom de AMD (ROCm/hrx-system) para GPU Strix Halo.

El interes de esta ficha no reside en el modelo en si (que es un derivado conocido), sino en el formato de empaquetado: Loom compila los kernels del modelo para el backend ROCm y expone un servidor compatible con la API de OpenAI (`/v1/chat/completions`). El paquete se publica como runtime en borrador: requiere `loom-serve` compilado desde el commit `85a695125d` de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo.

La licencia declarada es MIT. El repositorio ocupa 0,0 GB y no publica pesos en `safetensors`; el artefacto es un paquete Loom que referencia el GGUF original de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B, destilado de DeepSeek-R1-0528); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (configurado en el preset Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de Unsloth); otras cuantizaciones no disponibles en este paquete |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) sobre GGUF `UD-Q4_K_XL`; no incluye `safetensors` |
| Modelo base | `unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF` |
| Runtime | hrx-loom (loom-serve) sobre ROCm/hrx-system, backend AMD Strix Halo |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-0528-Qwen3-8B, un modelo de 8.000 millones de parametros construido sobre Qwen3-8B y ajustado con datos de razonamiento destilados de DeepSeek-R1-0528. La informacion proporcionada no incluye detalles del dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO. El paquete Loom no modifica el checkpoint: segun la model card, se genera a partir del GGUF "unmodified" de Unsloth mediante `loom-port`, que compila los kernels y produce los programas `.loom` y la tarjeta `model.json`.

La innovacion tecnica del paquete es el propio runtime Loom: kernels generados especificamente para el backend ROCm/hrx-system de AMD, con opciones de espera activa (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`). No hay decodificacion especulativa habilitada: la model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un derivado de razonamiento de DeepSeek-R1-0528; la model card del paquete Loom marca "reasoning / thinking" como "not applicable" en el runtime, es decir, el preset no expone un modo de razonamiento separado.
- Codigo y matematicas: capacidades heredadas del modelo base; no verificadas en la informacion proporcionada.
- Tool calling / function calling: marcado como "not determined" en la tabla de features del paquete Loom.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible.
- Vision / audio: no aplicable (el paquete no soporta entrada de imagen ni audio).
- API compatible con OpenAI: si, endpoint `/v1/chat/completions`.
- Muestreo: marcado como "not determined" en la model card.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: el paquete Loom esta disenado para ejecutarse en Strix Halo via ROCm/hrx-system, exponiendo un endpoint compatible con OpenAI que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente.
- Experimentacion con el runtime Loom: util para desarrolladores que quieran evaluar el rendimiento de Loom frente a llama.cpp ROCm en el mismo GGUF y el mismo hardware, con las metricas ya publicadas en la model card.
- Procesamiento de documentos de hasta 40.960 tokens: el preset configura 40.960 tokens de contexto por peticion, adecuado para resumir o analizar documentos largos en una sola pasada, aunque con una sola peticion concurrente.
- Evaluacion de cuantizacion UD-Q4_K_XL: el paquete sirve para medir la calidad y el rendimiento de la cuantizacion dinamica de Unsloth en un modelo de razonamiento de 8.000 millones de parametros.
- Prototipado de asistentes con razonamiento: el modelo base esta destilado de DeepSeek-R1-0528, por lo que puede emplearse en tareas de razonamiento paso a paso, siempre que se valide la calidad frente al modelo original.
- Integracion en pipelines de investigacion sobre inferencia en AMD: el paquete incluye mediciones de prefill y decode en distintos tamanos de contexto (1k a 32k), utiles para planificar cargas de trabajo en Strix Halo.

## Benchmarks y rendimiento

La model card publica comparativas de rendimiento de inferencia de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD Strix Halo (DevLab Dispatch runner X2-LA05-S01-D08, limite de 85 W), con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 42,9 | +1 % |
| Decode tok/s, contexto 2k | 40,2 | +2 % |
| Decode tok/s, contexto 32k | 21,2 | -6 % |
| Prefill tok/s, documento 1k | 1.026,8 | -16 % |
| Prefill tok/s, documento 2k | 852,8 | -29 % |
| Prefill tok/s, documento 8k | 388,0 | -64 % |
| Prefill tok/s, documento 16k | 216,7 | -77 % |
| Prefill tok/s, documento 32k | 107,0 | -86 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; medido el 2026-12-20. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye ademas una tabla de "Correctness" con las puertas `kernel_tests`, `golden`, `compare` y `kl`, todas marcadas como "no evidence" en el fragmento disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo base tiene 8.000 millones de parametros en cuantizacion UD-Q4_K_XL (aproximadamente 4-5 GB de pesos, estimacion orientativa no confirmada en la ficha).
- GPU objetivo: AMD Strix Halo (backend ROCm/hrx-system), segun la model card.
- GPU consumer: no se indica compatibilidad con NVIDIA ni con otras GPU consumer; el paquete esta generado especificamente para el backend ROCm/hrx-system.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput: 42,9 tok/s de decode en prompt corto y 40,2 tok/s a 2k de contexto; prefill de 1.026,8 tok/s en documento de 1k y 107,0 tok/s en documento de 32k (medido en Strix Halo a 85 W).
- Concurrencia: 1 peticion concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom` | 8.000 M | 40.960 tokens (preset Loom) | Paquete Loom sobre GGUF UD-Q4_K_XL | MIT | Runtime en borrador para AMD Strix Halo |
| `unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF` | 8.000 M | no disponible en la informacion proporcionada | GGUF (varias cuantizaciones) | no disponible en la informacion proporcionada | Checkpoint original del que deriva este paquete |
| `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` | 8.000 M | no disponible en la informacion proporcionada | safetensors (formato habitual) | no disponible en la informacion proporcionada | Modelo base de DeepSeek destilado sobre Qwen3-8B |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento del modelo con alternativas de la misma categoria. La comparativa se limita a parametros, formato, contexto configurado y licencia.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Correctness sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la informacion disponible, por lo que no hay garantia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion concurrente, lo que restringe el uso en produccion con multiples usuarios.
- Maximo de 4.096 tokens de salida en el preset, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling no determinado; no se debe asumir soporte de function calling sin validacion previa.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Sin vision ni audio: no aplicable en este paquete.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue del modelo base a partir de esta ficha.
- Rendimiento de prefill significativamente inferior a llama.cpp en documentos largos (hasta -86 % en 32k), lo que penaliza cargas de trabajo con prompts extensos.
- Sesgos y riesgo de alucinacion: no se han documentado en la informacion proporcionada; el modelo base es un derivado de razonamiento y debe validarse antes de uso en produccion.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar la licencia de `deepseek-ai/DeepSeek-R1-0528-Qwen3-8B` antes de uso comercial.
- El paquete no incluye pesos `safetensors`; depende del GGUF de Unsloth referenciado.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/DeepSeek-R1-0528-Qwen3-8B-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de DevLab Dispatch con las mediciones: https://github.com/loom-fun/loom-port/actions/runs/50656570361
- `info.json` con throughput y techos roofline: https://huggingface.co/loom-draft/unsloth-DeepSeek-R1-0528-Qwen3-8B-loom/blob/main/info.json
