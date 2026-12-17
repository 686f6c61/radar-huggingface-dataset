# loom-draft/mradermacher-Laguna-S-2.1-Uncensored-i1-loom

## Resumen

`loom-draft/mradermacher-Laguna-S-2.1-Uncensored-i1-loom` es un paquete de ejecucion en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Laguna-S-2.1-Uncensored.i1-IQ2_S.gguf` publicado por mradermacher, que a su vez es una cuantizacion IQ2_S de un modelo base de la familia Laguna-S 2.1 en su variante "Uncensored". El repositorio no contiene pesos nuevos: es un artefacto de portabilidad que traduce el GGUF a programas Loom ejecutables sobre el runtime ROCm `hrx-system` para GPUs AMD, con foco declarado en Strix Halo (gfx1151).

El interes practico es acotado pero concreto: permite servir el checkpoint mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, sin depender de llama.cpp, con un limite de 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una sola peticion concurrente. Es, sin embargo, un runtime en estado de borrador: la propia model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade aun no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de `loom-port`.

La informacion disponible sobre el modelo subyacente (arquitectura, numero de parametros, datos de entrenamiento, idiomas y benchmarks) es practicamente nula en este repositorio, por lo que la ficha refleja el estado real de los datos: la ficha tecnica del artefacto Loom esta documentada, la del modelo de origen no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente de la familia Laguna-S 2.1; el artefacto es un paquete Loom de programas `.loom` y `weights.loom`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | IQ2_S (GGUF de origen); el paquete Loom no declara cuantizaciones adicionales |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`program/*.loom`, `weights.loom`, `model.json`) derivado de GGUF IQ2_S |
| Tamano del repositorio | 0,0 GB (sin pesos empaquetados en el repo) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `mradermacher/Laguna-S-2.1-Uncensored-i1-GGUF` (revision `89ee9c5`) |
| Generador | `loom-port` commit `c78994a957`, contra `ROCm/hrx-system` commit `4804a0259e` |
| Esquema de tarjeta | `loom-card/3`, generador `7742274` |
| Plataforma objetivo | AMD GPU, `amdgpu://`; probado para Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo Laguna-S 2.1 subyacente: la model card de este repositorio no describe si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni indica numero de capas, dimensiones, mecanismos de atencion o si emplea decodificacion especulativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO o ajuste por preferencias. La etiqueta "Uncensored" del nombre del checkpoint de origen sugiere un ajuste que elimina o relaja los filtros de rechazo del modelo base, pero no se aporta ninguna descripcion tecnica del procedimiento.

Lo que si esta documentado es la capa de ejecucion. `loom-port` genera, sin intervencion de un LLM en el bucle, un conjunto de programas `.loom` que implementan el grafo de inferencia del GGUF sobre el runtime ROCm `hrx-system`. La tarjeta describe dos parametros de ejecucion relevantes: `completion_spin_ns=4294967295`, que activa espera activa por parte de la CPU mientras hay trabajo en vuelo en la GPU (y que es la configuracion usada para las mediciones de rendimiento), y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecerlo de forma elastica. El paquete incluye `tokenizer.json`, `llm_config.json` con la configuracion desde la que se generaron los programas, `info.json` con mediciones y evidencias de gates, y `REPORT.md` con el detalle de como se midio cada valor.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI: endpoint `/v1/chat/completions` en `http://127.0.0.1:8080`, con el identificador de modelo `SC117/Laguna-S-2.1-Uncensored`.
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida, suficiente para documentos largos y conversaciones multi-turno de extension media.
- Tool calling: estado "no determinado" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "no determinado"; el campo "reasoning effort" figura como no aplicable.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperatura, top_k, semilla y penalizaciones): estado "no determinado".
- Concurrencia: limitada a una peticion simultanea.
- Multilingue: no disponible; no se declaran idiomas soportados.
- Correccion frente a llama.cpp: los gates de `kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits` y `decision` figuran como "not yet re-measured" en Strix Halo, es decir, sin evidencia registrada en esta publicacion.

## Casos de uso

- Servicio local de chat sobre GPU AMD: el paquete expone un endpoint compatible con OpenAI que permite conectar clientes existentes (SDKs de OpenAI, interfaces de chat, scripts propios) contra un unico modelo servido con `loom-serve`. Es adecuado cuando el objetivo es validar el runtime Loom sobre hardware AMD y no depender de llama.cpp.
- Evaluacion de portabilidad de GGUF a Loom: al derivarse de un GGUF IQ2_S concreto y fijarse por SHA-256 en `model.json.lock`, el paquete sirve como banco de pruebas reproducible para comparar la salida de Loom frente a la referencia de llama.cpp en los mismos prompts.
- Analisis de documentos de hasta 40k tokens: el contexto por peticion permite resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos largos en una sola pasada, siempre que se acepte el limite de 4.096 tokens de salida.
- Prototipado de asistentes conversacionales multi-turno: con una unica peticion concurrente y 40k de contexto, encaja en demos y entornos de desarrollo personal donde el trafico es secuencial y no se requiere escalado.
- Experimentacion con modelos sin censura en entornos de investigacion: la variante "Uncensored" del checkpoint de origen resulta util para estudiar el comportamiento del modelo ante solicitudes que los modelos alineados rechazan, dentro de un marco de uso interno y controlado.
- Integracion en pipelines de generacion de texto por lotes: el servidor HTTP local permite encadenar peticiones desde scripts para tareas de reescritura, clasificacion o generacion de borradores, aceptando el coste de procesar una peticion cada vez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento en Strix Halo (gfx1151) "not yet re-measured", y que todos los gates de correccion frente a llama.cpp carecen de ejecucion registrada en esta publicacion. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint de origen esta cuantizado en IQ2_S, lo que reduce el peso por parametro por debajo de 3 bits, pero se desconoce el numero de parametros del modelo y, por tanto, el total de memoria.
- GPU objetivo declarada: AMD, con soporte de `amdgpu://` en el runtime `hrx-system`; las mediciones de la tarjeta se plantean sobre AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- GPU recomendadas: no disponibles; no se documentan pruebas en A100, H100, RTX 4090 ni en otras GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no confirmada. Strix Halo es un APU con memoria unificada, no una GPU discreta; no hay datos sobre RTX 4090 u otras consumer.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la tarjeta advierte de que hay que compilarlo desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), descarga con `loom-fetch`, y Lemonade (`lemonade pull loom-draft/mradermacher-Laguna-S-2.1-Uncensored-i1-loom`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.
- Memoria: el arranque con `--pool_backing=fixed` reserva de antemano el pool del preset, lo que implica un consumo de memoria fijo y conocido al iniciar el servidor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de parametros, contexto ni rendimiento del modelo Laguna-S 2.1 subyacente, por lo que no es posible compararlo con alternativas de la misma categoria. Como referencia del propio artefacto, si se dispone de la comparacion frente a llama.cpp que el autor plantea como metodologia (gates `golden`, `compare`, `kl`, `agent`, `sampling`), pero sin resultados registrados en esta publicacion.

## Limitaciones y advertencias

- Runtime en estado de borrador: la model card advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`. No es un artefacto listo para produccion.
- Ausencia total de evidencia de correccion: los doce gates de `loom-benchmark` figuran como "not yet re-measured" en Strix Halo. No hay prueba registrada de que la salida coincida con la referencia de llama.cpp, ni de que el muestreo, el tool calling o la consistencia concurrente funcionen segun lo especificado.
- Capacidades sin determinar: tool calling, razonamiento y muestreo aparecen como "not determined"; no deben asumirse en un despliegue real.
- Concurrencia limitada a una peticion, lo que descarta escenarios de servidor con trafico paralelo.
- Limite de 4.096 tokens de salida por peticion, que puede resultar insuficiente para generacion de documentos largos.
- Modelo "Uncensored": la relajacion de filtros de rechazo implica un riesgo mayor de generar contenido inapropiado, sesgado o danino; no se documentan los sesgos conocidos ni el procedimiento de desalineacion aplicado.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones de fidelidad ni de tasas de alucinacion.
- Idiomas soportados: no disponibles; no se puede asumir un buen rendimiento en castellano.
- Licencia MIT: permisiva y compatible con uso comercial, pero se aplica al artefacto Loom; no se documenta la licencia del modelo base Laguna-S 2.1, que podria imponer condiciones adicionales.
- Trazabilidad: el paquete fija el checkpoint de origen a la revision `89ee9c5` y verifica los ficheros por SHA-256 con `loom-fetch`, lo que ayuda a la reproducibilidad, pero el repositorio tiene 0,0 GB y 0 descargas, sin senales de uso o mantenimiento por parte de la comunidad.
- Fecha de creacion y actualizacion: 17 de diciembre de 2026, con un segundo de diferencia entre ambas, lo que sugiere una publicacion automatizada sin revision posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Laguna-S-2.1-Uncensored-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-i1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit concreto de loom-port: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de pantalla de Atlassian) y a la marca de ropa Loom France, sin relacion con este modelo; se descartan por no ser relevantes.
