# loom-draft/LiquidAI-LFM2.5-24B-A2B-loom

## Resumen

LiquidAI-LFM2.5-24B-A2B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF no modificado `LiquidAI/LFM2.5-24B-A2B-GGUF`, en su variante cuantizada Q4_K_M. El modelo subyacente, LFM2.5-24B-A2B, es un modelo de lenguaje de LiquidAI con arquitectura MoE (24.000 millones de parametros totales y 2.000 millones activos, segun la nomenclatura A2B), empaquetado por el autor `loom-draft` para su ejecucion en GPUs AMD mediante el runtime `loom-serve` y el ecosistema ROCm/hrx-system.

El paquete no modifica los pesos: traduce el GGUF a programas Loom que exponen una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador (draft) que no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade, y que requiere compilar `loom-serve` desde un commit concreto de `loom-port`. No hay mediciones de rendimiento ni evidencia de correctitud registradas todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun nomenclatura A2B del modelo base; detalles no disponibles) |
| Parametros totales | 24B (segun nombre del modelo) |
| Parametros activos | 2B (segun nomenclatura A2B) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `weights.loom`) |

## Arquitectura y entrenamiento

El paquete Loom no aporta informacion sobre la arquitectura interna ni sobre el entrenamiento del modelo base: la model card describe unicamente el proceso de generacion del paquete con `loom-port` (commit `40c6eb6cf9`), sin LLM en el bucle, a partir del GGUF `LFM2.5-24B-A2B-Q4_K_M.gguf` del repositorio `LiquidAI/LFM2.5-24B-A2B-GGUF` (revision `d790f11`). La nomenclatura del modelo base indica una arquitectura MoE con 24B parametros totales y 2B activos, pero no se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas del modelo original.

El componente diferencial de este repositorio es el runtime: los programas `.loom` se compilan contra ROCm/hrx-system `4804a0259e` con backports de runtime de `loom-port`. El servidor expone una API estilo OpenAI, admite 1 peticion concurrente, un maximo de 4.096 tokens de salida (preset `max_tokens`) y 40.960 tokens de contexto por peticion. Las opciones `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria) forman parte de la configuracion recomendada.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida limitada a 4.096 tokens por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado no determinado ("not determined" en la model card).
- Razonamiento / modo thinking: estado no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado no determinado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de inferencia local en GPUs AMD Strix Halo (gfx1151): el paquete permite servir el modelo Q4_K_M con `loom-serve` y consumirlo con clientes compatibles con la API de OpenAI, util para evaluar el runtime Loom frente a llama.cpp en el mismo hardware.
- Integracion en Lemonade: el flujo `lemonade pull loom-draft/LiquidAI-LFM2.5-24B-A2B-loom` esta documentado, aunque la model card advierte de que las versiones publicadas de Lemonade y hrx-loom 0.3.0 todavia no pueden servir estos programas; sirve para preparar la integracion futura.
- Chat de proposito general con contexto largo: la ventana de 40.960 tokens permite procesar documentos extensos o conversaciones multi-turno largas en una unica peticion, siempre que se acepte el limite de 4.096 tokens de salida.
- Evaluacion comparativa de runtimes: las puertas de correctitud de loom-benchmark (`golden`, `compare`, `kl`, `sampling`, `logits`) estan disenadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, por lo que el paquete es adecuado como banco de pruebas de fidelidad numerica.
- Desarrollo de kernels y backends ROCm: los programas `.loom` generados y el archivo `REPORT.md` documentan el proceso de compilacion y medicion, util para ingenieros que trabajen en el ecosistema hrx-system.
- Servicio local de un solo usuario: con 1 peticion concurrente, encaja en escenarios de estacion de trabajo individual (asistentes de codigo, resumen de documentos) mas que en servicios multi-tenant.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 24B parametros totales, lo que situa los pesos en torno a 13-14 GB, pero la model card no confirma cifras.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- Compatibilidad con GPU consumer: no confirmada; el runtime depende de ROCm/hrx-system y de `amdgpu://` como dispositivo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte de que la version 0.3.0 publicada no sirve estos programas y hay que compilar desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` con Bazel), `loom-fetch` para descargar el paquete y Lemonade (flujo documentado pero no operativo con las versiones actuales).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han repetido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| LiquidAI-LFM2.5-24B-A2B-loom (este paquete) | 24B totales / 2B activos | 40.960 tokens | Loom (GGUF Q4_K_M empaquetado) | MIT | Borrador; requiere compilar loom-serve |
| LiquidAI/LFM2.5-24B-A2B-GGUF | 24B totales / 2B activos | no disponible en la informacion | GGUF | MIT (segun este paquete) | Checkpoint base publicado |
| llama.cpp (referencia de comparacion) | no aplica | no disponible | GGUF | MIT | Runtime de referencia usado por las puertas de correctitud |

No se dispone de datos de rendimiento comparativo entre el paquete Loom y llama.cpp, ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `40c6eb6cf9` contra ROCm/hrx-system `4804a0259e`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correctitud: todas las puertas de loom-benchmark figuran como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput en Strix Halo.
- Funcionalidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens.
- Sin soporte de imagen, audio ni decodificacion especulativa.
- Idiomas soportados no disponibles.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base LiquidAI/LFM2.5-24B-A2B-GGUF antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano del repo 0.0 GB, lo que sugiere que los pesos se obtienen via `loom-fetch` y no estan alojados en el propio repositorio.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-24B-A2B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
