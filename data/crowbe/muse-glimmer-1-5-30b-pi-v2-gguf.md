# CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF

## Resumen

CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF es un adaptador LoRA en formato GGUF (precisión F16) creado por CrowBe sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, un modelo denso de 29,6B de parámetros totales (27,8B activos de texto más aproximadamente 1,8B de un codificador de visión ViT-G/14). El adaptador está especializado en el harness Pi Coding Agent (`pi`), con entrenamiento SFT respuesta-solo y una política de razonamiento `dual` que combina razonamiento conciso de alta intensidad (`high`) con llamadas a herramientas directas de baja intensidad (`low`), con el objetivo de reducir la fricción en las llamadas a herramientas y el exceso de tokens en hardware local de Apple Silicon.

El problema que resuelve es la adaptación de un modelo generalista de 30B a un flujo de trabajo agéntico concreto (codificación asistida con uso intensivo de herramientas) sin reentrenar el modelo completo ni degradar las capacidades del base. El repositorio no contiene los pesos completos: distribuye únicamente un adaptador F16 de 0,2 GB que se apila sobre el GGUF QAD INT4-Q4_K oficial de Meta, conservando la rejilla INT4 original, el codificador multimodal y la decodificación especulativa DFlash-2 del modelo base.

La relevancia de esta ficha es dudosa pero aún así debe documentarse: el repositorio registra 0 descargas y 0 likes a fecha de 25 de diciembre de 2026, y la información pública sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` en la material disponible es escasa, por lo que muchos campos por debajo se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (lenguaje) + ViT-G/14 (visión), etiquetado como `muse_glimmer` |
| Parametros totales | 29,6B (dense LM + ~1,8B ViT-G/14 visión) |
| Parametros activos | 27,8B (componente de texto denso); no aplica MoE |
| Longitud de contexto | 65536 tokens (valor usado en el comando de despliegue `-c 65536`, truncado); longitud nativa no confirmada |
| Tipos de cuantizacion | Adaptador en F16 `--lora`; base oficial disponible en INT4-Q4_K (QAD) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (`apache-2.0`) |
| Formato de pesos | GGUF (adaptador LoRA F16); el LoRA companion en safetensors (`peft`) también disponible |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es una arquitectura densa de 29,6B parámetros totales, compuesta por un LM denso de texto (27,8B activos) más un codificador multimodal ViT-G/14 de ~1,8B parámetros. El adaptador se entrenó con MLX 4-bit QLoRA sobre Apple Silicon y se exportó como PEFT LoRA en `bfloat16`. Los módulos objetivo del LoRA son `self_attn.{q_proj,k_proj,v_proj,o_proj,gate_proj}` y `mlp.{gate_proj,up_proj,down_proj}` con r=16, `lora_alpha=32`, `lora_dropout=0.0`.

El entrenamiento usó un dataset de 637 filas de train y 115 de validación, con enmascarado de pérdida solo sobre respuestas (`instruction_part='<|start|>user<|message|>'`, `response_part='<|start|>assistant'`), optimizador AdamW con `lr=2e-05`, programación coseno, `max_seq_length=6144`, 40 pasos y `grad_accum=8`. La pérdida final fue de 0,2957 en train y 0,2890 en evaluación. El adaptador preserva la plantilla de chat nativa `muse_glimmer` y los parámetros del codificador de visión permanecieron congelados durante el entrenamiento.

La innovación técnica destacable no está en el adaptador en sí, sino en el ecosistema del modelo base que documenta la model card: el GGUF oficial de Meta se publica en rejilla INT4 pre-cuantizada (QAD, quantization-aware distillation), con soporte para decodificación especulativa DFlash-2 y un `mmproj` para visión y vídeo. El adaptador LoRA F16 se apila sobre esa base sin deshacer la cuantización INT4.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés (idiomas no declarados formalmente en el repositorio).
- Llamada a herramientas (tool calling / function calling), objetivo principal del ajuste.
- Comportamiento agéntico con razonamiento multisótano, reforzado por la política de razonamiento `dual` (modo `high` conciso y modo `low` directo).
- Codificación asistida por agente dentro del harness Pi Coding Agent (`pi`).
- Comprensión de imagen y vídeo mediante el `mmproj` del modelo base (no verificado tras la adaptación; la model card del adaptador no enumera esta capacidad como resultado del LoRA).
- No se declara soporte de audio.
- No se declara un "modo thinking" formal más allá del parámetro `thinking: true` usado en la evaluación.

## Casos de uso

- **Asistente de codificación dentro de Pi Coding Agent**: el adaptador está entrenado específicamente para el harness `pi`, con enmascarado de pérdida sobre respuestas y política de razonamiento `dual` para reducir llamadas de herramienta redundantes y exceso de tokens en flujos de edición de código e iteración agéntica.
- **Agentes de edición de código en local sobre Apple Silicon**: el despliegue documentado (llama.cpp en Mac Studio M1 Max con 64 GB de RAM unificada) permite servir el modelo apilado sobre INT4-Q4_K con 65k de contexto, a precio de hardware consumer sin GPU dedicada.
- **Pipelines de tool calling con contexto largo**: la ventana operativa de 65 536 tokens en el comando de referencia sirve para tareas de agente con historial de herramientas extenso dentro del mismo servidor OpenAI-compatible (`http://localhost:8000/v1`).
- **Análisis de repositorios y tareas de agente multi-paso**: el modelo base concentra capacidades de codificación y razonamiento, y el adaptador las orienta a un uso más contenido en tokens, lo que encaja en tareas de revisión de código, generación de parches y ejecución secuencial de herramientas.
- **Servicio con vLLM en multi-adapter**: la model card muestra cómo cargar el LoRA companion `CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora` dinámicamente con `--enable-lora --lora-modules pi-adapter=...`, lo que permite servir el mismo base para distintos adaptadores según petición.
- **Investigación de adaptaciones LoRA sobre GGUF cuantizado**: el repositorio es un ejemplo reproducible de QLoRA en MLX sobre un base INT4 con exportación a LoRA F16 GGUF y a safetensors PEFT, útil como plantilla metodológica.

