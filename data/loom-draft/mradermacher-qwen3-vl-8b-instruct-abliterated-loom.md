# loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom

## Resumen

`loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom` es un paquete de despliegue para AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Qwen3-VL-8B-Instruct-abliterated.Q4_K_M.gguf` de `mradermacher` en programas `.loom` y una tarjeta `model.json`, generados con la herramienta `loom-port` sin intervención de un LLM en el proceso. El modelo subyacente es una variante abliterated del Qwen3-VL-8B-Instruct de Alibaba, con cuantización Q4_K_M.

El paquete está orientado a ejecutar inferencia sobre GPUs AMD, en concreto el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), sirviendo una API compatible con OpenAI (`/v1/chat/completions`). La model card lo marca explícitamente como "draft runtime": los programas se generaron contra una revisión concreta de ROCm/hrx-system y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

Es relevante ahora porque representa un ejemplo temprano de empaquetado de modelos GGUF para el stack de inferencia de AMD, con un sistema de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `agent`, `sampling`...) que compara la salida de Loom frente a llama.cpp. La licencia es MIT y el modelo base es Qwen3-VL-8B-Instruct-abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen3-VL-8B-Instruct) |
| Parametros totales | 8B (segun el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (configuracion de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint fuente); programas `.loom` y `weights.loom` en el paquete |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo base si la tiene) |
| Tool calling | no determinado |
| Reasoning / thinking | no aplicable en Loom |
| Decodificacion especulativa | no aplicable en Loom |

## Arquitectura y entrenamiento

No se proporcionan detalles de arquitectura, datos de entrenamiento ni metodologia de ajuste en la informacion disponible. El paquete es un artefacto de despliegue generado por `loom-port` (commit `40c6eb6cf9`) contra ROCm/hrx-system (`4804a0259e`), que compila kernels para el modelo GGUF y expone una API de chat.

El modelo subyacente es Qwen3-VL-8B-Instruct-abliterated, una variante "abliterated" (eliminacion de direcciones de rechazo en la representacion interna) del Qwen3-VL-8B-Instruct. La cuantizacion Q4_K_M del checkpoint original se conserva sin modificar; el paquete no reentrena ni recalibra pesos.

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion.
- Salida maxima de 4.096 tokens.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: no aplicable en el runtime de Loom.
- Entrada de imagen: no soportada por Loom, aunque el modelo base Qwen3-VL si la tiene.
- Entrada/salida de audio: no determinado.
- Muestreo (temperature, top_k, seed): no determinado.
- Concurrencia: 1 peticion concurrente.

## Casos de uso

- Despliegue local en AMD Strix Halo: ejecutar un modelo de 8B cuantizado en Q4_K_M sobre Ryzen AI Max+ 395 mediante `loom-serve`, usando la API OpenAI para integrarlo en clientes existentes.
- Pruebas de integracion con clientes compatibles con OpenAI: apuntar un cliente a `http://127.0.0.1:8080/v1/chat/completions` y validar respuestas con prompts de chat cortos.
- Evaluacion de la pila Loom frente a llama.cpp: usar el paquete como banco de pruebas para las puertas de correccion (`golden`, `compare`, `kl`, `sampling`) comparando token a token la salida frente a la referencia de llama.cpp sobre el mismo GGUF.
- Prototipado de asistentes conversacionales de contexto medio: con 40.960 tokens de ventana se pueden procesar documentos largos y conversaciones prolongadas en un unico nodo local.
- Desarrollo de pipelines de generacion de texto en entornos sin GPU NVIDIA: al ejecutarse sobre ROCm/gfx1151, permite probar cargas de trabajo de 8B en hardware AMD integrado.
- Investigacion sobre modelos abliterated: evaluar el comportamiento de la variante sin rechazo en tareas de generacion abierta, comparando con el checkpoint original.
- Generacion de codigo y texto en lote secuencial: con concurrencia 1 y 4.096 tokens de salida maxima, es adecuado para tareas por lotes de un solo hilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento para este paquete en Strix Halo (gfx1151) "aun no se han vuelto a medir", y que todas las puertas de correccion aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El modelo es de 8B en Q4_K_M; el paquete esta orientado a AMD Strix Halo (Ryzen AI Max+ 395, gfx1151), que usa memoria unificada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU compatibles.
- GPU consumer: el paquete esta disenado para Strix Halo; no se indica compatibilidad con RTX 4090 ni otras consumer.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom`), y `loom-fetch` para descargar el paquete. Requiere recompilar `loom-serve` desde el commit de `loom-port` si se usa la revision actual.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a medir.
- Flags relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizacion en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom | 8B | 40.960 | MIT | GGUF + `.loom` | Paquete de despliegue para AMD Strix Halo, draft runtime |
| mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF | 8B | no disponible | MIT | GGUF | Checkpoint fuente, sin empaquetar para Loom |
| Qwen3-VL-8B-Instruct (original) | 8B | no disponible | no disponible | safetensors/GGUF | Modelo base no abliterated, con vision |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Draft runtime: los programas se generaron contra una revision concreta de ROCm/hrx-system y no funcionan con hrx-loom 0.3.0 ni Lemonade publicados; es necesario recompilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin mediciones: todas las puertas de correccion y las mediciones de rendimiento en Strix Halo aparecen como "not yet re-measured"; no hay evidencia registrada de correccion ni de rendimiento.
- Sin soporte de imagen: aunque el modelo base Qwen3-VL es multimodal, Loom no soporta entrada de imagen en este paquete.
- Tool calling no determinado: el estado de tool calling y de muestreo es "no determinado".
- Concurrencia limitada a 1 peticion concurrente.
- Salida maxima de 4.096 tokens por peticion.
- Modelo abliterated: la eliminacion de direcciones de rechazo puede alterar el comportamiento de seguridad y la calidad en tareas sensibles; no se proporcionan evaluaciones al respecto.
- Licencia MIT declarada en el paquete, pero no se detallan restricciones del modelo base Qwen3-VL en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Riesgo de alucinacion y sesgos: no se proporcionan datos especificos en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3-VL-8B-Instruct-abliterated-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Qwen3-VL-8B-Instruct-abliterated-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
