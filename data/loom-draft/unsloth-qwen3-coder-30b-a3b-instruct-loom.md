# loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom

## Resumen

`loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL.gguf` de unsloth, que a su vez deriva del modelo Qwen3-Coder-30B-A3B-Instruct de Qwen. No es un modelo nuevo: es una reempaquetado del checkpoint sin modificar para ejecutarlo sobre la pila Loom/ROCm (hrx-system) en GPUs AMD, con enfasis declarado en Strix Halo (gfx1151).

El interes practico esta en el runtime, no en los pesos: Loom genera kernels y programas especificos para el dispositivo a partir del GGUF original, y expone una API compatible con OpenAI (`/v1/chat/completions`) con 40.960 tokens de contexto por peticion, 1 peticion concurrente y un maximo de 4.096 tokens de salida. El autor lo marca explicitamente como runtime en borrador (draft), generado con `loom-port` en el commit `c78994a957` contra `hrx-system` `4804a0259e`.

La relevancia ahora es acotada: sirve para evaluar la via de ejecucion Loom en hardware AMD antes de que exista una release estable de `hrx-loom` que lo soporte. Las mediciones de rendimiento y las puertas de correccion de esta tarjeta aparecen como "not yet re-measured", por lo que no hay evidencia publicada de rendimiento ni de fidelidad numerica frente a llama.cpp en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen3-Coder-30B-A3B-Instruct); empaquetado en programas Loom generados |
| Parametros totales | 30B (segun el nombre del checkpoint base) |
| Parametros activos | 3B (segun el sufijo A3B del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `weights.loom` |
| Modelo base | unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF @ `b17cb02` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Generador | loom-port `c78994a957` (sin LLM en el bucle) |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El paquete no documenta entrenamiento propio: los pesos son el checkpoint `Qwen3-Coder-30B-A3B-Instruct-UD-Q4_K_XL.gguf` de unsloth, sin modificar, y el modelo subyacente es un transformer con mezcla de expertos (MoE) de 30B parametros totales y 3B activos, orientado a codigo. La tarjeta no aporta datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO; esa informacion corresponderia a la documentacion del modelo Qwen3-Coder original, no incluida aqui.

La innovacion tecnica del paquete es el propio pipeline de Loom: `loom-port` genera programas `.loom` y kernels especificos para el dispositivo a partir del GGUF y de `llm_config.json`, con una tarjeta `model.json` y un fichero de bloqueo `model.json.lock` que fija los sha256 de las fuentes que `loom-fetch` verifica. El autor indica que se genero solo con el generador, sin LLM en el bucle. La tarjeta declara como "not applicable" la decodificacion especulativa, el modo de razonamiento y el esfuerzo de razonamiento, y como "not determined" el tool calling y el muestreo.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del checkpoint Qwen3-Coder-30B-A3B-Instruct (modelo orientado a programacion), aunque la tarjeta no las detalla.
- API compatible con OpenAI: endpoint `/v1/chat/completions` servido por `loom-serve`.
- Contexto largo: 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: marcado como "not applicable" en el paquete.
- Decodificacion especulativa: "not applicable".
- Entrada de imagen y audio: "not applicable".
- Multilingue: no disponible (idiomas no declarados).
- Concurrencia: 1 peticion simultanea; la puerta de consistencia bajo concurrencia figura sin medir.

## Casos de uso

- Evaluacion del runtime Loom en AMD: probar `loom-serve` con un modelo de codigo de 30B MoE en Strix Halo (gfx1151) para medir latencia y throughput reales antes de adoptar la pila en produccion. Es el caso de uso principal declarado por el autor.
- Asistencia de codigo en local sobre hardware AMD: servir el modelo con la API OpenAI y conectarlo a un cliente de chat o a un IDE que hable ese protocolo, aprovechando los 40.960 tokens de contexto para ficheros y repositorios medianos.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom` permite incorporar el paquete al gestor de modelos de Lemonade, aunque el autor advierte que la version publicada de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.
- Comparativa de fidelidad frente a llama.cpp: usar las puertas `golden`, `compare` y `kl` de loom-benchmark para verificar que la salida codiciosa y las probabilidades del siguiente token coinciden con la referencia de llama.cpp sobre el mismo GGUF; util para validar la generacion de kernels.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y una sola peticion concurrente, encaja en tareas por lotes de resumen o analisis de codigo donde no se requiere paralelismo.
- Banco de pruebas de cuantizacion UD-Q4_K_XL: comparar la calidad de esta cuantizacion frente a otras del mismo checkpoint en un entorno controlado, siempre que se re-midan las puertas de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Como referencia del checkpoint base, un MoE de 30B en Q4_K_XL ocupa del orden de 17-18 GB de pesos, pero el paquete no publica cifra medida.
- GPU objetivo: AMD Strix Halo (gfx1151), es decir, Ryzen AI Max+ 395 con memoria unificada; el paquete se genero contra ROCm/hrx-system.
- GPU consumer: no hay datos de ejecucion en NVIDIA ni en GPUs AMD discretas; el unico dispositivo mencionado es gfx1151.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y Lemonade como gestor. El autor advierte que la release publicada hrx-loom 0.3.0 no sirve estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de loom-port con Bazel.
- Opciones de ejecucion recomendadas por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han re-medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom | 30B totales, 3B activos | 40.960 tokens | Paquete Loom (`.loom`) sobre ROCm/hrx-system | MIT | Draft; puertas sin medir |
| unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF | 30B totales, 3B activos | Segun config del checkpoint | GGUF (UD-Q4_K_XL y otras) | MIT | Checkpoint de origen |
| Qwen3-Coder-30B-A3B-Instruct (original) | 30B totales, 3B activos | Segun model card de Qwen | Pesos originales (safetensors) | MIT (segun este paquete) | Modelo de referencia |

La comparativa se limita al linaje del propio checkpoint: este paquete no introduce cambios en los pesos, solo en el runtime. No hay datos de rendimiento propios que permitan comparar numeros frente a llama.cpp u otras pilas.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con loom-port `c78994a957` contra `hrx-system` `4804a0259e`; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: todas las puertas de loom-benchmark aparecen como "not yet re-measured"; no hay prueba publicada de que la salida coincida con llama.cpp en este dispositivo.
- Sin mediciones de rendimiento: la propia tarjeta declara que los resultados en Strix Halo no se han re-medido.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas con paralelismo real.
- Salida maxima de 4.096 tokens por peticion, por debajo de lo habitual en tareas de generacion larga.
- Tool calling y muestreo figuran como "not determined": no se debe asumir soporte de function calling ni de parametros de muestreo en produccion sin verificar.
- Modo de razonamiento, decodificacion especulativa, vision y audio marcados como "not applicable".
- Idiomas no declarados; no hay garantia documentada de comportamiento multilingue.
- Licencia MIT declarada en la tarjeta, pero conviene verificar las condiciones del checkpoint Qwen3-Coder original antes de uso comercial.
- El paquete depende de un dispositivo concreto (gfx1151) y de una pila ROCm/hrx-system; la portabilidad a otras GPUs no esta documentada.
- Riesgo de alucinacion y sesgos: no evaluados en esta tarjeta; son los del modelo base y no hay analisis publicado aqui.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Coder-30B-A3B-Instruct-loom
- Checkpoint base (unsloth): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
