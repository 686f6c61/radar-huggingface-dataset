# leinops/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen
Qwen-Image-2.1-Uncensored-Omni-Quantized es una colección de pesos cuantizados del transformer de Qwen/Qwen-Image-2.1, un modelo de difusión para generación de imágenes a partir de texto y edición de imágenes. La publica el usuario leinops en Hugging Face y se basa en el adaptador "Omni" de rango 128 del proyecto ChatR Labs, fusionado con el modelo base a fuerza LoRA 1.0 y posteriormente cuantizado. El repositorio contiene únicamente los pesos cuantizados del transformer; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base.

El modelo resuelve dos tareas con un mismo backbone: text-to-image y edición de imágenes instruccional, con una versión "uncensored" que elimina las restricciones de contenido del modelo original. Su relevancia práctica está en que ofrece múltiples formatos de cuantización (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4 para ComfyUI; FP8, NF4 e INT8 para Diffusers) que permiten ejecutar un modelo que en BF16 ocupa 14,23 GB en GPUs de consumo, además de adaptadores Turbo LoRA que reducen la inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0.

El repositorio tiene un tamaño total de 187,0 GB, lo que refleja la acumulación de variantes de cuantización y versiones (v0.1 en la raíz y v0.2 en subcarpeta). No se dispone de número de parámetros ni de longitud de contexto en la información proporcionada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) para generación y edición de imágenes; no disponible el detalle interno |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M), FP8, INT8 ConvRot, NVFP4 (ComfyUI); FP8 (torchao), NF4, INT8 (bitsandbytes) para Diffusers; BF16 sin cuantizar |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (etiquetada como "other" en los metadatos, license_name: qwen-research) |
| Formato de pesos | safetensors y GGUF; librería diffusers; compatible con ComfyUI |

## Arquitectura y entrenamiento
El modelo es un transformer de difusión derivado de Qwen/Qwen-Image-2.1. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 denominado "Omni" a fuerza 1.0 y el resultado se ha cuantizado en varias precisiones. No se proporciona información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni sobre si hubo etapas de RLHF o DPO.

Las innovaciones técnicas documentadas por el autor se centran en la eficiencia de inferencia y la evaluación: adaptadores Turbo LoRA de 8 pasos y 4 pasos con CFG 1.0 (frente a los 35 pasos con CFG 5.0 estándar, con una aceleración declarada de 6-7× para el de 8 pasos), flujos de trabajo para ComfyUI con el sampler `er_sde` y scheduler `simple`, y un conjunto de código y estándar de evaluación abierto en github.com/chatrlabs/omni-eval para reproducir métricas de General SFW, GEdit-Bench de edición e identidad. La versión v0.2 se publicó el 2026-12-20 en 13 builds fusionados y cuantizados, con mejoras declaradas en anatomía y adherencia a palabras clave del prompt.

## Capacidades
- Generación de imágenes a partir de texto (text-to-image) mediante pipeline `text-to-image`.
- Edición de imágenes instruccional, con evaluación específica mediante GEdit-Bench.
- Variante "uncensored" que relaja las restricciones de contenido del modelo base.
- Inferencia acelerada mediante Turbo LoRA de 8 pasos y 4 pasos con CFG 1.0.
- Ejecución en ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4; flujos de trabajo incluidos) y en Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16).
- Preservación de identidad en edición, según la métrica de identidad incluida en el estándar de evaluación del autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso
- Generación de ilustraciones y concept art en estudios pequeños: el modelo puede ejecutarse en GPUs de consumo usando las variantes GGUF Q4_K_M (5,21 GB) o Q5_K_M (5,21 GB) dentro de ComfyUI, con el adaptador Turbo de 8 pasos para iterar rápido sobre prompts.
- Edición de imágenes en producción fotográfica: la capacidad de edición instruccional evaluada con GEdit-Bench permite tareas como retoque, cambio de fondo o ajuste de vestuario manteniendo la identidad del sujeto, según la métrica de identidad declarada.
- Prototipado de pipelines de difusión en investigación: la disponibilidad de builds en FP8, NF4 e INT8 para Diffusers permite comparar precisión y calidad en un mismo entorno de código sin reentrenar.
- Despliegue en servidores con VRAM limitada: las cuantizaciones NVFP4 e INT8 ConvRot están pensadas para GPUs con aceleración de cuantización, reduciendo el consumo frente al BF16 de 14,23 GB.
- Flujos de trabajo en ComfyUI para creadores de contenido: el repositorio incluye seis flujos v0.2 y flujos de 8 pasos Turbo, 35 pasos text-to-image y edición, listos para cargar con sampler `er_sde` y scheduler `simple`.
- Evaluación reproducible de modelos de edición: el código abierto en omni-eval y el estándar STANDARD.md permiten ejecutar los mismos jueces sobre prompts propios y comparar con el leaderboard publicado por el autor.
- Generación de material visual sin restricciones de contenido para casos de uso creativo adulto, sujeto a las limitaciones legales y de licencia indicadas más abajo.

