# loom-draft/BenKDover-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta loom-port a partir del checkpoint GGUF `BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M`). Lo publica el usuario loom-draft, sin descargas ni likes registrados, y su proposito es permitir la ejecucion del checkpoint en GPUs AMD mediante el runtime hrx-loom y el servidor `loom-serve`, con una API compatible con OpenAI en `/v1/chat/completions`.

El modelo subyacente se identifica por nombre como un Qwen3.8 de 27.000 millones de parametros, en version "Heretic Abliterated Uncensored", es decir, un ajuste que elimina las capas de rechazo del modelo original. No obstante, la model card no aporta datos de arquitectura, entrenamiento ni benchmarks: se limita a documentar el proceso de generacion del paquete Loom, los requisitos de version del runtime y las puertas de correctitud (gates) que aun no se han medido.

Su relevancia es acotada y experimental: es un borrador de runtime (generado con loom-port `2f95d7bbcc` sobre ROCm/hrx-system `4804a0259e`) que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir, y cuyas mediciones de rendimiento en Strix Halo (gfx1151) estan pendientes. El tamano del repositorio es de 0,0 GB, por lo que el paquete no parece incluir los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base identificado como Qwen3.8-27B; tipo de transformer no detallado) |
| Parametros totales | 27B (segun el nombre del checkpoint base; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf` del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF en el modelo base; el repositorio distribuye programas `.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` y `info.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones como decodificacion especulativa o atencion lineal. El unico dato tecnico disponible es el nombre del checkpoint, que sugiere un Qwen3.8 de 27B con una intervencion de tipo "abliterated" (eliminacion de direcciones de rechazo) realizada por el autor BenKDover.

Lo que si documenta el repositorio es la capa de despliegue: los programas `.loom` y `weights.loom` se generan con loom-port (sin LLM en el bucle) contra una revision concreta de ROCm/hrx-system, y el paquete expone un preset con contexto de 40.960 tokens, limite de salida de 4.096 tokens y concurrencia de 1 peticion. El runtime admite espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y pool de memoria fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de la card.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`), con nombre de modelo `Qwen/Qwen3.8-27B`.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "not determined"; el paquete incluye una puerta de correctitud `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene (la puerta `vision` existe pero no se ha remedido).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Decodificacion especulativa: no aplicable en este paquete.

## Casos de uso

- Evaluacion de runtimes AMD: el paquete sirve para probar hrx-loom y `loom-serve` sobre GPUs AMD (gfx1151 / Strix Halo) con un modelo de 27B cuantizado en Q4_K_M, comparando la salida frente a llama.cpp mediante las puertas de correctitud.
- Integracion en Lemonade: una vez que una release de hrx-loom incluya la revision requerida, se puede instalar con `lemonade pull` y usar como backend local de chat para aplicaciones que hablen la API de OpenAI.
- Desarrollo de clientes compatibles con OpenAI: el endpoint `/v1/chat/completions` permite probar integraciones (SDKs, frameworks de agentes, interfaces de chat) contra un servidor local sin depender de la nube.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto, el preset puede usarse para resumir o analizar documentos de hasta decenas de miles de tokens en una sola peticion, siempre que la latencia y la memoria del dispositivo lo permitan.
- Experimentacion con modelos sin censura: al tratarse de una variante "abliterated uncensored", es adecuado para investigacion sobre comportamiento de modelos sin capas de rechazo, con las advertencias legales y eticas correspondientes.
- Banco de pruebas de correctitud: las puertas `golden`, `compare`, `kl`, `consistency` y `sampling` permiten validar la fidelidad numerica de los kernels generados frente a la referencia de llama.cpp en el mismo GGUF.
- Generacion de codigo y texto en entornos aislados: para equipos que requieran inferencia 100% local en hardware AMD y acepten un unico flujo concurrente y un limite de 4.096 tokens de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados en Strix Halo (gfx1151) "not yet re-measured" y que ninguna de las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, pero la card no confirma esta cifra ni el overhead del runtime.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la seccion de rendimiento de la card.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para el backend `amdgpu://` de hrx-loom y no se mencionan GPUs NVIDIA ni CUDA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull`), con la salvedad de que las releases publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `2f95d7bbcc` de loom-port con Bazel.
- Latencia y throughput: no disponibles; las mediciones estan pendientes de repetir.
- Memoria: el preset recomienda `--pool_backing=fixed` para reservar el pool por adelantado en lugar de crecimiento elastico.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones detalladas del modelo base que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El paquete es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; requiere compilar `loom-serve` desde un commit concreto de loom-port.
- Todas las puertas de correctitud y las mediciones de rendimiento estan sin registrar ("not yet re-measured"), por lo que no hay evidencia de que la salida coincida con la de llama.cpp.
- Concurrencia de 1 peticion y limite de 4.096 tokens de salida: restrictivo para cargas de produccion.
- Tool calling, razonamiento y muestreo figuran como "not determined": no se debe asumir su funcionamiento en produccion.
- La entrada de imagen del modelo upstream no esta soportada por Loom.
- El modelo base es una variante "abliterated uncensored": se ha eliminado el mecanismo de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado y traslada al operador la responsabilidad de filtrado y cumplimiento normativo.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni gates de calidad registrados.
- Sesgos e idiomas: no disponibles; la card no documenta idiomas soportados ni evaluaciones de sesgo.
- Licencia MIT declarada en el paquete, pero la licencia y las condiciones del checkpoint base (Qwen3.8-27B) no se detallan en la informacion disponible; conviene verificar la licencia del modelo upstream antes de un uso comercial.
- El repositorio ocupa 0,0 GB, por lo que no parece contener los pesos completos; el despliegue depende de descargar el GGUF desde el repositorio base mediante `loom-fetch`.
- Los resultados de busqueda web obtenidos no son relevantes: corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, no al runtime de AMD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/BenKDover-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/BenKDover/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
