# moeru-ai/Verre-26B-A3B-Preview-1203-LoRA

## Resumen

Verre-26B-A3B-Preview-1203-LoRA es un adaptador LoRA de tipo PEFT publicado por Moeru AI sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No se trata de un modelo completo, sino de un delta de pesos que se compone con el modelo base para producir el checkpoint completo `moeru-ai/Verre-26B-A3B-Preview-1203`. El adaptador está orientado a conversación, roleplay, escritura creativa y generación de contenido sin censura, y conserva la pila multimodal image-text-to-text del modelo original.

El adaptador se entrena exclusivamente sobre las capas de atención en BF16 del modelo base: 24 capas, 120 matrices (`q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj`) con rango `r=32` y `lora_alpha=32`. El resto de la arquitectura del modelo base —los 128 expertos enrutados en NVFP4/MXFP8, los routers, los controladores de bucle, la torre de visión y el especulador DSpark— permanece congelado. Esto reduce drásticamente el tamaño del repositorio (0,1 GB) y permite recomponer los pesos finales aplicando el adaptador sobre el checkpoint base.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de bajo rango sobre un modelo MoE multimodal con contexto y licencia Apache-2.0; por otro, ilustra una técnica de "abliteration" combinada con un posterior "healing" mediante LoRA, donde se parte de un delta de precisión sin censura (`OpenUncensored/Inkling-2-Mini-Uncensored-LoRA`) y se entrena encima un adaptador que recupera capacidades. El modelo base y sus derivados están publicados bajo licencia Apache-2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multimodal con atención de 24 capas y torre de visión |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B-A3B (26B totales, 3B activos) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en BF16; el modelo base admite cuantizaciones NVFP4/MXFP8 en sus expertos y versiones GGUF y GSQ-RCO-GGUF publicadas por separado |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo completo está disponible en safetensors, GGUF y GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, un modelo con arquitectura transformer de mezcla de expertos (MoE) y capacidades multimodales image-text-to-text. El modelo base integra 128 expertos enrutados cuantizados en NVFP4/MXFP8, routers, controladores de bucle ("loop controllers"), una torre de visión y un especulador DSpark para decodificación especulativa. El adaptador LoRA congela todos esos componentes y solo entrena las proyecciones de atención en BF16: 24 capas con 120 matrices y rango 32.

El entrenamiento parte de un delta de "abliteration" de precisión (`OpenUncensored/Inkling-2-Mini-Uncensored-LoRA`, 20 capas de `attn.wo_ud` con `r=2`) que se mantiene congelado como punto de partida; sobre él se entrena el LoRA de atención para recuperar capacidades ("healing"). Para reproducir exactamente los pesos fusionados del checkpoint 1203, la model card indica que deben componerse ambos adaptadores en FP32 antes de convertir a BF16, o bien usar directamente el checkpoint pre-fusionado `moeru-ai/Verre-26B-A3B-Preview-1203`. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que AdairLi2504 colaboró en la recolección y organización de los datos.

## Capacidades

- Generación de texto conversacional multi-turno, con énfasis en roleplay y escritura creativa.
- Generación de contenido sin censura ("uncensored"), gracias al delta de abliteration sobre el que se entrena.
- Procesamiento image-text-to-text heredado del modelo base (torre de visión congelada).
- Soporte multilingüe en chino, inglés, japonés y otros idiomas.
- Razonamiento multi-paso y agentes: heredado del modelo base, no modificado por el adaptador.
- Tool calling / function calling: no documentado específicamente para este adaptador; debe verificarse contra el modelo base.
- Modo "thinking": no disponible en la información proporcionada.
- Decodificación especulativa mediante el especulador DSpark del modelo base (congelado).

## Casos de uso

