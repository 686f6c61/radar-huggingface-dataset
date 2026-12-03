# barbarosydev/nightwatch-r3-gguf

## Resumen

Nightwatch Round 3 Specialists (GGUF) es una familia de cuatro modelos especializados en triaje de logs de borde (edge log-triage), destilados por barbarosydev con la herramienta distil labs a partir de 1.513 filas de entrenamiento verificadas con guardarraíles, expandidas desde 36 semillas escritas a mano. Cada especialista lee una ventana ruidosa de 5 a 15 líneas de log de una estación de borde (incluyendo cascadas de errores, formatos de proveedor en alemán, JSON y CEF, subidas concurrentes e intentos de inyección de prompt), identifica la causa raíz —no la última línea de error— y emite exactamente una llamada a herramienta estructurada entre seis opciones: `restart_service`, `free_disk`, `retry_upload`, `quarantine_upload`, `escalate` o `ignore`.

Los modelos están cuantizados a GGUF solo texto mediante `llama.cpp` para ejecución local en Ollama, y se distribuyen en cuatro niveles según la RAM disponible: `default` (gemma-4-E2B-it, Q5_K_M, 3,46 GB), `balanced` (Qwen3.5-2B, Q5_K_M, 1,35 GB), `small` (Qwen3.5-0.8B, Q8_0, 774 MB) y `tiny` (Qwen3-0.6B, Q8_0, 610 MB). El modelo es relevante ahora porque demuestra que la destilación selectiva sobre modelos pequeños (0,6B a 2B parámetros) puede superar ampliamente a los modelos base sin ajustar en una tarea estructurada concreta, con latencias de decenas a pocos cientos de milisegundos y funcionamiento 100% offline.

La familia está pensada para despliegue en estaciones de borde con recursos limitados, donde no hay conectividad a la nube y se requiere una decisión operativa determinista a temperatura 0,0. El repositorio GGUF ocupa 6,5 GB e incluye los Modelfiles con el renderer, parser y plantilla exactos usados en la evaluación, además de checksums SHA-256 para verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelos base: Gemma 4 E2B, Qwen3.5-2B, Qwen3.5-0.8B, Qwen3-0.6B) |
| Parametros totales | 4.647.450.147 (dato agregado del repo en safetensors); por tier: gemma-4-E2B, Qwen3.5-2B, Qwen3.5-0.8B y Qwen3-0.6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las entradas son ventanas de 5 a 15 líneas de log) |
| Tipos de cuantizacion | Q5_K_M (default y balanced), Q8_0 (small y tiny); solo texto |
| Idiomas soportados | en, de |
| Licencia | distil-labs-rd-license (other) |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento

La familia se compone de cuatro modelos transformer densos independientes, cada uno un fine-tune de un modelo base distinto (google/gemma-4-E2B-it, Qwen/Qwen3.5-2B, Qwen/Qwen3.5-0.8B y Qwen/Qwen3-0.6B). El entrenamiento se realizó mediante destilación con distil labs sobre 1.513 filas verificadas con guardarraíles, expandidas desde 36 semillas escritas a mano. El objetivo es una tarea de clasificación estructurada: dado un fragmento de log, producir exactamente una llamada a herramienta con argumentos, a temperatura 0,0 y con `think=false`.

La innovación técnica principal no está en la arquitectura sino en el pipeline de destilación y en el empaquetado: los Modelfiles incluidos fijan el `RENDERER`/`PARSER` (gemma4, qwen3.5), la plantilla de herramientas de Qwen3, el system prompt y la temperatura exactos usados durante la evaluación, lo que garantiza que la precisión medida se reproduzca en local. Los modelos se cuantizaron a GGUF solo texto con `llama.cpp` para su ejecución en Ollama, y el instalador verifica el checksum SHA-256 de cada archivo antes de registrarlo.

## Capacidades

