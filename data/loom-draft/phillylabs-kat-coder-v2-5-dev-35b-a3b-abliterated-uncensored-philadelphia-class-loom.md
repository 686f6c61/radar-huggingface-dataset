# loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom

## Resumen

PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom es un paquete de despliegue para el runtime AMD Loom (ecosistema `hrx-system`/`hrx-loom`) que empaqueta el checkpoint GGUF cuantizado en Q4_K_M del modelo PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port`, que traduce el GGUF a programas `.loom` ejecutables sobre GPUs AMD (en concreto, orientado a Strix Halo / gfx1151).

El modelo subyacente es un modelo de código de tipo MoE con 35B de parámetros totales y 3B activos (según la nomenclatura 35B-A3B), afinado y "abliterado"/"uncensored" por PhillyLabs a partir de KAT-Coder-V2.5-Dev de Kwaipilot. El paquete Loom no modifica los pesos: solo aporta los programas generados, el tokenizador, la configuración y una tarjeta `model.json` con mediciones y evidencias de corrección.

Su relevancia es de nicho: permite servir el modelo en GPUs AMD mediante Loom y una API compatible con OpenAI (`/v1/chat/completions`), con 40.960 tokens de contexto por petición y 1 petición concurrente. El repositorio tiene 0 descargas, 0 likes y 0,0 GB de tamaño declarado, y el propio autor advierte de que es un runtime en borrador (draft) no servible con versiones publicadas de `hrx-loom`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura 35B-A3B); detalles internos no disponibles |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | 3B (según nombre del modelo) |
| Longitud de contexto | 40.960 tokens por petición (límite del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Modelo base | PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS |
| Runtime | Loom (`hrx-loom` 0.3.0 en borrador, commit `40c6eb6cf9`) |
| Plataforma objetivo | AMD Strix Halo (gfx1151) |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura interna del modelo base más allá de la nomenclatura 35B-A3B, que indica una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. El sufijo "ABLITERATED-UNCENSORED" indica que el modelo base fue sometido a una técnica de abliteración (eliminación de direcciones de rechazo en los pesos) por parte de PhillyLabs, pero no se aportan detalles técnicos del procedimiento.

La innovación del paquete es de despliegue, no de modelado: `loom-port` genera programas `.loom` y kernels a partir del GGUF sin intervención de un LLM en el bucle, y `loom-serve` expone una API compatible con OpenAI. El autor advierte que los programas provienen de un commit en borrador (`40c6eb6cf9`) construido contra `ROCm/hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos, por lo que hay que compilar `loom-serve` desde ese mismo commit con Bazel.

## Capacidades

- Generación de texto y código (el modelo base es un modelo de código, KAT-Coder-V2.5-Dev).
- API compatible con OpenAI: endpoint `/v1/chat/completions`.
- Contexto de 40.960 tokens por petición.
- Salida máxima de 4.096 tokens (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tabla de características del paquete.
- Razonamiento / modo thinking: estado "no determinado".
- Reasoning effort: no aplicable.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la tiene, según la tarjeta).
- Entrada/salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): estado "no determinado".
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistencia de código en local sobre hardware AMD: servir el modelo con `loom-serve` en una GPU Strix Halo (gfx1151) para autocompletado y generación de código en un entorno de desarrollo sin depender de la nube, aprovechando los 40.960 tokens de contexto.
- Integración con clientes compatibles con OpenAI: al exponer `/v1/chat/completions`, se puede conectar a herramientas que ya hablan el protocolo OpenAI (por ejemplo, clientes de chat o SDKs) cambiando únicamente la URL base a `http://127.0.0.1:8080`.
- Prototipado de pipelines de agentes: el paquete permite experimentar con bucles de tool calling de varios turnos mediante la puerta de corrección `agent`, aunque el soporte de tool calling está marcado como "no determinado" y las puertas aún no se han re-medido.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`, `consistency`, `spec`, `agent`) diseñadas para comparar la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, lo que lo hace útil para validar el runtime.
- Despliegue en entornos con restricciones de memoria: la cuantización Q4_K_M reduce el peso del modelo de 35B y el preset fija `--pool_backing=fixed` para comprometer la memoria por adelantado, algo útil en máquinas con memoria unificada como Strix Halo.
- Investigación sobre modelos abliterados: el checkpoint base "UNCENSORED" permite estudiar el comportamiento de modelos con direcciones de rechazo eliminadas, siempre que se asuman los riesgos de contenido sin filtrar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavía", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo MoE de 35B en Q4_K_M suele requerir del orden de 20 GB de memoria, pero este dato no está confirmado en la tarjeta.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), única plataforma mencionada en la tarjeta.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a `amdgpu://` y a Strix Halo.
- Opciones de despliegue:
  - `loom-serve` compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`).
  - Lemonade (`lemonade pull loom-draft/...`), aunque el autor advierte que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servir estos programas.
  - `loom-fetch` para descargar el paquete: `loom-fetch huggingface:loom-draft/...:chat --output=KAT-Coder-V2.5-Dev`.
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han re-medido.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` compromete el pool de memoria por adelantado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de un commit no publicado de `loom-port` y no funcionan con `hrx-loom` 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencias de corrección: todas las puertas de corrección figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Tool calling y razonamiento: marcados como "no determinado"; no se debe asumir su funcionamiento en producción.
- Entrada de imagen no soportada por Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea.
- Contexto limitado a 40.960 tokens por petición y salida máxima de 4.096 tokens.
- Modelo "uncensored"/abliterado: la eliminación de direcciones de rechazo implica un mayor riesgo de generar contenido inapropiado o dañino; requiere filtros y supervisión adicionales en producción.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, pero el modelo base y el paquete no documentan restricciones adicionales; conviene revisar la licencia del checkpoint original de PhillyLabs/Kwaipilot.
- Repositorio con 0 descargas y 0 likes, tamaño declarado 0,0 GB: disponibilidad y mantenimiento no garantizados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/PhillyLabs-KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS-loom
- Modelo base: https://huggingface.co/PhillyLabs/KAT-Coder-V2.5-Dev-35B-A3B-ABLITERATED-UNCENSORED-PHILADELPHIA-CLASS
- Repositorio `hrx-system` (ROCm): https://github.com/ROCm/hrx-system
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
