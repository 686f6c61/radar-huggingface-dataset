# loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom

## Resumen

`loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated.Q4_K_M.gguf` publicado por mradermacher, que a su vez deriva de la familia Qwen3-Coder-30B-A3B-Instruct de Alibaba (variante abliterated de Huihui). No es un modelo nuevo: es un artefacto de despliegue que traduce los pesos GGUF originales a un runtime propio orientado a GPUs AMD (gfx1151, "Strix Halo", Ryzen AI Max+ 395).

El objetivo del paquete es servir el modelo con `loom-serve` (y potencialmente Lemonade) mediante una API compatible con OpenAI, exponiendo una ventana de contexto de 40.960 tokens por petición y un máximo de 4.096 tokens de salida. Por la nomenclatura del checkpoint base, se trata de un modelo de arquitectura Mixture-of-Experts con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos (30B-A3B), especializado en generación de código y con la variante "abliterated" que elimina los mecanismos de rechazo del modelo original.

Es relevante ahora porque ejemplifica una tendencia incipiente: empaquetar checkpoints GGUF de terceros en runtimes alternativos optimizados para hardware AMD consumer (APUs Strix Halo), ofreciendo una vía de ejecución local que no depende de CUDA ni de llama.cpp. No obstante, el propio autor lo etiqueta como "draft runtime": la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y las mediciones de rendimiento y las puertas de corrección están pendientes de re-medición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3-Coder-30B-A3B-Instruct; inferida por la nomenclatura del checkpoint base) |
| Parametros totales | 30.000 millones (según nomenclatura 30B-A3B del checkpoint base) |
| Parametros activos | ~3.000 millones (según nomenclatura 30B-A3B; no confirmado en la información disponible) |
| Longitud de contexto | 40.960 tokens por petición (límite de la preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom usa pesos propios `weights.loom` derivados de esa cuantización |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y programa Loom propietario (`program/*.loom`, `weights.loom`, `llm_config.json`, `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3-Coder-30B-A3B-Instruct, una arquitectura Mixture-of-Experts de 30.000 millones de parámetros totales con unos 3.000 millones activos por token, diseñada por Alibaba para tareas de generación de código. Sobre esa base, el usuario Huihui-ai publicó una variante "abliterated", que aplica técnicas de abliteración para suprimir direcciones de representación asociadas al rechazo, y mradermacher la cuantizó a GGUF en formato Q4_K_M. El paquete Loom de `loom-draft` no modifica los pesos: los recompila a su propio formato de programas y pesos para ejecutarse sobre el runtime `hrx-system`/`loom-serve`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas del paquete Loom más allá de la compilación de kernels y la configuración de runtime (por ejemplo, `completion_spin_ns=4294967295` para espera activa de completados en GPU y `--pool_backing=fixed` para reservar el pool de memoria por adelantado). La tarjeta del paquete indica explícitamente que la decodificación especulativa, el modo de razonamiento y la entrada de imagen o audio no son aplicables a este paquete.

## Capacidades

- Generación de texto y, por la naturaleza del checkpoint base (Qwen3-Coder), generación de código y asistencia de programación.
- Razonamiento y matemáticas: no disponible (la tarjeta del paquete marca "reasoning / thinking" como no aplicable).
- Tool calling / function calling: no determinado en la tarjeta del paquete (estado "?").
- Agentes y razonamiento multi-paso: no determinado; las puertas `agent` y `agent_think_off` están pendientes de re-medición.
- Capacidades multilingües: no disponible.
- Capacidades especiales: sin visión, sin audio, sin decodificación especulativa y sin modo de razonamiento según la matriz de características del paquete.
- Servicio vía API compatible con OpenAI (`/v1/chat/completions`), con 1 petición concurrente y máximo de 4.096 tokens de salida.
- Muestreo (temperature, top_k, seed): no determinado en la tarjeta del paquete.

## Casos de uso

- Asistencia de programación local en equipos con APU AMD Strix Halo: el modelo puede servir peticiones de chat con hasta 40.960 tokens de contexto a través de `loom-serve`, lo que permite pegar fragmentos de código largos y mantener conversaciones multi-turno sin salir del equipo.
- Autocompletado y revisión de código en entornos de desarrollo sin conexión: al ejecutarse sobre hardware local con pesos Q4_K_M, encaja en escenarios con requisitos de privacidad o sin acceso a la nube.
- Generación de código en pipelines de integración continua: la API OpenAI-compatible permite integrar el endpoint en scripts de revisión o generación de pruebas, siempre que se valide previamente la puerta `agent` de tool calling, hoy no determinada.
- Experimentación con runtimes alternativos a llama.cpp sobre ROCm: el paquete incluye `REPORT.md`, `info.json` y puertas de corrección (`golden`, `compare`, `kl`, `sampling`, etc.) que lo convierten en un banco de pruebas para comparar la fidelidad numérica de Loom frente a llama.cpp.
- Evaluación de modelos "abliterated" en investigación: el checkpoint base suprime los mecanismos de rechazo, lo que puede interesar en estudios sobre alineación y seguridad de modelos de código, con las cautelas correspondientes.
- Despliegue en entornos con Lemonade: el flujo `lemonade pull loom-draft/...` permite incorporar el paquete a un servidor local de modelos, aunque la tarjeta advierte de que la versión publicada de Lemonade todavía no puede servirlo.
- Prototipado de agentes de código en un único equipo: con 1 petición concurrente y 4.096 tokens de salida, es adecuado para demos y pruebas de concepto, no para cargas de producción concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) no se han vuelto a medir, y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (30B en Q4_K_M, típicamente en torno a 18-20 GB de pesos) se requiere una GPU con al menos ~20-24 GB de memoria unificada o dedicada, aunque la cifra exacta no está publicada en la información proporcionada.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que es el objetivo declarado del paquete. No se mencionan A100, H100 ni RTX 4090 en la documentación.
- Cabe en GPU consumer: sí, en APUs AMD Strix Halo con memoria unificada; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull ...`). La tarjeta advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete y hay que compilar `loom-serve` desde un commit concreto de `loom-port`.
- Latencia y throughput estimados: no disponible; las mediciones en Strix Halo están pendientes de re-medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom | 30B totales / ~3B activos (MoE) | 40.960 tokens (preset Loom) | MIT | Paquete Loom en HF; runtime draft | Objetivo AMD Strix Halo; puertas de corrección pendientes |
| mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF | 30B totales / ~3B activos (MoE) | no disponible | MIT (según el paquete derivado) | GGUF en HF | Checkpoint de origen; ejecutable con llama.cpp |
| Qwen3-Coder-30B-A3B-Instruct (Alibaba) | 30B totales / ~3B activos (MoE) | no disponible en la información proporcionada | no disponible en la información proporcionada | Modelo original de la familia Qwen3-Coder | Base del fine-tune abliterated |
| Alternativas de código de tamaño similar (p. ej. DeepSeek-Coder, Codestral) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- Runtime en estado draft: el paquete se generó con una revisión concreta de `loom-port` y no es servible con hrx-loom 0.3.0 ni con Lemonade publicados; requiere compilar `loom-serve` desde el commit indicado.
- Puertas de corrección sin evidencia: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `sampling`, `agent`, etc.) figuran como no re-medidas, por lo que no hay garantía publicada de fidelidad numérica frente a llama.cpp.
- Tool calling no determinado: la matriz de características marca el soporte de tool calling como "?", lo que impide asumir su funcionamiento en producción.
- Variante abliterated: el checkpoint base suprime los mecanismos de rechazo, lo que puede aumentar la probabilidad de respuestas inapropiadas o de contenido sensible; debe evaluarse antes de cualquier uso público.
- Riesgo de alucinación: no hay datos específicos publicados; es un riesgo general de los modelos de código y debe mitigarse con verificación de salidas.
- Concurrencia limitada a 1 petición simultánea y máximo de 4.096 tokens de salida, lo que restringe su uso en cargas de producción concurrentes.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano.
- Licencia MIT declarada en el paquete, pero la información sobre la licencia del modelo original Qwen3-Coder no está disponible en la documentación proporcionada; conviene verificarla antes de uso comercial.
- Tamaño del repositorio de 0.0 GB y 0 descargas/0 likes en el momento de la consulta: el paquete es muy reciente y no tiene validación comunitaria.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