- Roleplay y personajes conversacionales: el adaptador está entrenado específicamente para mantener personalidad y coherencia en diálogos largos, con contexto multi-turno y sin restricciones de contenido, lo que lo hace adecuado para plataformas de entretenimiento conversacional.
- Escritura creativa asistida: generación de narrativa, guiones y ficción con estilo consistente, aprovechando el ajuste fino sobre datos de creative-writing y la ausencia de filtros de contenido.
- Prototipado rápido de asistentes sin censura: al ser un adaptador de 0,1 GB sobre un modelo Apache-2.0, permite experimentar con variantes de comportamiento sin reentrenar el modelo completo.
- Investigación sobre abliteration y "healing": sirve como caso de estudio reproducible de cómo componer un delta de abliteration con un LoRA de recuperación en FP32 antes de fusionar a BF16.
- Generación multimodal image-text-to-text: descripción de imágenes y conversación sobre contenido visual, heredando la torre de visión del modelo base.
- Despliegue en local con llama.cpp u Ollama: usando las versiones GGUF o GSQ-RCO-GGUF del modelo completo, el adaptador permite distribuir una variante personalizada con huella de almacenamiento mínima.
- Fine-tuning iterativo: al ser un adaptador PEFT, puede servir de base para nuevos LoRA sobre atención sin tocar los expertos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la ficha del modelo completo `moeru-ai/Verre-26B-A3B-Preview-1203` para benchmarks, comparativas y ajustes de muestreo, pero esos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB y puede aplicarse en cualquier equipo que ya cargue el modelo base.
- El modelo base se denomina 26B-A3B: 26B parámetros totales con unos 3B activos, lo que reduce el coste de inferencia frente a un denso de 26B.
- VRAM estimada para el modelo completo: no disponible con precisión; dependerá de la cuantización (NVFP4/MXFP8 en expertos, GGUF y GSQ-RCO-GGUF para despliegue ligero).
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar A100/H100 para BF16 y GPUs de consumo para cuantizaciones GGUF, pero no se confirma.
- Despliegue: llama.cpp y Ollama mencionados por el autor; también Unsloth para tooling. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Verre-26B-A3B-Preview-1203-LoRA | Adaptador sobre 26B-A3B | No disponible | Apache-2.0 | safetensors (PEFT) | Adaptador de atención BF16, orientado a roleplay sin censura |
| thinkingmachines/Inkling-2-Mini | 26B-A3B (según nomenclatura) | No disponible | Apache-2.0 | safetensors, GGUF | Modelo base multimodal MoE |
| OpenUncensored/Inkling-2-Mini-Uncensored-LoRA | Adaptador (r=2, 20 capas) | No disponible | Apache-2.0 | safetensors (PEFT) | Delta de abliteration de precisión usado como punto de partida |
| migtissera/Tess-4.5-26B-A3B | 26B-A3B | No disponible | No disponible | No disponible | Receta de fusión BF16 solo atención citada por el autor |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: requiere el modelo base `Inkling-2-Mini` y, para reproducir los pesos exactos, la composición con el delta de abliteration en FP32.
- El contenido es explícitamente "uncensored": puede generar material sensible, ofensivo o inapropiado; no es apto para despliegues sin moderación externa.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de fidelidad para este adaptador.
- Idiomas documentados limitados a chino, inglés y japonés; el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada en la información disponible.
- Sesgos: no documentados; al entrenarse sobre datos de roleplay y escritura creativa, puede amplificar estereotipos presentes en esos corpus.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue de contenido sin censura puede contravenir normativas locales o términos de plataforma.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-LoRA
- Modelo completo: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203
- GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GGUF
- GSQ-RCO-GGUF: https://huggingface.co/moeru-ai/Verre-26B-A3B-Preview-1203-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LoRA de abliteration: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored-LoRA
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Organización Moeru AI: https://github.com/moeru-ai
- Perfil de Continuity Research: https://huggingface.co/migtissera
- Perfil de AdairLi2504: https://github.com/AdairLi2504
- Unsloth: https://unsloth.ai
