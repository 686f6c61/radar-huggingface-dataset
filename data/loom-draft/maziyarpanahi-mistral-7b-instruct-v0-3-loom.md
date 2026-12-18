# loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom

## Resumen

`loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom` es un paquete de despliegue en formato Loom para el checkpoint GGUF cuantizado `Mistral-7B-Instruct-v0.3.Q4_K_M.gguf` de MaziyarPanahi, que a su vez deriva del modelo Mistral-7B-Instruct-v0.3 de Mistral AI. El paquete ha sido generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso) y contiene programas `.loom` junto con un `model.json` de configuracion, orientados a ejecutar el modelo sobre hardware AMD (principalmente Strix Halo, gfx1151) mediante el runtime `hrx-loom`.

El modelo subyacente es un transformer denso de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens, licencia MIT y capacidad de generacion de texto y conversacion multi-turno. No incorpora tool calling, modo de razonamiento, vision ni audio segun la model card del paquete. Su relevancia actual es acotada: se trata de un artefacto experimental en estado de borrador ("draft runtime") que requiere compilar `loom-serve` desde un commit concreto de `loom-port`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo.

El paquete tiene 63 descargas y 0 likes en el momento de la consulta, el repositorio ocupa 0.0 GB en la interfaz de Hugging Face y no se han publicado mediciones de rendimiento ni evidencias de las puertas de correccion en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | MIT |
| Formato de pesos | GGUF (`Mistral-7B-Instruct-v0.3.Q4_K_M.gguf`) empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0.0 GB (segun la interfaz de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Interfaz de API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo base es Mistral-7B-Instruct-v0.3, un transformer denso de 7.000 millones de parametros con atencion de ventana deslizante y RoPE, afinado para instrucciones por Mistral AI. La model card del paquete Loom no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original de Mistral AI y no se detallan aqui.

La innovacion tecnica de este artefacto no esta en el modelo sino en el empaquetado: `loom-port` genera programas `.loom` (kernels y grafo de ejecucion) a partir del GGUF sin modificar el checkpoint, junto con `tokenizer.json`, `llm_config.json`, `info.json` (mediciones y evidencias) y `REPORT.md` (metodologia de medicion). El runtime `hrx-loom` expone una API compatible con OpenAI y permite opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 32.768 tokens por peticion, adecuada para documentos largos y dialogos extensos.
- Generacion de codigo y matematicas heredada del modelo Mistral-7B-Instruct-v0.3 (capacidad del modelo base, no verificada en este paquete).
- Capacidad multilingue del modelo base (no detallada en la model card del paquete).
- Tool calling: no aplicable segun la model card.
- Modo de razonamiento o thinking: no aplicable.
- Esfuerzo de razonamiento (reasoning effort): no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo (sampling): estado indeterminado ("not determined") en la model card.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Asistente conversacional local en equipos AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint compatible con OpenAI, lo que permite integrarlo en clientes de chat existentes sin adaptar el codigo. Es adecuado porque el modelo cabe en un equipo de escritorio con GPU integrada AMD y no requiere GPU dedicada.
- Generacion de texto y resumenes de documentos de hasta 32.000 tokens: la ventana de contexto permite procesar informes, articulos o contratos completos en una sola peticion, aunque el limite de salida de 4.096 tokens restringe la longitud de la respuesta.
- Prototipado de aplicaciones de IA en local: al no depender de la nube y usar una licencia MIT, sirve para desarrollar y probar integraciones de chat en entornos de desarrollo sin coste de API.
- Evaluacion de la cadena de herramientas Loom: investigadores interesados en comparar el rendimiento de `hrx-loom` frente a llama.cpp sobre el mismo GGUF pueden usar este paquete como banco de pruebas, aunque las mediciones de rendimiento y las puertas de correccion aun no estan registradas.
- Automatizacion de tareas de redaccion y correccion: el modelo base Mistral-7B-Instruct-v0.3 es competente en generacion de texto en ingles y otros idiomas, por lo que puede usarse para borradores, reescritura y clasificacion simple en un flujo local.
- Base para experimentos de cuantizacion y despliegue en hardware AMD: al ser un empaquetado reproducible con `model.json.lock` y verificacion sha256, es util para validar pipelines de despliegue en ROCm y medir latencias en gfx1151.
- Inferencia offline en entornos sin conectividad: al ejecutarse localmente con `loom-serve`, puede desplegarse en equipos aislados para tareas de procesamiento de texto donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) tiene evidencias registradas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB con cuantizacion Q4_K_M (7B parametros a ~4,5 bits por peso mas overhead de contexto y KV cache). No se proporciona una cifra oficial en la model card.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el objetivo declarado del paquete. No se mencionan otras GPU AMD o NVIDIA compatibles con `hrx-loom`.
- Cabe en GPU de consumo: si, en GPUs con al menos 6-8 GB de VRAM o en APUs con memoria unificada como Strix Halo.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (aunque la version publicada aun no puede servir este paquete), y `loom-fetch` para descargar el modelo desde Hugging Face.
- Latencia y throughput estimados: no disponible. La model card indica que las mediciones en Strix Halo no se han vuelto a medir.
- Concurrencia: 1 peticion concurrente, lo que limita el throughput en escenarios de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom` | 7B | 32.768 | MIT | Loom (GGUF Q4_K_M empaquetado) | Draft runtime, requiere compilar `loom-serve` |
| `MaziyarPanahi/Mistral-7B-Instruct-v0.3-GGUF` | 7B | 32.768 | MIT | GGUF | Publico en Hugging Face, compatible con llama.cpp |
| Mistral-7B-Instruct-v0.3 (Mistral AI) | 7B | 32.768 | Apache 2.0 | safetensors | Publico en Hugging Face |
| Llama 3.1 8B Instruct | 8B | 131.072 | Llama 3.1 Community License | safetensors, GGUF | Publico en Hugging Face |

El paquete Loom comparte arquitectura, parametros y contexto con el GGUF de MaziyarPanahi y con el modelo original de Mistral AI; la diferencia principal es el formato de despliegue y el runtime objetivo (AMD ROCm/Strix Halo). Frente a Llama 3.1 8B Instruct, el modelo Mistral tiene una ventana de contexto cuatro veces menor (32.768 frente a 131.072) y una licencia MIT mas permisiva que la licencia comunitaria de Llama. No hay datos de rendimiento comparativo disponibles para este paquete.

## Limitaciones y advertencias

- Estado de borrador: el paquete proviene de un runtime draft (`loom-port` commit `c78994a957`) y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia; es necesario compilar `loom-serve` desde ese commit concreto.
- Sin evidencias de correccion: ninguna de las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) tiene mediciones registradas en Strix Halo, por lo que no hay garantia publicada de que la salida coincida con la de llama.cpp.
- Sin mediciones de rendimiento: no se han publicado datos de latencia ni throughput frente a llama.cpp.
- Concurrencia limitada a 1 peticion, lo que impide usarlo como servidor multiusuario.
- Limite de salida de 4.096 tokens, insuficiente para tareas que requieran respuestas muy largas.
- Sin tool calling, sin modo de razonamiento, sin vision y sin audio: no es adecuado para agentes que requieran llamadas a funciones ni para tareas multimodales.
- Muestreo indeterminado: la model card marca el estado de sampling como "not determined", por lo que el comportamiento de temperatura, top_k y seed no esta verificado.
- Idiomas no declarados: la model card no detalla los idiomas soportados; el comportamiento multilingue depende del modelo base Mistral-7B-Instruct-v0.3 y no esta verificado en este paquete.
- Riesgo de alucinacion: inherente a un modelo de 7B sin tecnicas de grounding; no se han publicado evaluaciones de fidelidad.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero el modelo base Mistral-7B-Instruct-v0.3 de Mistral AI se distribuye bajo Apache 2.0; conviene verificar la compatibilidad de ambas licencias en el uso derivado.
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el modelo base Mistral-7B-Instruct-v0.3 puede heredar sesgos de sus datos de entrenamiento.
- Dependencia de hardware AMD: el paquete esta orientado a ROCm y Strix Halo (gfx1151); no se documenta compatibilidad con GPU NVIDIA u otras arquitecturas AMD.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Mistral-7B-Instruct-v0.3-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Mistral-7B-Instruct-v0.3-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio `hrx-system`: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