## Benchmarks y rendimiento
El autor declara haber publicado resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, un leaderboard comparando su modelo de 8 pasos con otros modelos abiertos que hacen text-to-image y edición, y una descripción del método en BENCHMARK_METHOD.md. Sin embargo, las cifras concretas no están incluidas en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; como referencia de tamaño de pesos, el transformer en GGUF BF16 ocupa 14,23 GB, Q8_0 7,69 GB, Q6_K 6,00 GB, Q5_K_M 5,21 GB y Q4_K_M (tamaño no listado en el fragmento disponible). A estos pesos hay que sumar el codificador de texto, el procesador y el VAE del repositorio base, cuyo tamaño no se indica.
- GPU recomendadas: no disponibles en la información proporcionada. Los formatos NVFP4 e INT8 ConvRot apuntan a GPUs con soporte de cuantización de baja precisión; FP8 a GPUs con aceleración FP8.
- Cabe en GPU de consumo: previsiblemente sí con las variantes GGUF Q4_0/Q4_K_M y Q5_K_M, siempre que se añada la memoria del codificador de texto y el VAE; el modelo concreto de GPU no está confirmado en la información disponible.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4, con flujos incluidos) y Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de difusión.
- Latencia y throughput: el autor declara que el Turbo LoRA de 8 pasos con CFG 1.0 es aproximadamente 6-7× más rápido que 35 pasos con CFG 5.0; no se dan valores absolutos de latencia ni de imágenes por segundo.

## Comparativa con modelos similares
No se dispone de datos suficientes en la información proporcionada para construir una comparativa con cifras verificables. El autor publica un leaderboard (LEADERBOARD.md) que compara su modelo de 8 pasos con otros modelos abiertos que realizan text-to-image y edición de imágenes, pero las cifras y los nombres de los modelos comparados no están incluidos en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized (este) | No disponible | No disponible | No disponible (ver leaderboard del autor) | qwen-research | Hugging Face, pesos cuantizados |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información proporcionada; al ser una variante "uncensored" sobre un modelo base, cabe esperar que se amplíe la distribución de contenidos generables, con los riesgos asociados.
- Riesgo de alucinación: en modelos de difusión se traduce en artefactos visuales y desviaciones del prompt; el autor indica que v0.2 mejora la adherencia a palabras clave y la anatomía, lo que sugiere que en versiones anteriores estos eran puntos débiles.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de prompt máxima.
- Restricciones de licencia: la licencia es qwen-research (etiquetada como "other"). No se detallan los términos; el uso comercial no está confirmado y debe verificarse en el archivo LICENSE antes de cualquier despliegue productivo. La marca "uncensored" puede entrar en conflicto con las condiciones de la licencia de investigación del modelo base.
- El repositorio contiene únicamente los pesos del transformer cuantizados: no incluye codificador de texto, procesador ni VAE, que deben descargarse de Qwen/Qwen-Image-2.1. Un uso incompleto de esos componentes produce fallos de carga.
- El recuento de parámetros de los metadatos de Hugging Face no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- El repositorio acumula 187,0 GB por la coexistencia de v0.1 en la raíz y v0.2 en subcarpeta; conviene descargar solo los archivos necesarios.
- Los resultados de benchmark y el leaderboard están publicados por el propio autor; la evaluación es reproducible mediante el código abierto, pero no se ha realizado una verificación independiente en la información disponible.
- Las descargas y "likes" figuran a 0 y el repositorio se creó el 2026-12-25, por lo que se trata de una publicación muy reciente sin validación de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/leinops/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio del autor en Hugging Face (según la model card): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Carpeta v0.2: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/tree/main/omni_v0.2
- Repositorio LoRA complementario: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/tree/main/omni_v0.2
- Playground: https://thechatr.ai/playground
- Sitio de Chatr AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
