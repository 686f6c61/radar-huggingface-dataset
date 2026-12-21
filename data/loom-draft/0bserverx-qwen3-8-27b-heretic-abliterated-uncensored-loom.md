# loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y un `model.json`) generado automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF `0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (variante `RVN-Q4_K_M.gguf`). No es un modelo nuevo entrenado desde cero: es una adaptación de empaquetado para el runtime Loom sobre GPUs AMD (ROCm/hrx-system), orientada específicamente a Strix Halo.

El interés del paquete es de infraestructura más que de modelado: permite servir un Qwen de 27B cuantizado en Q4_K_M sobre hardware AMD integrado (Strix Halo, límite de 85 W) con una API compatible con OpenAI, y publica mediciones comparativas frente a llama.cpp ROCm. El paquete se publica como borrador (`Draft runtime`) y requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo.

El modelo base es una variante "abliterated" y "uncensored" de la familia Qwen3.8 de 27B, es decir, con las capas de rechazo eliminadas o reducidas mediante edición de pesos. La información disponible no documenta el proceso de abliteración, los datos de entrenamiento ni los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del checkpoint; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); contexto del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia a la familia Qwen3.8 con 27.000 millones de parámetros. El paquete Loom no modifica los pesos: según la model card, se genera a partir del GGUF "unmodified" mediante `loom-port` (el generador únicamente, sin LLM en el bucle), que produce kernels y programas `.loom` para el runtime ROCm/hrx-system.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El sufijo "Heretic-Abliterated-Uncensored" indica que el checkpoint deriva de un proceso de edición de pesos orientado a eliminar el comportamiento de rechazo, pero no se aportan detalles técnicos del método, del número de capas intervenidas ni de las métricas de degradación asociadas.

En el plano de la infraestructura, el paquete introduce dos ajustes de ejecución relevantes: `completion_spin_ns=4294967295`, que activa espera activa (busy-wait) en las finalizaciones de GPU consumiendo CPU, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de usar un respaldo elástico. La decodificación especulativa no está soportada (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto).

## Capacidades

- Generación de texto y conversación multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Límite de 4.096 tokens de salida (`max_tokens` del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada o salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin drafter ni cabeza MTP).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local sobre Strix Halo: el paquete está calibrado para servir un modelo de 27B en Q4_K_M en un APU AMD con límite de 85 W, con 13,5 tok/s de decodificación en contexto corto, lo que permite uso interactivo en un equipo de escritorio o nodo de desarrollo sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill de 500,5 tok/s en documentos de 1k y 432,4 tok/s en 16k, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes o código de hasta decenas de miles de tokens.
- Evaluación comparativa de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm b1412 sobre el mismo GGUF, por lo que sirve como banco de pruebas reproducible para medir el rendimiento de Loom en Strix Halo.
- Desarrollo de pipelines de inferencia con API OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, aunque con concurrencia limitada a una petición.
- Experimentación con modelos sin filtros de rechazo: al tratarse de una variante abliterated, puede emplearse en investigación sobre comportamiento de modelos, evaluación de sesgos o generación de contenido que los modelos alineados rechazan, siempre bajo licencia MIT y con las advertencias de seguridad correspondientes.
- Prototipado de agentes y automatización de tareas de texto: el modelo puede usarse como motor de generación en scripts y flujos de trabajo locales, aunque el soporte de tool calling no está confirmado y la concurrencia es de una sola petición.
- Generación de código en entornos de desarrollo local: el modelo base pertenece a la familia Qwen, con buen rendimiento habitual en código, y el empaquetado Loom permite ejecutarlo en hardware AMD sin CUDA; no obstante, no hay benchmarks publicados que lo confirmen para esta variante concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente incluye mediciones de throughput del runtime Loom frente a llama.cpp ROCm b1412, sobre AMD Strix Halo (DevLab Dispatch runner X2-LA03-S03-D03) a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,5 | +2 % |
| Decode tok/s, contexto 2k | 13,2 | +1 % |
| Decode tok/s, contexto 32k | 11,0 | -4 % |
| Prefill tok/s, documento 1k | 500,5 | +44 % |
| Prefill tok/s, documento 2k | 520,8 | +46 % |
| Prefill tok/s, documento 8k | 513,6 | +43 % |
| Prefill tok/s, documento 16k | 432,4 | +24 % |
| Prefill tok/s, documento 32k | 304,4 | -5 % |
| Decode agregado, 4 streams | no medido | no medido |
| Tokens aceptados en decodificacion especulativa | no aplicable | no aplicable |

