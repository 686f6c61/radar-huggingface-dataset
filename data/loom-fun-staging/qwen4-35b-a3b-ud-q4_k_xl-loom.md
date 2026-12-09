# loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor `loom-fun-staging` a partir del checkpoint GGUF sin modificar `unsloth/Qwen4-35B-A3B-GGUF`, en su variante de cuantizacion `UD-Q4_K_XL`. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de empaquetado que traduce los pesos GGUF de Qwen4-35B-A3B a kernels y presets optimizados para ejecutarse sobre el runtime `loom-serve` en GPUs AMD concretas, el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB).

El modelo subyacente, Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parametros totales y 3000 millones activos por token, segun se deduce de la nomenclatura A3B. Incluye capacidades multimodales de entrada de imagen (pipeline `image-text-to-text`, proyector `mmproj-BF16.gguf`), modo de razonamiento configurable, tool calling y decodificacion especulativa mediante MTP (multi-token prediction) con profundidad 2 por defecto.

Su relevancia ahora es practica: permite servir un MoE de 35B con vision y contexto nativo de hasta 1 048 576 tokens en hardware AMD de consumo y estaciones de trabajo, sin CUDA, con una API compatible con OpenAI. La licencia MIT y la disponibilidad del GGUF original lo hacen apto para experimentacion y despliegue comercial, aunque el paquete Loom en si esta pensado para el ecosistema `hrx-loom`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal image-text-to-text |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | Nativa: 1 048 576 tokens. Strix Halo: 1 048 576 tokens por peticion. Radeon AI PRO R9700: 229 376 tokens por peticion (limitado por 32 GB) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, unsloth dynamic quant); proyector de vision en BF16 (`mmproj-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (dos shards: `Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf` y `00002`), empaquetado como programa `.loom` + `model.json` |
| Salida maxima | 65 536 tokens (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | MTP, profundidad 2 por defecto (profundidad 3 en R9700); drafter del mismo GGUF |
| GPUs objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon AI PRO R9700 (gfx1201, 32 GB) |
| Runtime | `loom-serve` (paquete `hrx-loom[hf]==0.3.0`), tambien via Lemonade |

## Arquitectura y entrenamiento

La informacion disponible no describe el entrenamiento del modelo base Qwen4-35B-A3B: no se indican numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. Lo unico confirmado es que se trata de un MoE con 35B totales y 3B activos, con soporte multimodal de imagen y un modo de razonamiento (thinking) activado por defecto y regulable mediante `reasoning_effort` en tres niveles (low, high, xhigh; por defecto high).

La innovacion tecnica del paquete Loom no esta en los pesos, que son identicos al GGUF de unsloth, sino en la capa de ejecucion: kernels generados para las arquitecturas AMD gfx1151 y gfx1201, un pool de memoria de tamano fijo (`--pool_backing=fixed`) que se reserva por adelantado, espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y decodificacion especulativa MTP con profundidad configurable. El paquete incluye ademas una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida contra una referencia de llama.cpp registrada sobre el mismo GGUF; en el momento de la publicacion, ninguna de estas puertas estaba re-medida.

## Capacidades

- Generacion de texto y razonamiento con modo thinking opcional, activado por defecto y desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Control del esfuerzo de razonamiento mediante `reasoning_effort` (low, high, xhigh).
- Entrada de imagenes en estilo OpenAI (`image_url`), con proyector `mmproj-BF16.gguf`.
- Tool calling / function calling en formato OpenAI (`tools` y `tool_calls`).
- Bucles de agente multiturno con reutilizacion de historial y renderizado exacto del prompt.
- Decodificacion especulativa MTP integrada, con salida identica a la de la decodificacion no especulativa segun la puerta `spec` disenada para verificarlo.
- API compatible con OpenAI (`/v1/chat/completions`) y hasta 4 peticiones concurrentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Audio: no aplicable segun la model card.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1 048 576 tokens de contexto en Strix Halo, el modelo puede mantener conversaciones multiturno con historial completo y documentacion de producto adjunta sin truncar.
- Analisis de documentos largos con imagenes: informes escaneados, contratos o manuales tecnicos donde se combinan paginas de texto e imagenes, usando la entrada multimodal y el contexto extendido.
- Agentes de automatizacion con herramientas: el soporte de tool calling en formato OpenAI y el bucle de agente verificado permiten encadenar llamadas a APIs internas, busquedas y calculos en varios pasos.
- Asistente de codigo en local: un MoE de 3B activos ofrece latencia baja por token en hardware AMD de estacion de trabajo, adecuado para autocompletado y explicacion de codigo sin salir de la maquina.
- Razonamiento con esfuerzo configurable: tareas de clasificacion o extraccion con `reasoning_effort: low` para reducir coste, y auditoria o planificacion con `xhigh` cuando se requiere mayor profundidad.
- Despliegue en estaciones AMD sin CUDA: equipos con Radeon AI PRO R9700 que necesitan servir un modelo multimodal con API OpenAI sin depender de NVIDIA; el preset limita el contexto a 229 376 tokens para caber en 32 GB.
- Prototipado e investigacion en Strix Halo: portatiles y mini-PC con Ryzen AI Max+ 395 que requieren inferencia local de un modelo de 35B con vision para experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp para este paquete "no se han vuelto a medir" tanto en Strix Halo (gfx1151) como en Radeon AI PRO R9700 (gfx1201), y que las puertas de correccion figuran como "not yet re-measured". No se dispone de cifras de MMLU, HumanEval, GSM8K, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la cuantizacion UD-Q4_K_XL de un modelo de 35B implica del orden de 18-20 GB para los pesos, mas el proyector de vision BF16 y el pool de memoria fijo, aunque el autor no publica la cifra exacta.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB). No se menciona soporte para A100, H100 ni RTX 4090.
- En consumer GPU: si, en el sentido de que Strix Halo es un SoC con memoria unificada; en R9700 el contexto queda limitado a 229 376 tokens por los 32 GB.
- Despliegue: `loom-serve` via `hrx-loom[hf]==0.3.0` (instalacion con pipx) o Lemonade (`lemonade pull loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom`). No se documenta vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones del autor estan pendientes de re-medicion.
- Concurrencia: 4 peticiones simultaneas; salida maxima de 65 536 tokens por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom | 35B totales, 3B activos | 1 048 576 (Strix Halo); 229 376 (R9700) | GGUF empaquetado en Loom, `loom-serve` | MIT | Hugging Face, 240 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, 3B activos | no disponible | GGUF, llama.cpp y otros runtimes GGUF | no disponible en esta ficha | Hugging Face |
| Modelos MoE de ~30-35B con 3B activos de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es con el propio GGUF de unsloth del que deriva: mismos pesos y misma licencia, pero distinto runtime. El paquete Loom anade kernels especificos para AMD, decodificacion especulativa MTP con profundidad configurable y presets de memoria fija, a cambio de atarse al ecosistema `hrx-loom` y a dos GPUs concretas. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: cualquier limitacion del Qwen4-35B-A3B original se hereda integra.
- Las puertas de correccion y las mediciones de rendimiento del paquete estan sin re-medir; no hay evidencia publicada de que la salida coincida con la referencia de llama.cpp en esta version.
- El contexto de 229 376 tokens en R9700 es una restriccion del preset por memoria, no del modelo; en Strix Halo se mantiene el millon de tokens.
- Compatibilidad limitada a gfx1151 y gfx1201; no hay soporte documentado para GPUs NVIDIA ni para otras AMD.
- La seccion de idiomas no esta disponible, por lo que no se puede garantizar cobertura multilingue mas alla de la del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se aplican los del modelo base.
- La licencia MIT cubre el paquete y, segun la model card, el modelo; conviene verificar las condiciones del GGUF original de unsloth antes de uso comercial.
- El modo thinking esta activado por defecto, lo que incrementa tokens de salida y latencia si no se desactiva explicitamente.
- El paquete depende de la version `hrx-loom[hf]==0.3.0`; cambios de version del runtime pueden romper los presets.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- GGUF base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de empaquetado loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
