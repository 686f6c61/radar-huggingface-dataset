# glossia/Rambley-V2.1-350M-Pretrain

## Resumen

Rambley-V2.1-350M-Pretrain es un modelo de lenguaje de tipo transformer decoder-only con 348.583.480 parámetros, desarrollado por el colectivo glossia. Se trata de un modelo base (pretrain) entrenado desde cero sobre aproximadamente 12.900 millones de tokens procedentes de DCLM-Edu, UltraData-Math, subconjuntos filtrados de Common Pile (YouTube y LibreTexts) y el dataset propio picl-text. El modelo se publica como paso intermedio antes del ajuste final (midtrain/base), disponible en glossia/Rambley-V2.1-350M.

La relevancia de este modelo no reside en su escala, sino en su arquitectura: incorpora innovaciones poco habituales en modelos de este tamaño, como atención con puertas por cabeza, sumideros de atención aprendidos, un patrón de atención híbrido SWA:SWA:GQA con ventana deslizante de 128 tokens, embeddings posicionales HoPE y un esquema de optimización dual con Muon y AdamW. Además, el 60% del presupuesto de tokens se dedicó a pretraining a nivel de parche, una técnica experimental que busca mejorar la eficiencia del aprendizaje.

Con 2.048 tokens de contexto nativo y licencia CC BY-SA 4.0, el modelo está orientado a investigación y experimentación con arquitecturas eficientes de pequeño tamaño, más que a despliegues de producción generalistas. Su rendimiento en benchmarks de conocimiento y razonamiento es propio de un modelo de 350M en fase de pretraining.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con SwiGLU, headwise gated attention, attention sinks, patrón SWA:SWA:GQA y HoPE |
| Parámetros totales | 348.583.480 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (nativo); ventana deslizante de 128 tokens |
| Tipos de cuantización | No disponible (pesos en bfloat16; safetensors) |
| Idiomas soportados | No disponible |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (custom_code; requiere cargar código propio) |

## Arquitectura y entrenamiento

El modelo emplea un transformer decoder-only con MLPs SwiGLU de tamaño intermedio 2,5x, atención con puertas por cabeza (headwise en lugar de elementwise para ahorrar parámetros en las familias pequeñas), sumideros de atención aprendidos en cada cabeza y un patrón de atención SWA:SWA:GQA donde las dos primeras capas usan atención de ventana deslizante y la última se fuerza a GQA. La ventana deslizante es de 128 tokens y el contexto nativo de 2.048. Los embeddings posicionales son HoPE, aplicados tanto a capas SWA como GQA.

El entrenamiento consumió aproximadamente 12.900 millones de tokens con una mezcla de DCLM-Edu, UltraData-Math, common-pile/youtube_filtered, common-pile/libretexts_filtered y glossia/picl-text. El 60% del presupuesto de tokens se destinó a pretraining a nivel de parche. La optimización combina Muon con LR 0,02 y restricciones de norma de pesos Hyperball para matrices, y AdamW con LR 0,002 sin weight decay ni Hyperball para embeddings, vectores y normas. El código de pretraining está basado en OLMo-core (fork en code.allura.moe). No se documenta fase de RLHF, DPO ni ajuste por instrucciones en esta versión.

## Capacidades

- Generación de texto autoregresiva a nivel de modelo base: continuación de secuencias, no diálogo instruido.
- Razonamiento matemático elemental: el benchmark arithmark-3 evalúa continuación de problemas de aritmética de primaria (sumas, restas, fracciones, geometría, medidas).
- Comprensión lectora básica y sentido común: evaluado en ARC, HellaSwag y PIQA.
- Capacidad multilingüe: no documentada; los datasets son mayoritariamente en inglés.
- Tool calling / function calling: no soportado (modelo base sin ajuste).
- Agentes y razonamiento multi-paso: no soportado de forma nativa.
- Modo thinking, visión o audio: no disponible.
- Eficiencia arquitectónica: SWA de 128 tokens y attention sinks permiten inferencia con memoria de atención reducida.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas para estudiar el efecto de headwise gating, attention sinks y HoPE en modelos pequeños, comparando con variantes sin estas técnicas.
- Experimentos de pretraining a nivel de parche: permite reproducir y analizar el impacto de dedicar el 60% de tokens a esta modalidad, ya que el código OLMo-core está publicado.
- Fine-tuning académico con presupuesto reducido: con 348M parámetros y 0,7 GB de pesos, se puede ajustar en una sola GPU consumer para tareas de clasificación o generación de dominio específico.
- Evaluación de técnicas de optimización: la combinación Muon + AdamW con Hyperball es replicable y el modelo sirve para medir su estabilidad y convergencia en escala pequeña.
- Generación de texto educativo de dominio acotado: dado el peso de DCLM-Edu y UltraData-Math, es adecuado para continuar textos didácticos o problemas matemáticos elementales tras un fine-tuning específico.
- Base para destilación: al ser un modelo base pequeño y con licencia permisiva (con atribución y share-alike), puede emplearse como estudiante en pipelines de destilación desde modelos mayores.
- Prototipado rápido en local: su tamaño permite iterar en CPU o GPU de gama baja antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (zero-shot, sin filtro):

