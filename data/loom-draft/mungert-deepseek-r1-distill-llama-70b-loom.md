# loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom

## Resumen

`loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom` es un paquete de ejecucion para la plataforma Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF `DeepSeek-R1-Distill-Llama-70B-q4_k_m.gguf` de Mungert, derivado a su vez del modelo DeepSeek-R1-Distill-Llama-70B de DeepSeek. No es un modelo nuevo: es una conversión del GGUF sin modificar a programas `.loom` y una tarjeta `model.json`, generada con la herramienta `loom-port` (sin LLM en el bucle) y orientada a hardware AMD Strix Halo (gfx1151).

El paquete expone un servidor compatible con la API OpenAI (`/v1/chat/completions`) mediante `loom-serve` o Lemonade, con un límite de contexto de 40.960 tokens por petición, 4.096 tokens máximos de salida y una sola petición concurrente. Se trata de un runtime en estado de borrador: la versión publicada de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

Su relevancia es acotada: sirve como artefacto de prueba para validar la pila Loom sobre un modelo de razonamiento de 70B cuantizado en Q4_K_M en GPUs integradas AMD, no como una alternativa generalista de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 70B destilado de DeepSeek-R1); el paquete Loom no la redefine, solo la ejecuta |
| Parametros totales | 70B (heredados del checkpoint base; no se detalla en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado: `DeepSeek-R1-Distill-Llama-70B-q4_k_m.gguf`) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Schema de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `c78994a957`, contra ROCm/hrx-system `4804a0259e` |
| Checkpoint fuente | `Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF` @ `bcdbd5d` |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Llama-70B, un Llama 3.1 70B ajustado por DeepSeek con trazas de razonamiento generadas por DeepSeek-R1. La ficha del paquete no aporta detalles sobre el dataset de destilacion, el numero de tokens de entrenamiento ni si hubo RLHF o DPO; esa informacion pertenece a la model card original de DeepSeek y no se reproduce aqui.

La innovacion de este repositorio no esta en el modelo sino en la capa de ejecucion: `loom-port` traduce el GGUF a programas `.loom` y `weights.loom` que se ejecutan sobre ROCm/hrx-system con kernels generados. La tarjeta documenta un conjunto de gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) frente a llama.cpp, pero todos aparecen como "not yet re-measured" en Strix Halo, por lo que no hay evidencia registrada de correccion numerica en esta publicacion.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del checkpoint DeepSeek-R1-Distill-Llama-70B, orientado a cadenas de razonamiento largas.
- API compatible con OpenAI: endpoint `/v1/chat/completions` con formato de mensajes chat.
- Contexto de 40.960 tokens por peticion, suficiente para documentos de decenas de miles de tokens.
- Tool calling: la tarjeta lo marca como "not applicable".
- Razonamiento / thinking: estado "not determined".
- Decodificacion especulativa: "not applicable".
- Entrada de imagen: "not determined".
- Entrada/salida de audio: "not determined".
- Muestreo (temperature, top_k, seed): "not determined".
- Concurrencia: limitada a 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la pila Loom en Strix Halo: usar el paquete como banco de pruebas para validar `loom-serve`, los kernels generados y los gates de correccion frente a llama.cpp antes de adoptar Loom en produccion.
- Razonamiento offline en GPU integrada AMD: ejecutar un 70B en Q4_K_M sobre Ryzen AI Max+ 395 para tareas de analisis y resumen de documentos largos (hasta 40.960 tokens) sin depender de GPU dedicada.
- Procesamiento de documentos extensos: resumen, extraccion de entidades y preguntas sobre contratos o informes de hasta ~40k tokens en una sola peticion, aprovechando el contexto del preset.
- Asistente local de un solo usuario: dado que la concurrencia es 1, encaja en estaciones de trabajo individuales con un unico flujo de chat, no en servicios multiusuario.
- Generacion de codigo y explicaciones tecnicas: el checkpoint destilado de R1 mantiene buen rendimiento en tareas de codigo y matematicas; el limite de 4.096 tokens de salida obliga a trocear respuestas muy largas.
- Integracion via API OpenAI en herramientas existentes: clientes que ya hablan `/v1/chat/completions` pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo, util para prototipos y pruebas de integracion.
- Referencia para portar otros GGUF a Loom: el flujo `loom-fetch` + `loom-port` documentado sirve de plantilla para empaquetar otros checkpoints de la familia Llama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todos los gates de correccion aparecen sin ejecucion registrada. Tampoco se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint es Q4_K_M de un modelo de 70B, lo que en la practica implica decenas de GB de memoria; la tarjeta no publica la cifra exacta para este preset.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), unica plataforma mencionada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta pila; Loom depende de ROCm/hrx-system y del backend `amdgpu://`.
- Opciones de despliegue:
  - `lemonade pull loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom` (Lemonade; la tarjeta advierte de que la version publicada aun no puede servir estos programas).
  - `pipx install "hrx-loom[hf]==0.3.0"` + `loom-fetch` + `loom-serve --model=... '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
  - Compilacion manual de `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; no se han re-medido en Strix Halo.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom` | 70B | 40.960 tokens (preset) | `.loom` + `weights.loom` | MIT | Runtime Loom en borrador, solo AMD Strix Halo, concurrencia 1 |
| `Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF` | 70B | Segun runtime (llama.cpp) | GGUF (Q4_K_M y otras) | MIT | Checkpoint fuente; ejecutable en llama.cpp, Ollama y similares |
| DeepSeek-R1-Distill-Llama-70B (original) | 70B | 128k en la familia Llama 3.1 (no confirmado en esta ficha) | safetensors | MIT | Modelo de referencia de DeepSeek; requiere runtime estandar |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la unica comparacion documentada en la tarjeta es cualitativa (gates frente a llama.cpp, todos sin re-medir).

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con `loom-port` `c78994a957` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Sin evidencia de correccion: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `logits`, etc.) aparecen como "not yet re-measured"; no hay garantia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento en Strix Halo: no se conocen throughput ni latencia.
- Concurrencia limitada a 1 peticion: no apto para servicios multiusuario sin replicar instancias.
- Salida maxima de 4.096 tokens: puede truncar cadenas de razonamiento largas tipicas de los modelos R1.
- Tool calling no soportado ("not applicable") y decodificacion especulativa no soportada.
- Estado de razonamiento/thinking, vision, audio y muestreo sin determinar.
- Plataforma restringida: solo backend `amdgpu://` sobre ROCm/hrx-system; no hay soporte documentado para CUDA ni CPU.
- Riesgo de alucinacion y sesgos: no evaluados en esta ficha; son los heredados del checkpoint DeepSeek-R1-Distill-Llama-70B, sin datos especificos disponibles.
- Licencia MIT declarada en la tarjeta, pero conviene verificar las condiciones del checkpoint fuente y del modelo original DeepSeek antes de uso comercial.
- Repositorio sin descargas ni likes y con tamano de repo de 0.0 GB en el momento de la consulta: posible publicacion incompleta o recien creada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/Mungert-DeepSeek-R1-Distill-Llama-70B-loom
- Checkpoint fuente: https://huggingface.co/Mungert/DeepSeek-R1-Distill-Llama-70B-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
