# loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom

## Resumen

OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom es un paquete de despliegue para el runtime AMD Loom (ecosistema ROCm/hrx-system) que empaqueta el checkpoint GGUF `Qwen3.8-27B-OBLITERATED-Q4_K_M.gguf`, derivado a su vez del modelo base OBLITERATUS/Qwen3.8-27B-OBLITERATED. Lo publica el usuario loom-draft y no contiene pesos nuevos: es una conversión del GGUF a programas `.loom` y un `model.json` que permite servirlo con `loom-serve` o Lemonade sobre GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interés de esta ficha es limitado pero específico: documenta cómo ejecutar un modelo de 27B cuantizado en Q4_K_M sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp, con API compatible con OpenAI (`/v1/chat/completions`), ventana de 40 960 tokens por petición y un máximo de 4 096 tokens de salida. Es un borrador de runtime: el propio autor advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo y que hay que compilar `loom-serve` desde un commit concreto de loom-port.

La relevancia es de nicho: sirve como banco de pruebas para el backend Loom en GPUs AMD y para validar la paridad numérica frente a llama.cpp. No hay métricas de rendimiento ni de corrección medidas todavía para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3.8-27B); no se detalla en la informacion disponible |
| Parametros totales | 27B (segun el nombre del modelo base); no confirmado en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40 960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa programas `.loom` y `weights.loom` generados a partir de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; paquete Loom con `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Modelo base | OBLITERATUS/Qwen3.8-27B-OBLITERATED (commit `a58c3b5`) |
| Maximo de tokens de salida | 4 096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No hay información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO: la model card de este repositorio solo describe el empaquetado para Loom, no el entrenamiento del modelo base. El paquete se genera con `loom-port` (commit `40c6eb6cf9`), compilado contra ROCm/hrx-system `4804a0259e` con backports del runtime, y se construye "solo con el generador, sin LLM en el bucle", es decir, la conversión de GGUF a programas Loom es determinista y no pasa por un modelo generador.

Técnicamente, el paquete incluye kernels generados (`program/*.loom`), el tokenizador, la configuración (`llm_config.json`) y un `info.json` con las mediciones y evidencias de gates. El runtime expone dos opciones relevantes de despliegue: `completion_spin_ns=4294967295`, que activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elástica. No se mencionan innovaciones como decodificación especulativa (marcada como "not applicable") ni atención lineal.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40 960 tokens por petición, suficiente para documentos largos de 1k-32k tokens según los propios gates de corrección.
- Máximo de 4 096 tokens de salida por respuesta.
- Tool calling: marcado como "not applicable" en la tabla de características del paquete.
- Razonamiento / modo thinking: "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Decodificación especulativa: "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined" en la tabla de características, aunque existe un gate `sampling` definido para verificarlo.
- Multilingüismo: no disponible.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Evaluación del backend Loom en GPUs AMD: el paquete permite medir paridad numérica frente a llama.cpp con los gates `golden`, `compare` y `kl` sobre el mismo GGUF, lo que resulta útil para validar kernels generados antes de adoptar el runtime en producción.
- Despliegue local en un Ryzen AI Max+ 395 (Strix Halo): con `loom-fetch` y `loom-serve` se sirve un modelo de 27B cuantizado en Q4_K_M sobre una GPU integrada, sin necesidad de GPU dedicada, usando `--pool_backing=fixed` para reservar memoria de forma determinista.
- Asistente conversacional de un solo usuario: la API `/v1/chat/completions` y la concurrencia de 1 petición encajan con un uso de escritorio o estación de trabajo individual con prompts de hasta 40 960 tokens.
- Procesamiento de documentos largos en local: la ventana de 40 960 tokens permite resumir o extraer información de documentos de 1k-32k tokens, que es exactamente el rango que cubren los gates de corrección del paquete.
- Integración con Lemonade: el flujo `lemonade pull loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom` permite incorporar el modelo a un servidor local compatible con clientes OpenAI, aunque el autor advierte que la versión publicada de Lemonade aún no puede servirlo.
- Banco de pruebas para desarrollo de kernels: los programas `.loom` generados y el `REPORT.md` con comandos y valores de cada ejecución sirven como referencia reproducible para quien desarrolle kernels ROCm o backends alternativos.
- Prototipado de agentes multi-turno: existe un gate `agent` y `agent_think_off` para validar bucles de tool calling, aunque la característica de tool calling figura como no aplicable en este paquete, por lo que el caso queda limitado a experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y todos los gates de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". Un gate sin ejecución registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El checkpoint de origen es Q4_K_M de un modelo de 27B, pero no se publica el consumo medido en este paquete.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las referencias de la model card. No se mencionan otras GPU.
- GPU recomendadas: no disponible. El runtime es específico de AMD (ROCm/hrx-system); no se indica soporte para NVIDIA ni para GPU de consumidor dedicadas.
- Cabe en GPU de consumidor: no confirmado; el único hardware citado es un SoC con GPU integrada.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque el autor recomienda compilar desde el commit `40c6eb6cf9` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) y Lemonade (`lemonade pull loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Las mediciones de rendimiento frente a llama.cpp en Strix Halo no se han vuelto a medir.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni de otros paquetes Loom comparables, y las mediciones frente a llama.cpp están pendientes. Como referencia estructural, el paquete se puede comparar con el propio GGUF de origen `OBLITERATUS/Qwen3.8-27B-OBLITERATED-Q4_K_M.gguf`, que es el mismo checkpoint servido por llama.cpp, pero no hay cifras publicadas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e` con backports; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todos los gates de corrección aparecen como "not yet re-measured", incluidos `golden`, `compare` y `kl`. No hay garantía documentada de paridad con llama.cpp.
- Sin mediciones de rendimiento: no hay latencia ni throughput publicados para Strix Halo.
- Sin soporte de imagen: aunque el modelo upstream tiene capacidad de visión, Loom no la soporta en este paquete.
- Tool calling no aplicable y razonamiento/modo thinking sin determinar; el muestreo también figura como "not determined".
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4 096 tokens, lo que restringe su uso en cargas de producción multiusuario.
- Licencia MIT según los metadatos y la model card; no se detallan restricciones adicionales, pero conviene verificar la licencia del modelo base OBLITERATUS/Qwen3.8-27B-OBLITERATED antes de uso comercial.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe.
- Tamaño de repo de 0,0 GB en los metadatos, lo que sugiere que los pesos no están incluidos en el repositorio y se resuelven vía `loom-fetch` desde el checkpoint de origen; hay que tener en cuenta la dependencia de red y de la disponibilidad de ese repositorio.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Qwen3.8-27B-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen3.8-27B-OBLITERATED
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de búsqueda web obtenidos corresponden a productos no relacionados (Loom de grabación de vídeo y la marca textil Loom), por lo que no se incluyen como enlaces relevantes.
