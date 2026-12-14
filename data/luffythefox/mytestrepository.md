# LuffyTheFox/MyTestRepository

## Resumen

Qwen4-35B-A3B-Genesis es una reconstrucción numérica del modelo base Qwen4-35B-A3B en formato GGUF, publicada por el usuario LuffyTheFox bajo el identificador LuffyTheFox/MyTestRepository. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor aplica un algoritmo propio denominado Genesis, que actúa sobre los bytes de los tensores para corregir desajustes de escala, saturación de pesos, deriva de medias y bloques de ceros no dispersos, sin reentrenar. El objetivo declarado es estabilizar las operaciones matriciales entre tensores durante la inferencia para que el modelo responda con más fidelidad a las instrucciones del system prompt.

El modelo hereda la arquitectura del Qwen4-35B-A3B original: un transformer híbrido con mezcla de expertos (MoE) que combina capas de atención con capas de estado espacial (SSM, visibles en tensores como ssm_conv1d), y con capacidades multimodales de image-text-to-text. Los metadatos del Hub indican 56.376.690.560 parámetros totales de pesos y un repositorio de 118,4 GB, lo que sugiere pesos en BF16 con algún componente adicional. El pipeline declarado es image-text-to-text y los idiomas soportados son inglés, chino y multilingüe.

La relevancia de esta ficha es doble: por un lado documenta una técnica poco ortodoxa de "cirugía numérica" sobre pesos publicados; por otro, sirve de advertencia sobre las limitaciones de trazabilidad cuando la model card no aporta datos de entrenamiento, benchmarks ni verificación independiente. La licencia declarada es Apache 2.0 y el modelo base es unsloth/Qwen4-35B-A3B-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y capas SSM (mezcla atención/estado espacial), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y F32 en los tensores reparados; se recomienda un quant NVFP4 externo; no se publican otros GGUF en este repo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 118,4 GB); el modelo base también en GGUF |
| Libreria | hermes |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Fecha de creación / actualización | 2026-11-24 / 2026-12-11 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen4-35B-A3B: un transformer con mezcla de expertos que, según los nombres de tensores del registro de reparación (hc_attn_up, hc_ffn_up, ssm_conv1d), incorpora capas de atención, capas feed-forward de expertos y capas de convolución de estado espacial. La presencia de ssm_conv1d en los bloques 20, 33 y 36 apunta a un diseño híbrido que alterna atención con SSM, aunque la model card no detalla la proporción ni el orden de las capas. El pipeline image-text-to-text confirma que el modelo acepta entradas de imagen y texto.

No hay información sobre el entrenamiento original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO. Lo único documentado es el post-procesado Genesis, que el autor describe como una reconstrucción estadística que restaura bloques corruptos, ajusta escalas (factor α acotado a [0,01, 100]), corrige la saturación sigmoide y reduce la deriva de CDF (distancia de Wasserstein) respecto a tensores pares, todo ello con un presupuesto declarado de variación del 1 % en la norma de Frobenius. El autor menciona el uso parcial del paper arXiv:2605.29843 y una base tensorial "normalized-sylvester-walsh-hadamard". No se aporta validación independiente de estas afirmaciones.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de system prompt y plantillas específicas (System_Prompt_Base.txt y System_Prompt_Deep.txt).
- Razonamiento con modo thinking controlable mediante los parámetros reasoning_effort (niveles xhigh y otros) y preserve_thinking; por defecto opera en reasoning_effort=high con preserve_thinking activado.
- Procesamiento multimodal image-text-to-text: acepta imágenes junto a texto según el pipeline declarado.
- Capacidades multilingües limitadas a inglés, chino y etiqueta "multilingual" sin detalle de cobertura.
- Uso conversacional y de rol (roleplay) según indica el autor, con instrucciones en lenguaje natural.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento agéntico multi-paso en la información disponible.
- No se documenta soporte de audio.

## Casos de uso

