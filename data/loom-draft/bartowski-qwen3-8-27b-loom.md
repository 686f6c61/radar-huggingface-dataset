# loom-draft/bartowski-Qwen3.8-27B-loom

## Resumen

`loom-draft/bartowski-Qwen3.8-27B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `bartowski/Qwen3.8-27B-GGUF`, en su variante `Qwen3.8-27B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada al runtime AMD Loom construido sobre ROCm/hrx-system. No es un modelo nuevo ni un fine-tuning: es un empaquetado de inferencia de un modelo Qwen de 27.000 millones de parametros ya existente.

Su relevancia es de infraestructura, no de modelado: permite ejecutar el checkpoint Q4_K_M en hardware AMD (en concreto el APU Ryzen AI Max+ 395 "Strix Halo", gfx1151) mediante `loom-serve` o Lemonade, exponiendo una API compatible con OpenAI en `/v1/chat/completions`. El paquete esta marcado explicitamente como **draft runtime**: requiere compilar `loom-serve` desde un commit concreto de `loom-port` porque las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El estado de la informacion es muy incompleto: el repositorio ocupa 0.0 GB, no declara idiomas, no hay mediciones de rendimiento ni resultados de los gates de correccion, y las capacidades de tool calling, razonamiento y muestreo figuran como "not determined".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Qwen3.8-27B; detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF), segun el checkpoint de origen |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` (`program/*.loom`, `weights.loom`) generados a partir de GGUF `Q4_K_M`; incluye `tokenizer.json` y `llm_config.json` |
| Modelo base | `bartowski/Qwen3.8-27B-GGUF` @ `87410e7` |
| Pipeline declarado | image-text-to-text |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Descargas / likes | 71 descargas, 0 likes |
| Fechas | Creado 2026-12-15, actualizado 2026-12-17 |

## Arquitectura y entrenamiento

Este repositorio no entrena ni modifica el modelo: empaqueta el checkpoint GGUF `Qwen3.8-27B-Q4_K_M.gguf` de `bartowski` en programas Loom generados por `loom-port` (commit `c78994a957`), compilados contra ROCm/hrx-system `4804a0259e` con backports del propio `loom-port`. Los ficheros del paquete son `model.json` y `model.json.lock` (tarjeta y ficheros fuente fijados con verificacion sha256 por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md`.

No se dispone de informacion sobre datos de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF/DPO) ni innovaciones del modelo original en la informacion proporcionada. A nivel de runtime, el paquete documenta dos opciones de arranque relevantes para el rendimiento: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria del preset por adelantado en lugar de crecimiento elastico). La decodificacion especulativa figura como "not applicable".

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`), con `model: "Qwen/Qwen3.8-27B"`.
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" (sin determinar).
- Razonamiento / modo thinking: estado "not determined". El gate `agent_think_off` sugiere soporte del bucle de tool calling con etiquetas think desactivadas, pero no hay evidencia registrada.
- Esfuerzo de razonamiento (reasoning effort): "not determined".
- Entrada de imagen: **no soportada por Loom**, aunque el modelo original si la tiene (el pipeline declarado en Hugging Face es image-text-to-text).
- Entrada/salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): "not determined".
- Concurrencia: 1 peticion simultanea.
- Multilingue: no disponible.

## Casos de uso

- Inferencia local en AMD Strix Halo: ejecutar un modelo de 27B cuantizado en Q4_K_M sobre el APU Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, usando `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed` para minimizar latencia de finalizacion de GPU. Es el escenario para el que el paquete esta disenado.
- Servidor compatible con OpenAI en local: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, de modo que clientes y frameworks que hablan la API de OpenAI pueden apuntar a el sin cambios de codigo.
- Despliegue via Lemonade: `lemonade pull loom-draft/bartowski-Qwen3.8-27B-loom` integra el paquete en el flujo de gestion de modelos de Lemonade (con la salvedad de que las versiones publicadas actualmente no pueden servir estos programas).
- Procesado de documentos largos: con 40.960 tokens de contexto por peticion es viable resumir o extraer informacion de documentos de decenas de miles de tokens en una sola pasada, siempre que la concurrencia de 1 peticion sea aceptable.
- Evaluacion y comparacion de runtimes: el paquete esta pensado para compararse contra llama.cpp sobre el mismo GGUF mediante los gates `golden`, `compare` y `kl` (tokens greedy y top-5 log-probs, divergencias y cercania de probabilidades al calculo exacto en f32), lo que lo hace util como banco de pruebas de correctitud numerica.
- Integracion en pipelines de chat de un solo usuario: al limitar a 1 peticion concurrente y 4.096 tokens de salida, encaja en asistentes interactivos personales o herramientas de escritorio, no en servicios multiusuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una seccion "Performance vs llama.cpp" para Strix Halo (gfx1151), pero indica literalmente que los resultados de este paquete "are not yet re-measured". Todos los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured", es decir, sin evidencia registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El checkpoint de origen es `Qwen3.8-27B-Q4_K_M.gguf`; a 4 bits por peso, un modelo de 27B ocupa del orden de 15-16 GB solo en pesos, a lo que hay que sumar la cache KV para hasta 40.960 tokens de contexto. Es una estimacion basada en el formato de cuantizacion, no un dato publicado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma con mediciones previstas en la model card.
- GPU consumer: no hay datos publicados para RTX 4090, A100 ni H100; el runtime documentado es especifico de AMD (`--device=amdgpu://...`).
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch huggingface:loom-draft/bartowski-Qwen3.8-27B-loom:chat --output=Qwen3.8-27B`) o Lemonade. **Requisito critico**: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a9570a94d0da032681a66503a79bf138f7` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- vLLM, llama.cpp, Ollama y TGI: no aplicables a este paquete (los pesos estan en formato `.loom`, no en GGUF directo).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime | Estado |
|---|---|---|---|---|---|---|
| `loom-draft/bartowski-Qwen3.8-27B-loom` | 27B | 40.960 tokens (preset Loom) | Q4_K_M via programas `.loom` | MIT | Loom / `loom-serve` (AMD) | Draft runtime, gates sin medir |
| `bartowski/Qwen3.8-27B-GGUF` | 27B | no disponible | GGUF (incluye Q4_K_M) | MIT (heredada) | llama.cpp y derivados | Checkpoint de origen |
| Otros empaquetados GGUF de 27B | no disponible | no disponible | GGUF | no disponible | llama.cpp, Ollama, LM Studio | no disponible |

La comparativa relevante es frente al propio checkpoint GGUF de origen: este paquete no anade capacidad al modelo, solo cambia el runtime (Loom sobre AMD en lugar de llama.cpp) y restringe funciones (sin entrada de imagen, concurrencia 1, 40.960 tokens de contexto frente al contexto completo del checkpoint, que no se detalla). No hay datos de rendimiento que permitan afirmar ventaja o desventaja frente a llama.cpp en esta publicacion.

## Limitaciones y advertencias

- **Runtime en estado draft**: los programas provienen de un commit concreto de `loom-port` con backports; hrx-loom 0.3.0 y Lemonade publicados no los sirven. En produccion obliga a compilar `loom-serve` desde fuente.
- **Sin evidencia de correctitud**: ninguno de los gates (`golden`, `compare`, `kl`, `sampling`, `agent`, etc.) tiene medicion registrada; no hay prueba publicada de que la salida coincida con llama.cpp sobre el mismo GGUF.
- **Capacidades sin determinar**: tool calling, razonamiento/thinking, reasoning effort y parametros de muestreo figuran como "not determined".
- **Sin vision**: aunque el pipeline declarado en Hugging Face es image-text-to-text y el modelo original soporta imagen, Loom no soporta entrada de imagen en este paquete.
- **Concurrencia limitada a 1 peticion**: no apto para servicios multiusuario sin capa de encolado o replicas.
- **Limite de contexto reducido**: 40.960 tokens por peticion, frente al contexto completo del checkpoint base (no documentado aqui).
- **Idiomas no declarados**: no hay lista de idiomas soportados; no se puede asumir cobertura multilingue sin verificar.
- **Alucinacion y sesgos**: no hay informacion especifica sobre sesgos ni tasas de alucinacion en la documentacion proporcionada; aplican los riesgos generales de un modelo de 27B cuantizado a 4 bits.
- **Repositorio vacio en metadatos**: el tamano del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar subidos o que los metadatos no estan actualizados; conviene verificar antes de depender de `loom-fetch`.
- **Adopcion minima**: 71 descargas y 0 likes; sin validacion de la comunidad.
- **Licencia**: MIT declarada en el paquete; conviene confirmar la licencia del checkpoint base y del modelo original Qwen antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen3.8-27B-loom
- Checkpoint base: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Runtime ROCm/hrx-system (Loom): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
