# loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom

## Resumen

`loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom` es un paquete de ejecución en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` para el checkpoint GGUF `culturerevolt/gemma-4-12b-heretic-abliterated-GGUF` en cuantización Q4_K_M. No es un modelo nuevo: es un artefacto de portabilidad que permite servir el GGUF sobre el runtime `hrx-loom`/ROCm en GPUs AMD Strix Halo, con una API compatible con OpenAI (`/v1/chat/completions`).

El paquete está pensado para el ecosistema Loom y Lemonade, y su interés principal es de infraestructura más que de modelado: publica mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF y el mismo hardware, con resultados mixtos (mejor prefill, decode similar o peor en contexto largo). El modelo subyacente es una variante "abliterated" de un Gemma de 12B, lo que implica que se ha modificado para reducir rechazos, con las implicaciones de seguridad que ello conlleva.

Es relevante ahora porque documenta el estado incipiente del soporte de Loom en AMD Strix Halo (runtime en borrador, no servible con versiones publicadas) y porque ofrece datos reproducibles de throughput en un hardware concreto, algo poco habitual en paquetes de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma; familia transformer, detalle no especificado en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura del modelo base ni su proceso de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El nombre del checkpoint (`gemma-4-12b-heretic-abliterated`) sugiere una variante derivada de la familia Gemma de 12B sometida a "abliteration", una tecnica de edicion de pesos orientada a suprimir direcciones de activacion asociadas al rechazo; no se aporta documentacion tecnica sobre el procedimiento aplicado.

En cuanto al paquete Loom en si, la innovacion tecnica es de runtime: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin bucle de LLM, y `hrx-loom` los sirve sobre ROCm con opciones como espera activa de completions (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`). El paquete se construyo contra ROCm/hrx-system `cffb8e5e85` con backports de loom-port `85a695125d`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de hasta 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado no determinado en la documentacion del paquete.
- Razonamiento / modo thinking: estado no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen y audio: no soportadas por Loom, aunque el modelo upstream las soporta.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar el GGUF Q4_K_M con `loom-serve` y exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin reescribir clientes.
- Evaluacion de runtimes alternativos a llama.cpp: usar las mediciones publicadas (decode y prefill de 1k a 32k) como referencia para decidir entre Loom y llama.cpp ROCm en cargas con documentos largos, donde Loom muestra ventajas de prefill de hasta +49 %.
- Procesamiento de documentos de hasta 32k tokens: el prefill sostenido (570-1.030 tok/s segun tamano) lo hace adecuado para resumen y extraccion sobre documentos extensos en un unico servidor.
- Prototipado de pipelines de agentes en entorno controlado: la API chat completions permite iterar sobre prompts y flujos multi-turno, aunque el estado de tool calling no esta determinado y la concurrencia es de 1 peticion.
- Investigacion sobre modelos "abliterated": analizar el comportamiento de una variante sin rechazo sobre un runtime reproducible, con fines de estudio de seguridad y alineamiento.
- Integracion con Lemonade: `lemonade pull` facilita la distribucion del paquete en flujos de trabajo ya basados en Lemonade, una vez que la version publicada del runtime soporte los programas generados.
- Benchmarking reproducible en hardware AMD: el paquete incluye metodologia detallada (mediana de 3 sesiones, mismas prompts, mismo runner) util para comparar configuraciones de servidor.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,7 | +4 % |
| Decode tok/s, contexto 2k | 26,4 | +9 % |
| Decode tok/s, contexto 32k | 18,1 | -18 % |
| Prefill tok/s, documento 1k | 1003,5 | +49 % |
| Prefill tok/s, documento 2k | 1030,6 | +42 % |
| Prefill tok/s, documento 8k | 920,3 | +30 % |
| Prefill tok/s, documento 16k | 764,1 | +18 % |
| Prefill tok/s, documento 32k | 570,4 | +5 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`) figuran sin evidencia en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es de 12B en Q4_K_M y el repo ocupa 0,1 GB (solo los programas Loom, no los pesos).
- GPU objetivo: AMD Strix Halo (mediciones en runners DevLab Dispatch, 85 W).
- Compatibilidad con GPU consumer: no disponible; el soporte es via ROCm/hrx-loom, no se menciona CUDA.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (`lemonade pull`).
- Latencia y throughput: decode de 18,1 a 27,7 tok/s y prefill de 570 a 1.030 tok/s segun contexto, en el hardware de referencia.
- Requiere compilar `loom-serve` desde el commit de loom-port indicado mientras no haya release de hrx-loom con esa revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom) | 12B | 40.960 | `.loom` + GGUF Q4_K_M | MIT | Runtime en borrador, solo AMD Strix Halo |
| GGUF base (`culturerevolt/...-GGUF`) | 12B | no disponible | GGUF | MIT | Mismo checkpoint, sirve en llama.cpp |
| llama.cpp ROCm (`b1412`) | 12B | 65.536 (config. de prueba) | GGUF | MIT | Referencia de rendimiento en la comparativa |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde un commit concreto.
- No hay evidencia de correccion: `kernel_tests`, `golden` y `compare` figuran como "no evidence", por lo que la fidelidad de la salida frente a llama.cpp no esta verificada.
- El modelo base es una variante "abliterated", disenada para reducir rechazos; esto incrementa el riesgo de generar contenido danino o inapropiado y debe tenerse en cuenta en cualquier despliegue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por peticion.
- Sin soporte de imagen ni audio en Loom, aunque el modelo upstream si los tiene.
- Tool calling y modo thinking sin determinar; no asumir su funcionamiento en produccion.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-18 %).
- Licencia MIT declarada en el paquete, pero no se detallan restricciones del modelo base subyacente.
- Idiomas soportados no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/culturerevolt-gemma-4-12b-heretic-abliterated-loom
- Modelo base GGUF: https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated-GGUF
- Repositorio hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50542839223