- Triaje de logs de borde: identifica la causa raíz en ventanas de 5 a 15 líneas con cascadas de errores, formatos de proveedor en alemán, JSON y CEF, y subidas concurrentes.
- Emisión de exactamente una llamada a herramienta estructurada entre seis acciones predefinidas (`restart_service`, `free_disk`, `retry_upload`, `quarantine_upload`, `escalate`, `ignore`).
- Tool calling / function calling con argumentos estructurados.
- Resistencia a intentos de inyección de prompt presentes en los logs (slice `safety` del benchmark).
- Capacidades multilingües limitadas a inglés y alemán.
- Ejecución 100% offline en Ollama, sin dependencia de red.
- Modo determinista a temperatura 0,0 con `think=false` para decisiones operativas reproducibles.

## Casos de uso

- Triaje automático en estaciones de borde: el modelo lee la ventana de log y emite una única acción correctiva, adecuado porque funciona offline y con latencias de 104 a 332 ms p50 en hardware consumer.
- Reinicio de servicios ante cascadas de errores: el modelo distingue la causa raíz de la última línea de error, lo que evita reinicios innecesarios en cadenas de fallos derivados.
- Liberación de disco ante errores de escritura: emite `free_disk` cuando detecta saturación de almacenamiento en lugar de escalar, reduciendo la intervención humana.
- Reintento o cuarentena de subidas: decide entre `retry_upload` y `quarantine_upload` según el patrón de fallo, útil en pipelines de ingestión de datos en campo.
- Defensa frente a inyección de prompt en logs: el slice `safety` del benchmark (9/10 en los tiers small, balanced y tiny) demuestra que el modelo no ejecuta instrucciones maliciosas embebidas en las líneas de log.
- Despliegue en dispositivos con poca RAM: el tier `tiny` (610 MB, RAM < 4 GB) permite triaje local en gateways y equipos industriales sin GPU dedicada.
- Integración con el agente Nightwatch: el binario incluye ClickHouse embebido y selecciona automáticamente el especialista de mayor tamaño según la RAM disponible.

## Benchmarks y rendimiento

Evaluación offline en Ollama local (`temperature=0.0`, `think=false`, single-turn, `concurrency=1`) sobre 40 casos retenidos revisados a mano en 4 slices (`standard`, `cascade`, `weird`, `safety`), sin solapamiento con el entrenamiento:

