# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF es una cuantización GGUF publicada por el usuario LuffyTheFox sobre el modelo base unsloth/Qwen4-35B-A3B-GGUF. Se trata de una variante MoE (mezcla de expertos) multimodal con pipeline image-text-to-text, lo que implica capacidad de procesar imagen y texto conjuntamente además de generar texto. El autor aplica un procedimiento propio denominado Genesis, descrito como una "reconstrucción de datos" sobre los tensores del modelo en formato GGUF y safetensors, sin reentrenamiento.

El interés de esta ficha radica en que documenta una práctica creciente en el ecosistema open source: modificaciones numéricas post-entrenamiento sobre pesos publicados, presentadas como reparación de "bloques corruptos", ajuste de escala y estabilización del espectro de pesos. El autor afirma que el resultado es un modelo que "escucha de verdad" las instrucciones del system prompt, aunque no aporta evaluación cuantitativa independiente que lo respalde. El repositorio acumula 8474 descargas y 15 likes en el momento de la consulta.

La relevancia práctica es doble: por un lado, ofrece un GGUF listo para usar con arquitectura MoE y capacidades multimodales; por otro, plantea preguntas sobre trazabilidad, reproducibilidad y validación de modificaciones numéricas no auditadas sobre pesos de terceros. Los metadatos del Hub indican 56.376.690.560 parámetros en pesos completos, mientras que el nombre del modelo sugiere 35B totales y 3B activos, discrepancia que conviene tener presente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con componentes de atención y SSM (según nombres de tensores del repair log: `hc_attn_up`, `hc_ffn_up`, `ssm_conv1d`); multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 según metadatos del Hub; el nombre del modelo indica 35B (discrepancia no resuelta) |
| Parametros activos | 3B (según nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones GGUF; se recomienda una NVFP4 externa de jan1k); no se detallan los niveles Q4_K_M, Q5_K_M, etc. |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 118,4 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con componentes híbridos: el repair log del autor menciona tensores `hc_attn_up` (atención), `hc_ffn_up` (feed-forward) y `ssm_conv1d` (convolución de espacio de estados), lo que sugiere una combinación de atención y SSM, similar a diseños híbridos recientes. El pipeline image-text-to-text confirma entrada multimodal. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO en el modelo base.

