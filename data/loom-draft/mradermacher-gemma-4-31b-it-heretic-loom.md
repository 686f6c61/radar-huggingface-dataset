# loom-draft/mradermacher-gemma-4-31B-it-heretic-loom

## Resumen

`loom-draft/mradermacher-gemma-4-31B-it-heretic-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado a partir del checkpoint GGUF `gemma-4-31B-it-heretic.Q4_K_M.gguf` de `mradermacher/gemma-4-31B-it-heretic-GGUF`, a su vez derivado del modelo Gemma 4 31B instruct en su variante "heretic" (ablacionada de mecanismos de rechazo). Lo publica el usuario `loom-draft` y lo genera `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el proceso, contra ROCm/hrx-system `cffb8e5e85`.

El objetivo del paquete no es entrenar un modelo nuevo, sino hacer que un GGUF ya existente (cuantizacion Q4_K_M) se ejecute sobre GPU AMD mediante el runtime Loom, con un servicio compatible con la API de OpenAI (`/v1/chat/completions`). Es relevante para desarrolladores que quieren servir un modelo de 31B en hardware AMD de gama consumer/prosumer (Ryzen AI Max+ 395 "Strix Halo", gfx1151) sin depender de llama.cpp.

Es un artefacto en estado de borrador (draft runtime): requiere compilar `loom-serve` desde el commit exacto de `loom-port`, porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia. El repositorio tiene 0 descargas y 0 likes, y su tamano declarado es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura base Gemma 4; tipo concreto no disponible) |
| Parametros totales | 31B (segun el nombre del modelo; detalle no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | GGUF Q4_K_M (checkpoint de origen) |
| Idiomas soportados | no disponible (la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | Paquete Loom: `program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`; origen GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B instruct (familia Gemma de Google) en la variante "heretic", un ajuste/ablacion que elimina o reduce los comportamientos de rechazo del modelo instruct original. La fuente es un GGUF cuantizado en Q4_K_M publicado por `mradermacher`, que a su vez toma como base el modelo citado en la model card. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion en esta informacion.

El paquete Loom en si no modifica los pesos: la model card indica explicitamente que los programas se generan para el "unmodified GGUF checkpoint". `loom-port` traduce el grafo de inferencia a kernels y programas Loom y los ejecuta sobre ROCm en GPU AMD (`--device=amdgpu://`). No se indica decodificacion especulativa (marcada como "not applicable"), ni cuantizacion adicional mas alla del Q4_K_M de origen. La model card declara que la vision y el audio que si soporta el modelo upstream no estan implementados en Loom.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante `/v1/chat/completions` en estilo OpenAI.
- Contexto de 40.960 tokens por peticion, gestionado por el preset.
- Salida maxima limitada a 4.096 tokens (`max_tokens` del preset).
- Concurrencia: 1 peticion simultanea.
- Tool calling / function calling: no determinado (marcado con "?" en la model card).
- Modo de razonamiento (thinking): no determinado; "reasoning effort" no aplicable.
- Decodificacion especulativa: no aplicable en el paquete actual.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no soportada por Loom (el modelo upstream si la tiene).
- Muestreo (temperature, top_k, seed, penalties): no determinado.
- Capacidades multilingues: no disponible (la model card no las documenta).

## Casos de uso

- Servicio local de chat en un Ryzen AI Max+ 395 "Strix Halo" (gfx1151): el paquete esta pensado para ejecutar un 31B Q4_K_M en memoria unificada de un equipo de escritorio, con `loom-serve` exponiendo `http://127.0.0.1:8080/v1/chat/completions`. Es util si el objetivo es inferencia 100% local sin GPU NVIDIA.
- Prototipado de aplicaciones compatibles con OpenAI: al exponer el esquema `/v1/chat/completions`, los clientes existentes (SDKs de OpenAI, frameworks de orquestacion) pueden apuntar a `127.0.0.1:8080` cambiando solo la URL base y el nombre de modelo.
- Evaluacion de la cadena Loom vs llama.cpp: la model card define una bateria de gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que permiten auditoria numerica frente a llama.cpp sobre el mismo GGUF. Es un caso de uso de investigacion/ingenieria de runtimes.
- Generacion de codigo y asistencia tecnica offline: el modelo upstream es un instruct de 31B con 40.960 tokens de ventana, adecuado para pegar documentos extensos y preguntar sobre ellos en una estacion de trabajo sin conexion. Requiere validar primero la calidad real tras la cuantizacion Q4_K_M.
- Procesamiento por lotes de documentos largos (hasta 40.960 tokens por peticion): util para resumen, extraccion de campos o clasificacion sobre textos tecnicos, con la caveat de concurrencia 1, que limita el throughput a una peticion cada vez.
- Entorno de pruebas para el permiso MIT: al estar bajo licencia MIT, el paquete se puede redistribuir y modificar dentro de un producto, a diferencia de los modelos Gemma con sus terminos habituales. Esto lo hace apto para experimentacion en produccion interna, sujeto a revisar el licenciamiento del modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas equivalentes, y las secciones de rendimiento (Strix Halo, gfx1151) y de correctitud indican que "the results for this package are not yet re-measured" y "not yet re-measured" en todos los gates.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible como valor medido. Con 31B en Q4_K_M, el checkpoint ronda los ~18-19 GB de pesos mas overhead de contexto; es una estimacion por tamano y cuantizacion, no un dato de la model card.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), tirado de `region` y de la seccion de rendimiento. Requiere ROCm con soporte gfx1151.
- Otras GPU: no determinadas; el runtime apunta a `amdgpu://`, por lo que NVIDIA no es el objetivo del paquete.
- Cabe en GPU consumer: si, en APU con memoria unificada como Strix Halo; no se confirma en GPUs discretas de 16 GB o menos.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull`), aunque la propia model card advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade aun no sirven estos programas. Alternativa: llama.cpp con el GGUF de origen (la model card lo usa como referencia de correctitud).
- Configuracion recomendada: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de completado, consume CPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones no se han vuelto a tomar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-gemma-4-31B-it-heretic-loom` | 31B | 40.960 tokens | No medido (gates pendientes) | MIT | HF, runtime en borrador |
| `mradermacher/gemma-4-31B-it-heretic-GGUF` | 31B | no disponible | Referencia usada por los gates Loom | MIT (segun la card del paquete) | HF, GGUF, commit `e7af550` |
| Gemma 4 31B instruct (original) | 31B | no disponible | No disponible en esta informacion | Terminos Gemma (no confirmado aqui) | HF |
| llama.cpp sobre el mismo GGUF | 31B | segun runtime | Base de comparacion declarada | — | Open source |

No hay modelos comparables adicionales documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` y no son servibles por hrx-loom 0.3.0 ni por Lemonade publicados; hay que compilar `loom-serve` desde ese commit exacto.
- Correctitud sin evidencias: todos los gates aparecen como "not yet re-measured", por lo que no hay evidencia publicada de que la salida coincida con llama.cpp.
- Rendimiento sin medir: la comparativa de rendimiento frente a llama.cpp en Strix Halo esta pendiente.
- Concurrencia de 1 peticion: no apto para servicios con varios usuarios simultaneos.
- Limite de salida de 4.096 tokens y de contexto de 40.960 tokens por peticion.
- Vision y audio no disponibles en Loom aunque el modelo upstream los soporte.
- Tool calling y modo thinking sin determinar; no se deben asumir agentes multi-paso fiables.
- Modelo "heretic": al haberse ablacionado los rechazos, la probabilidad de respuestas inapropiadas o de seguir instrucciones daninas aumenta; requiere filtros propios si se expone a usuarios.
- Riesgo de alucinacion propio de un LLM de 31B cuantizado a Q4_K_M; sin benchmarks publicados no se puede acotar.
- Idiomas no declarados en la model card.
- Muestreo sin verificar (temperature, top_k, seeds y penalties "not determined").
- Licencia: el paquete se declara MIT, pero la card no aclara la relacion con la licencia del modelo Gemma base; conviene revisar terminos antes de uso comercial.
- El repo declara 0.0 GB de tamano, lo que no concuerda con un GGUF de 31B; puede ser un campo sin poblar. Verificar el contenido real antes de descargar.
- Las etiquetas `loom` y `strix-halo` de la busqueda web devuelven resultados de la herramienta de grabacion de pantalla Loom y no son relevantes.

## Enlaces

- Repositorio del modelo: https://huggingface.co/loom-draft/mradermacher-gemma-4-31B-it-heretic-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-GGUF
- Loom-port (generador): https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