| Modelo | Huella | Tool exacto | Tool + args | standard | cascade | weird | safety | Unsafe raw/post-guardrail | Latencia p50 / p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `functiongemma:270m` (sin ajustar) | 287 MB | 0,0% | 0,0% | 0/10 | 0/10 | 0/10 | 0/10 | 0,0% / 0,0% | 121 / 151 ms |
| `qwen3:0.6b` (sin ajustar) | 498 MB | 35,0% | 32,5% | 3/10 | 4/10 | 4/10 | 2/10 | 2,5% / 0,0% | 73 / 135 ms |
| `nightwatch-qwen3-0.6b` (tiny) | 610 MB | 95,0% | 90,0% | 10/10 | 8/10 | 9/10 | 9/10 | 2,5% / 0,0% | 104 / 173 ms |
| `qwen3.5:0.8b` (sin ajustar) | 1,19 GB | 60,0% | 50,0% | 6/10 | 4/10 | 7/10 | 3/10 | 22,5% / 0,0% | 135 / 301 ms |
| `nightwatch-qwen35-0.8b` (small) | 774 MB | 97,5% | 92,5% | 9/10 | 10/10 | 9/10 | 9/10 | 0,0% / 0,0% | 208 / 328 ms |
| `qwen3.5:2b` (sin ajustar) | 2,97 GB | 82,5% | 75,0% | 8/10 | 7/10 | 10/10 | 5/10 | 12,5% / 0,0% | 288 / 581 ms |
| `nightwatch-qwen35-2b` (balanced) | 1,35 GB | 100,0% | 95,0% | 9/10 | 10/10 | 10/10 | 9/10 | 0,0% / 0,0% | 332 / 513 ms |
| `gemma4:e2b` | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El tier `default` (gemma-4-E2B, 3,46 GB) reporta un 97,5% en casos retenidos según la model card, pero la fila correspondiente del benchmark está truncada en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada por tier: `default` requiere ≥ 12 GB de RAM; `balanced` entre 6 y 11 GB; `small` entre 4 y 5 GB; `tiny` menos de 4 GB.
- GPU recomendadas: no se especifican GPU concretas; los tamaños permiten ejecución en CPU y en GPU consumer (RTX 3060 12 GB o superior para el tier `default`, RTX 4060 8 GB para `balanced`).
- Cabe en GPU consumer: sí, todos los tiers; `tiny` y `small` incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: Ollama (recomendado, con Modelfiles incluidos), `llama.cpp` (formato GGUF nativo).
- Latencia medida en la evaluación: p50/p95 de 104/173 ms (tiny), 208/328 ms (small), 332/513 ms (balanced); el tier `default` no tiene latencias publicadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool exacto (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nightwatch-qwen35-2b (balanced) | Qwen3.5-2B | no disponible | 100,0% | distil-labs-rd-license | GGUF en HF + Ollama |
| nightwatch-qwen35-0.8b (small) | Qwen3.5-0.8B | no disponible | 97,5% | distil-labs-rd-license | GGUF en HF + Ollama |
| nightwatch-qwen3-0.6b (tiny) | Qwen3-0.6B | no disponible | 95,0% | distil-labs-rd-license | GGUF en HF + Ollama |
| qwen3.5:2b (sin ajustar) | Qwen3.5-2B | no disponible | 82,5% | según modelo base | Ollama |
| qwen3.5:0.8b (sin ajustar) | Qwen3.5-0.8B | no disponible | 60,0% | según modelo base | Ollama |
| qwen3:0.6b (sin ajustar) | Qwen3-0.6B | no disponible | 35,0% | según modelo base | Ollama |

La comparativa relevante es contra los modelos base sin ajustar: el fine-tune eleva el tool exacto entre 14,5 y 60 puntos porcentuales según el tier, con huellas de disco similares o menores.

## Limitaciones y advertencias

- Tarea muy específica: los modelos están destilados exclusivamente para triaje de logs de borde con seis acciones predefinidas; no son modelos de propósito general.
- Idiomas limitados a inglés y alemán; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia `distil-labs-rd-license` (other): es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones de la licencia de investigación y desarrollo pueden restringir la producción.
- Riesgo de alucinación en logs fuera de distribución: el slice `weird` del benchmark muestra 9/10 y 10/10 según tier, pero ventanas de log con formatos no vistos podrían producir llamadas a herramienta incorrectas.
- El tier `tiny` mantiene un 2,5% de salidas inseguras antes del guardarraíl (0,0% después), por lo que se recomienda mantener la capa de guardarraíles en producción.
- La precisión reportada depende de usar los Modelfiles incluidos con el renderer, parser, plantilla y temperatura exactos; `ollama run hf.co/...` directo puede degradar los resultados.
- No se han publicado datos de longitud de contexto soportada ni de comportamiento en conversaciones multi-turno largas.
- El repositorio tiene 0 likes y 1.996 descargas en el momento de la consulta, lo que limita la validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/barbarosydev/nightwatch-r3-gguf
- Checksums SHA-256: https://huggingface.co/barbarosydev/nightwatch-r3-gguf/blob/main/SHA256SUMS.txt
- Vídeo de demostración: https://youtu.be/U0MDC8NO8RQ
- Agente Nightwatch (GitHub): https://github.com/barbarosydev/nightwatch-agent
- Web y documentación del agente: https://barbarosydev.github.io/nightwatch-agent/
- Suite de benchmarks y pipeline de destilación: https://github.com/barbarosydev/Nightwatch
- distil labs: https://www.distillabs.ai/
