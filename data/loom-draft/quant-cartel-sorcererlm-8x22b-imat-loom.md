# loom-draft/Quant-Cartel-SorcererLM-8x22b-iMat-loom

## Resumen

`loom-draft/Quant-Cartel-SorcererLM-8x22b-iMat-loom` es un paquete de despliegue en formato Loom (`.loom` programs y una tarjeta `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `Quant-Cartel/SorcererLM-8x22b-iMat-GGUF` (`SorcererLM-8x22b-iMat-IQ2_S.gguf`). No es un modelo entrenado de nuevo ni un fine-tune: es una conversión del GGUF original a los programas Loom que ejecuta el runtime `hrx-loom` sobre GPU AMD, en concreto el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir el checkpoint original con una API compatible con OpenAI (`/v1/chat/completions`) usando el stack Loom/ROCm, con un límite de contexto de 40.960 tokens por petición, un máximo de 4.096 tokens de salida y una única petición concurrente. El paquete se publica como borrador ("draft runtime"): requiere una compilación específica de `loom-serve` desde el commit `85a695125d` de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

El nombre del checkpoint indica una arquitectura 8x22b (presumiblemente MoE) en cuantización IQ2_S, pero la información disponible no documenta parámetros, contexto nativo del modelo base, idiomas ni datos de entrenamiento. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre del checkpoint indica 8x22b; no se documenta el tipo de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del runtime Loom) |
| Tipos de cuantizacion | IQ2_S (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` para el runtime Loom |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) |
| Estado del runtime | borrador (requiere `loom-serve` compilado desde `loom-port` @ `85a695125d`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del checkpoint `SorcererLM-8x22b-iMat-GGUF` ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El nombre sugiere una arquitectura 8x22b, pero no se confirma en la model card. Tampoco hay datos sobre innovaciones tecnicas del modelo base.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` genera programas Loom a partir del GGUF sin modificar el checkpoint ("unmodified GGUF checkpoint"). El runtime `hrx-loom` expone una API estilo OpenAI y aplica un preset con contexto de 40.960 tokens, `max_tokens` de 4.096 y concurrencia 1. La tarjeta describe una bateria de puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) comparadas contra llama.cpp, pero todas aparecen como "not yet re-measured" en Strix Halo: no hay evidencia registrada de correccion ni de rendimiento para este paquete.

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento / modo thinking: no aplicable segun la tarjeta.
- Decodificacion especulativa: no aplicable segun la tarjeta.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): no determinado.
- Capacidades multilingues: no disponibles.
- Concurrencia: una sola peticion simultanea.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta pensado para ejecutar el checkpoint IQ2_S directamente sobre el Ryzen AI Max+ 395 mediante `loom-serve`, sin necesidad de GPU dedicada, usando el pool de memoria fijo (`--pool_backing=fixed`) para reservar memoria por adelantado.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente compatible con OpenAI al endpoint local `http://127.0.0.1:8080` para probar prompts y flujos de chat sin reescribir el codigo de integracion.
- Evaluacion de la pila Loom/ROCm: el paquete sirve como caso de prueba para medir el rendimiento y la correccion de `hrx-loom` frente a llama.cpp sobre el mismo GGUF, con las puertas de `loom-benchmark` como criterio.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, admite resumen o analisis de documentos extensos en un entorno de escritorio con hardware AMD.
- Generacion de texto por lotes de baja concurrencia: con una sola peticion concurrente y 4.096 tokens de salida, encaja en tareas secuenciales como redaccion asistida o generacion de respuestas a partir de plantillas.
- Reproducibilidad de despliegues: `loom-fetch` verifica los sha256 de los ficheros fuente fijados en `model.json.lock` y el checkpoint se referencia a un commit concreto (`3a403c8`), lo que permite reconstruir el entorno exacto en otra maquina Strix Halo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La seccion "Performance vs llama.cpp" de la tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de correccion aparecen sin medicion registrada.

## Requisitos de hardware

- VRAM/RAM: no disponible. El checkpoint es IQ2_S de un modelo etiquetado 8x22b, pero no se publica el tamano en bytes ni el consumo medido.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), un APU con memoria unificada; no se documenta soporte en otras GPU.
- GPU consumer NVIDIA: no disponible; el paquete esta generado para el backend ROCm/hrx-system.
- Despliegue: `loom-serve` (requiere compilacion desde `loom-port` @ `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/Quant-Cartel-SorcererLM-8x22b-iMat-loom`, aunque la tarjeta advierte de que la version publicada de Lemonade todavia no puede servir el paquete).
- Opciones de ejecucion documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni mediciones frente a llama.cpp u otras pilas de inferencia para este paquete.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, etc.) aparecen como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo.
- Concurrencia limitada a una peticion simultanea, lo que descarta cargas de servidor con varios usuarios.
- Salida maxima de 4.096 tokens por respuesta.
- Tool calling, modo thinking, decodificacion especulativa, vision y audio no estan soportados.
- El comportamiento de muestreo (temperature, top_k, seed) no esta determinado.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion del modelo base.
- La licencia MIT se declara en la tarjeta del paquete; no se detallan condiciones adicionales del checkpoint de origen.
- El repositorio aparece con 0.0 GB de tamano y 0 descargas en el momento de la consulta, lo que sugiere que los artefactos pueden no estar subidos o que la tarjeta es un borrador.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Quant-Cartel-SorcererLM-8x22b-iMat-loom
- Checkpoint base: https://huggingface.co/Quant-Cartel/SorcererLM-8x22b-iMat-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