- Asistente conversacional con imágenes: el pipeline image-text-to-text permite construir un chatbot que reciba capturas o fotografías y responda en inglés o chino, aprovechando el modo thinking para respuestas razonadas.
- Roleplay y simulación de personajes: el autor indica que las instrucciones naturales en lenguaje humano funcionan bien para roleplay, y ofrece plantillas de system prompt específicas para este fin.
- Generación de texto en chino e inglés: útil para equipos que necesiten un modelo bilingüe con licencia Apache 2.0 y despliegue local en GGUF.
- Experimentación con cuantización extrema: el repo recomienda un quant NVFP4 externo y ofrece ajustes para RTX 3060 de 12 GB, lo que lo hace apto para probar técnicas de cuantización en hardware de consumo.
- Investigación sobre estabilidad numérica de pesos: el registro de reparación (α, δ, saturación sigmoide, deriva de Wasserstein) sirve como caso de estudio para quienes investigan cirugía de pesos y su efecto en la fidelidad al prompt.
- Despliegue en estaciones de trabajo con VRAM limitada: con offload máximo de pesos MoE a CPU, caché de expertos de 4096 y seed 42, el autor documenta un flujo funcional en una GPU consumer de 12 GB.
- Evaluación comparativa de variantes GGUF: al existir un quant NVFP4 recomendado por un tercero (jan1k), se puede comparar el comportamiento del BF16 reparado frente al cuantizado en tareas de instrucción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 56,4 mil millones de parámetros, en BF16 el peso completo ronda los 113 GB; en el quant NVFP4 recomendado el tamaño sería sustancialmente menor, pero no se especifica.
- El autor documenta un flujo funcional en una RTX 3060 de 12 GB forzando el máximo de capas MoE a CPU, offload máximo de GPU, seed 42 y MoE Expert Cache de 4096.
- GPU recomendadas: no disponibles en la información. Por tamaño, un despliegue íntegro en GPU requeriría aceleradores de clase A100/H100 de 80 GB o múltiples GPU; no se confirma.
- Cabe en GPU consumer solo con offload parcial a CPU y cuantización agresiva (caso documentado: RTX 3060 12 GB).
- Opciones de despliegue: formato GGUF, compatible con llama.cpp y derivados; la librería declarada es hermes. No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Genesis (este repo) | 56,4B totales (activos no disponibles) | no disponible | Apache 2.0 | GGUF | Reconstrucción numérica sin reentrenamiento; multimodal |
| unsloth/Qwen4-35B-A3B-GGUF (base) | mismos pesos base | no disponible | Apache 2.0 (heredada) | GGUF | Modelo de referencia sin la reparación Genesis |
| Quant NVFP4 de jan1k | derivado del mismo base | no disponible | no disponible | GGUF NVFP4 | Cuantización recomendada por el autor de esta ficha |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación independiente que respalden las mejoras declaradas por el algoritmo Genesis; las afirmaciones del autor sobre estabilidad y fidelidad al system prompt no están verificadas.
- El modelo no se ha reentrenado: cualquier conocimiento, sesgo o limitación del Qwen4-35B-A3B original persiste, y la reparación numérica no corrige sesgos de datos.
- Riesgo de alucinación no cuantificado; al no haber evaluación publicada, no puede descartarse que la modificación de pesos introduzca degradaciones en dominios específicos.
- Idiomas documentados solo en, zh y "multilingual" sin detalle; el soporte de español no está confirmado.
- Longitud de contexto no especificada, lo que impide planificar cargas de trabajo con ventanas largas.
- El repositorio mezcla el identificador MyTestRepository con el título Qwen4-35B-A3B-Genesis-BF16-GGUF y enlaza a discusiones y archivos de otro repositorio, lo que dificulta la trazabilidad de los artefactos.
- El autor no publica cuantizaciones adicionales por limitaciones de disco y red; la recomendación de un quant NVFP4 de un tercero implica dependencia de un artefacto externo no auditado en esta ficha.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero conviene verificar la licencia del modelo base y de los artefactos de terceros recomendados antes de producción.
- La fecha de creación (2026-11-24) y el identificador del paper (arXiv:2605.29843) deben tratarse con cautela: no se ha verificado su existencia ni su contenido en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuffyTheFox/MyTestRepository
- Repositorio del autor citado en la model card: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Discusión importante antes de descargar: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/discussions/3
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Quant NVFP4 recomendado: https://huggingface.co/jan1k/Qwen4-35B-A3B-Genesis-Hadamard-NVFP4-GGUF
- Paper parcialmente utilizado: https://arxiv.org/pdf/2605.29843
- Plantilla de system prompt base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla de system prompt profunda: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Contacto del autor: luffythefox@mail.ru (Telegram: @LuffyTheFox)
