# loom-draft/lmstudio-community-Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini para Loom es un paquete de despliegue (`.loom` y `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF ya existente `lmstudio-community/Inkling-2-Mini-GGUF`, en concreto la cuantizacion `Inkling-2-Mini-Q4_K_M.gguf`. No es un modelo nuevo: es una reempaquetado de pesos sin modificar para el runtime Loom de AMD, orientado a hardware con GPU integrada Strix Halo (gfx1151) y servido mediante `loom-serve` o Lemonade con una API compatible con OpenAI.

El paquete lo publica el usuario `loom-draft` bajo licencia MIT y declara una ventana de contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y concurrencia de una sola peticion. Su relevancia es de nicho: permite ejecutar un GGUF de la familia Inkling-2-Mini sobre el stack Loom/ROCm sin pasar por llama.cpp, aunque el propio autor advierte de que se trata de un runtime en estado de borrador y de que las mediciones de rendimiento y las puertas de correccion aun no se han vuelto a medir.

La informacion disponible sobre el modelo subyacente es muy limitada: no se publican parametros, arquitectura, datos de entrenamiento ni idiomas en esta ficha, por lo que la mayoria de especificaciones del modelo base figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Runtime | Loom (`hrx-loom`), Lemonade |
| Hardware objetivo | AMD Strix Halo (gfx1151) |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Inkling-2-Mini: la model card del paquete Loom no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni detalla el numero de parametros, la composicion del dataset o si hubo fases de RLHF o DPO. El paquete se limita a envolver el checkpoint GGUF `Inkling-2-Mini-Q4_K_M.gguf` (revision `23c938b` de `lmstudio-community/Inkling-2-Mini-GGUF`) en programas `.loom` generados por loom-port, sin modificar los pesos.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: Loom compila kernels especificos para el dispositivo AMD objetivo y expone un servidor compatible con OpenAI. La generacion se hizo con loom-port en el commit `85a695125d`, construido contra ROCm/hrx-system en el commit `cffb8e5e85`, con backports de runtime propios. El autor indica que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas, por lo que es necesario compilar `loom-serve` desde ese mismo commit de loom-port.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-style `/v1/chat/completions`.
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: no aplicable segun la model card del paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Concurrencia: una unica peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el codigo de la aplicacion.
- Procesamiento de documentos largos en local: la ventana de 40.960 tokens permite resumir o extraer informacion de documentos extensos sin fragmentarlos, siempre que la respuesta quepa en los 4.096 tokens de salida.
- Prototipado de aplicaciones sobre el stack Loom: util para desarrolladores que quieran validar el runtime Loom y sus programas `.loom` con un modelo real antes de portar otros checkpoints.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) pensadas para verificar que Loom reproduce la salida de llama.cpp sobre el mismo GGUF, lo que lo hace adecuado para tareas de validacion de runtime.
- Inferencia en entornos sin GPU dedicada: al ejecutarse sobre la GPU integrada de un Ryzen AI Max+ 395, permite desplegar un modelo cuantizado Q4_K_M en un portatil o mini-PC sin tarjeta grafica discreta.
- Servicio de chat de un solo usuario en estacion de trabajo: la concurrencia de una peticion encaja en escenarios de uso personal o de desarrollo, no en servidores multiusuario.
- Integracion en pipelines de pruebas automatizadas: la API HTTP permite lanzar peticiones desde scripts de CI para comprobar la estabilidad del runtime tras actualizaciones de `hrx-loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete "aun no se han vuelto a medir" en Strix Halo (gfx1151), y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint es Q4_K_M, pero no se publica el numero de parametros del modelo base, por lo que no puede calcularse la huella de memoria.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el unico dispositivo mencionado en la model card.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090, A100, H100 ni otras GPU; el paquete esta orientado al stack ROCm/Loom.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port), Lemonade (`lemonade pull loom-draft/lmstudio-community-Inkling-2-Mini-loom`) y `loom-fetch` para descargar el paquete. No se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este paquete concreto.
- Latencia y throughput estimados: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a medir.
- Ajustes de ejecucion recomendados por el autor: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (paquete Loom) | no disponible | 40.960 tokens | no medido | MIT | Hugging Face, runtime Loom en borrador |
| lmstudio-community/Inkling-2-Mini-GGUF | no disponible | no disponible en esta ficha | referencia de llama.cpp | no disponible | Hugging Face, llama.cpp/LM Studio |
| Otros GGUF Q4_K_M para Strix Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es con el propio checkpoint GGUF original servido por llama.cpp, que actua como referencia de correccion en las puertas `golden`, `compare` y `kl`. No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencias de correccion registradas: todas las puertas de la model card figuran como "not yet re-measured", por lo que no hay evidencia publicada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a una peticion simultanea, lo que descarta su uso en servicios multiusuario.
- Maximo de 4.096 tokens de salida por respuesta, inferior a la ventana de contexto de 40.960 tokens.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream si la soporta.
- Tool calling, razonamiento y parametros de muestreo sin determinar en la model card.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT, sin restricciones comerciales conocidas, pero el estado de borrador del runtime desaconseja su uso en produccion.
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB en la informacion de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o que la ficha acaba de publicarse.

## Enlaces

- Paquete Loom en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Inkling-2-Mini-loom
- Checkpoint GGUF base: https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
