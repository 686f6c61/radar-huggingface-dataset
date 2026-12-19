# loom-draft/ggml-org-gemma-3-1b-it-loom

## Resumen

`loom-draft/ggml-org-gemma-3-1b-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ggml-org/gemma-3-1b-it-GGUF` (`gemma-3-1b-it-Q4_K_M.gguf`). El autor es `loom-draft` y el paquete se ha producido con la herramienta `loom-port` (commit `c78994a957`), sin bucle de LLM en el proceso de generacion, contra ROCm/hrx-system `4804a0259e`.

El modelo subyacente es Gemma 3 1B en su variante instruct (`gemma-3-1b-it`), cuantizada en Q4_K_M, orientada a ejecucion en GPU AMD mediante el runtime Loom. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` y Lemonade, con un contexto de 32.768 tokens por peticion y un maximo de 4.096 tokens de salida.

Es relevante porque ilustra el ecosistema emergente de runtimes alternativos para GPU AMD (Loom/hrx) aplicados a modelos pequenos de la familia Gemma 3, aunque se trata de un runtime en estado de borrador: la version publicada de hrx-loom 0.3.0 y Lemonade aun no pueden servir estos programas y las mediciones de rendimiento y correctitud en Strix Halo no estan re-medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 3 1B; paquete Loom generado con loom-port) |
| Parametros totales | no disponible (denominacion "1B" del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado en programas `.loom` y `weights.loom` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |
| Generador de tarjeta | `7742274` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base en la informacion disponible. El paquete Loom no modifica el checkpoint: se genera a partir del GGUF `gemma-3-1b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-1b-it-GGUF` (revision `f9c28bc`) mediante `loom-port`, que produce programas `.loom` y `weights.loom` junto con `tokenizer.json`, `llm_config.json` e `info.json`.

La innovacion tecnica del paquete no reside en el modelo sino en el runtime: Loom compila programas especificos para la GPU AMD objetivo (etiqueta `strix-halo`, gfx1151) y se sirve con `loom-serve`, con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se documentan en la informacion disponible datos de RLHF, DPO, composicion del dataset ni numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 32.768 tokens por peticion.
- Maximo de 4.096 tokens de salida por peticion.
- Concurrencia de 1 peticion simultanea.
- Tool calling: no aplicable segun la tarjeta.
- Razonamiento / thinking: no aplicable segun la tarjeta.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD Strix Halo: el paquete expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite conectar clientes existentes sin adaptar el codigo de integracion.
- Prototipado de pipelines de chat con contexto largo: los 32.768 tokens por peticion permiten procesar documentos medianos o historiales conversacionales extensos en un modelo de 1B cuantizado en Q4_K_M.
- Evaluacion comparativa de runtimes en GPU AMD: el paquete incluye puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`) pensadas para contrastar Loom frente a llama.cpp sobre el mismo GGUF.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/ggml-org-gemma-3-1b-it-loom` permite desplegar el modelo en entornos que ya usan Lemonade como servidor local.
- Experimentacion con `loom-serve` en modo borrador: util para desarrolladores que quieran validar el runtime hrx-loom antes de que una release oficial incluya la revision necesaria.
- Generacion de texto de bajo coste en local para tareas auxiliares (resumenes cortos, clasificacion simple, reescritura) donde un modelo de 1B cuantizado en Q4_K_M es suficiente y la latencia importa mas que la calidad maxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavia", y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint es Q4_K_M de un modelo de 1B, pero no se publican cifras de memoria del paquete Loom.
- GPU objetivo: AMD Strix Halo (gfx1151), segun la etiqueta `strix-halo` y la seccion de rendimiento de la tarjeta.
- GPU recomendadas: no disponible; la tarjeta solo menciona Strix Halo (gfx1151) como plataforma de referencia.
- Compatibilidad con GPU consumer: no disponible; el runtime Loom/hrx esta orientado a ROCm y GPU AMD.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/ggml-org-gemma-3-1b-it-loom`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade publicados aun no pueden servir estos programas y que es necesario compilar `loom-serve` desde el commit `c78994a957` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos o runtimes.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de loom-port `c78994a957`, construido contra ROCm/hrx-system `4804a0259e` con backports de runtime. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hasta que una release incluya esa revision hay que compilar `loom-serve` manualmente.
- Mediciones no re-medidas: rendimiento frente a llama.cpp y todas las puertas de correctitud figuran como no re-medidas en Strix Halo, por lo que no hay evidencia publicada de correctitud ni de rendimiento en la plataforma objetivo.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en escenarios de servidor con carga concurrente.
- Sin soporte de tool calling, razonamiento, decodificacion especulativa, vision ni audio segun la tarjeta.
- Estado de muestreo "no determinado": no hay confirmacion de que temperature, top_k y seed se comporten segun lo especificado.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue.
- Licencia MIT en el paquete Loom; el checkpoint base es `ggml-org/gemma-3-1b-it-GGUF` y las condiciones de uso del modelo Gemma 3 original no se detallan en la informacion proporcionada, por lo que conviene revisar la licencia del modelo base antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible; no se documentan evaluaciones de sesgo ni de fiabilidad.
- Tamano del repo listado como 0.0 GB, sin detalle de pesos en la informacion de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-gemma-3-1b-it-loom
- Modelo base: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port referenciado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
