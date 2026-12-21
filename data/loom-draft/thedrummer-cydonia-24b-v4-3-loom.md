# loom-draft/TheDrummer-Cydonia-24B-v4.3-loom

## Resumen

TheDrummer-Cydonia-24B-v4.3-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por el usuario loom-draft a partir del checkpoint GGUF sin modificar TheDrummer/Cydonia-24B-v4.3-GGUF, concretamente el archivo `Cydonia-24B-v4zg-Q4_K_M.gguf`. No es un modelo nuevo ni un fine-tune: es una portabilidad del modelo original al runtime Loom de AMD, orientada a GPUs Strix Halo (gfx1151), como el Ryzen AI Max+ 395.

La generacion se realizo con la herramienta loom-port (commit `85a695125d`) contra ROCm/hrx-system (commit `cffb8e5e85`), sin ningun LLM en el bucle. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), soporta un contexto de 40.960 tokens por peticion, un maximo de 4.096 tokens de salida y una concurrencia de una sola peticion.

Su relevancia es acotada pero concreta: permite ejecutar el modelo Cydonia 24B cuantizado en Q4_K_M sobre hardware AMD Strix Halo mediante el ecosistema Loom/Lemonade, algo que hasta ahora requeria llama.cpp u otros runtimes. Se trata de un borrador de runtime (draft runtime), no de una version estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base TheDrummer/Cydonia-24B-v4.3-GGUF) |
| Parametros totales | 24B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base TheDrummer/Cydonia-24B-v4.3-GGUF, sobre el que esta ficha no aporta detalles adicionales: no se especifica si es un transformer denso o MoE, ni el numero de tokens de entrenamiento, composicion del dataset o tecnicas de alineacion (RLHF, DPO). El checkpoint utilizado es la variante Q4_K_M, que ocupa aproximadamente 0,1 GB en el repositorio (los pesos se referencian desde el repo base mediante `loom-fetch`).

La innovacion tecnica de este paquete no esta en el modelo sino en el runtime: los programas `.loom` se generan con loom-port a partir de la configuracion del GGUF y se ejecutan en el runtime Loom de AMD (hrx-system). El paquete incluye `tokenizer.json`, `llm_config.json`, `model.json` con hashes sha256 de los ficheros fuente, e `info.json` con mediciones y evidencia de gates. La card advierte que los programas provienen de un commit concreto de loom-port y que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlos; es necesario compilar `loom-serve` desde ese mismo commit.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: no aplicable segun la card.
- Razonamiento / thinking: no aplicable segun la card.
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado no determinado.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: ejecutar Cydonia 24B Q4_K_M en un Ryzen AI Max+ 395 mediante `loom-serve` o Lemonade, aprovechando la memoria unificada del SoC para cargar el modelo sin GPU discreta.
- Servicio de chat compatible con OpenAI en local: exponer `/v1/chat/completions` en `127.0.0.1:8080` para integrarlo con clientes que ya hablan el protocolo OpenAI sin cambios de codigo.
- Procesamiento de documentos largos: el contexto de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion.
- Evaluacion comparativa de runtimes: usar los gates de correctitud de loom-benchmark (`golden`, `compare`, `kl`, `sampling`, `logits`) para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF.
- Prototipado de agentes y pipelines: aunque tool calling no es aplicable en esta configuracion, el modelo puede usarse como generador de texto en pipelines de un solo turno o conversaciones cortas con contexto largo.
- Banco de pruebas de cuantizacion Q4_K_M: validar el comportamiento de la cuantizacion Q4_K_M del modelo base en hardware AMD antes de adoptarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que las mediciones para Strix Halo (gfx1151) "not yet re-measured", y todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidos todavia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 24B, lo que en la practica ronda los 14-16 GB de pesos, pero la card no publica la cifra.
- GPU objetivo: AMD Strix Halo (gfx1151), como el Ryzen AI Max+ 395, con memoria unificada.
- GPU consumer: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a Strix Halo.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/TheDrummer-Cydonia-24B-v4.3-loom`).
- Opciones de ejecucion recomendadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completions en GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheDrummer-Cydonia-24B-v4.3-loom | 24B | 40.960 tokens | Loom (`.loom`) sobre Strix Halo | MIT | Borrador, requiere `loom-serve` desde commit concreto |
| TheDrummer/Cydonia-24B-v4.3-GGUF | 24B | no disponible | GGUF, ejecutable en llama.cpp | MIT | Publicado en Hugging Face |
| Mistral-Small-3.2-24B-Instruct-2506 | 24B | no disponible | GGUF / safetensors | no disponible | Publicado en Hugging Face (referenciado en los comandos de la card) |

El paquete Loom es funcionalmente equivalente al GGUF base en cuanto a modelo, pero anade una capa de runtime especifica para AMD. Frente a llama.cpp, la card no aporta aun comparativa de rendimiento medida.

## Limitaciones y advertencias

- Es un draft runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Todos los gates de correctitud figuran como no medidos en Strix Halo; no hay evidencia registrada de fidelidad frente a llama.cpp en este paquete.
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling, razonamiento/thinking y decodificacion especulativa no son aplicables en esta configuracion.
- La entrada de imagen no esta soportada por Loom, aunque el modelo upstream si la tiene.
- El estado del muestreo (sampling) no esta determinado.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base TheDrummer/Cydonia-24B-v4.3-GGUF antes de uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifica del modelo base en esta ficha.
- El rendimiento medido frente a llama.cpp no se ha vuelto a realizar; no hay cifras de latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/TheDrummer-Cydonia-24B-v4.3-loom
- Modelo base: https://huggingface.co/TheDrummer/Cydonia-24B-v4.3-GGUF
- Repositorio Loom: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
