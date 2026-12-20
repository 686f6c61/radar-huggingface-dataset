# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Balanced-VL-MLX

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Balanced-VL-MLX es una cuantización de precisión mixta en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B (edición sin censura) de Meta, publicada por el usuario Jakevin. Se trata de la variante "Balanced" de la familia Speed-D3, diseñada para ejecutarse en Apple Silicon mediante la librería `mlx-lm` (versión 0.32.3 o superior) y orientada a inferencia de texto e imagen.

El modelo parte del checkpoint base `meta-models/Muse-Glimmer-1.5-30B` con una ablación de dirección de rechazo (rank-1) aplicada según la fuente de AtomicChat, lo que elimina los mecanismos de negativa del modelo original. La cuantización emplea asignación de bits por componente (72 unidades a 4 bits y 34 a 6 bits, con `embed` y `head` a 6 bits, `k_proj`/`v_proj` fijados a 8 bits y normas en BF16), lo que reduce el peso de texto a 17,482 GB manteniendo una divergencia KL de 0,03224 frente al BF16 exacto en inglés.

Su relevancia radica en ofrecer un equilibrio medido entre tamaño y fidelidad: frente a una cuantización uniforme de 4 bits, reduce la KL en inglés un 35,3 % y en chino un 37,3 %, con un rendimiento de 99,07 tok/s en prefill y 13,67 tok/s en generación sobre un Apple M4 Pro de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer) con capas de atención global NoPE y atención de ventana deslizante RoPE |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precisión mixta Speed-D3: 4 bits (72 unidades), 6 bits (34 unidades), `k_proj`/`v_proj` a 8 bits, normas en BF16; `group_size=64` affine; torre de visión sin cuantizar en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con shards de texto de hasta 4,80 GB y `model-vision-bf16.safetensors` separado |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30.000 millones de parámetros con una torre de visión de 809 tensores. La arquitectura `muse_glimmer` combina capas de atención global sin codificación posicional (NoPE) con capas de atención de ventana deslizante con RoPE. El análisis de sensibilidad realizado durante la cuantización concluyó que las capas globales `full_attention` NoPE son 1,197 veces más sensibles a la cuantización que las capas `sliding_attention` RoPE (KL media de 0,010352 frente a 0,008648 en atención a 2 bits), lo que motivó una asignación de bits diferenciada por componente.

