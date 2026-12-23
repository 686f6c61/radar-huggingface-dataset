# loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom

## Resumen

`loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF`, en concreto la variante cuantizada `gemma-4-26B-A4B-it-qat-heretic-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se distribuye con licencia MIT. No es un modelo nuevo ni un fine-tune adicional: es una conversión de un GGUF existente a un formato de ejecución propio del ecosistema Loom, orientado a GPUs AMD (en concreto Strix Halo, gfx1151).

El interés del paquete es de infraestructura más que de modelado: permite servir el checkpoint original mediante `loom-serve` y la API compatible con OpenAI `/v1/chat/completions`, con un preset de 40.960 tokens de contexto por petición, 1 petición concurrente y un máximo de 4.096 tokens de salida. Según la model card, los programas se generaron con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system `cffb8e5e85`, sin LLM en el bucle de generación.

Se trata de un borrador de runtime: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía, y las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como no re-medidas en Strix Halo. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (el nombre indica un modelo Gemma 4 de tipo MoE con 26B totales y 4B activos, no confirmado en la ficha) |
| Parametros totales | 26B (segun el identificador del modelo; no detallado en la model card) |
| Parametros activos | 4B (segun el identificador `A4B`; no detallado en la model card) |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF de origen); el paquete Loom usa pesos `weights.loom` derivados de ese GGUF |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (paquete Loom) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: la model card se centra exclusivamente en el empaquetado Loom. Por el identificador (`gemma-4-26B-A4B-it-qat-heretic`) se deduce que el checkpoint de partida es un Gemma 4 de tipo mixture-of-experts con 26B parametros totales y 4B activos, afinado para instrucciones (`it`), con cuantizacion consciente del entrenamiento (`qat`) y una variante denominada `heretic`; ninguno de estos extremos se detalla en la documentacion proporcionada, por lo que deben tratarse como indicios del nombre y no como especificaciones confirmadas.

El trabajo tecnico del paquete consiste en la traduccion del GGUF a programas Loom generados por `loom-port` (commit `85a695125d5336f3c8181ad08d9732ee4263f94f`), compilados contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios. El paquete incluye `model.json` y `model.json.lock` con los ficheros fuente fijados por sha256, los programas `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodologia de medida. La decodificacion especulativa figura como no aplicable y el razonamiento con esfuerzo configurable tambien como no aplicable.

## Capacidades

- Generacion de texto conversacional a traves de la API `/v1/chat/completions` con formato compatible con OpenAI.
- Contexto de hasta 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida acotada a 4.096 tokens por respuesta mediante el preset `max_tokens`.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada de que funcione.
- Razonamiento / modo thinking: estado "not determined"; la puerta `agent_think_off` existe pero no tiene ejecucion registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no soportadas por Loom, aunque el modelo upstream si las tiene.
- Muestreo (temperatura, top_k, semilla, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed`, de modo que un Ryzen AI Max+ 395 puede atender un endpoint compatible con OpenAI sin depender de CUDA.
- Asistente de documentacion con contexto largo: los 40.960 tokens por peticion permiten cargar manuales, informes o bases de codigo extensas en una sola consulta, util en entornos de desarrollo donde no se quiere trocear el contexto.
- Prototipado de aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier SDK o herramienta que hable con la API de OpenAI puede apuntar a `http://127.0.0.1:8080` cambiando solo la URL base, lo que simplifica la integracion en pruebas internas.
- Evaluacion comparativa frente a llama.cpp: el paquete incluye puertas de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) disenadas para contrastar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, por lo que sirve como banco de pruebas de runtime.
- Entorno de investigacion sobre cuantizacion QAT: al partir de un checkpoint `qat` en UD-Q4_K_XL, es util para estudiar la degradacion de calidad de cuantizaciones de 4 bits en un MoE de 26B con 4B activos.
- Despliegue en estaciones de trabajo con una sola GPU integrada: con 1 peticion concurrente y un pool de memoria fijo, encaja en escenarios de uso individual (asistente personal, generacion de borradores, resumen de documentos) donde no se requiere throughput alto.
- Validacion de portabilidad de kernels: los programas `.loom` generados permiten comprobar la correccion de kernels propios frente a implementaciones de referencia antes de adoptar una version estable de `hrx-loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene ejecucion registrada. Tampoco se ofrecen cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es un MoE de 26B parametros totales en cuantizacion UD-Q4_K_XL; como referencia aproximada, el peso en 4 bits de 26B ronda los 13-15 GB, pero la model card no publica cifra de consumo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada en la documentacion.
- Compatibilidad con GPU de consumo: no confirmada; el runtime Loom documentado aqui apunta a `amdgpu://` sobre Strix Halo y no se mencionan RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade (`lemonade pull loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom`). Advertencia: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d5336f3c8181ad08d9732ee4263f94f` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion recomendados por el autor: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de este paquete ni de alternativas comparables, y la unica referencia de comparacion mencionada es llama.cpp como implementacion de referencia para las puertas de correccion, sin cifras publicadas.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom | 26B totales / 4B activos (segun identificador) | 40.960 tokens | MIT | `.loom` (desde GGUF UD-Q4_K_XL) | No disponible |
| SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF (checkpoint de origen) | 26B totales / 4B activos (segun identificador) | No disponible | No disponible en esta ficha | GGUF | No disponible |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` manualmente; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no los sirven.
- Sin evidencia de correccion: ninguna de las puertas de correccion tiene ejecucion registrada en Strix Halo, por lo que no hay garantia publicada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput para este paquete.
- Modalidades recortadas: Loom no soporta entrada de imagen ni entrada/salida de audio, aunque el modelo upstream si las ofrece; el paquete pierde esas capacidades.
- Tool calling y modo thinking sin determinar: no se puede asumir que funcionen en produccion.
- Concurrencia limitada a 1 peticion: no es adecuado para cargas de servidor con multiples usuarios simultaneos.
- Limite de salida de 4.096 tokens por respuesta, que puede resultar insuficiente para generacion de codigo o documentos extensos.
- Idiomas soportados no documentados; no hay confirmacion del comportamiento multilingue del checkpoint.
- Licencia MIT en el paquete, pero la licencia y las condiciones del checkpoint de origen (`SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF`) no se detallan en la informacion disponible; conviene verificarlas antes de un uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la documentacion proporcionada.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario o correcciones.
- Los resultados de busqueda web obtenidos corresponden a la herramienta de grabacion de pantalla Loom y a la marca de ropa Loom, no al runtime Loom de AMD; no aportan informacion tecnica sobre este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/SC117-gemma-4-26B-A4B-it-qat-heretic-loom
- Checkpoint GGUF de origen: https://huggingface.co/SC117/gemma-4-26B-A4B-it-qat-heretic-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
