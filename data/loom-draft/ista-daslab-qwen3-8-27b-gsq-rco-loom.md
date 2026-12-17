# loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom

## Resumen

`loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF`, en su variante cuantizada `IQ3_S`. No es un modelo entrenado por el autor de este repositorio: es un artefacto de portabilidad que traduce el grafo de inferencia de un GGUF a programas ejecutables sobre el runtime Loom de AMD (ROCm/hrx-system), orientado a aceleradores integrados como el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente pertenece a la familia Qwen3.8, con 27.000 millones de parametros y capacidades multimodales declaradas en el modelo original (entrada de imagen), aunque el paquete Loom no las soporta. El repositorio se publica con licencia MIT y una fecha de creacion de diciembre de 2026, con cero descargas y cero likes en el momento de la consulta, y un tamano de repositorio de 0,0 GB (los pesos no se alojan aqui, se referencian desde el GGUF de origen).

Su relevancia es de nicho pero tecnica: permite ejecutar un modelo de 27B cuantizado en IQ3_S sobre hardware AMD sin GPU discreta, mediante un runtime alternativo a llama.cpp. El propio autor advierte de que se trata de un runtime en estado de borrador (*draft runtime*) y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 27.000 millones (segun el nombre del checkpoint, Qwen3.8-27B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); el paquete Loom no redistribuye pesos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) + programas `.loom` y `model.json` (paquete de despliegue) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La arquitectura del modelo base es la de la familia Qwen3.8, un transformer de 27.000 millones de parametros. La informacion disponible no detalla el numero de capas, la configuracion de atencion (GQA, ventana deslizante, etc.), el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se documenta la composicion del dataset. Todo ello debe considerarse no disponible en esta ficha.

Lo que si esta documentado es la capa de despliegue: el paquete se genera con `loom-port` (commit `c78994a957`), construido contra ROCm/hrx-system `4804a0259e` con backports de runtime propios. `loom-port` traduce el grafo del GGUF a programas `.loom` sin intervencion de un LLM en el bucle. El paquete incluye `model.json` y `model.json.lock` (con hashes sha256 verificados por `loom-fetch`), los programas generados en `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y un `REPORT.md` con la metodologia de medida. No se aplica decodificacion especulativa (marcada como "not applicable").

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Esfuerzo de razonamiento (*reasoning effort*): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Concurrencia: 1 peticion simultanea; no hay evidencia de la puerta `consistency`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con Ryzen AI Max+ 395 (Strix Halo): el paquete esta disenado para ejecutar un modelo de 27B cuantizado en IQ3_S sobre la GPU integrada gfx1151 mediante `loom-serve`, sin necesidad de GPU discreta. Es el escenario principal y el unico validado por el autor.
- Asistente conversacional de contexto largo en local: con 40.960 tokens de ventana se pueden mantener sesiones multi-turno con documentos extensos adjuntos, siempre que se acepte el limite de 4.096 tokens de salida y la concurrencia de 1.
- Prototipado de agentes y tool calling: la API es compatible con OpenAI, por lo que clientes existentes pueden apuntar a `http://127.0.0.1:8080/v1`. No obstante, el soporte de tool calling no esta determinado, por lo que este caso requiere validacion previa.
- Evaluacion comparativa de runtimes: el paquete existe precisamente para comparar Loom frente a llama.cpp sobre el mismo GGUF, con puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que permiten medir fidelidad numerica token a token.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom` permite desplegar el modelo desde un gestor de modelos local, util en entornos de escritorio.
- Investigacion sobre portabilidad de grafos GGUF: al generarse los programas con `loom-port` sin LLM en el bucle, el repositorio sirve como caso de estudio reproducible de traduccion automatica de checkpoints a un runtime alternativo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion e integracion, aunque deben verificarse los terminos del modelo base Qwen3.8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Una puerta sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 27.000 millones de parametros en IQ3_S (aproximadamente 3 bits por peso mas escalas), el peso del modelo ronda los 11-13 GB, a lo que hay que sumar la cache KV para 40.960 tokens, cuyo tamano depende de la configuracion de atencion no documentada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- GPU discretas: no se documenta soporte para A100, H100 ni RTX 4090; el paquete esta generado contra el backend ROCm/hrx-system y el dispositivo `amdgpu://`.
- Cabe en GPU de consumo: si, en el sentido de que el hardware objetivo es un SoC con GPU integrada y memoria unificada, no una GPU de escritorio dedicada.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como gestor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Aviso de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion documentados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom | 27B | 40.960 tokens | `.loom` sobre hrx-loom / ROCm | MIT | Borrador, 0 descargas, puertas sin medir |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | No disponible | GGUF (IQ3_S) | No disponible | Modelo de origen del que deriva este paquete |
| Qwen3.8-27B (modelo upstream) | 27B | No disponible | Pesos originales | No disponible | Incluye entrada de imagen, no soportada en Loom |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La unica comparacion mencionada es frente a llama.cpp sobre el mismo GGUF, pero sin resultados registrados.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de hrx-system y no son servibles por las versiones publicadas de hrx-loom 0.3.0 ni por Lemonade; requiere compilacion manual.
- Ausencia total de evidencia de correccion: ninguna de las doce puertas de correccion tiene ejecucion registrada para este paquete, por lo que no hay garantia de que la salida coincida con la referencia de llama.cpp.
- Capacidades clave sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y parametros de muestreo figuran como "not determined".
- Sin soporte de vision: aunque el modelo upstream acepta imagenes, Loom no las soporta.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor multi-cliente.
- Limite de salida de 4.096 tokens por respuesta, insuficiente para generaciones largas sin trocear.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad factual para este paquete ni para el checkpoint de origen en la informacion disponible.
- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos del modelo base.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue sin datos.
- Restricciones de licencia: el paquete es MIT, pero la licencia del modelo base Qwen3.8 no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento comunitario.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de video y la marca textil Loom), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ISTA-DASLab-Qwen3.8-27B-GSQ-RCO-loom
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
