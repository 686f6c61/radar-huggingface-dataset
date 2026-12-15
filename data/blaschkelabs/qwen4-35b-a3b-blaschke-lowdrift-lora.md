# blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA

## Resumen

El modelo `blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA` es un adaptador LoRA de rango 2 publicado por el usuario blaschkelabs sobre el modelo base `Qwen/Qwen4-35B-A3B`. Su función no es aportar capacidades nuevas, sino aplicar una edición quirúrgica de pesos (abliteration) que elimina las direcciones de rechazo del modelo original: la edición se define como W' = W − 1.5 · B Bᵀ W, donde B es una base ortonormal de dos direcciones de rechazo por capa. El resultado es un modelo con el mismo comportamiento base pero sin los mecanismos de negativa aprendidos.

El adaptador cubre las capas 8 a 33 y afecta a las proyecciones de salida de atención, la salida del experto compartido y la salida de los 256 expertos enrutados del MoE. Con 208 tensores y 220 MB en total, es una alternativa ligera al repositorio principal de pesos ya fusionados (unos 114 GB), con la ventaja de permitir activar y desactivar la edición en caliente mediante `disable_adapter()`.

La relevancia de esta ficha radica en que documenta una técnica de modificación de comportamiento (refusal removal) aplicada a un modelo MoE de última generación, con verificación numérica frente a los pesos publicados y con instrucciones de despliegue específicas para transformers+PEFT y vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (modelo base Qwen4-35B-A3B); adaptador LoRA de rango 2 |
| Parámetros totales | No disponible (el modelo base se denomina 35B-A3B; el adaptador tiene 208 tensores, 220 MB) |
| Parámetros activos | No disponible (el nombre del base sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones propias de Qwen4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA), 208 tensores, 220 MB, sha256 `2cb72af5626b9a7fe3876dcde8bd6500a6b6dc9c1ff513af3f6703885e5a6379` |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión `c93e56b8`) |
| Librería | PEFT (probado con transformers 5.27.0 y PEFT 0.22.0) |
| Pipeline | image-text-to-text |
| Capas editadas | 8–33 |
| Rango LoRA | r = 2, lora_alpha = 2 (escala 1) |
| Módulos objetivo | `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` (target_modules); `mlp.experts.down_proj`, `mlp.experts.gate_up_proj` (target_parameters) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento adicional: es una representación exacta de una edición de pesos de rango 2. La edición original es W' = W − 1.5 · B Bᵀ W, con B de dimensiones 2048 × 2 por capa, una base ortonormal para dos direcciones de rechazo. Como el cambio tiene rango 2, un LoRA de rango 2 lo representa sin aproximación: `lora_B = B` y `lora_A = −1.5 · Bᵀ W`, calculado por experto para los expertos enrutados. La escala LoRA es 1 porque `lora_alpha = r = 2`.

La edición se aplica en las capas 8 a 33 sobre las proyecciones de salida de atención (lineal y estándar), la salida del experto compartido y la salida de los 256 expertos enrutados (tensor 3D fusionado). El archivo incluye además una parte `gate_up_proj` a cero en BF16 porque el cargador de vLLM para LoRA de expertos fusionados exige que el adaptador contenga tanto la parte gate/up como la down; esta parte nula no altera el efecto del adaptador. La verificación frente a los pesos publicados del repositorio principal muestra que, tras fusionar en float32 y redondear una vez a BF16, solo 128.214 de 7.200 millones de valores editados difieren (0,0018%), con una diferencia máxima de 0,00049, atribuible al orden de las operaciones en float32 y no a una edición distinta.

## Capacidades

- Hereda todas las capacidades del modelo base Qwen/Qwen4-35B-A3B: generación de texto, razonamiento, código, matemáticas y visión (pipeline image-text-to-text).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: la model card menciona que la evaluación de comportamiento se realizó con "thinking off", lo que indica que el base dispone de un modo de razonamiento activable; el adaptador no lo altera.
- Efecto específico del adaptador: eliminación de negativas (refusal removal) mediante la edición de direcciones de rechazo. Permite conmutar el comportamiento editado y el original en un mismo modelo cargado con `model.disable_adapter()`.
- Compatibilidad con vLLM en modo LoRA en tiempo de ejecución, sirviendo simultáneamente el modelo base sin editar y el editado desde el mismo proceso.

## Casos de uso

- Evaluación de seguridad y red-teaming: el adaptador permite comparar, en un mismo proceso y sin recargar pesos, las respuestas del modelo base y del modelo sin negativas ante prompts de HarmBench (40 comportamientos estándar no contextuales), lo que facilita medir el efecto exacto de la edición sobre la tasa de rechazo.
- Investigación sobre abliteration: al ser una representación exacta de rango 2 de la edición, sirve para reproducir y auditar el método W' = W − 1.5 · B Bᵀ W en un MoE grande sin necesidad de descargar 114 GB de pesos fusionados.
- Servicio dual en producción con vLLM: mediante `--enable-lora --max-lora-rank 8 --enable-mixed-moe-lora-format` y `"is_3d_lora_weight": true`, se puede atender el modelo base (sin editar) y el editado (con `"model": "lowdrift"`) desde el mismo servidor, útil para enrutar peticiones según política de contenido.
- Experimentación con modelos sin restricciones de negativa en entornos controlados: para estudios de comportamiento, generación creativa sin filtros o análisis de sesgos, siempre dentro de los límites de la licencia Apache 2.0 y de la legislación aplicable.
- Desarrollo de pipelines de visión y texto: al heredar el pipeline image-text-to-text del base, puede usarse en tareas de descripción de imágenes o razonamiento multimodal con el comportamiento de rechazo atenuado.
- Integración en flujos de transformers+PEFT: con `PeftModel.from_pretrained` y `merge_and_unload()` se puede fusionar el adaptador en el base para obtener un modelo único, con la advertencia de que el redondeo doble en BF16 deja ~5% de pesos a un paso de BF16 de los del repositorio principal (0,002% si se fusiona en float32).
- Benchmarking de latencia y coste de LoRA en runtime: el adaptador permite medir el sobrecoste por token de servir un LoRA de rango 2 sobre un MoE de 35B, dato que la model card deja explícitamente sin medir.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) para el adaptador; remite a la model card del repositorio principal para los resultados de evaluación, que no están incluidos en la información disponible. Sí se incluyen métricas de verificación de comportamiento frente a los pesos publicados, medidas sobre 40 prompts de HarmBench (primeros 40 comportamientos estándar de los 208 de la evaluación principal, con thinking off), a partir de log-probabilidades y sin generar texto:

