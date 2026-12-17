# loom-draft/lmstudio-community-Bonsai-27B-loom

## Resumen

Bonsai-27B (Q1_0) for AMD Loom es un paquete de despliegue en formato `.loom` generado a partir del checkpoint GGUF sin modificar `lmstudio-community/Bonsai-27B-GGUF` (concretamente el archivo `Bonsai-27B-Q1_0.gguf`). Lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port`, que traduce el grafo del modelo a programas Loom ejecutables sobre el runtime `hrx-system` de ROCm. No es, por tanto, un modelo nuevo ni un fine-tune: es una reempaquetado de inferencia orientado a GPUs AMD, en particular al SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El interes practico esta en que permite servir el modelo Bonsai-27B de 27.000 millones de parametros cuantizado a Q1_0 mediante una API compatible con OpenAI (`/v1/chat/completions`), sin depender de llama.cpp, y con mediciones de correccion (gates) pensadas para comparar token a token frente a la referencia de llama.cpp. La model card advierte de que se trata de un runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` y no los pueden servir todavia ni `hrx-loom 0.3.0` publicado ni Lemonade, por lo que es necesario compilar `loom-serve` desde el mismo commit de `loom-port`.

El repositorio tiene un tamano declarado de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no incluye informacion sobre arquitectura, contexto de entrenamiento ni benchmarks de calidad del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base Bonsai-27B; la card no la describe) |
| Parametros totales | 27.000 millones (segun el nombre del modelo; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q1_0 (unica variante empaquetada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (programas `program/*.loom` y `weights.loom`) generados desde GGUF |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Backend | AMD Loom sobre ROCm `hrx-system` (amdgpu) |
| API | Compatible con OpenAI `/v1/chat/completions` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

La card no documenta la arquitectura del modelo subyacente (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, RLHF/DPO, etc.). Lo unico que se sabe es que el checkpoint de origen es `Bonsai-27B-Q1_0.gguf` de `lmstudio-community/Bonsai-27B-GGUF`, fijado en el commit `f4e1b84`, y que el empaquetado se hizo con `loom-port` en el commit `c78994a957`, compilado contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` genera programas Loom (kernels y grafo de ejecucion) a partir del GGUF, y el servidor `loom-serve` los ejecuta sobre AMDGPU con opciones como `completion_spin_ns=4294967295` (espera activa de finalizacion en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). El paquete incluye `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y versiones.

## Capacidades

- Generacion de texto conversacional a traves de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida limitada a 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling / function calling: estado "not determined" en la card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo "reasoning effort" figura como "not applicable".
- Decodificacion especulativa: "not applicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo original la admite segun la propia card.
- Entrada/salida de audio: "not applicable".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; existe un gate `sampling` definido pero sin medicion registrada.
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Inferencia local en equipos con AMD Ryzen AI Max+ 395 (Strix Halo): el paquete esta pensado para ejecutarse sobre gfx1151 con `loom-serve`, aprovechando la memoria unificada del SoC para cargar un modelo de 27B en Q1_0 sin GPU discreta.
- Servicio de chat compatible con OpenAI en local: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede conectar cualquier cliente que hable el protocolo de OpenAI sin adaptar el codigo de la aplicacion.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, es viable resumir o consultar contratos, informes o codigo de hasta decenas de miles de tokens en una sola pasada.
- Evaluacion comparativa de runtimes AMD: los gates de correccion (`golden`, `compare`, `kl`, `sampling`, `agent`) permiten medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, util para equipos que validan backends ROCm.
- Prototipado de asistentes conversacionales en entornos de desarrollo: la instalacion via `lemonade pull` o `pipx install "hrx-loom[hf]==0.3.0"` facilita levantar un endpoint de chat en una estacion de trabajo AMD.
- Pruebas de cuantizacion agresiva: Q1_0 reduce drasticamente el peso en memoria de un modelo de 27B, lo que sirve para estudiar el impacto de cuantizaciones de muy baja precision en tareas de generacion de texto.
- Integracion en pipelines de evaluacion automatizada: el servidor expone un endpoint HTTP estandar, de modo que scripts de benchmark pueden lanzar peticiones y registrar respuestas sin dependencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir todavia", y todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la card. Como referencia orientativa, un modelo de 27.000 millones de parametros en Q1_0 ocupa del orden de 5-6 GB de pesos, pero el paquete no publica cifras de memoria del pool ni de activaciones.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unico dispositivo para el que la card define mediciones (aunque sin re-medir).
- Compatibilidad con GPU consumer: no confirmada; el runtime apunta a AMDGPU via ROCm `hrx-system`, no a CUDA.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/lmstudio-community-Bonsai-27B-loom` (aunque la card advierte de que Lemonade todavia no puede servir estos programas).
- Flujo de ejecucion: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:loom-draft/lmstudio-community-Bonsai-27B-loom:chat --output=Bonsai-27B-unpacked` y `loom-serve --model=Bonsai-27B-unpacked '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Bonsai-27B (Q1_0) for AMD Loom | 27B (segun nombre) | 40.960 tokens | `.loom` (desde GGUF Q1_0) | MIT | Borrador, sin mediciones |
| lmstudio-community/Bonsai-27B-GGUF | 27B (segun nombre) | no disponible | GGUF | MIT (heredada) | Checkpoint de origen |
| Alternativas de 27B en GGUF para llama.cpp | no disponible | no disponible | GGUF | no disponible | no disponible |

La comparativa se limita al propio checkpoint de origen, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables. El paquete Loom se diferencia del GGUF original en el runtime (ROCm/AMDGPU en lugar de llama.cpp) y en el formato de artefactos (`.loom` en lugar de `.gguf`), no en los pesos.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra una revision concreta de `hrx-system` (`4804a0259e`) y no los sirven ni `hrx-loom 0.3.0` publicado ni Lemonade; es obligatorio compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de correccion: todos los gates figuran como "not yet re-measured"; no hay prueba registrada de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia, throughput ni comparativa frente a llama.cpp en Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Sin vision: la entrada de imagen no esta soportada por Loom, aunque el modelo original la admite.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe su uso en produccion con trafico concurrente.
- Salida maxima de 4.096 tokens por respuesta, insuficiente para tareas que requieran generaciones muy largas.
- Cuantizacion Q1_0: es una precision muy baja, con riesgo de degradacion de calidad frente a cuantizaciones mayores; no hay evaluaciones que cuantifiquen esa perdida.
- Sesgos e idiomas: no disponibles; la card no declara idiomas soportados ni analisis de sesgos.
- Licencia MIT: permite uso comercial, pero el paquete hereda las condiciones del checkpoint base; conviene verificar la licencia del modelo de origen antes de desplegar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-Bonsai-27B-loom
- Checkpoint base: https://huggingface.co/lmstudio-community/Bonsai-27B-GGUF
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
