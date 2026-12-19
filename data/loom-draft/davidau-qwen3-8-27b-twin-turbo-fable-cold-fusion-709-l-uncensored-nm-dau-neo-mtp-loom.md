# loom-draft/DavidAU-Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` para el checkpoint GGUF `Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP` en cuantización Q4_K_M, publicado por el usuario `loom-draft` y derivado del repositorio de `DavidAU`. Su propósito es ejecutar ese GGUF concreto sobre GPUs AMD mediante el runtime `hrx-loom`/`loom-serve`, sin modificar los pesos originales: el paquete solo aporta los programas generados, el tokenizador, la configuración y la tarjeta de modelo.

El interés práctico es acotado pero claro: permite servir un modelo de aproximadamente 27.000 millones de parámetros en hardware AMD con memoria unificada (el autor cita AMD Ryzen AI Max+ 395 "Strix Halo", gfx1151) con una API compatible con OpenAI y un contexto declarado de 40.960 tokens por petición. La contrapartida es que se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía y hay que compilar `loom-serve` desde un commit concreto.

La información disponible sobre el modelo subyacente (arquitectura, datos de entrenamiento, benchmarks) es mínima, y las mediciones de rendimiento y las puertas de corrección de este paquete aparecen como "no re-medidas". Todo lo cuantitativo que sigue procede de la model card del paquete o de los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | aproximadamente 27.000 millones (deducido del nombre del checkpoint; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas Loom (`.loom`) mas `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |
| Modelo base | DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF |
| Tamano del repo | 0,0 GB en el momento de la consulta |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente en los materiales disponibles: la model card del paquete no describe capas, atencion, tipo de mezcla de expertos ni proceso de entrenamiento, y los metadatos de Hugging Face no aportan detalles. El nombre del checkpoint sugiere un ajuste fino de la familia Qwen3.8 de 27.000 millones de parametros, con variantes de "uncensored" y "MTP" (posible prediccion multi-token), pero estos extremos no estan confirmados por documentacion tecnica en la informacion proporcionada.

Lo que si esta documentado es la capa de despliegue. `loom-port` (commit `85a695125d`) genera, sin intervencion de un LLM en el bucle, programas `.loom` y kernels a partir del GGUF `Qwen3.8-27B-TTURBO-Fable-C-Fusion-709-L-Uncen-NM-DAU-NEO-Q4_K_M.gguf`, compilados contra ROCm/hrx-system (`cffb8e5e85`) con backports propios del runtime. El paquete incluye `model.json` con hashes sha256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con mediciones y evidencias de puertas, y `REPORT.md` con la metodologia. La decodificacion especulativa figura como "no aplicable" y no se documenta ninguna innovacion de atencion o de inferencia mas alla de las opciones de runtime (`completion_spin_ns` para espera activa de finalizaciones de GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado).

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta segun el preset.
- Concurrencia de una sola peticion: no apto para servir varios usuarios en paralelo sin instancias adicionales.
- Tool calling: estado "no determinado" en la model card; no hay evidencia registrada de la puerta `agent` ni de `agent_think_off`.
- Razonamiento / modo thinking: estado "no determinado"; la puerta `agent_think_off` existe pero sin ejecucion registrada.
- Esfuerzo de razonamiento: estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite segun la propia model card.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "no determinado"; la puerta `sampling` no tiene ejecucion registrada.
- Multilingue: no disponible; no se declaran idiomas en los metadatos.

## Casos de uso

- Asistente de chat local en un equipo con AMD Ryzen AI Max+ 395: el paquete esta pensado exactamente para este escenario, con `loom-fetch` y `loom-serve` sobre `amdgpu://`, y permite exponer un endpoint compatible con OpenAI en `127.0.0.1:8080` sin depender de CUDA.
- Procesamiento de documentos largos en local: el limite de 40.960 tokens por peticion permite resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes que caben en ese presupuesto, siempre que la salida quepa en 4.096 tokens.
- Evaluacion comparativa de runtimes en hardware AMD: las puertas de correccion (`golden`, `compare`, `kl`, `logits`, `decision`) estan disenadas para comparar Loom frente a llama.cpp token a token sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas de fidelidad numerica.
- Integracion en prototipos de agentes: la API es compatible con OpenAI, de modo que clientes existentes pueden apuntar al endpoint local; no obstante, el soporte de tool calling no esta determinado y habria que validarlo antes de usarlo en bucles multi-paso.
- Sustitucion de un backend CUDA en pipelines internos: al mantener el formato de peticiones de OpenAI, un servicio que hoy llame a un servidor compatible puede redirigirse a `loom-serve` cambiando la URL base, con la limitacion de una sola peticion concurrente.
- Reproduccion de inferencia para auditoria: `model.json.lock` fija los ficheros fuente con sha256 y `info.json` registra versiones y evidencias, lo que facilita reconstruir exactamente el entorno de ejecucion en un commit concreto de `loom-port`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "no se han re-medido todavia", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene una ejecucion registrada. Tampoco se aportan cifras de latencia ni de throughput.

| Puerta | Estado en Strix Halo |
|---|---|
| `kernel_tests` | no re-medida |
| `golden` | no re-medida |
| `compare` | no re-medida |
| `kl` | no re-medida |
| `vision` | no re-medida |
| `consistency` | no re-medida |
| `spec` | no re-medida |
| `agent` | no re-medida |
| `agent_think_off` | no re-medida |
| `sampling` | no re-medida |
| `logits` | no re-medida |
| `decision` | no re-medida |

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la informacion proporcionada. Como referencia de calculo, un checkpoint de aproximadamente 27.000 millones de parametros en Q4_K_M ocupa del orden de 15 a 17 GB de pesos, a lo que hay que sumar la cache KV para 40.960 tokens de contexto; la cifra exacta no esta publicada en la ficha.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete esta generado contra ROCm/hrx-system.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que es especifico de Loom sobre AMD; para esas GPUs habria que usar el GGUF original con llama.cpp u otro runtime.
- Cabe en GPU de consumo: no hay datos de consumo de memoria ni de rendimiento en tarjetas de consumo; el escenario previsto es un SoC con memoria unificada, no una GPU dedicada.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port` mientras no exista una release de `hrx-loom` con esa revision) o Lemonade, aunque la model card advierte de que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Opciones de runtime recomendadas en la ficha: `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` para reservar el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este paquete.

## Comparativa con modelos similares

No hay datos de rendimiento del paquete que permitan una comparacion cuantitativa. A modo de referencia estructural:

| Aspecto | Este paquete (Loom, Q4_K_M) | GGUF original de DavidAU | Ejecucion con llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `weights.loom` | GGUF | GGUF |
| Runtime | `hrx-loom` / `loom-serve` (borrador) | Cualquiera compatible con GGUF | llama.cpp |
| Hardware objetivo | AMD gfx1151 (Strix Halo) | Multiples | Multiples |
| Contexto | 40.960 tokens por peticion | No disponible | Depende de configuracion |
| Concurrencia | 1 peticion | No disponible | Configurable |
| Licencia | MIT | MIT (heredada) | MIT (heredada) |
| Estado de validacion | Sin puertas registradas | No disponible | Referencia usada por las puertas |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con `hrx-loom` 0.3.0 publicado ni con Lemonade; es necesario compilar `loom-serve` desde el commit indicado, lo que anade friccion y riesgo de incompatibilidades.
- Ausencia total de evidencias de correccion: ninguna puerta de `loom-benchmark` tiene ejecucion registrada para este paquete, de modo que no hay prueba publicada de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: no se recomienda usar el paquete en produccion para agentes o function calling sin validarlo antes.
- Sin soporte de vision en Loom, aunque el modelo original la tenga: cualquier caso de uso con imagenes queda fuera.
- Concurrencia limitada a una peticion y salida maxima de 4.096 tokens: restricciones del preset que afectan a cargas de trabajo reales.
- Modelo base con etiqueta "Uncensored": el ajuste elimina o reduce filtros de seguridad, por lo que puede generar contenido inapropiado; requiere controles propios si se expone a usuarios.
- Riesgo de alucinacion no evaluado: no hay mediciones de fidelidad factual ni de sesgos en la informacion disponible.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y tamano de repo de 0,0 GB, lo que sugiere que los artefactos pueden no estar completos o que el paquete es muy reciente.
- Licencia MIT declarada en el paquete, heredada del modelo base; conviene verificar las condiciones del checkpoint original antes de un uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/DavidAU-Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-loom
- Checkpoint GGUF base: https://huggingface.co/DavidAU/Qwen3.8-27B-TWIN-TURBO-Fable-Cold-Fusion-709-L-Uncensored-NM-DAU-NEO-MTP-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
