# loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom

## Resumen

`loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF`, en su cuantizacion Q8_0. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino un artefacto de portabilidad: traduce los pesos GGUF a programas ejecutables por el runtime Loom sobre GPUs AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un CyberStrike-OffSec de 35B de parametros, una variante "abliterated" (eliminacion de rechazos de seguridad mediante modificacion de direcciones de activacion) orientada a tareas de seguridad ofensiva. El paquete es relevante porque demuestra la via de ejecucion de modelos GGUF grandes sobre hardware AMD de consumo mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI.

El estado del artefacto es de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade todavia no pueden servir estos programas, y todas las mediciones de rendimiento y las puertas de correccion aparecen como "not yet re-measured". El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 35B; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q8_0 (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programas `.loom` + `weights.loom` (paquete Loom) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada en Loom (el modelo upstream si la tiene) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Decodificacion especulativa | no aplicable en este paquete |
| Entrada/salida de audio | no aplicable |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base (tipo de transformer, atencion, atencion lineal, SSM o hibrida), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo fases de RLHF o DPO. Lo unico verificable es que se trata de un modelo de 35B de parametros en el que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo, y que la variante upstream soporta entrada de imagen (aunque el paquete Loom no la expone).

El artefacto publicado no reentrena pesos: `loom-port` (commit `c78994a957`) genera los programas `.loom` a partir del GGUF Q8_0 sin intervencion de un LLM en el bucle. Estos programas se compilan contra `ROCm/hrx-system` (commit `4804a0259e`) con backports del propio loom-port, y se sirven con `loom-serve`. El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 verificados por `loom-fetch`, `info.json` con las mediciones y `REPORT.md` con la metodologia.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / thinking: estado "not determined"; no hay evidencia registrada.
- Razonamiento multi-paso y agentes: la puerta `agent` y `agent_think_off` existen en el esquema pero aparecen como "not yet re-measured".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el modelo upstream la soporta, pero Loom no la expone (marcado como no soportado).
- Audio: no aplicable.
- Concurrencia: limitada a 1 peticion simultanea en este preset.

## Casos de uso

- Evaluacion de tareas de seguridad ofensiva en laboratorio: el modelo esta orientado a dominio OffSec y la variante abliterated elimina rechazos, por lo que encaja en ejercicios de red team, analisis de vulnerabilidades y generacion de PoCs en entornos controlados. Requiere aislamiento y supervision humana.
- Despliegue local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse en el APU Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite inferencia de un modelo de 35B en Q8_0 sin GPU dedicada NVIDIA.
- Integracion en pipelines con API OpenAI-compatible: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan el protocolo de OpenAI sin cambios de codigo, sustituyendo la URL base.
- Analisis de documentos largos: con 40.960 tokens de contexto por peticion, es util para resumir o extraer informacion de informes tecnicos, logs extensos o codigo de proyectos medianos en una sola pasada.
- Prototipado de asistentes conversacionales de un solo usuario: la concurrencia de 1 peticion y el limite de 4.096 tokens de salida lo hacen adecuado para uso interactivo individual, no para servicio multiusuario.
- Banco de pruebas de runtime Loom frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) disenadas para comparar token a token contra llama.cpp sobre el mismo GGUF, por lo que sirve para validar la fidelidad numerica del runtime.
- Generacion de codigo asistida en entornos aislados: sin datos de benchmarks de codigo publicados, su uso en produccion requeriria evaluacion propia previa; el contexto largo ayuda en tareas de refactorizacion sobre archivos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Un modelo de 35B en Q8_0 ocupa del orden de 35 GB de pesos, mas overhead de contexto y KV cache; el preset Loom usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada; es el unico dispositivo mencionado en la tarjeta.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que se compila contra ROCm/hrx-system y usa `--device=amdgpu://`.
- Cabe en GPU de consumo: si, en el sentido de que el objetivo es un APU AMD de consumo con memoria unificada; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom` (aunque la tarjeta advierte de que la version publicada de Lemonade todavia no puede servir estos programas). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han repetido. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed`.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo para comparar numericamente. Comparativa estructural con alternativas de la misma categoria (modelos de ~35B en GGUF para despliegue local):

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-CyberStrike-OffSec-35B-abliterated (Loom, este paquete) | 35B | 40.960 tokens (preset Loom) | `.loom` sobre `loom-serve` (AMD) | MIT | Borrador, 0 descargas, runtime no publicado |
| Huihui-CyberStrike-OffSec-35B-abliterated-GGUF (upstream) | 35B | no disponible | GGUF Q8_0, ejecutable en llama.cpp y derivados | MIT | Publicado en Hugging Face |
| Modelos GGUF de ~32-35B en llama.cpp (familia generica) | ~32-35B | variable segun configuracion | GGUF, llama.cpp / Ollama / LM Studio | variable | Ampliamente disponible |

La diferencia clave frente al upstream es el runtime: el paquete Loom anade compilacion de kernels para gfx1151 y una API OpenAI-compatible, pero pierde la entrada de imagen y no tiene mediciones publicadas. Frente a soluciones basadas en llama.cpp, el paquete Loom esta en estado de borrador y requiere compilar `loom-serve` desde un commit concreto.

## Limitaciones y advertencias

- Estado de borrador: el runtime publicado (`hrx-loom 0.3.0`) y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port.
- Cero evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `sampling`, `logits`, `agent`, etc.) aparecen como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput en Strix Halo.
- Modelo "abliterated": la eliminacion de rechazos de seguridad incrementa el riesgo de generar contenido danino, instrucciones de ataque o codigo malicioso; requiere uso en entornos controlados y supervision.
- Riesgo de alucinacion: no evaluado; no hay datos de benchmarks que permitan estimarlo.
- Concurrencia limitada a 1 peticion: no apto para servicio multiusuario sin escalado.
- Salida maxima de 4.096 tokens: puede truncar respuestas largas o razonamientos extensos.
- Sin soporte de vision en Loom, aunque el modelo upstream la tenga.
- Tool calling y razonamiento en estado "not determined": no se debe asumir su funcionamiento en produccion.
- Idiomas soportados no documentados.
- Licencia MIT: permite uso comercial, pero el modelo base y la variante abliterated pueden arrastrar obligaciones o consideraciones adicionales no detalladas en la informacion disponible.
- Repositorio vacio en terminos de traccion (0.0 GB, 0 descargas, 0 likes) y creado en 2026-12-17: artefacto reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/loom-draft/huihui-ai-Huihui-CyberStrike-OffSec-35B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/huihui-ai/Huihui-CyberStrike-OffSec-35B-abliterated-GGUF
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor local): https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a Loom (marca de ropa), no relacionados con el runtime Loom de AMD; se han descartado por no ser relevantes.
