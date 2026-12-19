# loom-draft/ISTA-DASLab-Inkling-2-Mini-GSQ-RCO-loom

## Resumen

Inkling-2-Mini-GSQ-RCO (IQ3_S) for AMD Loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF` (concretamente el fichero `Inkling-2-Mini-GSQ-RCO-IQ3_S.gguf`). Lo publica el usuario `loom-draft` y el modelo base pertenece a ISTA-DASLab. El paquete se ha generado con la herramienta `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle, y esta orientado a ejecutar el modelo sobre GPUs AMD, en particular Strix Halo (gfx1151).

El modelo subyacente es un modelo de lenguaje de la familia Inkling-2-Mini cuantizado en IQ3_S, con una ventana de contexto declarada de 40.960 tokens por peticion y un limite de salida de 4.096 tokens segun el preset. La relevancia de este paquete no reside en el modelo en si, sino en que ofrece una via de ejecucion nativa en el ecosistema Loom/ROCm para hardware AMD con memoria unificada, un nicho habitualmente cubierto solo por llama.cpp.

Es importante senalar que se trata de un runtime en estado de borrador: los programas generados dependen de una revision concreta de `hrx-system` y no pueden servirse con las versiones publicadas de `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve`. Ademas, el repositorio no contiene pesos propios (tamano 0,0 GB), sino referencias y programas generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ3_S (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom`, `weights.loom`, `model.json`) generado desde GGUF IQ3_S; incluye `tokenizer.json` y `llm_config.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Inkling-2-Mini ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. Lo unico documentado es que el checkpoint de origen es un GGUF cuantizado en IQ3_S publicado por ISTA-DASLab.

La innovacion tecnica del paquete reside en el propio runtime: `loom-port` traduce el checkpoint GGUF a programas Loom (`.loom`) que se ejecutan sobre ROCm/hrx-system en GPUs AMD. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta un maximo de 1 peticion concurrente y un limite de 4.096 tokens de salida por preset. Segun la model card, la decodificacion especulativa no aplica y el modo de razonamiento tampoco.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos.
- Concurrencia limitada a 1 peticion simultanea.
- Limite de 4.096 tokens de salida por peticion (preset `max_tokens`).
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: no aplica segun la model card.
- Esfuerzo de razonamiento: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplica.
- Muestreo (temperature, top_k, seed): no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en equipos con AMD Strix Halo (Ryzen AI Max+ 395): el paquete esta disenado especificamente para gfx1151 y permite ejecutar el modelo sobre memoria unificada sin GPU dedicada, usando `loom-serve` o Lemonade como servidor.
- Chat conversacional con contexto largo: con 40.960 tokens de ventana se pueden procesar documentos extensos o historiales de conversacion largos en una sola peticion, siempre que se respete el limite de 1 peticion concurrente.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, entre otras) que permiten comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que validan runtimes alternativos en AMD.
- Prototipado de servicios compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes existentes (por ejemplo, scripts con `curl` o librerias que hablan el protocolo OpenAI) para pruebas de integracion en local.
- Desarrollo y depuracion de kernels: los programas `.loom` generados y las pruebas unitarias de kernels permiten a desarrolladores de ROCm validar kernels generados contra implementaciones de referencia.
- Pruebas de cuantizacion IQ3_S en hardware AMD: util para medir el impacto de la cuantizacion IQ3_S en calidad y rendimiento sobre Strix Halo antes de adoptar el modelo en produccion.
- Experimentacion con el ecosistema Loom: el paquete sirve como ejemplo reproducible de como `loom-port` convierte un GGUF en un paquete Loom, con `model.json`, `info.json` y `REPORT.md` documentando el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured" (aun no se han vuelto a medir), y todas las puertas de correccion aparecen como no re-medidas. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base esta cuantizado en IQ3_S, lo que reduce el requisito frente a pesos en f16, pero no se publica el tamano exacto del checkpoint en la informacion proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete; no se documentan otras GPUs compatibles.
- Cabe en GPU consumer: si, en el caso concreto de Strix Halo con memoria unificada, segun el diseno del paquete; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/ISTA-DASLab-Inkling-2-Mini-GSQ-RCO-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de `hrx-loom 0.3.0` y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Latencia y throughput estimados: no disponibles; la model card no incluye mediciones para este paquete.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria. El unico punto de comparacion mencionado es llama.cpp, usado como referencia en las puertas de correccion del runtime, pero sin cifras publicadas para este paquete.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` (`cffb8e5e85`) y no funcionan con `hrx-loom 0.3.0` ni con Lemonade sin recompilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Repositorio sin pesos: el tamano del repo es de 0,0 GB; el paquete referencia el checkpoint GGUF de ISTA-DASLab y depende de `loom-fetch` para descargarlo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con multiples usuarios.
- Limite de 4.096 tokens de salida por peticion, insuficiente para tareas que requieran respuestas muy largas.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling, esfuerzo de razonamiento y muestreo aparecen como "not determined" en la model card; no hay evidencia de que funcionen correctamente.
- Todas las puertas de correccion (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) aparecen como no re-medidas en Strix Halo, por lo que no hay evidencia publicada de correccion numerica frente a llama.cpp.
- Licencia MIT: permite uso comercial, pero el modelo base y el checkpoint de origen deben verificarse por separado.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede asumir cobertura multilingue.
- Hardware muy especifico: el paquete esta orientado a AMD Strix Halo (gfx1151); no hay datos de compatibilidad con otras GPUs AMD o NVIDIA.

## Enlaces

- Repositorio del paquete en Hugging Face: https://huggingface.co/loom-draft/ISTA-DASLab-Inkling-2-Mini-GSQ-RCO-loom
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado para generar el paquete: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
