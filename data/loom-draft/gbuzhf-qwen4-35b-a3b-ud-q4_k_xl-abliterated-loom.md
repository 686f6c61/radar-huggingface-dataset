# loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom

## Resumen

`loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom` es un paquete de ejecución para la plataforma Loom (ecosistema de ROCm/hrx-system) generado a partir del checkpoint GGUF `gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF`. No es un modelo nuevo: es un artefacto de portabilidad que traduce el GGUF original a programas Loom (`.loom`) y una tarjeta `model.json`, con el objetivo de servir el modelo en hardware AMD, en concreto en la APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente es un Qwen4 de 35B de parámetros totales con arquitectura MoE de 3B parámetros activos (según la nomenclatura A3B del identificador), en cuantización UD-Q4_K_XL y con un ajuste "abliterated" que elimina la dirección de rechazo del modelo base. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), una ventana de contexto de 40.960 tokens por petición y un límite de salida de 4.096 tokens.

Su relevancia es operativa más que algorítmica: demuestra el estado embrionario del soporte de GGUF en Loom sobre GPUs AMD integradas, con un runtime en fase de borrador (construido contra una revisión concreta de `hrx-system`) y sin mediciones de rendimiento ni de corrección publicadas todavía para este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura A3B del modelo base); detalles internos no disponibles |
| Parametros totales | 35B (según identificador del modelo base) |
| Parametros activos | 3B (según identificador A3B) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit, según el checkpoint de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) y programas Loom (`.loom`, `weights.loom`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, según la convención de nombres del checkpoint original `Qwen4-35B-A3B`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o similares. El checkpoint intermedio lleva el sufijo "abliterated", lo que indica una modificación posterior al entrenamiento orientada a suprimir la dirección de rechazo en el espacio de activaciones; no se detalla el método exacto ni el conjunto de datos usado para esa intervención.

El elemento diferencial de este repositorio no es el modelo, sino la capa de ejecución. `loom-port` (commit `85a695125d`) genera programas `.loom` a partir del GGUF sin intervención de un LLM en el bucle, y `loom-serve` los ejecuta sobre ROCm/hrx-system (commit `cffb8e5e85`). El paquete incluye `model.json` con hashes sha256 de los ficheros de origen, `tokenizer.json`, `llm_config.json` e `info.json` con las mediciones y evidencias de las puertas de corrección. La decodificación especulativa no aplica en este paquete.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, suficiente para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: estado "no determinado" en la tarjeta del paquete; existe una puerta de corrección (`agent`, `agent_think_off`) para bucles multi-turno con llamadas a herramientas, pero sin medición registrada.
- Razonamiento / modo thinking: estado "no determinado"; hay puertas `reasoning` y `reasoning effort` sin evaluar.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene. La puerta `vision` existe pero no se ha medido.
- Entrada/salida de audio: no determinado.
- Multilingüismo: no disponible; la tarjeta no declara idiomas.
- Concurrencia: 1 petición simultánea.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado, con puerta `sampling` sin medir.

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete está pensado para ejecutar un MoE de 35B en cuantización Q4 sobre una Ryzen AI Max+ 395 con memoria unificada, usando `loom-serve` o Lemonade como servidor. Es el escenario principal y el único validado por el autor.
- Asistente conversacional de contexto largo: con 40.960 tokens de ventana se pueden mantener conversaciones de decenas de turnos o analizar documentos extensos sin truncar, siempre que la salida quepa en 4.096 tokens.
- Sustitución de llama.cpp en entornos AMD: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`) diseñadas para comparar token a token contra llama.cpp sobre el mismo GGUF, lo que permite evaluar si Loom es una alternativa viable en producción sobre ROCm.
- Prototipado de agentes con herramientas: aunque el tool calling está sin determinar, la existencia de puertas `agent` y `agent_think_off` indica que el runtime aspira a soportar bucles multi-turno con renderizado exacto de prompts y reutilización de historial. Uso recomendado solo tras medir esas puertas.
- Evaluación de cuantizaciones dinámicas UD-Q4_K_XL: al ser un GGUF de Unsloth Dynamic, sirve para comparar calidad y velocidad frente a cuantizaciones estándar Q4_K_M en el mismo hardware.
- Integración en Lemonade: el flujo `lemonade pull loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom` permite desplegar el modelo como servicio local con una sola orden, útil para entornos de desarrollo sin GPU dedicada NVIDIA.
- Investigación sobre "abliteration": el checkpoint base permite estudiar el efecto de la supresión de la dirección de rechazo en un MoE de 35B, comparando respuestas con el Qwen4 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta del paquete indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" para este paquete, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible en la información proporcionada. Con 35B parámetros en Q4_K_XL, la estimación habitual ronda los 20-22 GB de pesos, pero el paquete no publica cifra medida.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada. Es el único hardware mencionado.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que depende de ROCm/hrx-system y del backend `amdgpu://`.
- Despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade como servidor de nivel superior. La versión publicada hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía; hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con Bazel.
- Opciones de aceleración: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecimiento elástico.
- Latencia y throughput: no disponibles; no se han medido para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware | Estado |
|---|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B abliterated, Loom) | 35B totales / 3B activos | 40.960 | GGUF + `.loom` | MIT | AMD Strix Halo | Borrador, sin mediciones |
| `gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF` | 35B / 3B activos | no disponible | GGUF | MIT (heredada) | Multiplataforma (llama.cpp) | Checkpoint de origen |
| `unsloth/Qwen4-35B-A3B-GGUF` | 35B / 3B activos | no disponible | GGUF | no disponible | Multiplataforma | Referencia citada en la tarjeta |
| Qwen4-35B-A3B original | 35B / 3B activos | no disponible | safetensors/GGUF | no disponible | Multiplataforma | Modelo base upstream |

