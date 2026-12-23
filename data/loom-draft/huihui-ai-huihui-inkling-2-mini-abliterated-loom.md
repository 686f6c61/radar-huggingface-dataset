# loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom

## Resumen

Este repositorio no contiene un modelo entrenado, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta loom-port a partir del checkpoint GGUF ya existente `huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF`, concretamente el archivo `unsloth/Inkling-2-Mini-UD-Q4_K_XL.gguf`. El autor del paquete es el usuario `loom-draft`, y el modelo subyacente es una variante "abliterated" de Inkling-2-Mini, un modelo pequeño de la familia Inkling-2 de Thinking Machines. La relevancia de esta publicación es operativa: ofrece un camino de ejecución del GGUF sobre GPUs AMD Strix Halo mediante el runtime hrx-loom, con mediciones comparativas frente a llama.cpp ROCm.

El paquete está marcado por el propio autor como "draft runtime": requiere compilar `loom-serve` desde un commit concreto de loom-port (`85a695125d`) y no funciona con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin ese paso previo. El repositorio ocupa 0.0 GB y declara licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Inkling-2-Mini; el paquete es un artefacto de despliegue Loom, no una arquitectura nueva) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features del paquete) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |
| Modelo base | huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo subyacente en la informacion proporcionada. El paquete Loom se genera con loom-port "the generator alone, no LLM in the loop", es decir, sin intervencion de un LLM en la generacion del paquete, y se compila contra ROCm/hrx-system en el commit `cffb8e5e85` con backports de runtime de loom-port.

La innovacion tecnica destacable no esta en el modelo sino en el runtime: Loom expone el GGUF a traves de `loom-serve` con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El paquete no incluye cabezal MTP ni drafter, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Tool calling: estado "no determinado" segun la tabla de features del autor.
- Razonamiento / thinking: marcado como "no aplicable" en el paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplicable.
- Sampling: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPUs AMD Strix Halo: el paquete esta disenado y medido especificamente para runners AMD DevLab Dispatch Strix Halo a 85 W, con `loom-serve --device=amdgpu://`, lo que permite ejecutar el GGUF en hardware AMD sin depender de CUDA.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos de hasta 32k tokens: las mediciones de prefill cubren documentos de 1k a 32k tokens (de 297,1 a 59,1 tok/s), por lo que es viable para resumen o analisis de documentos extensos en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye `info.json` con throughput bruto y metodologia, util para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts.
- Entornos de investigacion sobre modelos "abliterated": al derivar de una variante abliterated de Inkling-2-Mini, sirve para estudiar el comportamiento de modelos sin las capas de rechazo, siempre que se acepten las implicaciones eticas.
- Despliegue en Lemonade: con `lemonade pull loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom` se integra en el flujo de Lemonade, aunque el autor advierte que las versiones actuales aun no pueden servirlo sin el build manual.

## Benchmarks y rendimiento

El autor publica mediciones de throughput de Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` en AMD Strix Halo (runner X2-LA05-S01-D07, limite de 85 W, 2026-12-20). Valores medianos de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 35,6 | -2 % |
| Decode, contexto 2k | 31,8 | +0 % |
| Decode, contexto 32k | 21,4 | +5 % |
| Prefill, documento 1k | 297,1 | -46 % |
| Prefill, documento 2k | 253,8 | -56 % |
| Prefill, documento 8k | 180,9 | -69 % |
| Prefill, documento 16k | 111,3 | -79 % |
| Prefill, documento 32k | 59,1 | -88 % |
| 4 streams, decode agregado | no registrado | no disponible |
| Decodificacion especulativa | n/a | n/a |

No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible (el paquete no declara el tamano del GGUF; el repo ocupa 0.0 GB porque solo contiene programas `.loom` y metadatos).
- GPU objetivo: AMD Strix Halo (medido en AMD DevLab Dispatch runners a 85 W). No hay datos para NVIDIA ni para GPUs de consumo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d`), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia comparativa. vLLM, Ollama y TGI no aparecen en la documentacion.
- Latencia y throughput: decode de 21,4 a 35,6 tok/s segun contexto; prefill de 59,1 a 297,1 tok/s segun longitud del documento (ver tabla de benchmarks).
- Configuracion recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | llama.cpp ROCm b1412 sobre el mismo GGUF | Lemonade / hrx-loom 0.3.0 |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | Paquete Loom |
| Estado | Draft runtime (requiere build manual) | Estable | No puede servirlo aun |
| Decode corto | 35,6 tok/s | ~2 % superior | no disponible |
| Prefill 32k | 59,1 tok/s | hasta 88 % superior | no disponible |
| Contexto | 40.960 tokens | 65.536 configurado (`-c 65536`) | no disponible |
| Licencia | MIT | MIT (heredada) | MIT |

No se dispone de comparativas con otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; es obligatorio compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de correccion: las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con multiples usuarios.
- Entrada de imagen no soportada por Loom aunque el modelo upstream si la tenga.
- Tool calling, sampling y esfuerzo de razonamiento sin determinar.
- Modelo "abliterated": la variante elimina mecanismos de rechazo, con el riesgo asociado de generar contenido inapropiado o danino; requiere filtros adicionales en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados.
- Idiomas soportados no disponibles, por lo que no se puede garantizar cobertura multilingue.
- El margen de prefill es negativo frente a llama.cpp en todos los tamanos de documento (hasta -88 % a 32k), lo que penaliza cargas con prompts largos.
- Las mediciones se realizaron en runners concretos de AMD DevLab que varian entre sesiones, y el propio autor indica que el margen de ruido es de +-3 %.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/huihui-ai-Huihui-Inkling-2-Mini-abliterated-loom
- Modelo base (GGUF): https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 50564488258): https://github.com/loom-fun/loom-port/actions/runs/50564488258
