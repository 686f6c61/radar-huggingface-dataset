# loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom

## Resumen

`loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por `loom-port` a partir del checkpoint GGUF `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF` (fichero `Qwen4-35B-A3B-Uncensored-Q4_K_M.gguf`). No es un modelo nuevo: es una reempaquetado del checkpoint original para el runtime Loom de ROCm/hrx-system, orientado a GPUs AMD, en concreto al Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo subyacente se identifica por nombre como Qwen4-35B-A3B, es decir, una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, en una variante "Uncensored" afinada para reducir rechazos. El paquete expone una API compatible con OpenAI (`/v1/chat/completions`), 40.960 tokens de contexto por peticion, 4.096 tokens maximos de salida y una concurrencia de una peticion.

Su relevancia es acotada y de nicho: permite ejecutar el GGUF en el stack Loom sobre hardware AMD sin pasar por llama.cpp. El autor advierte explicitamente de que se trata de un runtime en borrador: los programas se generaron contra una revision concreta de `loom-port` (`2f95d7bbcc`) y `hrx-system` (`4804a0259e`), y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del nombre Qwen4-35B-A3B; no detallada en la model card) |
| Parametros totales | ~35.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | ~3.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas Loom (`.loom`) |

## Arquitectura y entrenamiento

La model card del paquete Loom no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento; solo documenta el empaquetado. Por la nomenclatura `Qwen4-35B-A3B` se deduce una arquitectura Mixture-of-Experts con 35B parametros totales y 3B activos, pero no hay en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas concretas.

El elemento diferencial del paquete es el propio runtime: `loom-port` genera programas `.loom` y kernels especificos para el dispositivo a partir del GGUF, con un `model.json` que fija los ficheros fuente por sha256. El paquete declara soporte de decodificacion especulativa como "no aplicable" y no registra mediciones de rendimiento: todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured" en Strix Halo.

## Capacidades

- Generacion de texto y chat multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida (limite del preset `max_tokens`).
- Concurrencia de una sola peticion simultanea.
- Tool calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el autor menciona una puerta `agent_think_off` para el bucle de tool calling con thinking desactivado, pero sin resultados medidos.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada y salida de audio: no aplicable.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "not determined".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de modelos cuantizados en hardware AMD Strix Halo: el paquete permite lanzar el GGUF Q4_K_M sobre gfx1151 con `loom-serve` y comparar su comportamiento frente a llama.cpp en el mismo equipo, que es precisamente el proposito de las puertas de correccion declaradas.
- Prototipado de chat local con API OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, se puede apuntar cualquier cliente compatible con OpenAI para probar prompts de hasta 40.960 tokens sin adaptar el codigo.
- Integracion en Lemonade: el flujo documentado `lemonade pull loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom` esta pensado para servir el modelo desde Lemonade, una vez que la version de `hrx-loom` incluya la revision necesaria.
- Experimentacion con modelos "uncensored": la variante afinada reduce rechazos, lo que resulta util en tareas de generacion creativa o analisis de contenido sensible donde los modelos alineados por defecto declinan responder; debe usarse con supervision humana.
- Banco de pruebas de kernels y runtime: las puertas `kernel_tests`, `golden`, `compare` y `kl` permiten validar la fidelidad numerica de los kernels generados frente a una ejecucion f32 del mismo GGUF y frente a llama.cpp.
- Desarrollo de agentes con tool calling (condicional): el paquete incluye puertas `agent` y `agent_think_off` para validar bucles multi-turno de llamadas a herramientas, pero al no haber mediciones registradas no se puede garantizar su funcionamiento en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo "are not yet re-measured" y que todas las puertas de correccion figuran sin ejecucion registrada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con ~35B parametros en Q4_K_M cabe esperar del orden de 20-22 GB de pesos, mas overhead de contexto y pool; el paquete usa `--pool_backing=fixed`, que reserva el pool de memoria por adelantado.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documentan otras GPU.
- GPU consumer: el modelo esta orientado a un SoC con memoria unificada; no hay datos de ejecucion en RTX 4090 ni similares.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade. Para el runtime en borrador hay que compilar `loom-serve` desde el commit `2f95d7bbcc` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de llama.cpp, vLLM, Ollama o TGI: no documentadas para este paquete; el checkpoint GGUF origen si es compatible con llama.cpp, que se usa como referencia en las puertas de correccion.
- Latencia y throughput: no disponibles; no hay mediciones publicadas.
- Ajuste relevante: `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo); es el ajuste usado en las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom` | ~35B totales / ~3B activos | 40.960 | Loom (`.loom`) | MIT | Runtime en borrador, sin mediciones |
| `master-is-six/Qwen4-35B-A3B-Uncensored-GGUF` | ~35B totales / ~3B activos | no disponible | GGUF (Q4_K_M) | no disponible | Checkpoint origen, ejecutable con llama.cpp |
| Modelos Qwen4-35B-A3B sin fine-tune "uncensored" | ~35B totales / ~3B activos | no disponible | GGUF / safetensors | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No hay en la informacion disponible datos de benchmarks ni de otros modelos comparables mas alla del propio checkpoint origen.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra `loom-port` `2f95d7bbcc` y `hrx-system` `4804a0259e`; `hrx-loom` 0.3.0 y Lemonade publicados no pueden servirlos todavia. Es necesario compilar `loom-serve` desde ese commit.
- Sin evidencia de correccion: las once puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantia de que la salida coincida con llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: la model card marca estas capacidades como "not determined"; no deben asumirse en produccion.
- Concurrencia limitada a una peticion; no apto para servir trafico concurrente sin escalado horizontal.
- Sin soporte de imagen en Loom aunque el modelo upstream la tenga; sin audio.
- Variante "Uncensored": el afinado reduce los rechazos, lo que incrementa el riesgo de generar contenido inapropiado o danino; requiere filtros y supervision en cualquier despliegue publico.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; el modelo subyacente es un MoE de ~3B activos, con la capacidad efectiva que eso implica.
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingue.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint origen figura como "no disponible"; conviene verificar la del modelo base antes de uso comercial.
- Sesgos conocidos: no disponibles.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/master-is-six-Qwen4-35B-A3B-Uncensored-loom
- Checkpoint origen: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
