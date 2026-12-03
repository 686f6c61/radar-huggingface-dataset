# moeru-ai/Verre-26B-A3B-Preview-1129-LoRA

## Resumen

Verre-26B-A3B-Preview-1129-LoRA es un adaptador PEFT de tipo LoRA (aproximadamente 67 MB) publicado por Moeru AI sobre el modelo `moeru-ai/Verre-26B-A3B-Preview-1129`, que a su vez deriva de `thinkingmachines/Inkling-2-Mini`. El adaptador se ha entrenado sobre la variante cuantizada a 4 bits de Unsloth (`unsloth/Inkling-2-Mini-unsloth-bnb-4bit`) y está pensado para fusionarse de forma limpia en el checkpoint oficial en BF16 sin descomprimir los expertos nativos NVFP4/MXFP8.

El modelo busca resolver un problema de comportamiento más que de capacidades: elimina cierres estereotipados, avisos no solicitados y tono aleccionador en conversación multilingüe, roleplay, escritura creativa y programación, manteniendo intactas las capacidades del modelo base. Está orientado a un uso conversacional con personalidad definida ("clara, cálida, viva y presente") y funciona mejor sin system prompt.

La relevancia actual reside en su enfoque de post-entrenamiento quirúrgico: solo se adaptan 120 proyecciones de atención en BF16 en las 24 capas, dejando sin tocar el tower de visión, los embeddings, la configuración RoPE de 1M y el especulador DSpark. El modelo base es un MoE de 26B de parámetros totales con 3B activos (según la nomenclatura A3B del nombre), contexto de 1M tokens y pipeline image-text-to-text.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con expertos nativos NVFP4/MXFP8 y atención BF16; incluye tower de visión y especulador DSpark |
| Parametros totales | 26B (según nomenclatura del modelo base) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 1M tokens (configuración RoPE nativa del modelo base) |
| Tipos de cuantizacion | El adaptador es BF16; el modelo base admite NVFP4/MXFP8 nativos y cuantizaciones GGUF publicadas por el autor |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA); el modelo completo se distribuye en safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 (scaling 1.0, dropout 0, bias none) aplicado sobre los módulos `q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `gate_proj` (`o_proj.gate_proj`) en las 24 capas del modelo. En total se adaptan 120 proyecciones de atención en BF16. No se tocan los expertos MoE nativos en NVFP4/MXFP8, el tower de visión, los embeddings, la configuración RoPE de 1M ni el especulador DSpark. El adaptador se entrena sobre `unsloth/Inkling-2-Mini-unsloth-bnb-4bit` y se fusiona en fp32 -> bf16 sobre `thinkingmachines/Inkling-2-Mini`, siguiendo la receta de merge limpio de `migtissera/Tess-4.5-26B-A3B`.

El post-entrenamiento se centra en ajustar el estilo conversacional y la personalidad, no en añadir capacidades nuevas. El modelo base Inkling-2-Mini aporta la arquitectura MoE, el pipeline image-text-to-text, el contexto de 1M tokens y el modo de razonamiento con "reasoning effort" configurable (minimal, low, medium, high, max). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multilingüe con tono claro, cálido y sin avisos no solicitados.
- Roleplay y escritura creativa con personalidad definida y sin cierres estereotipados.
- Programación y respuesta técnica, con temperatura recomendada de 0.6-0.7.
- Razonamiento multi-paso mediante el parámetro `reasoning_effort` (minimal, low, medium, high, max).
- Procesamiento image-text-to-text (hereda el tower de visión del modelo base).
- Contexto largo de hasta 1M tokens (configuración RoPE nativa del modelo base).
- Decodificación especulativa mediante el especulador DSpark del modelo base.
- Soporte multilingüe (etiqueta `multilingual`; se muestra un ejemplo en chino en la model card).
- No se documenta explícitamente soporte de tool calling o function calling en la información disponible.

## Casos de uso

- Asistentes conversacionales con personalidad: el modelo está diseñado para mantener un tono cálido y directo sin advertencias innecesarias, adecuado para productos de chat donde la voz del asistente es parte de la propuesta de valor.
- Roleplay y narrativa interactiva: la temperatura recomendada de 0.85 y el modo `reasoning_effort=minimal` favorecen respuestas ágiles y creativas en sesiones multi-turno.
- Escritura creativa asistida: generación de ficción, diálogos y borradores con estilo consistente y sin cierres formulaicos.
- Asistencia a programación: con temperatura 0.6-0.7 y `reasoning_effort` low/medium, puede integrarse en editores o pipelines para explicar código, generar fragmentos y responder dudas técnicas.
- Análisis de imágenes con texto: al heredar el pipeline image-text-to-text, permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos visuales.
- Procesamiento de documentos largos: el contexto de 1M tokens del modelo base permite resumir o consultar corpus extensos en una sola pasada.
- Razonamiento profundo en tareas técnicas: con `reasoning_effort` high/max y `max_new_tokens >= 16384` puede abordar problemas de varios pasos que requieren cadenas de pensamiento largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la model card del modelo completo y al blog de lanzamiento para comparativas cualitativas (10 comparaciones multilingües lado a lado contra `Inkling-2-Mini`), pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 67 MB y requiere cargar el modelo base para su uso.
- El modelo completo publicado pesa 20,2 GB, pensado para servir con vLLM.
- Existen cuantizaciones GGUF publicadas para `llama.cpp` (incluye `mmproj` y DSpark).
- Para cargar el adaptador con Unsloth/PEFT se recomienda `load_in_4bit=True` y `max_seq_length=8192` según el ejemplo de la model card.
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del checkpoint completo (20,2 GB) sugiere que la inferencia en BF16 requiere al menos ~40 GB, mientras que las versiones cuantizadas GGUF podrían caber en GPUs de consumo, aunque no se confirma en la información disponible.
- GPUs recomendadas: no disponible de forma explícita; el autor menciona vLLM para el modelo completo.
- Opciones de despliegue: vLLM (modelo completo), `llama.cpp` (GGUF), Unsloth/PEFT (adaptador).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Verre-26B-A3B-Preview-1129 (LoRA) | 26B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (adaptador, modelo completo y GGUF) | Post-entrenamiento de estilo sobre Inkling-2-Mini |
| Inkling-2-Mini (base) | 26B totales / 3B activos | 1M | Apache 2.0 | Hugging Face (thinkingmachines) | Modelo base sin el ajuste de personalidad de Verre |
| Tess-4.5-26B-A3B | 26B totales / 3B activos | no disponible | no disponible | Hugging Face (migtissera) | Referencia de la receta de merge limpio citada por el autor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks cuantitativos; el rendimiento debe validarse empíricamente antes de usarlo en producción.
- El adaptador está pensado para funcionar sin system prompt; su comportamiento puede degradarse si se le impone uno.
- El ajuste se centra en estilo y personalidad, por lo que puede alterar respuestas en dominios sensibles donde se esperan advertencias o descargos (el modelo elimina avisos no solicitados).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El contexto de 1M tokens hereda las limitaciones del modelo base; no se detalla su degradación efectiva a longitudes extremas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` para uso comercial.
- El adaptador requiere cargar el modelo base, lo que implica los requisitos de hardware del checkpoint completo o de sus cuantizaciones.
- No se documenta soporte explícito de tool calling, lo que limita su uso en pipelines de agentes que dependan de function calling.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-LoRA
- Modelo completo: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129
- Cuantizaciones GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1129-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base de entrenamiento (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-unsloth-bnb-4bit
- Referencia de merge limpio: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Repositorio Moeru AI: https://github.com/moeru-ai
- Blog de lanzamiento: https://blog.moeru.ai/introducing-verre/
- Organización Thinking Machines Lab: https://huggingface.co/thinkingmachines
- Unsloth: https://unsloth.ai