La cuantización se generó mediante un barrido D3 completo con 417+10 sondas, corregido contra la propagación BF16 y con una sonda nula de KL 0,00000000 y Top-1 del 100 %. Los pesos BF16 sin censura se verificaron 15/15 frente al GGUF Q8_0 de AtomicChat (coseno de 0,999983–0,999985), y la comparación entre backend MLX BF16 y `llama.cpp` Q8_0 alcanzó una KL ajustada de 0,001755 con un 99,412 % de coincidencia en Top-1. La asignación exacta por unidad está guardada en `d3_recipe.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con torre de visión completa en BF16 para cargadores MLX-VLM.
- Razonamiento y generación de código (capacidades heredadas del modelo base de 30B, sin benchmarks específicos publicados en esta ficha).
- Modo sin censura: la ablación de dirección de rechazo elimina las negativas del modelo original; en las variantes inferiores de la misma familia se registró 0/32 rechazos en prompts dañinos y 0/16 en prompts inocuos.
- Compatibilidad con `mlx-lm >= 0.32.3` para inferencia de texto, con eliminación automática de los tensores de visión durante `sanitize()`.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está optimizado para ejecutarse en equipos con chip M-series mediante `mlx-lm`, lo que permite desplegar un modelo de 30B en un Mac con 64 GB de memoria unificada sin GPU dedicada.
- Análisis de imágenes con descripción en inglés o chino: la torre de visión en BF16 permite tareas de image-text-to-text como captioning, VQA o extracción de información de documentos escaneados.
- Investigación sobre cuantización de precisión mixta: el repositorio incluye `d3_recipe.json` y gráficas Pareto de fidelidad frente a BF16, útiles para estudiar el impacto de la asignación de bits por componente en modelos multimodales.
- Evaluación de modelos sin censura: adecuado para proyectos de investigación que necesitan medir el comportamiento de modelos abliterados en dominios sensibles, con la advertencia de que no se ha repetido el smoke test de rechazo en esta variante concreta.
- Generación de texto en entornos con memoria limitada: con 17,482 GB de pesos de texto, cabe en configuraciones de 32 GB de memoria unificada si se omite la torre de visión.
- Servicio de chat multilingüe inglés-chino: el modelo mantiene una perplejidad de 6,5147 en chino y 7,5885 en inglés frente al BF16 exacto (6,3526 y 7,4222), lo que lo hace viable para asistentes conversacionales bilingües.
- Integración en pipelines de CI/CD para pruebas de regresión de cuantización: las métricas de KL y Top-1 publicadas permiten comparar nuevas recetas de cuantización contra esta línea base.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro de 64 GB con `mlx_lm 0.32.3.dev27`, `BOS=200000` y `score_from=256`. Conjuntos held-out disjuntos de calibración: WikiText-2 líneas 1–120 (20 × 512 chunks) para inglés, con PPL BF16 exacta de 7,4222, y conjunto chino held-out (10 × 512 chunks) con PPL BF16 exacta de 6,3526.

| Variante | Texto (GB) | Total VL (GB) | Histograma de bits | PPL EN | KL EN | Top-1 EN | PPL ZH | KL ZH | Top-1 ZH | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Balanced-VL-MLX (este repo) | 17,482 | 21,326 | 4b:72, 6b:34 | 7,5885 | 0,03224 | 92,59 % | 6,5147 | 0,03542 | 91,88 % | 99,07 | 13,67 |
| Uniform-4bit (línea base texto) | 15,759 | — | todo 4b (kv=8b) | 7,5966 | 0,04984 | 91,43 % | 6,6341 | 0,05651 | 90,08 % | 99,64 | 14,97 |
| Fast-VL-MLX | 14,498 | 18,342 | 3b:42, 4b:62, 6b:2 | 7,7688 | 0,08495 | 88,65 % | 6,9847 | 0,10067 | 87,02 % | 99,41 | 15,74 |
| Compact-VL-MLX (v3) | 13,290 | 17,134 | 3b:71, 4b:35 | 8,4892 | 0,17229 | 84,67 % | 7,6843 | 0,20025 | 82,43 % | 99,46 | 16,12 |

Frente a Uniform-4bit, Balanced-VL-MLX reduce la KL en inglés un 35,3 % y en chino un 37,3 %, y mejora el Top-1 en 1,16 y 1,80 puntos porcentuales respectivamente. El smoke test de rechazo no se repitió en esta variante, pero en Fast-VL-MLX y Compact-VL-MLX se registró 0/32 rechazos en prompts dañinos y 0/16 en prompts inocuos con decodificación greedy.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,326 GB (19,861 GiB) para el modelo completo con torre de visión; 17,482 GB (16,281 GiB) solo para pesos de texto.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (M4 Pro de 64 GB es la plataforma de referencia de las pruebas). No se documenta soporte para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple con 32 GB o más de memoria unificada si se omite la torre de visión; con visión completa se recomienda 32–64 GB.
- Opciones de despliegue: `mlx-lm >= 0.32.3` (carga directa de texto), MLX-VLM para multimodalidad, oMLX 0.7.2 con actualización de `mlx-lm` o eliminación de `model-vision-bf16.safetensors` para texto.
- Latencia y throughput: 99,07 tok/s en prefill (`pp512`) y 13,67 tok/s en generación (`tg128`) sobre Apple M4 Pro de 64 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | PPL EN | KL EN | Top-1 EN | Tamaño texto (GB) |
|---|---|---|---:|---:|---:|---:|---:|
| Balanced-VL-MLX (este repo) | 30B | No disponible | Apache 2.0 | 7,5885 | 0,03224 | 92,59 % | 17,482 |
| Uniform-4bit (línea base texto) | 30B | No disponible | Apache 2.0 | 7,5966 | 0,04984 | 91,43 % | 15,759 |
| Fast-VL-MLX | 30B | No disponible | Apache 2.0 | 7,7688 | 0,08495 | 88,65 % | 14,498 |
| Compact-VL-MLX (v3) | 30B | No disponible | Apache 2.0 | 8,4892 | 0,17229 | 84,67 % | 13,290 |

Las cuatro variantes pertenecen a la misma colección `Jakevin/muse-glimmer-15-30b-speed-d3-uncensored` y comparten el modelo base. Balanced-VL-MLX ofrece la mayor fidelidad al BF16 a costa de un mayor tamaño; Compact-VL-MLX es la más pequeña con la mayor pérdida de fidelidad. No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ablacionado para eliminar negativas; puede generar contenido dañino o inapropiado sin restricciones, lo que requiere filtros externos en producción.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de un modelo base de Meta sin censura, hereda los sesgos del dataset de entrenamiento original.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; la cuantización introduce una divergencia KL de 0,03224 en inglés y 0,03542 en chino frente al BF16.
- Limitaciones de idioma: solo inglés y chino; no se garantiza rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe revisarse `USAGE_POLICY.md` incluido en el modelo base de Meta.
- Caveat de compatibilidad: oMLX 0.7.2 falla al cargar los 809 tensores de visión con `ValueError: Received 809 parameters not in model`; es necesario actualizar `mlx-lm` a 0.32.3 o superior o eliminar `model-vision-bf16.safetensors` para servir solo texto.
- El smoke test de rechazo no se ha ejecutado en esta variante concreta; solo se ha validado en las variantes Fast y Compact de la misma familia.
- El recuento de parámetros de 30B no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La generación por defecto usa muestreo (`temp=1.0, top_p=0.95, top_k=64`); para pruebas reproducibles debe fijarse decodificación greedy.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Balanced-VL-MLX
- Colección Speed-D3: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- Variante Fast-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Fast-VL-MLX
- Variante Compact-VL-MLX: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-Compact-VL-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fuente LoRA sin censura: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