| Tarea | Métrica | Valor | Stderr |
|---|---|---|---|
| arc_challenge | acc | 0,2150 | ±0,0120 |
| arc_challenge | acc_norm | 0,2423 | ±0,0125 |
| arc_easy | acc | 0,5076 | ±0,0103 |
| arc_easy | acc_norm | 0,4579 | ±0,0102 |
| hellaswag | acc | 0,3051 | ±0,0046 |
| hellaswag | acc_norm | 0,3414 | ±0,0047 |
| piqa | acc | 0,6404 | ±0,0112 |
| piqa | acc_norm | 0,6371 | ±0,0112 |

Benchmark arithmark-3 (continuación de matemáticas de primaria): precisión bruta 34,80% (348/1000), normalizada por longitud 34,90% (349/1000). Por categoría destacan geometría de área (55,77%), perímetro (57,78%), multiplicación (51,35%) y tiempo (100,00%, con N=55); las más bajas son comparación (20,45%) y suma/resta en dos pasos (19,57%). No se han publicado comparaciones directas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los pesos ocupan aproximadamente 0,7 GB; con overhead de activaciones y caché KV para 2.048 tokens, la inferencia cabe holgadamente en 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son válidas, aunque para este tamaño las consumer son suficientes.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al usar `custom_code` y arquitectura no estándar, la carga requiere `trust_remote_code=True` en transformers; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada y no se documenta. Para conversión a GGUF sería necesario portar la arquitectura.
- Latencia y throughput: no disponibles de forma oficial; el benchmark arithmark reporta 625,9 ejemplos/s en el entorno de evaluación del autor (tokenize 0,28 s, evaluate 1,60 s para 1.000 ejemplos), lo que da una idea del orden de magnitud en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Rambley-V2.1-350M-Pretrain | 348,6M | 2.048 | CC BY-SA 4.0 | Arquitectura experimental, modelo base |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Modelo base e instruct, ecosistema amplio |
| Qwen2.5-0.5B | 494M | 32.768 | Apache 2.0 | Base e instruct, multilingüe |
| Pythia-410M | 410M | 2.048 | Apache 2.0 | Base con checkpoints intermedios |

La comparación de rendimiento con estos modelos no está disponible en la información proporcionada; los benchmarks publicados de Rambley no incluyen comparativas directas. En términos de contexto y ecosistema de despliegue, Rambley queda por detrás de SmolLM2 y Qwen2.5, mientras que su interés principal es arquitectónico.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene diálogo de forma fiable.
- Riesgo elevado de alucinación y de continuaciones incoherentes, especialmente fuera del dominio educativo y matemático.
- Contexto nativo corto (2.048 tokens) y ventana deslizante de 128 tokens, lo que limita tareas de contexto largo.
- Idiomas soportados no documentados; los datasets son mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- Requiere `trust_remote_code=True` por el uso de `custom_code`; conviene auditar el código antes de ejecutarlo en producción.
- Compatibilidad limitada con herramientas estándar de inferencia (vLLM, llama.cpp, Ollama) al no ser una arquitectura convencional.
- Sin datos publicados sobre sesgos, toxicidad o evaluación de seguridad; los datasets de Common Pile y DCLM pueden contener contenido no filtrado.
- Modelo con muy pocas descargas (48) y un solo like en el momento de la consulta: ecosistema y soporte comunitario mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glossia/Rambley-V2.1-350M-Pretrain
- Versión midtrain/base: https://hf.co/glossia/Rambley-V2.1-350M
- Código de pretraining (OLMo-core fork): https://code.allura.moe/fizz/OLMo-core
- Discord del autor: https://discord.gg/6acXmq3yx2
- Dataset DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset Common Pile (YouTube filtrado): https://huggingface.co/datasets/common-pile/youtube_filtered
- Dataset Common Pile (LibreTexts filtrado): https://huggingface.co/datasets/common-pile/libretexts_filtered
- Dataset picl-text: https://huggingface.co/datasets/glossia/picl-text
