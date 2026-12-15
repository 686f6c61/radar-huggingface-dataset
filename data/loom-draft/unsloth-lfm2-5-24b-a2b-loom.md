# loom-draft/unsloth-LFM2.5-24B-A2B-loom

## Resumen

`loom-draft/unsloth-LFM2.5-24B-A2B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `unsloth/LFM2.5-24B-A2B-GGUF`, en concreto la variante cuantizada `LFM2.5-24B-A2B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino empaquetar un GGUF ya existente para ejecutarlo con el runtime `loom-serve` sobre GPUs AMD (ROCm/hrx-system), con especial orientacion a APUs Strix Halo (gfx1151).

El paquete se genero con la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervencion de un LLM en el bucle de generacion, y expone una API compatible con OpenAI en `/v1/chat/completions`. El modelo subyacente es LFM2.5-24B-A2B, un modelo de la familia LFM de Liquid AI con 24.000 millones de parametros totales y 2.000 millones activos (arquitectura MoE), del que esta ficha solo puede documentar los datos que aparecen en la informacion proporcionada.

Su relevancia es acotada: se trata de un runtime en estado de borrador, con 0 descargas y 0 likes en el momento de la consulta, cuyas mediciones de rendimiento y puertas de correccion aun no se han vuelto a medir en Strix Halo. Resulta util como referencia tecnica del ecosistema Loom y de la ruta de ejecucion de GGUF en AMD, pero no como artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base LFM2.5-24B-A2B es de tipo MoE, segun el sufijo A2B) |
| Parametros totales | 24B (segun el nombre del modelo base) |
| Parametros activos | 2B (segun el sufijo A2B del nombre) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` y `weights.loom`) |

Otros datos del paquete: `max_tokens` del preset fijado en 4.096; concurrencia de 1 peticion simultanea; esquema de tarjeta `loom-card/3`; generador de tarjeta `7742274`; versiones de `loom-skills` y `hrx-loom` desconocidas. El tamano del repositorio en Hugging Face figura como 0,0 GB.

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se detalla el tipo de transformer, el numero de capas, la dimension de atencion ni el mecanismo de mezcla de expertos. El sufijo `A2B` del nombre indica un modelo de mezcla de expertos con 2.000 millones de parametros activos sobre 24.000 millones totales, pero no se aportan cifras de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si documenta la tarjeta es la capa de ejecucion: `loom-port` traduce el GGUF a programas `.loom` y genera los kernels asociados, compilados contra `ROCm/hrx-system` en la revision `4804a0259e` con backports de runtime. El paquete incluye `tokenizer.json`, `llm_config.json` (configuracion desde la que se generaron los programas) e `info.json` con las mediciones y evidencias de puertas. No se menciona decodificacion especulativa (marcada como "not applicable"), ni atencion lineal, ni ninguna innovacion de inferencia mas alla del propio runtime Loom.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, adecuada para documentos de decenas de miles de tokens.
- Salida maxima de 4.096 tokens por respuesta (valor del preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Entrada de imagen: "not applicable".
- Entrada y salida de audio: "not applicable".
- Decodificacion especulativa: "not applicable".
- Muestreo (temperatura, top_k, semilla): estado "not determined".
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de runtime en AMD: el paquete sirve para probar `loom-serve` sobre una APU Strix Halo (gfx1151) con un GGUF cuantizado en Q4_K_XL, midiendo latencia y correccion frente a la referencia de llama.cpp. Es el escenario para el que se publico.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-LFM2.5-24B-A2B-loom` permite desplegar el modelo como endpoint local compatible con OpenAI y consumirlo desde clientes que ya hablan ese protocolo.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o extraer informacion de contratos, informes o expedientes de decenas de paginas en una sola llamada, siempre que la concurrencia de 1 peticion sea suficiente.
- Asistente de chat de un solo usuario en estacion de trabajo: el limite de una peticion concurrente y 4.096 tokens de salida encaja con un uso interactivo individual sobre hardware AMD de escritorio.
- Banco de pruebas de cuantizacion: al estar construido sobre `UD-Q4_K_XL`, permite comparar la calidad de esta cuantizacion frente a otras variantes del mismo GGUF usando las puertas `golden` y `compare` de loom-benchmark cuando se midan.
- Referencia para desarrolladores de Loom: los ficheros `program/*.loom`, `weights.loom` y `REPORT.md` documentan el proceso de generacion y medicion, y sirven como plantilla para empaquetar otros GGUF con `loom-port`.
- Validacion de kernels: las puertas `kernel_tests`, `kl` y `logits` estan disenadas para verificar que los kernels generados reproducen la matematica exacta del GGUF; el paquete es un caso de prueba para ese flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco hay comparativa de rendimiento frente a llama.cpp con valores numericos.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia del orden de magnitud, un GGUF de 24B en Q4_K_XL ocupa del orden de 13-15 GB de pesos, pero la tarjeta no publica cifra de memoria del preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Compatibilidad con GPU consumer: no disponible; el runtime se invoca con `--device=amdgpu://`, por lo que requiere una GPU AMD con ROCm.
- Opciones de despliegue: `loom-serve` (con `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade. La tarjeta advierte de que `hrx-loom` 0.3.0 publicado y Lemonade aun no pueden servir estos programas; hasta que exista una release con la revision `4804a0259e`, hay que compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete Loom, por lo que la comparativa se limita a caracteristicas verificables.

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-LFM2.5-24B-A2B-loom` | 24B totales / 2B activos | 40.960 tokens | Loom (`.loom`) sobre `loom-serve` / Lemonade | MIT | 0 descargas, runtime en borrador |
| `unsloth/LFM2.5-24B-A2B-GGUF` | 24B totales / 2B activos | no disponible | GGUF (llama.cpp y derivados) | no disponible | checkpoint de origen, commit `aacc778` |
| `LiquidAI/LFM2.5-24B-A2B` | 24B totales / 2B activos | no disponible | pesos originales | no disponible | referenciado en el ejemplo de peticion de la tarjeta |

La diferencia practica entre el paquete Loom y el GGUF de origen no esta en el modelo, que es el mismo sin modificar, sino en el runtime: Loom genera kernels propios para AMD y expone una API OpenAI, mientras que el GGUF se ejecuta con llama.cpp. No se dispone de datos de rendimiento que permitan afirmar cual es mas rapido.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de una revision de `loom-port` no incluida en `hrx-loom` 0.3.0 ni en Lemonade; sin compilar `loom-serve` desde ese commit, el paquete no se puede servir.
- Ausencia total de evidencias de correccion: ninguna de las doce puertas de loom-benchmark tiene ejecucion registrada en Strix Halo, por lo que no hay garantia medida de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no hay latencia, throughput ni comparativa con llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta escenarios de servidor multiusuario.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para generaciones largas.
- Tool calling y modo thinking sin determinar; no deben asumirse en produccion.
- Sin soporte de imagen ni de audio.
- Idiomas soportados no disponibles; no se puede confirmar el comportamiento multilingue.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia MIT declarada en la tarjeta, pero la licencia del modelo base LFM2.5-24B-A2B no se detalla en la informacion proporcionada; conviene verificarla antes de un uso comercial.
- El repositorio figura con 0,0 GB y 0 descargas; los ficheros se obtienen con `loom-fetch`, que verifica los sha256 de `model.json.lock`.
- El ejemplo de peticion usa el identificador de modelo `LiquidAI/LFM2.5-24B-A2B`, no el del repositorio Loom.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-LFM2.5-24B-A2B-loom
- Checkpoint GGUF de origen: https://huggingface.co/unsloth/LFM2.5-24B-A2B-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la plataforma de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con este paquete de modelos; se han descartado.
