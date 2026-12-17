# loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom

## Resumen

`loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom` es un paquete de ejecucion para el runtime AMD Loom (ROCm/hrx-system) generado a partir del checkpoint GGUF `medgemma-2-26B-A4B-it-Q4_K_M.gguf` del repositorio `ggml-org/medgemma-2-26B-A4B-it-GGUF`, que a su vez deriva del modelo MedGemma 2 26B-A4B instruct de Google. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion del GGUF original a programas `.loom` y una tarjeta `model.json` para poder servirlo en GPU AMD mediante `loom-serve` o Lemonade, con API compatible con OpenAI.

El paquete lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (commit `c78994a957`), sin intervencion de un LLM en el bucle. Su interes es practico: permite ejecutar un modelo medico de 26B totales con 4B activos (arquitectura MoE) en hardware AMD, en concreto en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con un contexto de 40.960 tokens por peticion y un maximo de 4.096 tokens de salida.

Es relevante ahora porque el runtime es un borrador (draft): los programas se construyeron contra una revision concreta de `hrx-system` que no esta incluida en la version publicada `hrx-loom 0.3.0`, por lo que Lemonade y el `loom-serve` publicado no pueden servirlos todavia. Ademas, las mediciones de rendimiento y las puertas de correccion de Strix Halo aparecen como "not yet re-measured", de modo que el paquete debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MoE, segun el nombre `26B-A4B`) |
| Parametros totales | 26B (segun el nombre del checkpoint; no verificado en la informacion) |
| Parametros activos | 4B (segun el nombre del checkpoint; no verificado en la informacion) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (repo vacio o sin pesos subidos en el momento de la consulta) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo el nombre del checkpoint indica una arquitectura de mezcla de expertos con 26B parametros totales y 4B activos. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El modelo base es MedGemma 2 26B-A4B instruct, orientado a dominio medico, pero esta ficha no puede confirmar detalles de su entrenamiento porque no aparecen en la informacion proporcionada.

Lo que si describe la model card es la capa de ejecucion: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificarlo, y `loom-serve` los ejecuta sobre `amdgpu://` con dos ajustes relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de las mediciones.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI.
- El modelo base es de dominio medico (MedGemma), por lo que se espera capacidad en preguntas y razonamiento clinico, aunque no hay evaluacion en este paquete.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento o modo thinking: estado "not determined"; no hay evidencia registrada.
- Entrada de imagen: no soportada por Loom, aunque el modelo original si la admite.
- Entrada y salida de audio: estado "not determined".
- Muestreo (`temperature`, `top_k`, `seed`): estado "not determined".
- Decodificacion especulativa: no aplica.
- Multilingue: no disponible; no se listan idiomas.
- Concurrencia: 1 peticion simultanea.
- Contexto: hasta 40.960 tokens por peticion; salida maxima de 4.096 tokens.

## Casos de uso

- Asistencia clinica de segunda opinion en texto: el modelo puede responder consultas medicas con hasta 40.960 tokens de contexto, suficiente para incorporar historiales largos o articulos completos en la misma peticion. Es adecuado por su especializacion medica, aunque no hay evaluacion publicada en este paquete.
- Resumen de documentacion clinica extensa: con 40k tokens de ventana se pueden resumir informes, notas de evolucion o guias de practica clinica en una sola pasada, sin troceado.
- Prototipado en hardware AMD de sobremesa: el paquete esta pensado para Strix Halo (gfx1151) con `loom-serve`, lo que permite probar un MoE de 26B en un equipo de escritorio con GPU integrada de gran memoria compartida.
- Integracion en Lemonade: una vez que una version de `hrx-loom` incluya la revision necesaria, el paquete se instala con `lemonade pull` y se consume como cualquier endpoint compatible con OpenAI.
- Evaluacion comparativa de runtimes: el paquete incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que permiten comparar Loom frente a llama.cpp sobre el mismo GGUF; util para equipos que validan backends alternativos.
- Generacion de codigo: no hay evidencia especifica de rendimiento en codigo para este paquete ni para el modelo base en la informacion disponible; no se recomienda como caso de uso principal sin evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento en Strix Halo "are not yet re-measured" y que todas las puertas de correccion figuran como "not yet re-measured", por lo que no hay evidencia registrada de ninguna de ellas.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q4_K_M de un modelo de 26B parametros totales; como referencia orientativa, una cuantizacion de 4 bits de 26B suele situarse en el entorno de 14-16 GB de pesos, pero este dato no aparece en la informacion proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no confirmada; el paquete esta generado para el backend `amdgpu://` de Loom y no se mencionan otras GPU.
- Despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) o Lemonade (`lemonade pull`). Para el paquete draft es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.
- Nota operativa: el ajuste `completion_spin_ns=4294967295` mantiene la CPU ocupada mientras hay trabajo de GPU en vuelo, lo que afecta al consumo y a la latencia de otras cargas en el mismo equipo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom` | 26B totales / 4B activos (segun nombre) | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Publicado; runtime draft, sin mediciones |
| `ggml-org/medgemma-2-26B-A4B-it-GGUF` | 26B totales / 4B activos (segun nombre) | no disponible | GGUF | no disponible en esta ficha | Publicado; es el checkpoint de origen |
| MedGemma 2 26B-A4B instruct (modelo original de Google) | 26B totales / 4B activos (segun nombre) | no disponible | no disponible | no disponible en esta ficha | No verificado en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron contra una revision de `hrx-system` no incluida en `hrx-loom 0.3.0`; Lemonade y el `loom-serve` publicado no pueden servirlos sin compilar desde el commit indicado.
- Sin evidencia de correccion: todas las puertas (`golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo.
- Repo de 0,0 GB en el momento de la consulta: no consta que los pesos o programas esten subidos, por lo que la descarga puede fallar.
- Capacidades sin determinar: tool calling, modo thinking, audio y muestreo no estan verificados.
- Sin soporte de imagen en Loom, aunque el modelo original si la admite; esto limita los casos de uso radiologicos o de imagen medica.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta despliegues con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens, insuficiente para tareas de generacion muy larga.
- Dominio medico: riesgo de alucinacion en contenido clinico; no debe usarse como sustituto de juicio profesional sin validacion.
- Licencia MIT declarada en la model card, pero la licencia del modelo base (MedGemma) no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Sesgos e idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ggml-org-medgemma-2-26B-A4B-it-loom
- Checkpoint de origen: https://huggingface.co/ggml-org/medgemma-2-26B-A4B-it-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
