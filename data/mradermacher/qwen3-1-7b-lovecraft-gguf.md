# mradermacher/qwen3-1.7b-lovecraft-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF estáticas del modelo IzonIcty/qwen3-1.7b-lovecraft, un ajuste fino (LoRA/QLoRA) de Qwen3 de 1.700 millones de parámetros orientado a la generación de texto con estilo literario de H. P. Lovecraft en inglés. El autor de las cuantizaciones es mradermacher, un conocido publicador de versiones GGUF de modelos open source, mientras que el modelo base afinado pertenece a IzonIcty. El modelo original pesa 1.720.574.976 parámetros en safetensors y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un ajuste fino de estilo en hardware muy modesto: las cuantizaciones van desde 0,9 GB (Q2_K) hasta 3,5 GB (f16), lo que lo hace apto para GPU de consumo, portátiles e incluso CPU. Está pensado para escritura creativa, roleplay y generación de prosa atmosférica, no para tareas de razonamiento o código de alta exigencia.

Al tratarse de una cuantización de un LoRA sobre una base pequeña, sus capacidades heredan las de Qwen3-1.7B pero moduladas hacia el estilo lovecraftiano; conviene evaluarlo específicamente en ese dominio antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B, no disponible el detalle exacto en la información proporcionada) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-1.7B; consultar model card del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Sobre esa base se aplicó un ajuste fino con LoRA/QLoRA (según las etiquetas de la model card: lora, qlora, mlx, style, lovecraft) para inducir un estilo de escritura que imita la prosa de H. P. Lovecraft en inglés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Las cuantizaciones publicadas por mradermacher son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y se generaron con llama.cpp a partir del modelo base en Hugging Face. Existe además una variante con cuantizaciones ponderadas/imatrix en el repositorio hermano qwen3-1.7b-lovecraft-i1-GGUF. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá de las propias del modelo Qwen3 base.

## Capacidades
- Generación de texto en inglés con estilo literario lovecraftiano: prosa atmosférica, descripciones de horror cósmico, vocabulario arcaizante.
- Escritura creativa y narrativa: relatos, fragmentos, diálogos con tono consistente.
- Roleplay y personajes con voz estilizada.
- Conversación multi-turno (etiqueta conversational en el repo).
- Hereda del Qwen3-1.7B base capacidades generales de comprensión y generación, aunque el ajuste de estilo puede degradar el rendimiento en tareas neutras.
- Soporte de tool calling / function calling: no disponible de forma específica para este ajuste (depende del modelo base; no verificado).
- Capacidades de agente y razonamiento multi-paso: no garantizadas en un ajuste de estilo de 1.7B.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking (etiquetas think): no documentado para este ajuste.

## Casos de uso
- Generación de ficción de terror cósmico: el modelo produce prosa con registro y vocabulario lovecraftianos de forma consistente, útil para borradores de relatos o ambientación de juegos de rol.
- Roleplay narrativo en videojuegos o experiencias interactivas: puede dar voz a entidades cósmicas o narradores con tono adecuado, con latencia baja al ejecutarse en GPU de consumo.
- Prototipado creativo en local: al caber en menos de 2 GB en Q4_K_M, permite iterar guiones y textos en portátiles sin conexión.
- Generación de descripciones para mods y contenido de ambientación: textos de lore, descripciones de objetos y diálogos para juegos indie con temática de horror.
- Asistente de escritura estilística: reescritura o continuación de pasajes con un tono concreto, integrable en editores vía llama.cpp u Ollama.
- Experimentación académica con ajustes de estilo: caso de estudio de LoRA/QLoRA sobre modelos pequeños para transferencia de estilo, con cuantizaciones listas para reproducir.
- Demos y chatbots temáticos: despliegue rápido en endpoints compatibles (endpoints_compatible) para pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1 GB con Q2_K, ~1,2 GB con Q4_K_M (recomendado), ~1,5 GB con Q6_K, ~1,9 GB con Q8_0 y ~3,5 GB con f16 (más overhead de contexto).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan con holgura y permiten contextos largos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU discreta moderna e incluso en iGPU con memoria unificada; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un modelo de 1.7B en GPU moderna se espera decodificación muy rápida, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3-1.7b-lovecraft-GGUF (este) | 1,72 B | No disponible | Apache 2.0 | GGUF | Ajuste de estilo lovecraftiano en inglés |
| Qwen3-1.7B (base) | 1,72 B | No disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista, sin estilo |
| Qwen3-1.7B-i1-GGUF (mradermacher) | 1,72 B | No disponible | Apache 2.0 | GGUF (imatrix) | Misma base, cuantización ponderada |
| Modelos de estilo de 7B+ (no disponible) | — | — | — | — | No se dispone de comparativas publicadas para este ajuste |

La comparación directa con alternativas de estilo de mayor tamaño no está disponible en la información proporcionada. Frente al Qwen3-1.7B base, la diferencia principal es la especialización estilística, a costa de posible pérdida de generalidad.

## Limitaciones y advertencias
- Sesgos conocidos: al estar entrenado para imitar a Lovecraft, puede reproducir tópicos, vocabulario y sensibilidades del autor original (incluidos sesgos históricos y culturales de su obra).
- Riesgo de alucinación: alto en tareas factuales, ya que el ajuste prioriza estilo sobre precisión; no recomendado para preguntas de conocimiento.
- Limitaciones de contexto o idioma: solo inglés; el contexto efectivo no está documentado en esta ficha y debe consultarse en el modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3 y las condiciones del ajuste de IzonIcty.
- Caveat para producción: es un ajuste de estilo sobre un modelo de 1.7B; el rendimiento en razonamiento, código y matemáticas será inferior al de modelos mayores y puede degradarse respecto al base.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para calidad.
- No hay métricas publicadas de calidad estilística ni de fidelidad al autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/qwen3-1.7b-lovecraft-GGUF
- Modelo base afinado: https://huggingface.co/IzonIcty/qwen3-1.7b-lovecraft
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/qwen3-1.7b-lovecraft-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#qwen3-1.7b-lovecraft-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de comparación de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
