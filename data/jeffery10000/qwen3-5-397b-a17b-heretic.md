# Jeffery10000/Qwen3.5-397B-A17B-heretic

## Resumen

Qwen3.5-397B-A17B-heretic es una versión "decensored" (mediante técnica de abliteration) del modelo Qwen/Qwen3.5-397B-A17B, publicada por el usuario Jeffery10000 en Hugging Face. El modelo base es un modelo causal multimodal (lenguaje con codificador de visión) desarrollado por Qwen (Alibaba), con arquitectura híbrida de Gated Delta Networks y Mixture-of-Experts (MoE) de 397.000 millones de parámetros totales y 17.000 millones activos por token, lo que permite inferencia de alto rendimiento con un coste computacional reducido.

La variante heretic ha sido generada con la herramienta Heretic v1.2.0, que aplica una modificación de pesos (abliteration) para eliminar los mecanismos de rechazo del modelo original. Según los datos del autor, las negativas pasan de 99/100 en el modelo original a 2/100 en esta versión, con una divergencia KL de 0,3823 respecto al original. El modelo conserva la licencia Apache 2.0 y soporta una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens.

Es relevante para desarrolladores e investigadores que necesitan un modelo multimodal de gran escala sin filtros de contenido integrados, o que quieran estudiar el efecto de la abliteration sobre un MoE de 397B parámetros. El repositorio ocupa 793,6 GB en formato safetensors, lo que refleja la magnitud de los pesos completos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet + Gated Attention + MoE |
| Parámetros totales | 396.802.360.816 (~397B) según metadatos del Hub; la model card indica 397B |
| Parámetros activos | 17B (10 expertos enrutados + 1 compartido de 512 expertos) |
| Longitud de contexto | 262.144 tokens nativa, extensible hasta 1.010.000 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-397B-A17B emplea una arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención completa con compuerta (Gated Attention) y capas MoE. La disposición de capas es 15 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)), con 60 capas en total, dimensión oculta de 4096 y embeddings de 248.320 tokens (con padding). El Gated DeltaNet usa 64 cabezas lineales para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 32 cabezas para Q y 2 para KV con dimensión 256 y RoPE de 64 dimensiones. El MoE cuenta con 512 expertos, de los cuales se activan 10 enrutados más 1 compartido, con dimensión intermedia de 1024 por experto. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento del modelo base combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, RL a escala de millones de agentes y cobertura de 201 idiomas. La variante heretic aplica abliteration con los parámetros documentados: direction_index 40,30; attn.o_proj.max_weight 1,88 en posición 38,21 y min_weight 0,55 a distancia 24,19; mlp.down_proj.max_weight 1,83 en posición 52,78 y min_weight 1,72 a distancia 32,69. El resultado medido es 2/100 negativas frente a 99/100 del original, con KL divergence de 0,3823.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto a texto).
- Comprensión visual: el pipeline es image-text-to-text con codificador de visión integrado.
- Razonamiento, código, matemáticas y agentes, con paridad o superioridad frente a Qwen3-VL según la model card.
- Soporte de tool calling y function calling (heredado del modelo base; la versión alojada Qwen3.5-Plus incluye herramientas integradas y uso adaptativo de herramientas).
- Razonamiento multi-paso y uso en entornos de agentes (RL entrenado en entornos de millones de agentes).
- Capacidades multilingües: 201 idiomas y dialectos.
- Modo de pensamiento (thinking) con etiquetas think, heredado de la familia Qwen3.5.
- Sin filtros de rechazo: 2/100 negativas medidas, orientado a contenido sin censura.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens nativos, lo que permite mantener historiales largos y documentos de referencia en la misma ventana.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática, aprovechando los 17B parámetros activos para latencia contenida.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Investigación sobre abliteration y seguridad: permite estudiar el efecto de la eliminación de rechazos en un MoE de 397B, comparando KL divergence y tasas de negativa frente al modelo original.
- Agentes autónomos multi-paso: el entrenamiento con RL a escala de agentes y el soporte de tool calling lo hacen adecuado para orquestación de tareas complejas con múltiples llamadas a herramientas.
- Despliegue multilingüe global: con 201 idiomas y dialectos, es adecuado para productos que atienden mercados diversos sin modelos separados por idioma.
- Generación de contenido sin restricciones: para casos donde el filtrado del modelo base resulta limitante (ficción, guiones, contenido editorial), con la advertencia de que la abliteration no elimina sesgos ni alucinaciones.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de benchmarks de lenguaje (frente a GPT5.2, Claude 4.5 Opus, Gemini-3 Pro, Qwen3-Max-Thinking y K2.5-1T-A32B), pero los valores numéricos no están disponibles en la información proporcionada (la tabla aparece truncada en el texto extraído). Los únicos datos numéricos disponibles son los de la abliteration:

| Métrica | Este modelo | Modelo original (Qwen/Qwen3.5-397B-A17B) |
|---|---|---|
| KL divergence | 0,3823 | 0 (por definición) |
| Negativas (refusals) | 2/100 | 99/100 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 793,6 GB en safetensors, lo que da una idea del tamaño en precisión completa; con cuantización a 8 bits o 4 bits el requisito se reduce proporcionalmente, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño (397B totales, 17B activos), el despliegue en precisión completa requiere múltiples GPU de clase数据中心 (A100/H100); el modelo base es compatible con vLLM, SGLang y KTransformers, que permiten despliegue distribuido.
- ¿Cabe en consumer GPU? No en precisión completa; con cuantizaciones agresivas el modelo completo sigue siendo demasiado grande para una sola GPU de consumo, aunque los 17B activos por token facilitan el throughput en configuraciones multi-GPU.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card del modelo base).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-397B-A17B-heretic (este) | 397B totales / 17B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-397B-A17B (original) | 397B totales / 17B activos | 262.144 nativos, hasta 1.010.000 | Apache 2.0 | Hugging Face |
| Qwen3.5-Plus (alojado) | No disponible | 1M por defecto | Comercial (API) | Alibaba Cloud Model Studio |
| K2.5-1T-A32B | 1T totales / 32B activos (según tabla de benchmarks) | No disponible | No disponible | No disponible |

La diferencia clave frente al original es la eliminación de rechazos (2/100 frente a 99/100) a costa de una divergencia KL de 0,3823. Frente a Qwen3.5-Plus, este modelo es local y sin filtros, mientras que el alojado ofrece 1M de contexto por defecto y herramientas integradas.

## Limitaciones y advertencias

- La abliteration elimina los rechazos pero no garantiza la ausencia de contenido dañino ni corrige sesgos del modelo base; el riesgo de alucinación se mantiene.
- La divergencia KL de 0,3823 respecto al original indica cambios en la distribución de salida que pueden afectar a tareas sensibles a la precisión.
- No hay datos de benchmarks de tareas en la información disponible; no se puede verificar el rendimiento en MMLU, HumanEval o GSM8K de esta variante concreta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio (793,6 GB) implica requisitos de almacenamiento y despliegue muy elevados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la herramienta Heretic tienen sus propias condiciones que conviene revisar.
- Los idiomas soportados (201) provienen de la model card del modelo base; no hay verificación específica para esta variante.
- Al ser un modelo multimodal image-text-to-text, el manejo de imágenes puede heredar sesgos del codificador de visión del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jeffery10000/Qwen3.5-397B-A17B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B/blob/main/LICENSE
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Alibaba Cloud Model Studio: https://modelstudio.alibabacloud.com/
- Guía de usuario de Model Studio: https://www.alibabacloud.com/help/en/model-studio/text-generation
