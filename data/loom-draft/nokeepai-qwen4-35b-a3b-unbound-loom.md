# loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom

## Resumen

`loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `nokeepai/Qwen4-35B-A3B-Unbound-GGUF`, en concreto la variante cuantizada `Q4_K_M`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar un modelo ya existente al runtime Loom, orientado a GPUs AMD (en particular el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151).

El modelo subyacente es un Qwen4 de 35.000 millones de parametros totales con arquitectura MoE (aproximadamente 3.000 millones de parametros activos, segun la nomenclatura `35B-A3B`), afinado por `nokeepai` con el sufijo "Unbound". El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

La relevancia de esta ficha es acotada: se trata de un artefacto en estado de borrador ("draft runtime"), con 0 descargas y 0 likes en el momento de la consulta, generado automaticamente con la herramienta `loom-port` sin intervencion de un LLM en el bucle. Las mediciones de rendimiento y las puertas de correccion estan pendientes de re-medicion en Strix Halo, por lo que no debe considerarse un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura 35B-A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`) generado desde GGUF Q4_K_M |

## Arquitectura y entrenamiento

El paquete Loom no define una arquitectura propia: es un port del checkpoint GGUF `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` (commit `5602bf0`), que a su vez deriva de un Qwen4 de 35B con mezcla de expertos y aproximadamente 3B de parametros activos. La generacion del paquete se realizo con `loom-port` (commit `c78994a957`), compilado contra `ROCm/hrx-system` (`4804a0259e`), y produce programas `.loom` y un fichero `weights.loom` a partir del GGUF sin modificarlo.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO) del modelo base, mas alla de que `nokeepai` publica una variante "Unbound" del Qwen4-35B-A3B. Tampoco se documentan innovaciones tecnicas del runtime mas alla de la decodificacion especulativa (marcada como "no aplicable" en este paquete) y la gestion de memoria con `--pool_backing=fixed` y espera activa de finalizacion GPU (`completion_spin_ns=4294967295`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tarjeta del autor.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Decodificacion especulativa: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutarse en gfx1151 con `loom-serve`, lo que permite validar el runtime Loom sobre un modelo MoE de 35B en cuantizacion Q4_K_M sin depender de CUDA.
- Evaluacion comparativa de runtimes: las puertas `golden`, `compare` y `kl` estan disenadas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, por lo que este paquete sirve como banco de pruebas de correccion numerica.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI para tareas de generacion de texto y chat multi-turno dentro de la ventana de 40.960 tokens.
- Asistencia conversacional de contexto medio: con 40K tokens de ventana y 4K de salida, es adecuado para resumen de documentos de hasta ~30K tokens y respuesta en una sola pasada, siempre que no se requiera concurrencia.
- Experimentacion con modelos MoE cuantizados en Q4_K_M: permite estudiar el equilibrio entre calidad y huella de memoria de un MoE 35B-A3B en un formato de pesos no estandar (Loom) frente a GGUF.
- Desarrollo de herramientas del ecosistema Loom: el paquete incluye `model.json`, `REPORT.md` e `info.json`, utiles para probar `loom-fetch`, `loom-serve` y la integracion con Lemonade (`lemonade pull`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del autor indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint de origen es Q4_K_M de un MoE de 35B, lo que en la practica exige del orden de 20 GB o mas solo para pesos, pero el dato exacto no esta publicado en la tarjeta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la propia tarjeta.
- GPU recomendadas: no disponibles; el runtime Loom documentado aqui apunta a `amdgpu://` y no a CUDA.
- Cabe en GPU de consumo: no confirmado; Strix Halo es un APU con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0, aunque la tarjeta advierte que la version publicada no sirve estos programas y hay que compilar desde el commit `c78994a957` de `loom-port`), Lemonade (`lemonade pull loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom`) y `loom-fetch` para descarga.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de re-medicion.
- Nota de ejecucion: la tarjeta recomienda `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed` para reproducir las condiciones de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom | 35B totales / 3B activos (MoE) | 40.960 tokens | Sin mediciones (pendiente de re-medicion) | MIT | Paquete Loom en HF, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | MIT (heredada) | GGUF en HF, checkpoint de origen |
| Qwen4-35B-A3B (base, sin afinar) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparativa se limita al linaje directo del modelo, ya que la busqueda web no aporto informacion sobre modelos alternativos de la misma categoria (los resultados devueltos corresponden a la herramienta de grabacion de pantalla Loom y a una marca de ropa homonima, no al runtime Loom de ROCm).

## Limitaciones y advertencias

- Estado de borrador: la tarjeta advierte que los programas provienen de un runtime draft y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: ninguna de las doce puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada en Strix Halo.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput frente a llama.cpp.
- Capacidades sin determinar: tool calling, modo thinking, reasoning effort y parametros de muestreo figuran como "not determined".
- Sin soporte de imagen: aunque el modelo upstream tiene entrada de imagen, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo.
- Licencia MIT declarada en la tarjeta, pero conviene verificar la licencia del modelo base `nokeepai/Qwen4-35B-A3B-Unbound-GGUF` antes de uso comercial, ya que la tarjeta no la detalla.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al no haber puertas de correccion ejecutadas, no hay garantia de fidelidad frente a la implementacion de referencia.
- Sesgos conocidos: no documentados.
- Artefacto con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/nokeepai-Qwen4-35B-A3B-Unbound-loom
- Modelo base GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit citado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
