# loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom

## Resumen

`loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom` es un paquete de ejecucion para el runtime Loom de AMD (ROCm/hrx-system) construido sobre el checkpoint GGUF `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF` en cuantizacion IQ3_S. No es un modelo nuevo: es una distribucion empaquetada en formato `.loom` (programas generados y un `model.json` descriptivo) producida con la herramienta `loom-port`, cuyo objetivo es ejecutar el GGUF sin modificarlo sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente, segun la nomenclatura del checkpoint, es un Qwen3.8 de 27B de parametros afinado por el autor `ukisai` bajo el nombre Swift-1.5. El paquete esta pensado para servir una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida.

Su relevancia es de nicho pero practica: permite desplegar un modelo de 27B cuantizado en un equipo con GPU integrada AMD de gran ancho de banda de memoria sin depender de llama.cpp. La contrapartida es que se trata de un runtime en estado de borrador (draft), con gates de correccion aun sin re-medir y con soporte de imagen desactivado respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8, familia transformer; no se detalla en la informacion) |
| Parametros totales | 27B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ3_S (GGUF de origen); el paquete `.loom` se genera a partir de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (`program/*.loom`, `weights.loom`) generados desde GGUF IQ3_S; incluye `tokenizer.json`, `llm_config.json`, `model.json` e `info.json` |
| Modelo base | `ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF` @ `c4cfda6` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Decodificacion especulativa | no aplicable en este paquete |
| Tamano del repo | 0,0 GB reportados en Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. El nombre del checkpoint sugiere una base Qwen3.8 de 27B afinada por `ukisai` con la denominacion Swift-1.5, pero no se documentan en esta ficha los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es la capa de ejecucion. `loom-port` (commit `85a695125d`) genera programas Loom a partir del GGUF sin modificar, compilados contra ROCm/hrx-system `cffb8e5e85` con backports del propio loom-port. El paquete expone un servidor OpenAI-compatible con dos opciones de rendimiento relevantes: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. No se documentan innovaciones de inferencia como atencion lineal o decodificacion especulativa; esta ultima figura explicitamente como no aplicable.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada en Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado"; el gate `sampling` no tiene ejecucion registrada.
- Multilingue: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con Ryzen AI Max+ 395: el paquete sirve una API OpenAI-compatible en `127.0.0.1:8080` con 40.960 tokens de contexto, lo que permite mantener conversaciones largas con historial completo sin recortes agresivos y sin salir del equipo.
- Procesamiento de documentos extensos en local: con 40.960 tokens de ventana se pueden pasar informes, contratos o ficheros de codigo de decenas de miles de tokens en una sola peticion, util en entornos con requisitos de confidencialidad donde no se quiere enviar el contenido a la nube.
- Sustitucion de llama.cpp en pipelines ya existentes sobre AMD: el paquete expone el mismo contrato HTTP que un servidor llama.cpp, de modo que un cliente que ya hable `/v1/chat/completions` puede apuntar a `loom-serve` cambiando solo la URL base.
- Evaluacion y benchmarking de runtimes alternativos: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) estan disenados para comparar token a token la salida de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, lo que convierte este paquete en una pieza util para validar la madurez del runtime.
- Prototipado de agentes con tool calling, con reservas: la API soporta el bucle multi-turno a nivel de protocolo, pero el estado de tool calling y del gate `agent` figura como no determinado, por lo que solo es adecuado para pruebas exploratorias, no para produccion.
- Despliegue en un unico equipo con GPU integrada: al estar orientado a gfx1151 y soportar 1 peticion concurrente, encaja en escenarios de un solo usuario o de demo interna, no en servicios con trafico concurrente.
- Integracion con Lemonade: el paquete se puede traer con `lemonade pull`, lo que facilita su uso dentro del gestor de modelos de Lemonade en entornos de escritorio AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" todavia, y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. Un gate sin ejecucion registrada no constituye evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Un checkpoint de 27B en IQ3_S ocupa del orden de 10-13 GB de pesos, pero la model card no publica la cifra exacta ni el consumo del pool de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). Es el unico dispositivo para el que se documenta el paquete.
- GPU recomendadas: no disponible; no se mencionan A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el paquete esta orientado a GPU integrada AMD de gran ancho de banda; no se documenta soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom`) y descarga con `loom-fetch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete.
- Nota critica de despliegue: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia. Hasta que una release de hrx-loom incluya la revision `cffb8e5e85`, es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el paquete no es directamente comparable con otros modelos de la misma categoria porque su valor diferencial es el runtime (Loom sobre AMD) y no el modelo en si. Como referencia estructural, el propio checkpoint GGUF de origen (`ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`) seria la alternativa natural para ejecutar el mismo modelo con llama.cpp, pero no se dispone de numeros para comparar.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `85a695125d` con backports; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos, lo que obliga a compilar `loom-serve` desde fuente.
- Ausencia total de evidencia de correccion: ninguno de los gates (`golden`, `compare`, `kl`, `sampling`, `agent`, `vision`, `consistency`, etc.) tiene ejecucion registrada; no hay garantia documentada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no se ha re-medido el rendimiento frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado".
- Vision desactivada: el modelo original admite entrada de imagen, pero Loom no la soporta; cualquier caso de uso multimodal queda descartado en este paquete.
- Concurrencia limitada a 1 peticion: no es apto para servicios con trafico paralelo.
- Salida maxima de 4.096 tokens por respuesta segun el preset, lo que puede truncar respuestas largas.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, por lo que el comportamiento en castellano no esta verificado.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de sesgo, seguridad o tasas de alucinacion del modelo base ni del afinado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint de origen (`ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF`) y del modelo Qwen subyacente, ya que la ficha no detalla si heredan restricciones adicionales.
- Tamano de repo reportado como 0,0 GB: inconsistente con un modelo de 27B cuantizado, lo que sugiere que los pesos pueden no estar completos o que la metrica de Hugging Face no los contabiliza; conviene verificar la descarga antes de desplegar.
- Cero likes y 70 descargas: el paquete no tiene adopcion ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ukisai-Swift-1.5-Qwen3.8-27B-GSQ-RCO-loom
- Modelo base GGUF: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
