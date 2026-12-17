# loom-draft/AtomicChat-Qwen3.8-27B-loom

## Resumen

AtomicChat-Qwen3.8-27B-loom es un paquete de inferencia en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF sin modificar `AtomicChat/Qwen3.8-27B-GGUF` (variante `Qwen3.8-27B-AD-Q4_K_M.gguf`), publicado por el usuario `loom-draft`. No se trata de un modelo entrenado desde cero, sino de una conversión del GGUF original a los programas Loom que ejecuta el runtime de AMD (ROCm/hrx-system) sobre GPUs integradas y discretas de esa plataforma, con especial foco en el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

La relevancia del paquete es de infraestructura: permite servir un modelo de 27.000 millones de parametros cuantizado en Q4_K_M mediante una API compatible con OpenAI (`/v1/chat/completions`) usando `loom-serve` o Lemonade, sin depender de llama.cpp. Es una publicacion en estado de borrador ("draft runtime"): los programas se generaron con `loom-port` `c78994a957` contra una revision concreta de `hrx-system`, y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos sin recompilar `loom-serve` desde ese mismo commit.

El modelo subyacente es Qwen3.8-27B, de la familia Qwen, con licencia MIT. El paquete declara un contexto de 40.960 tokens por peticion, concurrencia de 1 peticion simultanea y un maximo de 4.096 tokens de salida en el preset. No hay mediciones de rendimiento ni evidencia de gates de correccion registradas para esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; el paquete Loom no documenta detalles internos) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada: `Qwen3.8-27B-AD-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas Loom (`.loom`, `weights.loom`) con `model.json` |

Otros datos del paquete: maximo de tokens de salida 4.096 (preset `max_tokens`); concurrencia 1; API OpenAI-style; sin decodificacion especulativa (no aplica); entrada de imagen no soportada por Loom aunque el modelo upstream si la tiene; audio no aplica; tool calling, razonamiento/thinking, effort de razonamiento y muestreo marcados como "not determined".

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: traduce el grafo de inferencia del GGUF `Qwen3.8-27B-AD-Q4_K_M.gguf` a programas Loom mediante la herramienta `loom-port` (generador puro, sin LLM en el bucle), compilados contra ROCm/hrx-system `4804a0259e` con backports de runtime. El resultado son kernels generados especificos para la GPU objetivo y un `model.json` con los ficheros fuente fijados por sha256, que `loom-fetch` verifica.

Al ser una conversion de un checkpoint Qwen3.8-27B, la arquitectura subyacente es la del transformer denso de Qwen, con tokenizador propio (`tokenizer.json`) y configuracion extraida en `llm_config.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento, porque la model card del paquete Loom no las documenta y no se ha proporcionado la ficha del modelo base.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: ejecucion nativa sobre AMD ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) disenados para comparar la salida de Loom contra llama.cpp sobre el mismo GGUF, aunque ninguna tiene medicion registrada todavia.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, suficiente para documentos largos y conversaciones multi-turno.
- Maximo de 4.096 tokens de salida por respuesta segun el preset.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el paquete incluye un gate `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin resultado registrado.
- Razonamiento effort: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si tiene capacidad de vision.
- Entrada/salida de audio: no aplica.
- Multilingue: no disponible (idiomas no declarados en el paquete).
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable en esta configuracion.

## Casos de uso

- Servicio local de chat en un APU Strix Halo: desplegar el modelo con `loom-serve` o Lemonade en un Ryzen AI Max+ 395 para tener un asistente conversacional privado con contexto de 40.960 tokens, sin GPU discreta ni conexion a la nube. Es el escenario para el que se genero el paquete (`strix-halo` en los tags).
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o codigo de decenas de miles de tokens en una sola peticion, con el modelo Q4_K_M cargado en memoria unificada del APU.
- Evaluacion de la pila Loom frente a llama.cpp: usar los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `logits`) para medir si los kernels generados reproducen la salida de llama.cpp sobre el mismo GGUF, token a token y en distribucion de probabilidades. Es util para equipos que desarrollan o auditan el runtime.
- Integracion en pipelines con interfaz OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, cualquier cliente compatible con OpenAI (SDKs, frameworks de agentes, herramientas de evaluacion) puede apuntar al endpoint local sin cambios de codigo, sustituyendo a un servicio remoto.
- Prototipado de asistentes de codigo en estacion de trabajo AMD: con 27B en Q4_K_M y 40.960 tokens de contexto, el modelo puede mantener conversaciones largas sobre un repositorio y generar parches o explicaciones, siempre que se acepte concurrencia de 1 y ausencia de tool calling verificado.
- Banco de pruebas de cuantizacion Q4_K_M: comparar la calidad de la cuantizacion Q4_K_M del checkpoint `AtomicChat/Qwen3.8-27B-GGUF` frente a otras variantes sirviendolas con el mismo runtime y los mismos prompts.
- Despliegue en entornos sin NVIDIA: equipos con hardware AMD ROCm que necesitan servir un modelo de 27B sin depender de CUDA ni de llama.cpp, usando `loom-fetch` para descargar y verificar el paquete por sha256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured" y que ninguno de los gates de correccion tiene ejecucion registrada. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint es Q4_K_M de un modelo de 27B; a ~4,5-5 bits efectivos por peso, el peso ronda los 15-17 GB, mas overhead de contexto KV para 40.960 tokens. No hay medicion publicada en el paquete; la cifra es una estimacion a partir del tamano y la cuantizacion.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; los tags del repo incluyen `strix-halo`.
- Otras GPU AMD con ROCm: teoricamente compatibles si `loom-port` genera kernels para ellas, pero no hay evidencia ni mediciones en el paquete.
- GPU NVIDIA: no soportado; el runtime es ROCm/hrx-system.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; en GPUs discretas de consumo con 16 GB o mas de VRAM es plausible pero no esta verificado.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/AtomicChat-Qwen3.8-27B-loom`), y descarga con `loom-fetch`. Requiere recompilar `loom-serve` desde el commit `c78994a957` de `loom-port` mientras no haya una release de `hrx-loom` con esa revision.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat-Qwen3.8-27B-loom | 27B | 40.960 tokens | Loom (ROCm/hrx-system) | MIT | Paquete draft; requiere `loom-serve` recompilado |
| AtomicChat/Qwen3.8-27B-GGUF | 27B | no disponible en la informacion | GGUF (llama.cpp) | MIT (heredada) | Publicado en Hugging Face; checkpoint fuente |
| Qwen3.8-27B (modelo original) | 27B | no disponible en la informacion | safetensors / GGUF | MIT | Publicado por Qwen |