La comparativa se limita a variantes del mismo modelo: este paquete es un envoltorio de ejecución, no un modelo distinto. Frente al GGUF de origen, añade el runtime Loom y la API OpenAI, pero pierde la entrada de imagen y no tiene mediciones de rendimiento. Frente a llama.cpp, la tarjeta incluye puertas de corrección diseñadas para verificar equivalencia numérica, pero ninguna está medida todavía.

## Limitaciones y advertencias

- Runtime en fase de borrador: los programas se generaron contra una revisión concreta de `hrx-system` (`cffb8e5e85`) y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; requieren compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin mediciones: ninguna puerta de corrección ni de rendimiento está medida para este paquete. No hay evidencia de que la salida coincida con llama.cpp.
- Tool calling, razonamiento, muestreo y audio: estado "no determinado". No se debe asumir que funcionen en producción.
- Sin soporte de imagen: Loom no soporta entrada de imagen, aunque el modelo upstream sí.
- Concurrencia limitada a 1 petición simultánea, lo que descarta despliegues con múltiples usuarios concurrentes.
- Salida máxima de 4.096 tokens por respuesta, insuficiente para tareas de generación larga.
- Modelo "abliterated": la supresión de la dirección de rechazo puede aumentar la probabilidad de respuestas inapropiadas o dañinas; requiere filtros y políticas de uso adicionales en producción.
- Sesgos y alucinaciones: no hay información publicada sobre sesgos del modelo base ni sobre tasas de alucinación.
- Idiomas: no disponibles; no se puede garantizar calidad multilingüe.
- Licencia MIT declarada en el paquete, heredada del checkpoint; conviene verificar las condiciones del modelo Qwen4 upstream antes de uso comercial.
- Dependencia de hardware: solo AMD Strix Halo (gfx1151); no hay soporte documentado para NVIDIA ni para otras GPUs AMD.
- Cero descargas y cero likes en el momento de la ficha: paquete sin validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/gbuzhf-Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/gbuzhf/Qwen4-35B-A3B-UD-Q4_K_XL-abliterated-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