Metodología: mediana de 3 sesiones, cada una mediana de sus muestras (4 muestras para decode_2k, 1 para el resto); Loom con espera activa y preset por defecto, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; un margen dentro de ±3 % se considera empate. Medido el 2026-12-19 con `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). El roofline no se calculó.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, más overhead de contexto; el paquete está orientado a Strix Halo, APU con memoria unificada, y usa `--pool_backing=fixed` para reservar el pool de memoria del preset.
- GPU objetivo: AMD Strix Halo (memoria unificada), con el runtime ROCm/hrx-system; las mediciones se hicieron en runners AMD DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no se documenta soporte para NVIDIA ni para GPUs AMD discretas; el paquete es específico del backend `amdgpu://` de Loom.
- Opciones de despliegue: `loom-serve` (con `hrx-loom` 0.3.0 o, obligatoriamente, compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull`) para la descarga, y `loom-fetch` para obtener el paquete. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 13,5 tok/s de decodificación en contexto corto y 500,5 tok/s de prefill en documentos de 1k, medidos en Strix Halo a 85 W; el throughput cae a 11,0 tok/s en decodificación con 32k de contexto y a 304,4 tok/s de prefill con 32k.
- Estado de madurez: runtime en borrador; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom (este paquete) | 27B | 40.960 tokens (preset Loom) | 13,5 tok/s decode, 500,5 tok/s prefill en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom en HF; runtime en borrador |
| 0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (modelo base) | 27B | no disponible | no disponible | MIT (segun el paquete derivado) | GGUF en HF |
| llama.cpp ROCm b1412 con el mismo GGUF | 27B | 65.536 tokens (`-c 65536`) | Decode entre 1 % y 4 % inferior o superior segun fila; prefill entre 5 % y 46 % inferior | MIT | Runtime estable y ampliamente usado |
| Modelos Qwen3 de 27B-32B sin abliterar | ~27-32B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 / MIT segun variante | Amplia disponibilidad en HF |

La comparación relevante es de runtime, no de modelo: el paquete Loom y llama.cpp ejecutan exactamente los mismos pesos. Loom gana en prefill (hasta +46 % en documentos de 2k) y empata en decodificación en contexto corto, pero pierde ligeramente en contexto de 32k y carece de decodificación especulativa.

## Limitaciones y advertencias

- Runtime en borrador: el paquete requiere compilar `loom-serve` desde un commit concreto de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no lo sirven.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp.
- Modelo abliterated: la eliminación de capas de rechazo puede degradar la calidad en tareas de razonamiento y aumentar la probabilidad de generar contenido dañino o inexacto; no se publican métricas de degradación.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación para esta variante.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens, lo que restringe su uso en producción con múltiples usuarios.
- Sin soporte de imagen en Loom aunque el modelo upstream sí la tiene; tool calling y modo thinking no determinados.
- Idiomas soportados no documentados.
- Licencia MIT: permisiva para uso comercial, pero el modelo base y el proceso de abliteración no documentan restricciones adicionales; conviene revisar la licencia del checkpoint original.
- Hardware restringido: orientado a AMD Strix Halo con ROCm/hrx-system; no hay soporte documentado para NVIDIA ni para GPUs AMD discretas.
- El paquete ocupa 0,0 GB en el repositorio de Hugging Face, lo que sugiere que los pesos se descargan desde el modelo base o mediante `loom-fetch`; no es un repositorio autocontenido.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/0bserverx-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/0bserverx/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch run 50515331811): https://github.com/loom-fun/loom-port/actions/runs/50515331811
