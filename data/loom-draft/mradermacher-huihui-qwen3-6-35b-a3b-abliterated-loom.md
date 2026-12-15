# loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom

## Resumen

Este repositorio no contiene un modelo de lenguaje entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF`, en concreto la cuantizacion `Q4_K_M`. El modelo subyacente es un Qwen3.6-35B-A3B en version abliterated, es decir, una variante con las capas de rechazo suprimidas, y con nomenclatura A3B que indica una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El paquete esta orientado a la ejecucion en GPUs AMD mediante el stack `hrx-loom` y `loom-serve`, con soporte experimental para el acelerador integrado AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

Su relevancia es fundamentalmente de infraestructura: demuestra un flujo de portado automatico de checkpoints GGUF a un runtime propietario de AMD que expone una API compatible con OpenAI (`/v1/chat/completions`). No obstante, el propio autor lo etiqueta como "draft runtime": los programas se generaron contra una revision concreta de `ROCm/hrx-system` y no son servibles con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0,0 GB, lo que sugiere que los artefactos no estan completamente subidos o que el paquete es un esqueleto de metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.000 millones (35B), segun el nombre del checkpoint |
| Parametros activos | Aproximadamente 3.000 millones (A3B), segun el nombre del checkpoint |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la soporta) |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Decodificacion especulativa | No aplicable |
| Entrada/salida de audio | No aplicable |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a un transformer con mezcla de expertos de 35B parametros totales y unos 3B activos por token, segun la convencion de nombres de la familia Qwen3.6. No se dispone de informacion sobre el numero de capas, dimension del modelo, numero de expertos, funcion de activacion ni mecanismo de atencion. El checkpoint de origen es una version "abliterated", tecnica que elimina o proyecta fuera las direcciones de activacion asociadas al rechazo en el modelo alineado, lo que reduce las negativas del modelo a peticiones sensibles a costa de degradar parcialmente la alineacion de seguridad.

No hay datos publicados en la informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas del modelo base. La unica innovacion relevante de este repositorio es de tipo compilador/runtime: `loom-port` genera programas `.loom` y kernels a partir del GGUF sin intervencion de un LLM en el bucle, y el paquete incluye un conjunto de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) para comparar la salida de Loom con la de llama.cpp sobre el mismo GGUF. En el momento de la consulta, ninguna de esas puertas tiene mediciones registradas para Strix Halo.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI.
- Razonamiento y modo thinking: el modelo base Qwen3.6 los soporta, pero el estado en Loom figura como "not determined".
- Tool calling / function calling: soportado por el modelo base, pero el estado en Loom figura como "not determined".
- Agentes y razonamiento multi-paso: existe una puerta de pruebas `agent` y `agent_think_off` para bucles multi-turno con llamada a herramientas, pero sin mediciones registradas.
- Capacidades multilingues: no disponibles.
- Vision: el modelo upstream acepta imagenes, pero Loom no lo soporta en este paquete.
- Audio: no aplicable.
- Concurrencia: limitada a una peticion simultanea.
- Ventana efectiva de 40.960 tokens por peticion y hasta 4.096 tokens de salida.

## Casos de uso

- Inferencia local en hardware AMD Strix Halo: el paquete esta disenado para ejecutarse en el AMD Ryzen AI Max+ 395 (gfx1151) mediante `loom-serve`, lo que permite servir un MoE de 35B en cuantizacion Q4_K_M en un equipo con memoria unificada. Es el escenario principal declarado por el autor.
- Evaluacion de la cadena de portado Loom: util para desarrolladores que quieran validar `loom-port` y las puertas de correccion frente a llama.cpp usando un checkpoint real de 35B.
- Servicio de chat compatible con OpenAI en local: la API `/v1/chat/completions` permite integrar el modelo en clientes existentes (por ejemplo, entornos tipo Lemonade) sin adaptar el codigo, aunque con una sola peticion concurrente.
- Experimentacion con modelos abliterated: para investigadores interesados en medir el efecto de la supresion de rechazo en un MoE de Qwen3.6, sujeto a las advertencias de seguridad y alineacion.
- Procesamiento de documentos largos: la ventana de 40.960 tokens por peticion permite resumir o analizar contratos, informes o articulos extensos en una sola pasada, siempre que se acepte el limite de 4.096 tokens de salida.
- Prototipado de agentes con herramientas: aunque el soporte no esta confirmado, el modelo base admite tool calling y el paquete incluye pruebas de bucle agentico; es adecuado para pruebas de concepto, no para produccion hasta que se publiquen mediciones.
- Banco de pruebas de cuantizacion Q4_K_M: util para comparar calidad y velocidad de Q4_K_M frente a otras cuantizaciones del mismo checkpoint en GPUs AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los resultados de rendimiento para Strix Halo "no se han vuelto a medir" y que ninguna de las puertas de correccion tiene evidencia registrada en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un MoE de 35B en Q4_K_M ocupa del orden de 20-22 GB de pesos, pero el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada por el autor. No se documentan otras GPUs AMD ni NVIDIA.
- Cabe en GPU de consumo: si, en GPUs con memoria unificada o VRAM suficiente para Q4_K_M, como Strix Halo; no se confirma compatibilidad con RTX 4090 u otras.
- Opciones de despliegue: `loom-serve` (con `hrx-loom` 0.3.0 o compilado desde el commit `40c6eb6cf9` de `loom-port`) y Lemonade mediante `lemonade pull`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete.
- Latencia y throughput: no disponibles; el autor indica que no se han vuelto a medir en Strix Halo.
- Opciones de runtime: `--pool_backing=fixed` reserva el pool de memoria por adelantado y `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU, ajuste con el que se midieron las prestaciones de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3.6-35B-A3B abliterated Q4_K_M) | 35B totales / ~3B activos | 40.960 tokens por peticion | MIT | Publicado en HF, 0 descargas | Solo runtime AMD Loom; sin benchmarks ni puertas verificadas |
| mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF | 35B totales / ~3B activos | No disponible | MIT | Publicado en HF | Checkpoint GGUF de origen; ejecutable con llama.cpp y derivados |
| Qwen3.6-35B-A3B (modelo base alineado) | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la informacion | Version no abliterated, con alineacion de seguridad intacta |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `ROCm/hrx-system` y no son servibles con `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el commit indicado. No es apto para produccion en su estado actual.
- Sin evidencia de correccion: ninguna de las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene mediciones registradas para Strix Halo.
- Modelo abliterated: la supresion de rechazo reduce las negativas del modelo a peticiones sensibles y degrada la alineacion de seguridad; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base Qwen3.6 no tiene datos publicados aqui.
- Idiomas soportados no disponibles.
- Concurrencia limitada a una peticion simultanea y salida maxima de 4.096 tokens, lo que restringe escenarios de alto trafico o generaciones muy largas.
- Vision no soportada en Loom aunque el modelo upstream la incluya.
- Tool calling y modo thinking sin confirmar en Loom.
- Licencia MIT declarada por el autor del paquete, pero la licencia del checkpoint upstream no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Repositorio con 0 descargas, 0 likes y 0,0 GB de tamano, lo que sugiere que los artefactos pueden no estar completos o que el paquete es experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3.6-35B-A3B-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3.6-35B-A3B-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con este paquete de inferencia.