La comparativa se limita al mismo modelo en distintos empaquetados: el paquete Loom anade soporte nativo ROCm y API OpenAI pero pierde la entrada de imagen y no tiene evidencia de correccion ni rendimiento registrada. No se dispone de datos de otros modelos de 27B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado draft: los programas se generaron con una revision concreta de `loom-port` y `hrx-system`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured"; no hay garantia publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo ni en otras GPU.
- Capacidades sin determinar: tool calling, razonamiento/thinking, effort de razonamiento y muestreo estan marcados como "not determined".
- Sin vision: Loom no soporta entrada de imagen aunque el modelo upstream si la tenga.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de servidor con varios usuarios concurrentes.
- Salida maxima de 4.096 tokens por respuesta en el preset, inferior al contexto de 40.960 tokens.
- Idiomas no declarados en el paquete; no se puede confirmar el soporte multilingue desde esta ficha.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas para este paquete; son los del modelo base Qwen3.8-27B, no documentados aqui.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del checkpoint fuente `AtomicChat/Qwen3.8-27B-GGUF` y del modelo original Qwen3.8-27B.
- Dependencia de hardware AMD ROCm: no es desplegable en NVIDIA ni en CPU sin el runtime correspondiente.
- El repo ocupa 0.0 GB y tiene 0 descargas y 0 likes; es una publicacion reciente y sin validacion de la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-Qwen3.8-27B-loom
- Checkpoint GGUF base: https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
