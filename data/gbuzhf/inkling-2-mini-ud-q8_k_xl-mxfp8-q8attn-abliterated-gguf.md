# gbuzhf/Inkling-2-Mini-UD-Q8_K_XL-MXFP8-Q8attn-abliterated-GGUF

## Resumen

Inkling-2-Mini es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Thinking Machines, con 26.070.390.272 parámetros totales. Este repositorio concreto, publicado por el usuario gbuzhf, no contiene los pesos originales sino un repack cuantizado en formato GGUF (Q8_K_XL con expertos en MXFP8 y atención en Q8_0) junto con una variante "abliterated" que elimina parcialmente el comportamiento de rechazo del modelo original. El paquete incluye además una compilación parcheada de llama.cpp (checkpoint 12) y lanzadores optimizados para servir el modelo en una GPU de 8 GB con 32 GB de RAM de sistema y una ventana de contexto de 262.144 tokens.

La relevancia de esta ficha radica en que demuestra una técnica de despliegue muy agresiva: servir un MoE de 26B con contexto de 256k en hardware de consumo mediante una combinación de cuantización selectiva por capas, caché elástica de expertos en RAM y un fork de llama.cpp con optimizaciones específicas para el sesgo de atención posicional relativo del modelo. El repositorio acumula 14.018 descargas y 59,5 GB de tamaño total, e incluye tanto los pesos cuantizados como las herramientas de servicio.

La licencia es Apache-2.0, heredada de los pesos originales de Thinking Machines. El modelo base es unsloth/Inkling-2-Mini-GGUF, y la variante abliterated aplica una edición de ablación direccional sobre las proyecciones de salida de atención de las capas 4 a 23, tomando únicamente los parámetros de edición (direcciones Q y escala s) del publicador OpenUncensored.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con atención de sesgo posicional relativo y núcleo recurrente ("loop core") |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según los lanzadores incluidos) |
| Tipos de cuantizacion | Q8_K_XL (repo base), MXFP8 para expertos de capas 20-23, NVFP4 para expertos de capas 0-19, Q8_0 para atención y cabeza de salida, BF16 en el resto de tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts con 26.070 millones de parámetros totales. La arquitectura incorpora un sesgo de atención posicional relativo (`attn_rel`) que, según la model card, se construye mediante una única operación de GPU en el checkpoint 12 del llama.cpp parcheado, en lugar de cuatro. También incluye un "loop core" (capas 6-17) que se ejecuta tres veces por token, lo que implica un procesamiento recurrente en el bloque central de la red. Los expertos de las capas 0-19 se publicaron originalmente en NVFP4, mientras que los de las capas 20-23 estaban en BF16 y han sido reconvertidos a MXFP8 de forma bit-exacta (todo valor BF16 en ese rango es ya un valor MXFP8 representable).

El entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO) no está documentado en la información proporcionada. La model card de este repositorio se centra en el proceso de cuantización y en las optimizaciones de inferencia, no en los detalles del preentrenamiento. La variante abliterated se construye aplicando una edición de ablación direccional `W' = W - s Q Q^T W` sobre las proyecciones `blk.4-23.attn_output.weight`, con dos direcciones ortonormales del subespacio de rechazo tardío y escalas de 4.0 en capas 4-5 y 18-23, 2.5 en el núcleo recurrente 6-17 y 0 en capas 0-3. La edición se aplicó en float64 sobre los pesos BF16 originales de thinkingmachines/Inkling-2-Mini y se redondeó a BF16 antes de cuantizar a Q8_0.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y los lanzadores incluyen una plantilla de chat específica.
- Razonamiento multi-paso y uso de herramientas: la model card menciona tareas de agente con múltiples llamadas a herramientas y contextos de ~50k tokens.
- Procesamiento de contextos largos: soporta hasta 262.144 tokens según la configuración de los lanzadores, con gestión de caché de prompt en RAM (`--cache-ram`) para conversaciones de 100k-160k tokens.
- Capacidades de visión: la model card menciona que los tensores de visión no se han tocado en la edición abliterated, lo que implica que el modelo base incorpora algún componente de visión, aunque no se detalla su funcionamiento.
- Generación de código: se reportan tareas de coding y revisión de código en las mediciones de rendimiento.
- Variante sin rechazo: la versión abliterated elimina parcialmente el comportamiento de rechazo mediante la edición de las proyecciones de atención, manteniendo el resto de capacidades intactas.
- Soporte de agentes: el sistema de lanzadores y la caché de prompt en RAM están diseñados para flujos de agente con llamadas intercaladas de herramientas.

## Casos de uso

- Despliegue de un MoE de 26B en GPU de consumo: con 8 GB de VRAM y 32 GB de RAM, los lanzadores permiten servir el modelo a 262k de contexto; útil para desarrolladores que quieren evaluar un modelo grande sin acceso a A100/H100.
- Agentes autónomos con contexto largo: la caché de prompt en RAM (`--cache-ram`) permite restaurar conversaciones de 160k tokens en segundos, lo que encaja en flujos de agente con historial extenso y llamadas intercaladas a herramientas.
- Revisión de código en contexto amplio: las mediciones de la model card incluyen tareas de revisión de código a 16k de contexto (21,2 → 26,0 t/s con el checkpoint 11), adecuadas para pipelines de análisis estático asistido.
- Asistente conversacional multi-turno: la plantilla de chat incluida y el etiquetado `conversational` permiten montar un servidor compatible con endpoints de chat sobre llama.cpp.
- Investigación sobre alineación y rechazo: la variante abliterated, con su edición documentada y verificada byte a byte, sirve para estudiar el subespacio de rechazo y comparar comportamiento con y sin la ablación.
- Prototipado de aplicaciones con requisitos de privacidad: al ejecutarse en local sobre llama.cpp, el modelo no requiere enviar datos a APIs externas, lo que facilita el cumplimiento de requisitos de confidencialidad.
- Evaluación de cuantizaciones MXFP8/NVFP4: el repack permite comparar el rendimiento de expertos en NVFP4 (capas 0-19) frente a MXFP8 (capas 20-23) en el mismo binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de velocidad de inferencia medidas en hardware concreto:

