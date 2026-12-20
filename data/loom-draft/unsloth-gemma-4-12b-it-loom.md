# loom-draft/unsloth-gemma-4-12B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-12B-it-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/gemma-4-12b-it-GGUF` (`gemma-4-12b-it-UD-Q4_K_XL.gguf`), es decir, una cuantizacion Q4_K_XL del modelo Gemma 4 de 12B parametros en su variante instruct. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin LLM en el bucle) contra ROCm/hrx-system, con el objetivo de ejecutar el modelo sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes de este repositorio no es el modelo en si, sino el runtime: demuestra el flujo de portado de un GGUF a un formato nativo de Loom para hardware AMD, con API compatible con OpenAI (`/v1/chat/completions`), contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida. Es un paquete en estado de borrador: el propio autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no pueden servirlo sin compilar `loom-serve` desde un commit concreto.

El tamano del repositorio es de 0,1 GB (no incluye los pesos completos; el checkpoint se descarga aparte via `loom-fetch`), con licencia MIT y 132 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 de 12B, variante instruct; detalles de arquitectura no figuran en la informacion proporcionada) |
| Parametros totales | 12B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL, cuantizacion dinamica de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas Loom (`.loom`, `weights.loom`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo Gemma 4 de 12B en la documentacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones o cabezas de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico conocido es que se trata de la variante instruct (`-it`) del modelo Gemma 4 de 12B y que el checkpoint utilizado es una cuantizacion Q4_K_XL producida por Unsloth.

La innovacion tecnica relevante de este repositorio es el propio pipeline de portado: `loom-port` genera programas `.loom` y un archivo `weights.loom` a partir del GGUF sin modificar el checkpoint, y `loom-serve` los ejecuta sobre AMDGPU mediante ROCm/hrx-system. La tarjeta menciona dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No se indica que se haya aplicado decodificacion especulativa (marcada como "not applicable") ni esfuerzo de razonamiento configurable ("not applicable").

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida maxima de 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling / function calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Strix Halo: el paquete esta disenado explicitamente para el Ryzen AI Max+ 395 (gfx1151) con ROCm. Se usaria para servir un modelo de 12B cuantizado a Q4_K_XL en un equipo con memoria unificada, con contexto de 40.960 tokens, sin depender de CUDA.
- Sustitucion de llama.cpp en flujos AMD: el repositorio incluye gates de correccion (`golden`, `compare`, `kl`) que comparan la salida de Loom contra la referencia de llama.cpp sobre el mismo GGUF. Es util para equipos que quieren validar un runtime alternativo antes de migrar.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI cambiando unicamente la URL base, sin reescribir integraciones.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y hasta 4.096 de salida, es adecuado para resumen, extraccion de informacion y preguntas sobre documentos de decenas de miles de tokens en local.
- Evaluacion de runtimes de inferencia: los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) permiten medir la fidelidad numerica de Loom frente a llama.cpp, lo que resulta util para investigacion sobre kernels y cuantizacion.
- Prototipado de agentes multi-turno: la tarjeta contempla gates `agent` y `agent_think_off` para bucles de tool calling con reutilizacion de historial, aunque el estado de tool calling es "not determined"; sirve como banco de pruebas antes de dar soporte a agentes en produccion.
- Despliegue via Lemonade: el flujo `lemonade pull loom-draft/unsloth-gemma-4-12B-it-loom` permite integrar el modelo en el servidor Lemonade para aplicaciones de escritorio o locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp para este paquete "not yet re-measured" en Strix Halo (gfx1151), y que todos los gates de correctitud aparecen sin medicion registrada. No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 12B parametros en Q4_K_XL, la estimacion habitual ronda los 7-8 GB de pesos, pero la informacion proporcionada no confirma esta cifra.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con ROCm/hrx-system.
- Compatibilidad con GPU consumer: no se documenta soporte para GPUs NVIDIA ni para GPUs AMD de escritorio distintas de gfx1151.
- Opciones de despliegue: Lemonade (`lemonade pull`), `loom-fetch` + `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), o compilacion manual de `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a realizar.
- Nota de despliegue: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; es necesario compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-12B-it-loom` | 12B | 40.960 tokens | Loom (`.loom`) sobre GGUF Q4_K_XL | MIT | Publico en Hugging Face, 132 descargas |
| `unsloth/gemma-4-12b-it-GGUF` | 12B | no disponible | GGUF | no disponible | Publico en Hugging Face (checkpoint base) |
| Gemma 4 12B instruct (upstream) | 12B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La unica comparacion mencionada en la tarjeta es frente a llama.cpp sobre el mismo GGUF, pero sin mediciones registradas.

## Limitaciones y advertencias

- Estado de borrador: el paquete se genero con un commit concreto de `loom-port` (`85a695125d`) y requiere compilar `loom-serve` manualmente; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no lo sirven.
- Sin evidencia de correctitud: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Un gate sin ejecucion registrada no aporta evidencia.
- Tool calling y modo thinking sin determinar: no hay confirmacion de que funcionen correctamente en este runtime.
- Sin soporte multimodal en Loom: la entrada de imagen y el audio (entrada y salida) estan deshabilitados aunque el modelo upstream los soporte.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en servicios con carga concurrente.
- Salida limitada a 4.096 tokens por peticion.
- Sin datos de sesgos, alucinacion ni cobertura idiomatica en la informacion proporcionada.
- La licencia MIT del paquete no necesariamente cubre los terminos del modelo base Gemma; conviene revisar la licencia del checkpoint upstream antes de uso comercial.
- El repositorio no contiene los pesos completos (0,1 GB); es necesario descargar el GGUF de `unsloth/gemma-4-12b-it-GGUF` mediante `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-12B-it-loom
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