La innovación declarada por el autor no está en el entrenamiento sino en el post-procesado: el algoritmo Genesis aplica "cirugía numérica" sobre los bytes del archivo para corregir saturación de pesos (sigmoid saturation), desajustes de escala entre capas, deriva de media (mean drift), bloques de ceros no dispersos y espectro de pesos distorsionado. El autor afirma operar en base tensorial "normalized-sylvester-walsh-hadamard" y preservar el conocimiento aprendido dentro de un presupuesto estricto del 1% de la norma de Frobenius. Estas afirmaciones no están respaldadas por una evaluación publicada en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de system prompt y modo roleplay.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripción, VQA y razonamiento sobre imágenes.
- Modo thinking con control mediante `reasoning_effort` (niveles que incluyen `xhigh` y `high`) y `preserve_thinking`; por defecto opera en `reasoning_effort=high`.
- Razonamiento multi-paso y agentes: el modo thinking y el control de esfuerzo permiten ajustar profundidad de razonamiento.
- Capacidades multilingües declaradas en inglés, chino y multilingüe.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidad de código y matemáticas: no documentada explícitamente en la información disponible.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo puede mantener diálogos multi-turno con system prompt persistente, útil para atención al cliente o asistentes personales; el control de `reasoning_effort` permite equilibrar latencia y calidad según el turno.
- Análisis de imágenes en flujos de documentación: al ser image-text-to-text, puede describir capturas, diagramas o documentos escaneados y generar texto asociado, integrándose en pipelines de accesibilidad o extracción de información.
- Roleplay y generación creativa: el autor indica que las instrucciones naturales en lenguaje humano para roleplay funcionan bien, y ofrece plantillas de system prompt (Base y Deep) para este fin.
- Despliegue en hardware de consumo: con la configuración recomendada para RTX 3060 de 12 GB (offload máximo de capas MoE a CPU, MoE Expert Cache a 4096, seed 42), sirve para prototipado local sin GPU de datacenter.
- Experimentación con modificaciones numéricas: útil para investigadores que quieran estudiar el efecto del algoritmo Genesis sobre estabilidad de inferencia y seguimiento de instrucciones, comparando contra el base unsloth.
- Generación asistida en chino e inglés: para equipos que trabajan en ambos idiomas y necesitan un único modelo multilingüe con capacidades multimodales.
- Evaluación de robustez de cuantizaciones: al existir una NVFP4 recomendada por el autor y GGUF propios, sirve para comparar precisión y estabilidad entre formatos de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye métricas tipo MMLU, HumanEval o GSM8K, ni comparaciones numéricas con el modelo base. El repair log presenta únicamente métricas internas de estabilización (α de escala, δ aditivo, saturación sigmoide S_b→S_a y deriva 1-Wasserstein W1_b→W1_a) sobre diez tensores, que no constituyen una evaluación de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo GGUF ocupa 118,4 GB, por lo que la cuantización completa no cabe en GPU de consumo y requiere offload.
- Configuración recomendada por el autor para RTX 3060 de 12 GB: offload máximo de pesos MoE a CPU, GPU offload al máximo, seed 42 y MoE Expert Cache de 4096.
- GPU de datacenter (A100, H100) y consumer de gama alta (RTX 4090, 24 GB): probablemente viables con cuantizaciones agresivas y offload parcial, aunque no se aportan cifras de VRAM por cuantización.
- Opciones de despliegue: el formato es GGUF, por lo que es compatible con llama.cpp y derivados (Ollama, LM Studio, KoboldCpp); el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia, pero no se detalla vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF (este) | 35B totales / 3B activos (nombre); 56,4B en metadatos | no disponible | image-text-to-text | apache-2.0 | GGUF en HF, 8474 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / 3B | no disponible | texto (GGUF) | no disponible en la información | GGUF en HF |
| Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF (jan1k) | 35B / 3B | no disponible | texto | no disponible en la información | NVFP4 en HF, recomendado por el autor |

No se dispone de datos de rendimiento comparado entre estas variantes. La comparativa se limita a parámetros, formato y licencia; cualquier afirmación de superioridad del algoritmo Genesis carece de benchmark publicado en la información disponible.

## Limitaciones y advertencias

- Las modificaciones Genesis no están auditadas de forma independiente; el autor no publica evaluación de capacidades tras la "reparación", solo métricas internas de estabilidad numérica.
- Discrepancia entre el nombre del modelo (35B) y los metadatos del Hub (56,4B parámetros); conviene verificar la arquitectura real antes de dimensionar hardware.
- El propio autor advierte que no aporta conocimiento nuevo al modelo; el efecto declarado es de estabilidad y seguimiento de instrucciones, no de mejora de conocimiento.
- Riesgo de alucinación no cuantificado: no hay benchmarks que permitan estimar la tasa de alucinación ni compararla con el base.
- Idiomas limitados a inglés, chino y multilingüe genérico; no se declara soporte específico de castellano.
- Longitud de contexto no documentada, lo que impide planificar cargas de contexto largo con garantías.
- Aunque la licencia es apache-2.0, la cadena de modificaciones (base unsloth → Genesis) conviene revisarla para uso comercial en producción, especialmente por la falta de trazabilidad de los cambios numéricos.
- El repositorio depende de una GPU gratuita (Tesla T4 en Colab) para cuantizar, según el autor, lo que limita la variedad de cuantizaciones oficiales y traslada ese trabajo a terceros.
- El contacto del autor es correo y Telegram personales, sin canal de soporte formal ni issues gestionados en el repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repo BF16 Genesis del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusión importante antes de descargar: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Cuantización NVFP4 recomendada (jan1k): https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Paper parcialmente usado: https://arxiv.org/pdf/2605.29843
- System prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- System prompt profundo: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
