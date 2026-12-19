# loom-draft/Abiray-Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-loom

## Resumen

Abiray-Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF` (variante IQ3_S). Lo publica el usuario `loom-draft` dentro del ecosistema Loom, una pila de ejecución de ROCm/hrx-system orientada a GPUs AMD, concretamente a Strix Halo (gfx1151).

El modelo subyacente es un fine-tune "uncensored" de Inkling-2-Mini, orientado a generación de texto y chat con restricciones de contenido reducidas. La aportación de este repositorio no es el entrenamiento del modelo, sino su portabilidad a Loom: programas generados automáticamente con `loom-port` (sin LLM en el bucle) que exponen una API compatible con OpenAI (`/v1/chat/completions`) sobre el hardware AMD.

Es relevante ahora porque demuestra la cadena de herramientas Loom para llevar checkpoints GGUF de terceros a GPUs AMD fuera del ecosistema CUDA, aunque el propio autor advierte que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y las mediciones de rendimiento y correctitud en Strix Halo están pendientes de repetirse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de origen; arquitectura del modelo base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ3_S (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas Loom generados (`program/*.loom`, `weights.loom`) |

Otros datos del paquete: salida maxima de 4.096 tokens (preset `max_tokens`), concurrencia de 1 peticion simultanea, API compatible con OpenAI, esquema de tarjeta `loom-card/3`, generador de tarjeta `7742274`.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base (tipo de transformer, numero de capas, atencion, etc.) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El checkpoint de origen es un fine-tune de Inkling-2-Mini con la etiqueta "Uncensored" y la variante "GSQ-RCO", cuyos detalles tecnicos no se documentan en la informacion disponible.

Lo que si documenta el paquete es la capa de ejecucion: los programas `.loom` se generan con `loom-port` en el commit `85a695125d`, compilados contra ROCm/hrx-system `cffb8e5e85` con backports de runtime. El despliegue usa `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y versiones.

## Capacidades

- Generacion de texto y chat mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: estado "no determinado" en la informacion proporcionada.
- Razonamiento / modo thinking: marcado como "no aplicable" en la tabla de caracteristicas.
- Decodificacion especulativa: "no aplicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la tarjeta.
- Entrada/salida de audio: "no aplicable".
- Capacidades multilingues: no disponible.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Evaluacion de la pila Loom en GPUs AMD: el paquete sirve para probar la cadena `loom-fetch` + `loom-serve` sobre Strix Halo (gfx1151) con un modelo real, verificando la API compatible con OpenAI y el rendimiento frente a llama.cpp.
- Prototipado de chat local en equipos con Ryzen AI Max+ 395: con 40.960 tokens de contexto y salida de 4.096 tokens, permite mantener conversaciones largas en local sin depender de CUDA.
- Investigacion sobre modelos sin censura: util para estudiar comportamiento de modelos con filtros reducidos en tareas de red teaming o analisis de sesgos, con la advertencia de que el contenido generado no esta filtrado.
- Generacion de texto sobre documentos extensos: el contexto de 40k tokens admite resumen y preguntas sobre documentos de decenas de paginas en una sola peticion.
- Integracion en pipelines con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier cliente compatible con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Banco de pruebas de correctitud: el paquete define gates (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) que permiten validar la fidelidad de Loom frente a llama.cpp en el mismo GGUF, util para desarrolladores de la pila.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguno de los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face.

## Requisitos de hardware

- VRAM estimada: no disponible (no se indican parametros del modelo; el checkpoint es IQ3_S, cuantizacion de 3 bits, pero no se da el tamano en GB).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun los tags y la tarjeta.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend AMD de Loom (`amdgpu://`).
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port `85a695125d`), `loom-fetch` para descarga, y Lemonade como cliente (`lemonade pull`), aunque la tarjeta advierte que Lemonade y hrx-loom 0.3.0 publicados todavia no pueden servir estos programas.
- Latencia y throughput: no disponibles; pendientes de medicion en Strix Halo.
- Nota de configuracion: `completion_spin_ns=4294967295` activa espera activa (consume CPU) y `--pool_backing=fixed` reserva memoria por adelantado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (ni parametros, ni benchmarks, ni contexto de alternativas). El unico punto de comparacion mencionado es llama.cpp como referencia de correctitud y rendimiento, pero sin cifras publicadas en esta tarjeta.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit concreto de loom-port y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correctitud: todos los gates de la tarjeta aparecen como "not yet re-measured"; no hay prueba registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo.
- Modelo "uncensored": el fine-tune reduce filtros de contenido, lo que implica riesgo de generar contenido inapropiado o danoso; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks publicados.
- Tool calling, razonamiento y sampling: estados "no determinado" o "no aplicable"; no asumir soporte de agentes multi-paso.
- Vision no soportada en Loom aunque el modelo upstream la tenga.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Idiomas soportados no documentados.
- Licencia MIT: permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas aqui.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; proyecto sin validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/Abiray-Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-loom
- Modelo base GGUF: https://huggingface.co/Abiray/Inkling-2-Mini-Unbound-Uncensored-v3.1-GSQ-RCO-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit referenciado): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