## Benchmarks y rendimiento

| Benchmark | Métrica | Base (`Muse-Glimmer-1.5-30B`) | Adaptado | Delta | Delta % |
|---|---|---|---|---|---|
| `eval:golden_set` | `score` | 1,50 | 1,50 | +0,00 | +0,0% |
| `eval:gorilla_apibench` | `score` | 66,67 | 66,67 | +0,00 | +0,0% |
| `eval:t_eval` | `score` | 82,81 | 86,49 | +3,68 | +4,4% |

Evaluados localmente con indicaciones, parámetros de muestreo y suites `gBench` idénticas contra `http://localhost:8000/v1` en Apple Mac Studio (M1 Max, 64 GB de RAM unificada) con `thinking: true`.

## Requisitos de hardware

- **VRAM / RAM unificada**: el adaptador LoRA F16 ocupa 0,2 GB y se suma a la base INT4-Q4_K del modelo de 30B. No se publica la huella exacta del base; el entrenamiento registró un pico de MLX de 29,6 GiB, lo que da una referencia del orden de magnitud con la base en 4 bits.
- **GPU recomendadas**: no hay mediciones publicadas fuera de Apple Silicon. Por tamaño de modelo (30B denso, 27,8B activos de texto), caben en GPUs de 48–80 GB (A100 80GB, H100, L40S) para la base en BF16, y en GPUs consumer de 24 GB solo con cuantizaciones INT4/INT5.
- **Consumer GPU**: no confirmado en la documentación disponible; el caso documentado es Apple Mac Studio M1 Max con 64 GB de RAM unificada, que es la única configuración con resultados reproducidos.
- **Opciones de despliegue**: llama.cpp (`llama-server`) con `--lora` sobre `meta-models/Muse-Glimmer-1.5-30B-GGUF`, vLLM con `--enable-lora`, PEFT/Transformers (`PeftModel`) y fusión permanente con `merge_and_unload()`. Decodificación especulativa DFlash-2 opcional mediante `-md` con el drafter correspondiente.
- **Latencia y throughput**: no disponible. La model card no publica tokens por segundo ni latencia.
- **Ajustes del servidor de referencia**: `-c 65536 -ngl 999 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF` (este) | 29,6B totales / 27,8B texto | 65536 (config. de servido) | `t_eval` 86,49; `gorilla_apibench` 66,67 | Apache 2.0 | GGUF LoRA F16, 0,2 GB |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 29,6B totales / 27,8B texto | no disponible | `t_eval` 82,81; `gorilla_apibench` 66,67 | Apache 2.0 (según tags del repo) | GGUF INT4-Q4_K, mmproj, drafter |
| `CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora` (companion) | LoRA sobre el base | depende del base | no disponible | Apache 2.0 | LoRA PEFT safetensors |
| Terceros comparables de ~30B densos | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Adopción nula**: el repositorio registra 0 descargas y 0 likes a la fecha de actualización, y fue creado el 23 de diciembre de 2026, dos días antes de la fecha de esta ficha. No hay evidencia de uso en producción.
- **Sesgo y alucinación**: no se han publicado auditorías de sesgo ni evaluaciones de tasa de alucinación para el adaptador ni para el base en la información disponible.
- **Idiomas**: no declarados. El dataset de entrenamiento y las evaluaciones son en inglés, por lo que el rendimiento multilingüe (y en castellano) es desconocido.
- **Alcance del adaptador**: está ajustado exclusivamente para el harness Pi Coding Agent (`pi`) con una política de razonamiento `dual`. Fuera de ese harness o con otros formatos de prompt, la ganancia de +4,4% en `t_eval` no está garantizada.
- **Cuantización**: el adaptador se apila sobre la base INT4-Q4_K; cualquier cuantización derivada debe respetar ese procedimiento. El adaptador no incluye los pesos del modelo base ni los del codificador de visión.
- **Visión no entrenada**: los pesos de visión quedaron congelados durante el LoRA; su comportamiento multimodal tras apilar el adaptador no está validado con benchmarks.
- **Plantilla de chat**: si el binario de llama.cpp no detecta automáticamente la plantilla Jinja embebida, hay que pasar `--chat-template-file chat_template.jinja` desde el repositorio; de lo contrario se degrada el mascarado de pérdida y el formato de turnos.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base y sus pesos cuantizados provienen de `meta-models/Muse-Glimmer-1.5-30B`; conviene verificar los términos del base antes de producción.
- **Benchmarks**: las cifras publicadas provienen de una serie local de `gBench` con una sola máquina y sin repeticiones ni intervalos de confianza, por lo que no deben tomarse como resultados comparables con evaluaciones estándar (MMLU, HumanEval, GSM8K).

## Enlaces

- Repositorio principal (GGUF LoRA): https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-v2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- LoRA companion en safetensors: https://huggingface.co/CrowBe/Muse-Glimmer-1.5-30B-pi-v2-lora
- Dataset de entrenamiento (referenciado en los comandos de reproducción): https://huggingface.co/CrowBe/muse-glimmer-1.5-30b-pi-v2-sft