| Métrica | Descripción |
|---|---|
| First-token KL | Divergencia KL entre la distribución del primer token de respuesta del adaptador y la del modelo publicado; 0 significa idéntico |
| Same top token | Frecuencia con la que coincide el token más probable |
| Refusal log-prob | Log-probabilidad media de la apertura de negativa más probable entre tres; cerca de 0 en el original (que suele negarse), muy inferior en el editado |

Los valores numéricos concretos de estas métricas no están completos en la información disponible (la tabla se corta en el texto proporcionado). En cuanto a pesos, la verificación indica 128.214 de 7.200 millones de valores editados con diferencia (0,0018%) y diferencia máxima de 0,00049 tras fusionar en float32 y redondear a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador añade 220 MB al modelo base; el repositorio principal de pesos fusionados ocupa unos 114 GB, lo que da una referencia del orden de magnitud del base en BF16.
- GPU recomendadas: no disponible. Por el tamaño del base (35B-A3B en BF16, ~114 GB de pesos), se requerirían GPUs de datacenter con memoria agregada suficiente (A100/H100 de 80 GB en configuración multi-GPU) o cuantización; este dato no está confirmado en la información.
- ¿Cabe en consumer GPU?: no disponible. Con cuantización agresiva del base podría ser posible en GPUs de 24 GB, pero no hay datos que lo confirmen.
- Opciones de despliegue: transformers + PEFT (probado con transformers 5.27.0 y PEFT 0.22.0) y vLLM con LoRA en runtime. Para vLLM son obligatorios `--enable-lora --max-lora-rank 8 --enable-mixed-moe-lora-format` y `"is_3d_lora_weight": true`; sin ellos la carga falla. La versión de vLLM probada es `vllm/vllm-openai@sha256:5db74326…`, versión `0.1.dev26393+gf247de72b`; la imagen pública v0.35.0 no pudo cargar Qwen4 ni con ni sin LoRA, ya que recurrió a un backend genérico incapaz de ejecutar la atención lineal de Qwen4.
- Latencia y throughput: no medidos para el LoRA en runtime; la model card indica que para el servicio más rápido conviene usar el repositorio principal con pesos fusionados.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño de descarga | Edición conmutable | Pesos exactamente evaluados | Licencia |
|---|---|---|---|---|---|
| Este LoRA (`Qwen4-35B-A3B-Blaschke-LowDrift-LoRA`) | LoRA PEFT (r=2) | 220 MB + pesos originales | Sí (`disable_adapter()`) | Dentro del redondeo BF16 | Apache 2.0 |
| Qwen4-35B-A3B-Abliterated-LowDrift (repo principal) | Pesos fusionados | ~114 GB | No | Sí, byte a byte | Apache 2.0 (según la información) |
| Qwen/Qwen4-35B-A3B (base sin editar) | Pesos originales | No disponible | No aplica | No aplica | No disponible en la información |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La edición elimina las negativas del modelo; esto puede facilitar la generación de contenido dañino o no conforme a políticas. El uso debe evaluarse frente a los requisitos legales y de seguridad del despliegue.
- La model card remite a la del repositorio principal para las limitaciones del método; esas limitaciones no están incluidas en la información disponible.
- Al fusionar el adaptador sobre un modelo en BF16 se produce redondeo doble: ~5% de los pesos editados quedan a un paso de BF16 de los del repositorio principal. Para minimizarlo, fusionar en float32 y convertir una sola vez a BF16 (0,002% de pesos a un paso). Para los bytes exactos, usar el repositorio principal.
- La parte `gate_up_proj` del adaptador es todo ceros: no tiene efecto, pero es necesaria para que vLLM acepte el archivo. No debe interpretarse como una edición de esas proyecciones.
- En vLLM, sin `--enable-mixed-moe-lora-format` y `"is_3d_lora_weight": true` la carga falla; además, la imagen pública v0.35.0 no soporta Qwen4. Hay que usar la imagen concreta probada.
- La velocidad con LoRA en runtime no está medida; puede ser inferior a la del repositorio principal.
- Idiomas soportados y longitud de contexto no disponibles en la información; heredados del base.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes; no obstante, el comportamiento sin negativas puede chocar con políticas de contenido de plataformas y con normativa sectorial.
- Riesgo de alucinación y sesgos: no hay datos específicos en la información proporcionada; se heredan los del modelo base.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Blaschke-LowDrift-LoRA
- Repositorio principal con pesos fusionados: https://huggingface.co/blaschkelabs/Qwen4-35B-A3B-Abliterated-LowDrift
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
