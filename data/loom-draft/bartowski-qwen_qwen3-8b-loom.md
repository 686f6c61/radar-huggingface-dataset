# loom-draft/bartowski-Qwen_Qwen3-8B-loom

## Resumen

`loom-draft/bartowski-Qwen_Qwen3-8B-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado a partir del checkpoint GGUF `Qwen_Qwen3-8B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-8B-GGUF`. No es un modelo entrenado ni ajustado: es una conversión del GGUF original a un formato de ejecución propio de AMD denominado Loom, orientado a la familia de aceleradores Strix Halo (gfx1151) y a la pila de software `hrx-system` / `hrx-loom`. El paquete lo publica el usuario `loom-draft` el 15 de diciembre de 2026, con licencia MIT y cero descargas registradas en el momento de la consulta.

El interés del repositorio es fundamentalmente de infraestructura: documenta cómo ejecutar Qwen3-8B cuantizado en Q4_K_M sobre GPUs AMD mediante `loom-serve` y Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). La model card advierte de que se trata de un runtime en borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`, y ni la versión publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavía sin recompilar `loom-serve` desde ese commit.

Las especificaciones del modelo subyacente (Qwen3-8B) no se detallan en la información proporcionada; la ficha recoge únicamente lo que el paquete Loom declara: contexto de 32.768 tokens por petición, un máximo de 4.096 tokens de salida y una concurrencia de una petición simultánea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Qwen3-8B, familia Qwen3; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible (el nombre del checkpoint indica 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Loom (`.loom`, `weights.loom`) generado desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` |
| Tamano del repositorio | 0.0 GB (segun la API de Hugging Face en el momento de la consulta) |
| Concurrencia | 1 peticion simultanea |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API | Compatible con OpenAI: `/v1/chat/completions` |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta el modelo: empaqueta el checkpoint `Qwen_Qwen3-8B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-8B-GGUF` (revision `0b69f75`) en un conjunto de programas Loom (`program/*.loom`, `weights.loom`) y una tarjeta `model.json`. La generacion se realizo con la herramienta `loom-port` en el commit `40c6eb6cf9`, sin LLM en el bucle, y los programas se compilaron contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime de `loom-port`. El paquete esta dirigido a la GPU integrada AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y al backend `amdgpu://`.

La model card no documenta datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones de arquitectura del modelo subyacente. La unica informacion tecnica adicional del paquete es la relativa al runtime: `loom-serve` se invoca con `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecer de forma elastica). La model card indica que la decodificacion especulativa, el razonamiento con esfuerzo variable, la entrada de imagen y la entrada/salida de audio no son aplicables en este paquete.

## Capacidades

- Generacion de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`), con un maximo de 4.096 tokens de salida por peticion.
- Contexto de 32.768 tokens por peticion, adecuado para documentos de hasta 1k-32k tokens segun los tests de correccion descritos en la tarjeta.
- Soporte de tool calling: estado "not determined" (no determinado) en la model card.
- Razonamiento / modo thinking: estado "not determined" (no determinado).
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined" (no determinado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI en una GPU integrada AMD Ryzen AI Max+ 395 mediante `loom-serve` y consumirlo con `curl` o cualquier cliente OpenAI, lo que encaja en prototipos y desarrollo en una sola maquina sin GPU dedicada.
- Integracion con Lemonade: `lemonade pull loom-draft/bartowski-Qwen_Qwen3-8B-loom` descarga el paquete en el gestor de modelos local de Lemonade, util para equipos que ya usan ese servidor y quieren anadir Qwen3-8B en cuantizacion Q4_K_M sin recompilar.
- Evaluacion de la pila Loom frente a llama.cpp: el repositorio incluye puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`, `agent`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que sirve a ingenieros de runtime que validan backends AMD.
- Procesamiento de documentos largos de hasta 32k tokens: la ventana de contexto por peticion permite resumir, extraer informacion o responder preguntas sobre documentos extensos en una unica llamada, siempre que se acepte el limite de 4.096 tokens de salida.
- Base para portar otros GGUF a Loom: el flujo `loom-port` documentado (generacion de programas y tarjeta `model.json`) sirve como referencia reproducible para empaquetar otros checkpoints GGUF en el mismo formato.
- Entorno de pruebas de inferencia en AMD ROCm: al compilarse contra `hrx-system`, el paquete es util para desarrolladores que verifican kernels generados y comportamiento de muestreo en gfx1151 antes de que la funcionalidad llegue a una release estable de `hrx-loom`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured" (aun no se han vuelto a medir), y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como no medidas todavia.

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card; el backend se selecciona con `--device=amdgpu://`.
- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 8B, pero la tarjeta no publica cifras de memoria.
- GPU recomendadas: no disponible; la unica plataforma mencionada es Strix Halo (gfx1151).
- Compatibilidad con GPU de consumo: no disponible; no se mencionan RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`) y Lemonade (`lemonade pull`). La tarjeta advierte de que la version publicada `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia: hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones frente a llama.cpp no se han vuelto a realizar.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo subyacente en la informacion proporcionada, por lo que no es posible construir una comparativa fiable con alternativas. A modo de referencia estructural, el paquete se apoya en el mismo checkpoint que `bartowski/Qwen_Qwen3-8B-GGUF`, del que solo se diferencia en el formato de despliegue (Loom frente a GGUF servido por llama.cpp).

| Aspecto | Este paquete (Loom) | `bartowski/Qwen_Qwen3-8B-GGUF` | llama.cpp sobre el mismo GGUF |
|---|---|---|---|
| Formato | Loom (`.loom`, `model.json`) | GGUF | GGUF |
| Cuantizacion | Q4_K_M | Q4_K_M y otras | Q4_K_M y otras |
| Contexto | 32.768 tokens por peticion | no disponible en la informacion | no disponible en la informacion |
| Licencia | MIT | no disponible en la informacion | no aplica |
| Plataforma | AMD Strix Halo (gfx1151) | multiplataforma | multiplataforma |
| Estado | runtime en borrador, gates sin medir | publicacion estable | referencia de correccion |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`; ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos sin recompilar `loom-serve` desde ese commit.
- Todas las puertas de correccion figuran como "not yet re-measured" (aun no se han vuelto a medir), por lo que no hay evidencia registrada de fidelidad frente a llama.cpp en Strix Halo.
- Rendimiento no medido: no hay cifras de latencia, throughput ni comparacion con llama.cpp para este paquete.
- Tool calling, razonamiento y muestreo aparecen como "not determined" (no determinado), lo que impide asumir su funcionamiento en produccion.
- Concurrencia limitada a una peticion simultanea y maximo de 4.096 tokens de salida por peticion.
- El repositorio registra 0 descargas y 0 likes, y un tamano de 0.0 GB en la API de Hugging Face, lo que sugiere que los artefactos pueden no estar completos o que las metricas no se han actualizado.
- Licencia MIT declarada en la tarjeta; no se detallan restricciones adicionales para uso comercial, pero tampoco se documenta la licencia del modelo base en la informacion proporcionada.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen_Qwen3-8B-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen_Qwen3-8B-GGUF
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Generador `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
