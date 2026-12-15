# loom-draft/MaziyarPanahi-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF Q4_K_M de Qwen2.5-7B-Instruct publicado por MaziyarPanahi. No es un modelo nuevo ni un fine-tune: los pesos son los del Qwen2.5-7B-Instruct original en cuantizacion Q4_K_M, y lo que aporta este repositorio son los programas `.loom` generados por `loom-port` junto con una tarjeta `model.json` que describe el paquete.

El objetivo es servir Qwen2.5-7B-Instruct sobre GPUs AMD, en concreto el SoC Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador de runtime: requiere `loom-serve` compilado desde un commit concreto de `loom-port` (40c6eb6cf9) porque la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

Es relevante para quienes trabajan con inferencia local en hardware AMD y quieren una alternativa a llama.cpp en ese ecosistema, aunque el propio autor indica que las mediciones de rendimiento y las puertas de correccion en Strix Halo aun no se han vuelto a medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), segun el modelo base |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens por peticion (segun la tarjeta del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen2.5-7B-Instruct.Q4_K_M.gguf) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros desarrollado por Alibaba Qwen. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card original de Qwen2.5-7B-Instruct, no incluida en esta ficha.

La aportacion de este repositorio es de infraestructura, no de entrenamiento. `loom-port` genera, a partir del GGUF Q4_K_M, un conjunto de programas `.loom` (`program/*.loom`, `weights.loom`) y una tarjeta `model.json` con los ficheros fuente fijados por sha256. El paquete declara soporte de API estilo OpenAI, contexto de 32.768 tokens por peticion, concurrencia de 1 peticion simultanea y un maximo de 4.096 tokens de salida (preset `max_tokens`). No hay decodificacion especulativa, ni modo de razonamiento, ni entrada de imagen o audio: la tarjeta los marca como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante `/v1/chat/completions` con formato de mensajes rol/contenido.
- Contexto de 32.768 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Hasta 4.096 tokens de salida por peticion (preset `max_tokens`).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento o modo thinking: no aplicable en este paquete.
- Vision y audio: no aplicable.
- Decodificacion especulativa: no aplicable.
- Muestreo (temperature, top_k, seed): estado "not determined".
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete se sirve con `loom-serve` en `amdgpu://` y expone una API OpenAI, de modo que cualquier cliente compatible puede conectarse a `http://127.0.0.1:8080/v1/chat/completions` sin adaptadores adicionales.
- Procesamiento de documentos de hasta 32k tokens: resumenes, extraccion de datos y preguntas sobre contratos o informes que caben en la ventana de contexto declarada.
- Generacion de codigo en un flujo de desarrollo local: Qwen2.5-7B-Instruct es un modelo de proposito general con buen comportamiento en codigo; el paquete permite usarlo como backend de un asistente de edicion sin depender de la nube.
- Evaluacion de la pila Loom frente a llama.cpp: el repositorio incluye `REPORT.md` y `info.json` con el esquema de puertas de correccion (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `decision`), pensado para comparar token a token contra la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de agentes con tool calling: aunque el estado es "not determined", la API OpenAI permite conectar frameworks de agentes; conviene validar antes el soporte real de llamadas a herramientas.
- Despliegue en entornos con hardware AMD y requisitos de licencia permisiva: la licencia MIT del paquete facilita la integracion en productos internos o comerciales.
- Banco de pruebas de cuantizacion Q4_K_M: util para medir la perdida de calidad frente al modelo en precision completa en tareas de chat y generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta del paquete indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay comparativa de throughput ni latencia frente a llama.cpp en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, un GGUF Q4_K_M de 7B ocupa del orden de 4-5 GB de pesos, pero el paquete no publica cifras de memoria del pool.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), via `--device=amdgpu://`.
- Otras GPU AMD con ROCm: no confirmadas en la informacion disponible.
- GPU NVIDIA: no soportadas por este paquete, que depende de ROCm/hrx-system.
- Opciones de despliegue: `loom-serve` (con `--pool_backing=fixed` y `completion_spin_ns=4294967295` para espera activa) o Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen2.5-7B-Instruct-loom`), aunque la tarjeta advierte de que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Requisito de compilacion: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit 40c6eb6cf9625d77c28349cc395771493739cc54 de `loom-port`.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| loom-draft/MaziyarPanahi-Qwen2.5-7B-Instruct-loom | 7B | 32.768 | GGUF Q4_K_M empaquetado en `.loom` | MIT | Paquete de runtime para AMD Loom; gates sin medir |
| MaziyarPanahi/Qwen2.5-7B-Instruct-GGUF | 7B | 32.768 (modelo base) | GGUF | MIT (modelo base) | Checkpoint GGUF de origen, sin empaquetado Loom |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 | safetensors | Qwen License | Modelo original de Alibaba Qwen |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un borrador de runtime: hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia; hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Ninguna puerta de correccion tiene evidencia registrada en Strix Halo; no hay garantia publicada de equivalencia con llama.cpp.
- Tool calling y muestreo figuran como "not determined": no se debe asumir su funcionamiento en produccion sin validacion previa.
- Concurrencia limitada a 1 peticion simultanea, lo que restringe el uso en servidores con carga concurrente.
- Contexto de 32.768 tokens por peticion y salida maxima de 4.096 tokens: insuficiente para tareas que requieran ventanas mayores o respuestas muy largas.
- Sin soporte de vision, audio, razonamiento ni decodificacion especulativa.
- Riesgo de alucinacion inherente a un modelo de 7B en cuantizacion Q4_K_M; no hay evaluaciones publicadas en este paquete que lo cuantifiquen.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Licencia MIT en el paquete; el modelo base Qwen2.5-7B-Instruct tiene su propia licencia Qwen, que conviene revisar antes de uso comercial.
- Dependencia de hardware AMD con ROCm; no es portable a NVIDIA ni a CPU sin otra via de despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/MaziyarPanahi/Qwen2.5-7B-Instruct-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
