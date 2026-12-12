# lihaoxin2020/qwen3.5-9b-pse-sft-actiononly64k-lora-replay

## Resumen

qwen3.5-9b-pse-sft-actiononly64k-lora-replay es un checkpoint de investigación derivado de Qwen/Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text. Lo publica el usuario lihaoxin2020 en Hugging Face y su propósito es muy específico: destilar el comportamiento del modelo base hacia una política "action-only", en la que cada turno del asistente contiene un bloque think vacío y la función de pérdida se calcula únicamente sobre las llamadas a herramientas y el token de fin de mensaje. El resultado es un modelo afinado para emitir tool calls de forma directa, sin razonamiento intermedio visible.

El ajuste se realizó mediante LoRA (rank 16, alpha 32) sobre un learner JAX en TPU, con 15 % de replay y una penalización KL contra el modelo base para mitigar el olvido catastrófico. Los adaptadores se fusionaron en los pesos completos (W + alpha/rank · A@B) y el repositorio raíz contiene los pesos de la época 3 ya fusionados, mientras que el subdirectorio restart-state/ conserva el adaptador LoRA y el estado del optimizador.

Con 8.953.803.264 parámetros (aproximadamente 9B), ventana de entrenamiento de 65.536 tokens y licencia Apache 2.0, es un artefacto pensado para reproducir experimentos de destilación de políticas de agente y para servir con SGLang usando la plantilla de chat incluida. No es un modelo de propósito general: su interés está en el pipeline de entrenamiento y en el comportamiento forzado de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (incluye módulos GatedDeltaNet según los módulos LoRA entrenados) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (filas de entrenamiento truncadas a ese límite; contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador LoRA + estado del optimizador en restart-state/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text. Los módulos sobre los que se aplicó LoRA revelan parte de la arquitectura interna: atención q/k/v/o, módulos GatedDeltaNet (in_proj_qkvz, in_proj_ba, out_proj) y MLP (wi_0, wi_1, wo). El ajuste se hizo con LoRA de rank 16 y alpha 32, learning rate constante de 3e-5 tras dos pasos de warmup, 16 filas por paso, 3 épocas y filas recortadas a 65.536 tokens. El entrenamiento corrió en un learner JAX sobre TPU.

La innovación principal es la estrategia de destilación "action-only": todos los turnos del asistente, incluido el historial, llevan un bloque think vacío (etiquetas think) y la pérdida se calcula solo sobre las llamadas a herramientas y el token `<|im_end|>`. Se añadió un 15 % de replay con divergencia KL respecto al modelo base para preservar capacidades. Los adaptadores se fusionaron en los pesos completos y el repositorio raíz corresponde a la época 3 fusionada; restart-state/ permite reanudar el entrenamiento.

## Capacidades

- Generación de tool calls / function calling de forma directa, sin bloque de razonamiento visible (etiquetas think vacías).
- Entrada multimodal image-text-to-text heredada del modelo base Qwen3.5-9B.
- Conversación multi-turno con historial, ya que el entrenamiento incluyó turnos previos con bloques think vacíos.
- Razonamiento multi-paso orientado a agentes: la política está optimizada para encadenar acciones (llamadas a herramientas) en lugar de texto libre.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: desactivado por diseño en el entrenamiento; la model card indica que se sirve con `enable_thinking=true` salvo que se indique lo contrario, lo que puede alterar el comportamiento aprendido.

## Casos de uso

- Agentes de automatización de herramientas: el modelo emite llamadas a funciones de forma limpia y sin texto intermedio, lo que simplifica el parseo en orquestadores de agentes y reduce tokens de salida.
- Reproducción de experimentos de destilación: el subdirectorio restart-state/ con adaptador LoRA y estado del optimizador permite reanudar o auditar el entrenamiento en JAX/TPU.
- Investigación sobre olvido catastrófico: el esquema de replay al 15 % con KL contra el base sirve como referencia para estudiar la retención de capacidades tras SFT selectivo.
- Pipelines de CI/CD con tool calling: al forzar salidas estructuradas de llamada a herramienta, encaja en flujos donde se requiere una acción determinista por turno.
- Evaluación de políticas action-only: útil como baseline para comparar si eliminar el razonamiento explícito degrada la precisión en tareas de agente.
- Servicio con SGLang: la model card indica despliegue con SGLang y la plantilla chat_template.jinja incluida, lo que facilita montar un endpoint compatible para pruebas internas.
- Prototipado multimodal con acciones: al heredar la entrada image-text-to-text, permite experimentar con agentes que reciben imágenes y responden con llamadas a herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 8,95B parámetros, en FP16/BF16 los pesos ocupan aproximadamente 17,9 GB; en cuantización de 8 bits, unos 9 GB; en 4 bits, unos 4,5 GB (estimaciones a partir del número de parámetros, no datos del autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, cabría en A100/H100 para servicio en BF16 y en GPUs de consumo de gama alta con cuantización.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño, sí con cuantización de 4-8 bits en tarjetas con VRAM suficiente, aunque el soporte multimodal y la cuantización no están documentados.
- Opciones de despliegue: SGLang es la opción indicada por el autor, con la plantilla chat_template.jinja incluida. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3.5-9b-pse-sft-actiononly64k-lora-replay | 8,95B | 65.536 (entrenamiento) | Apache 2.0 | Checkpoint de investigación action-only, multimodal |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | no disponible en la información | Modelo base sin destilación action-only |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos comparativos |

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo de producción validado; no hay benchmarks ni evaluación publicada.
- El entrenamiento fuerza bloques think vacíos y pérdida solo sobre tool calls: puede degradar la generación de texto libre y el razonamiento explícito.
- La model card indica servir con `enable_thinking=true`, lo que puede entrar en conflicto con la política action-only aprendida y producir comportamientos inconsistentes.
- Riesgo de alucinación en llamadas a herramientas: al no razonar de forma visible, puede emitir tool calls con argumentos incorrectos sin señal de duda.
- Sesgos: no documentados por el autor.
- Idiomas soportados: no disponibles; no hay garantía de comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B debe verificarse por separado y el artefacto no incluye garantías.
- El contexto de 65.536 tokens corresponde al truncamiento de las filas de entrenamiento; el contexto nativo del base no se especifica.
- El repositorio ocupa 18,4 GB e incluye pesos fusionados más el estado de reanudación; conviene revisar qué artefactos se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lihaoxin2020/qwen3.5-9b-pse-sft-actiononly64k-lora-replay
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
