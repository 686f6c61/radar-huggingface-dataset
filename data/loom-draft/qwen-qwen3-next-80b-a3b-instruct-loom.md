# loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom

## Resumen

`loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF` (`Qwen3-Next-80B-A3B-Instruct-Q4_K_M.gguf`). Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino portar el modelo base de Qwen a la pila de ejecucion Loom sobre ROCm/hrx-system, orientada a GPUs AMD (en concreto Strix Halo, gfx1151).

El modelo subyacente es Qwen3-Next-80B-A3B-Instruct, un modelo de arquitectura Mixture-of-Experts de Qwen con 80.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para inferencia eficiente con contexto largo. Este paquete concreto expone una API compatible con OpenAI (`/v1/chat/completions`) con una ventana de 40.960 tokens por peticion, concurrencia de 1 peticion y un maximo de 4.096 tokens de salida.

Su relevancia es acotada pero tecnica: permite ejecutar un MoE de 80B en cuantizacion Q4_K_M sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp. Es un paquete en estado de borrador (draft runtime): las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir todavia, y la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin compilar `loom-serve` desde el commit concreto de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base Qwen3-Next); paquete de ejecucion Loom sobre ROCm/hrx-system |
| Parametros totales | 80.000 millones (segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (segun el nombre del modelo base, sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` y `weights.loom` generados a partir de GGUF; incluye `tokenizer.json`, `llm_config.json`, `model.json` |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: toma el GGUF `Qwen3-Next-80B-A3B-Instruct-Q4_K_M.gguf` del repositorio `Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF` (revision `4c8630c`) y lo compila a programas Loom mediante `loom-port` en el commit `2f95d7bbcc`, construido contra ROCm/hrx-system en el commit `4804a0259e` con backports del runtime. La generacion es puramente mecanica ("the generator alone, no LLM in the loop"), es decir, no hay un modelo en el bucle de traduccion.

La arquitectura del modelo subyacente es Mixture-of-Experts con 80B de parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un modelo denso equivalente. El paquete Loom genera kernels especificos para la GPU objetivo y expone el modelo a traves de un servidor HTTP con API compatible con OpenAI. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO, porque la model card del paquete no los detalla y no se ha consultado la del modelo base.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la model card del paquete.
- Razonamiento / thinking: marcado como "not applicable" en el paquete.
- Razonamiento con esfuerzo variable (reasoning effort): "not applicable".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not applicable".
- Entrada/salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed): estado "not determined".
- Capacidades multilingues: no disponible (idiomas no declarados en el paquete).

## Casos de uso

- Ejecucion local de un MoE de 80B en hardware AMD Strix Halo: el paquete esta disenado para correr sobre Ryzen AI Max+ 395 (gfx1151) con el runtime Loom, permitiendo inferencia de un modelo de gran escala en un equipo integrado sin GPU dedicada de datacenter.
- Servidor de chat compatible con OpenAI para prototipado: al exponer `/v1/chat/completions`, se puede integrar con clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir, extraer informacion o responder preguntas sobre documentos de decenas de miles de tokens en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) disenadas para comparar la salida de Loom frente a llama.cpp sobre el mismo GGUF, lo que lo hace util para validar la fidelidad numerica de un runtime alternativo.
- Investigacion en portabilidad de modelos GGUF a aceleradores AMD: sirve como caso de estudio de traduccion automatica de checkpoints GGUF a programas nativos `.loom`.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia MIT del paquete facilita su uso y redistribucion en proyectos comerciales o internos.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom` permite incorporar el modelo a la pila de Lemonade una vez que la version de hrx-loom incluya el commit requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del paquete indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint de origen es Q4_K_M de un MoE de 80B, lo que en la practica implica decenas de gigabytes de memoria, pero la model card no publica la cifra.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Compatibilidad con GPU consumer: el paquete esta orientado a AMD Strix Halo; no se declara soporte para NVIDIA ni para otras GPU consumer.
- Opciones de despliegue:
  - `loom-serve` con `hrx-loom[hf]==0.3.0` (requiere compilar `loom-serve` desde el commit `2f95d7bbcc` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade mediante `lemonade pull loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom`, aunque la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.
  - Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.
- Latencia y throughput: no disponibles (no se han vuelto a medir).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom | 80B totales / 3B activos | 40.960 tokens | MIT | Loom (`.loom`) sobre ROCm/hrx-system | Publicado en HF, runtime en borrador |
| Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF | 80B totales / 3B activos | no disponible en esta ficha | no disponible en esta ficha | GGUF | Publicado en HF (modelo base) |
| llama.cpp (referencia de ejecucion del mismo GGUF) | 80B totales / 3B activos | no disponible | no disponible | GGUF | Runtime ampliamente disponible |

La comparativa se limita al mismo modelo base en distintos formatos de ejecucion, porque no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete se genero con un runtime draft de loom-port (`2f95d7bbcc`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo sin recompilar `loom-serve`.
- Sin mediciones: ninguna puerta de correccion ni benchmark de rendimiento ha sido re-medida para Strix Halo; no hay evidencia publicada de fidelidad numerica frente a llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico concurrente.
- Salida maxima de 4.096 tokens por peticion, insuficiente para tareas que requieran respuestas muy largas.
- Tool calling y muestreo marcados como "not determined": no hay garantia de que funcionen correctamente.
- Sin soporte de razonamiento (thinking), razonamiento con esfuerzo, decodificacion especulativa, imagen ni audio segun la model card.
- Idiomas soportados no declarados en el paquete.
- Dependencia de hardware AMD especifico (Strix Halo, gfx1151); no se declara soporte para otras GPU.
- Licencia MIT del paquete, pero la licencia del modelo base no se detalla en la informacion disponible; conviene verificar la del repositorio Qwen antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se documentan en la model card del paquete.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/loom-draft/Qwen-Qwen3-Next-80B-A3B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, no relacionados con este paquete; se han descartado por no ser relevantes.