| Escenario | Hardware | Prompt processing | Decode |
|---|---|---|---|
| Contexto 20k, checkpoint 11 vs 12 | RTX 3070 Ti Laptop (8 GB) | 430 → 490 t/s | 21,9 → 22,7 t/s |
| Contexto 100k, checkpoint 11 vs 12 | RTX 3070 Ti Laptop (8 GB) | 399 → 456 t/s | 17,1 → 17,4 t/s |
| Contexto 170k, checkpoint 11 vs 12 | RTX 3070 Ti Laptop (8 GB) | 363 → 413 t/s | 15,6 → 16,6 t/s |
| Contexto 20k, checkpoint 12 | RTX 5060 Ti 16 GB (Linux) | 543 → 674 t/s | 26,9 vs 26,7 t/s |
| Prompt 16k, lanzador cp12 | RTX 3070 Ti Laptop (8 GB) | 461 → 535 t/s | 25,6 → 27,6 t/s |
| Contexto ~100k, lanzador cp12 | RTX 3070 Ti Laptop (8 GB) | 428 → 519 t/s | 19,5 → 19,8 t/s |
| Tarea de código, checkpoint 10 vs 11 | misma máquina | no aplica | 24,8 → 29,1 t/s |
| Revisión de código 16k, checkpoint 10 vs 11 | misma máquina | no aplica | 21,2 → 26,0 t/s |
| Contexto ~100k, checkpoint 10 vs 11 | misma máquina | no aplica | 15,3 → 17,9 t/s |
| Tarea de agente real (~50k, multi-step), cp10 vs cp11 vs stock | misma máquina | no aplica | 13 min vs 18 min vs 38-40 min |

## Requisitos de hardware

- VRAM estimada: 8 GB de VRAM son suficientes según la model card, combinados con 32 GB de RAM de sistema para el contexto de 262.144 tokens.
- GPU recomendadas: RTX 3070 Ti Laptop (8 GB) y RTX 5060 Ti (16 GB) son las medidas en la model card; no se documentan pruebas en A100/H100.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con 32 GB de RAM de sistema.
- Opciones de despliegue: llama.cpp parcheado (checkpoint 12, incluido en el repo como archivos `llamacpp-unsloth-inkling-cp12*.tar.xz`), con lanzadores `server-...-cp12*`. El modelo base es compatible con el ecosistema llama.cpp/GGUF; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; el decode oscila entre 15,6 y 29,1 t/s según contexto y hardware, y el prompt processing entre 363 y 674 t/s.
- Ajuste automático: el primer arranque ejecuta `bench-cp11.exe` (~3 s) para fijar hilos y contexto; tras generar 5-10k tokens, guarda la distribución de caché de expertos en `moe-cache-tune.json`.
- Presupuesto mínimo de caché de expertos: `--moe-cache-mib` por debajo de ~1172 MiB provoca que el servidor rechace el arranque; los lanzadores cp12 asignan 1688 MiB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoría. La información proporcionada solo permite comparar el repack con su modelo base:

| Modelo | Parametros | Contexto | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (UD-Q8_K_XL-MXFP8-Q8attn) | 26.070.390.272 | 262.144 | 16,7 GiB | Apache-2.0 | GGUF |
| Unsloth UD-Q8_K_XL (base) | 26.070.390.272 | no disponible | 21,3 GiB | Apache-2.0 | GGUF |
| thinkingmachines/Inkling-2-Mini (original) | 26.070.390.272 | no disponible | no disponible | Apache-2.0 | safetensors/BF16 |

No se han identificado en la información disponible alternativas comparables de otros desarrolladores (mismo tamaño o misma tarea) con datos verificables.

## Limitaciones y advertencias

- La variante abliterated modifica el comportamiento de rechazo del modelo; no es adecuada para aplicaciones que requieran salvaguardas de contenido alineadas con el modelo original.
- El repositorio es un repack de terceros (gbuzhf), no los pesos oficiales de Thinking Machines; la reproducibilidad depende de la verificación documentada (diff de tensores y comparación byte a byte del 99,99% de valores).
- Los benchmarks publicados son exclusivamente de velocidad, no de calidad; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación.
- El rendimiento medido se limita a dos GPUs de consumo (RTX 3070 Ti Laptop y RTX 5060 Ti); no hay datos para A100/H100 ni para despliegues multi-GPU.
- El contexto de 262.144 tokens depende de los lanzadores y de la caché de prompt en RAM; configuraciones manuales pueden degradar el rendimiento o provocar fallos (el checkpoint 11.1 corrige un crash con conversaciones de ~100k+ tokens y peticiones cortas intercaladas).
- La compilación de llama.cpp incluida es un fork parcheado (checkpoint 12); no se garantiza compatibilidad con versiones estándar de llama.cpp ni con otros runners.
- No se documentan los idiomas soportados ni sesgos conocidos del modelo original.
- La licencia Apache-2.0 permite uso comercial, pero la variante abliterated puede incumplir políticas de proveedores de servicios que exijan modelos alineados.
- El tamaño del repo (59,5 GB) incluye pesos, binarios y archivos auxiliares; la descarga completa es necesaria para reproducir el entorno de servicio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gbuzhf/Inkling-2-Mini-UD-Q8_K_XL-MXFP8-Q8attn-abliterated-GGUF
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Pesos originales: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante uncensored de referencia: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
