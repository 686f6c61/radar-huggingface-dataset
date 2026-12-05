# ghostinthekernel/Anything-2.5-8B-LoRA

## Resumen

Anything-2.5-8B-LoRA es un adaptador LoRA de ajuste fino publicado por el usuario ghostinthekernel sobre el modelo base mlabonne/Qwen3-8B-abliterated, que a su vez deriva del Qwen3-8B de Alibaba. El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no el modelo completo, por lo que para su uso es necesario cargar primero el modelo base y aplicar el adaptador con PEFT o Unsloth. La model card es mínima: no documenta el dataset de entrenamiento, el número de pasos, la tasa de aprendizaje ni los hiperparámetros empleados.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con aproximadamente 8.200 millones de parámetros y una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN según la familia Qwen3). Al estar construido sobre una variante "abliterated", el modelo base ha sido modificado para eliminar los mecanismos de rechazo, lo que tiene implicaciones directas sobre su comportamiento en producción y su alineamiento de seguridad.

La relevancia de esta ficha es doble: por un lado documenta un adaptador de nicho con cero descargas y sin evaluación publicada; por otro, sirve como ejemplo de la cadena de derivaciones que proliferan en Hugging Face (Qwen3-8B → abliterated → LoRA), donde cada paso añade opacidad sobre los datos y el comportamiento final del modelo. Cualquier evaluación rigurosa debe partir del modelo base y tratar este adaptador como un ajuste de comportamiento no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), adaptador LoRA sobre modelo base |
| Parametros totales | ~8.200 millones (modelo base Qwen3-8B); adaptador LoRA de ~0,2 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-8B; extensible a 131.072 con YaRN (no verificado en este adaptador) |
| Tipos de cuantizacion | No disponible en el repositorio (el adaptador se distribuye en safetensors; admite cuantizacion del modelo base fusionado a GGUF/AWQ/GPTQ mediante herramientas externas) |
| Idiomas soportados | Inglés (declarado en la model card); el modelo base Qwen3 es multilingüe, pero el ajuste no documenta cobertura |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); requiere el modelo base en safetensors para fusionar |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mlabonne/Qwen3-8B-abliterated, un modelo derivado de Qwen3-8B. Qwen3-8B es un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE). La variante "abliterated" del modelo base se obtiene mediante técnicas de dirección de rechazo (refusal direction ablation), que eliminan selectivamente la dirección latente asociada a respuestas de negación, alterando el comportamiento de seguridad sin reentrenar el modelo completo.

El entrenamiento del LoRA se realizó con Unsloth, según indica la model card, lo que reduce el coste computacional y el uso de memoria frente a un ajuste fino convencional. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO, la configuración de rango y alpha del adaptador, ni la duración del entrenamiento. Tampoco se documenta ninguna innovación técnica adicional más allá del uso de Unsloth y la ablación heredada del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3-8B.
- Generación de código y matemáticas a nivel de un modelo de 8B (sin evaluación específica del adaptador).
- Modo "thinking" de Qwen3 mediante etiquetas think, si el adaptador no lo ha degradado (no verificado).
- Soporte de tool calling y function calling heredado del modelo base (no validado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso teóricas, dependientes de la preservación de las capacidades del base.
- Multilingüismo potencial del base Qwen3, aunque la model card solo declara inglés.
- Ausencia de mecanismos de rechazo por la ablación del modelo base (comportamiento sin filtros de seguridad).

## Casos de uso

- Investigación sobre alineamiento y seguridad: el adaptador permite estudiar cómo un ajuste LoRA adicional modifica el comportamiento de un modelo previamente abliterated, comparando respuestas antes y después del ajuste en conjuntos de prompts de evaluación.
- Experimentación con ajuste fino eficiente: sirve como ejemplo práctico de pipeline Unsloth + PEFT para desarrolladores que quieran replicar el flujo con sus propios datos sobre Qwen3-8B.
- Generación de texto creativo sin restricciones: para entornos controlados de escritura fiction o role-play donde se busca un modelo sin rechazos, siempre con supervisión humana.
- Base para nuevos adaptadores: al ser un LoRA pequeño (0,2 GB), puede servir como punto de partida para experimentos de composición de adaptadores (LoRA stacking) en investigación.
- Evaluación comparativa de derivaciones: útil para medir la degradación o deriva de capacidades a lo largo de la cadena Qwen3-8B → abliterated → LoRA en tareas estándar como MMLU o GSM8K.
- Prototipado interno en inglés: para pruebas de concepto de generación de texto en inglés en entornos de desarrollo, dado que la model card solo declara ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, y el repositorio no contiene informes de evaluación.

## Requisitos de hardware

- VRAM para inferencia del modelo base fusionado en FP16: aproximadamente 16 GB (8.200 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM en cuantización de 8 bits: ~9-10 GB; en 4 bits (GPTQ/AWQ/GGUF Q4): ~5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado o 8 bits; RTX 3090/4080 para cuantización 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti Super con cuantización 4 bits; en 6-8 GB solo con cuantizaciones agresivas y contexto reducido.
- Opciones de despliegue: vLLM y TGI tras fusionar el adaptador con el base; llama.cpp y Ollama requiriendo conversión a GGUF del modelo fusionado; PEFT para carga dinámica del adaptador sin fusionar.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y el backend. No hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Anything-2.5-8B-LoRA | ~8,2B (base) + LoRA | 32.768 (base) | Apache 2.0 | Hugging Face, 0 descargas | Adaptador sin evaluación; base abliterated |
| Qwen3-8B (original) | ~8,2B | 32.768 (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo oficial con benchmarks publicados y alineamiento estándar |
| mlabonne/Qwen3-8B-abliterated | ~8,2B | 32.768 | Apache 2.0 | Hugging Face | Base de este adaptador; sin filtros de rechazo |
| Llama 3.1 8B Instruct | ~8B | 131.072 | Llama 3.1 Community License | Hugging Face, Meta | Alternativa de tamaño similar con licencia más restrictiva |

## Limitaciones y advertencias

- Ausencia de evaluación: no hay benchmarks, ni evaluación de seguridad, ni comparación con el modelo base; el rendimiento real del adaptador es desconocido.
- Modelo base abliterated: la eliminación de la dirección de rechazo implica que el modelo puede generar contenido dañino, ilegal o explícitamente inseguro sin filtros; no apto para aplicaciones orientadas al público sin capas de moderación externas.
- Datos de entrenamiento no documentados: se desconoce qué datos se usaron para el LoRA, lo que impide evaluar sesgos introducidos y riesgo de sobreajuste.
- Idiomas: la model card solo declara inglés; el multilingüismo del base puede haberse degradado tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo derivado y su conformidad regulatoria.
- Riesgo de alucinación: inherente a los modelos de 8B, agravado por la falta de evaluación del ajuste.
- Cero adopción: 0 descargas y 0 likes en el momento de la ficha, sin issues ni discusiones que permitan validar su funcionamiento.
- Requiere fusionar el adaptador con el modelo base para su uso en la mayoría de backends de producción (vLLM, TGI, llama.cpp), lo que añade un paso operativo y posibles errores de compatibilidad de versión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostinthekernel/Anything-2.5-8B-LoRA
- Modelo base del adaptador: https://huggingface.co/mlabonne/Qwen3-8B-abliterated
- Modelo original Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Unsloth (framework de entrenamiento): https://github.com/unslothai/unsloth
