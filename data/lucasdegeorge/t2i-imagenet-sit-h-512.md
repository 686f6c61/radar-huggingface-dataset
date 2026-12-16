# Lucasdegeorge/T2I-ImageNet-SiT-H-512

## Resumen

T2I-ImageNet-SiT-H-512 es un modelo de generacion de imagenes texto-a-imagen desarrollado por Lucas Degeorge, Arijit Ghosh, Nicolas Dufour, David Picard y Vicky Kalogeiton (TMLR 2026). Se trata de un modelo de difusion basado en flow matching con arquitectura SiT-I H (Scalable Interpolant Transformer) de 1.190 millones de parametros, entrenado exclusivamente sobre ImageNet-1K (1,2 millones de imagenes) con captions sinteticas largas generadas por LLaVA.

El modelo demuestra que es posible obtener resultados competitivos en generacion texto-a-imagen usando unicamente ImageNet, un dataset historicamente considerado limitado para esta tarea. Para ello combina tres tecnicas: captions sinteticas largas (TA), composiciones mediante CutMix (IA) y condicionamiento multi-reward con MIRO sobre 7 metricas de recompensa. Genera imagenes de 512x512 pixeles a partir de prompts descriptivos detallados.

Su relevancia radica en que reduce drasticamente los requisitos de datos y computo frente a modelos entrenados sobre miles de millones de pares imagen-texto, manteniendo un rendimiento notable en GenEval (0,67 global). Es un modelo de investigacion con licencia MIT, util para estudiar el impacto de datos sinteticos y tecnicas de aumentacion en el entrenamiento de modelos generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SiT-I H (Scalable Interpolant Transformer), 32 bloques, hidden dim 1280, 16 cabezas, 4 bloques de refinamiento de texto, RMS QK-norm, SwiGLU |
| Parametros totales | 1.191.667.960 (~1,19B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del text encoder flan-t5-xl, hasta 512 tokens) |
| Tipos de cuantizacion | No disponible (se menciona inferencia en bfloat16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Text encoder | google/flan-t5-xl |
| VAE | stabilityai/sd-vae-ft-ema (latentes 64x64 a 512x512 RGB) |
| Resolucion de salida | 512x512 |
| Tamano del repo | 4,8 GB |

## Arquitectura y entrenamiento

La arquitectura es SiT-I H (Scalable Interpolant Transformer), un transformer de difusion con 32 bloques, dimension oculta de 1280, 16 cabezas de atencion, 4 bloques de refinamiento de texto, normalizacion RMS QK-norm y activaciones SwiGLU, totalizando 1,19 mil millones de parametros. El text encoder es google/flan-t5-xl y el VAE es stabilityai/sd-vae-ft-ema, que mapea latentes de 64x64 a imagenes RGB de 512x512.

El entrenamiento emplea flow matching con timesteps de distribucion logit-normal y muestreo Euler. Se entreno exclusivamente sobre ImageNet-1K (1,2 millones de imagenes) combinando tres tecnicas: captions sinteticas largas de 2 a 5 frases generadas con LLaVA (TA), composiciones de imagenes mediante CutMix (IA) y condicionamiento multi-reward MIRO sobre 7 recompensas (clip_score, aesthetic_score, image_reward_score, pick_a_score_score, hpsv2_score, vqa_score y sciscore_score). Los pesos publicados corresponden al checkpoint EMA del paso 375k.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion 512x512 a partir de prompts descriptivos.
- Flow matching con muestreo Euler configurable (por defecto 50 pasos, CFG 10).
- Condicionamiento multi-reward (MIRO) sobre 7 metricas de recompensa, con posibilidad de ajustar objetivos individuales o desactivar la guia de recompensa.
- Soporte de semilla determinista para reproducibilidad.
- Capacidad de composicion de escenas complejas (multiples objetos, colores, atributos) gracias al entrenamiento con CutMix.
- No soporta tool calling, agentes, vision de entrada, audio ni modo thinking: es un modelo puramente generativo texto-a-imagen.
- Capacidades multilingues: no disponibles; los ejemplos de la model card estan en ingles.

## Casos de uso

- Investigacion en generacion texto-a-imagen con datos limitados: el modelo sirve como referencia para estudiar como captions sinteticas y CutMix permiten entrenar modelos competitivos solo con ImageNet, reduciendo costes de dataset y computo.
- Generacion de imagenes para prototipado rapido: con prompts descriptivos de 2 a 5 frases, se pueden generar imagenes 512x512 en segundos para iterar sobre conceptos visuales en diseno o ilustracion.
- Estudio de condicionamiento multi-reward: los 7 objetivos MIRO permiten experimentar con el equilibrio entre estetica, alineacion con el prompt y calidad percibida, util para investigacion en alineacion de modelos generativos.
- Benchmarking de tecnicas de aumentacion: al estar entrenado con CutMix y captions sinteticas, es una base para comparar el impacto de estas tecnicas frente a entrenamiento con datos reales.
- Generacion de datos sinteticos para aumento de datasets: las imagenes generadas pueden usarse como datos aumentados en tareas de clasificacion o deteccion, aunque con cautela por posibles sesgos de ImageNet.
- Educacion y demos de difusion: el modelo es ligero (1,19B) y cabe en GPUs de consumo en bfloat16 (~6 GB), lo que facilita su uso en entornos docentes para explicar flow matching y difusion.
- Experimentos de composicion de escenas: el entrenamiento con CutMix permite generar escenas con varios objetos y atributos, util para estudiar composicionalidad en modelos generativos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Configuracion |
|---|---|---|
| GenEval (global) | 0,67 | 50 pasos Euler, CFG 10 |
| GenEval single object | 0,98 | 50 pasos Euler, CFG 10 |
| GenEval two objects | 0,82 | 50 pasos Euler, CFG 10 |
| GenEval counting | 0,47 | 50 pasos Euler, CFG 10 |
| GenEval colors | 0,85 | 50 pasos Euler, CFG 10 |
| GenEval position | 0,36 | 50 pasos Euler, CFG 10 |
| GenEval color attribution | 0,52 | 50 pasos Euler, CFG 10 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (FID, CLIP score, etc.) ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: ~11 GB en precision completa (float32) y ~6 GB en bfloat16, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM en bfloat16; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son adecuadas. Cabe en GPUs de consumo con bfloat16.
- El modelo (1,19B parametros) y el repo (4,8 GB) son ligeros en comparacion con modelos de difusion de miles de millones de parametros.
- Opciones de despliegue: el paquete oficial `t2i_imagenet` con `T2IPipeline` (instalable desde el repositorio de GitHub). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo de difusion texto-a-imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion usa por defecto 50 pasos Euler con CFG 10, lo que implica 50 evaluaciones del modelo por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Dataset de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T2I-ImageNet-SiT-H-512 | 1,19B | 512x512 | ImageNet-1K (1,2M imagenes) | MIT | Hugging Face + GitHub |
| Stable Diffusion 1.5 | ~0,86B (UNet) | 512x512 | LAION (miles de millones) | CreativeML OpenRAIL-M | Amplia |
| PixArt-alpha | ~0,6B | 512-1024 | SAM + datos internos | OpenRAIL++ | Hugging Face |
| SiT (original) | Variable | 256-512 | ImageNet | MIT | GitHub |

La comparativa se limita a caracteristicas estructurales porque no hay datos de benchmarks comparativos en la informacion disponible. La diferencia clave frente a Stable Diffusion o PixArt es el entrenamiento exclusivo con ImageNet y el uso de condicionamiento multi-reward MIRO, que no esta presente en los modelos citados. No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para comparar numericamente.

## Limitaciones y advertencias

- Entrenado solo con ImageNet-1K: el vocabulario visual y los conceptos cubiertos estan limitados a las 1000 clases de ImageNet, por lo que puede fallar en conceptos fuera de ese dominio.
- Depende de captions sinteticas de LLaVA: los prompts funcionan mejor si son largos y descriptivos (2 a 5 frases); prompts cortos pueden dar resultados pobres.
- Riesgo de alucinacion visual y de composicion incorrecta, especialmente en tareas de conteo (0,47 en GenEval counting) y posicion (0,36 en GenEval position), que son los puntos mas debiles segun los benchmarks.
- Sesgos heredados de ImageNet: el dataset tiene sesgos conocidos de clase, geografia y representacion, que pueden reflejarse en las imagenes generadas.
- Idiomas: no hay informacion sobre soporte multilingue; los ejemplos estan en ingles y el text encoder flan-t5-xl es principalmente ingles.
- Licencia MIT: permisiva para uso comercial, pero el modelo se publica como trabajo de investigacion sin garantias de calidad de produccion.
- El condicionamiento MIRO con 7 recompensas anadade complejidad: ajustar los objetivos de recompensa puede degradar la fidelidad al prompt si no se calibra adecuadamente.
- No es un modelo de proposito general: no soporta edicion de imagenes, inpainting, control por pose ni otras modalidades.
- Descargas y likes en el Hub son 0 en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasdegeorge/T2I-ImageNet-SiT-H-512
- Paper (arXiv): https://arxiv.org/abs/2502.21318
- Pagina del proyecto: https://lucasdegeorge.github.io/projects/t2i-imagenet/
- Codigo (GitHub): https://github.com/lucasdegeorge/T2I-ImageNet
- Datasets: https://huggingface.co/arijitghosh/datasets
