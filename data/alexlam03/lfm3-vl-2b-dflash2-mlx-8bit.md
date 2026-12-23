# alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit

## Resumen

LFM3-VL-2B-DFlash2-MLX-8bit es una conversión no oficial a formato MLX de 8 bits del modelo borrador (draft model) LFM3-VL-2B-DFlash2 de Liquid AI, publicado por el usuario alexLam03. No es un modelo autónomo: se utiliza junto a LFM3-VL-2B como modelo objetivo para acelerar la decodificación especulativa en Apple Silicon, generando hasta 15 tokens por pasada que el modelo objetivo verifica de forma paralela.

El modelo base pertenece a la familia LFM3-VL de Liquid AI, una arquitectura híbrida con componentes tipo Liquid/SSM y capacidades de visión (pipeline image-text-to-text). Este borrador ocupa 360 MB en disco y, según las mediciones del autor en un M4 Pro de 24 GB, acelera la respuesta sobre imágenes hasta 2,2 veces en tareas de razonamiento sobre gráficos, con una ganancia menor en fotos y una ligera penalización en texto sin imagen.

Su relevancia radica en que permite ejecutar inferencia multimodal acelerada localmente en Macs con memoria unificada, manteniendo prácticamente la misma calidad de respuesta que la decodificación estándar (las predicciones erróneas del borrador se descartan).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa (draft model) para LFM3-VL-2B; arquitectura base híbrida Liquid/SSM con visión (según tags: lfm3, liquid, vision) |
| Parámetros totales | No disponible (el recuento de parámetros de la ficha de HF no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (group size 64, cuantización afín MLX estándar sin calibración); existen variantes 6-bit y 4-bit del mismo borrador |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other"; limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares) |
| Formato de pesos | safetensors (formato MLX), cuantización 8-bit; 360 MB en disco |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa (DFlash2) diseñado para acompañar a LFM3-VL-2B. En cada pasada propone hasta 15 tokens candidatos, que el modelo objetivo verifica simultáneamente; los tokens rechazados se descartan, de modo que el borrador afecta a la velocidad pero no a la calidad de las respuestas. El número de tokens propuestos se reduce automáticamente cuando el objetivo rechaza de forma sostenida.

La conversión realizada por alexLam03 parte de LiquidAI/LFM3-VL-2B-DFlash2 (revisión dcde2473c3979cbdc00417ed5d2db6ff97759b40) y aplica cuantización afín de MLX (mx.quantize) a 8 bits con group size 64 sobre las capas lineales y los dos codebooks del selector; las capas de normalización y los kernels base de convolución permanecen en BF16. Los tensores se renombraron al layout de mlx-vlm y se añadió un script generate.py. No se proporcionan datos sobre el entrenamiento original del borrador (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Decodificación especulativa multimodal: acelera la generación de respuestas sobre imágenes cuando se usa junto a LFM3-VL-2B como modelo objetivo.
- Procesamiento de imagen y texto (image-text-to-text) heredado del modelo objetivo LFM3-VL-2B.
- Soporte de modo de razonamiento (thinking) del modelo objetivo; el borrador acelera especialmente las tareas de razonamiento sobre gráficos con thinking activado.
- No es un modelo autónomo: no genera respuestas por sí solo, solo propone tokens candidatos.
- No soporta vídeo en el script incluido (generate.py).
- Soporte de tool calling, agentes y capacidades multilingües: no disponible (dependen del modelo objetivo, no documentados en esta ficha).

## Casos de uso

- Aceleración de inferencia multimodal local en Mac: usar el borrador junto a LFM3-VL-2B-MLX-8bit en una app nativa Swift (mlx-swift-lm) para responder preguntas sobre imágenes hasta 2,2 veces más rápido en chips Apple Silicon recientes.
- Análisis de gráficos y diagramas: en tareas de razonamiento sobre ChartQA con thinking activado, el borrador alcanza 250 tokens/s frente a 115 sin borrador en un M4 Pro, lo que lo hace adecuado para aplicaciones interactivas de lectura de gráficos.
- Descripción de fotografías en aplicaciones de accesibilidad: con ganancias de 1,3 veces en fotos de COCO (148 frente a 116 tokens/s), útil para generar descripciones detalladas en tiempo real.
- Prototipado de asistentes visuales en local: el script generate.py incluido permite comparar velocidad con y sin borrador (opción --compare) para evaluar la viabilidad antes de integrar en producción.
- Evaluación de decodificación especulativa en investigación: el repositorio incluye datos de aceptación (tokens aceptados por pasada) comparando builds de 8, 6 y 4 bits frente a BF16, útil para estudios de compromiso velocidad/cuantización.
- Despliegue en equipos con memoria unificada limitada: el borrador de 360 MB añade solo unos 0,36 GB de memoria pico (3,58 GB frente a 3,22 GB del objetivo solo), lo que permite acelerar en Macs de 24 GB sin comprometer el presupuesto de memoria.
- No recomendado para texto sin imagen: en texto puro el borrador fue aproximadamente un 7 % más lento que el objetivo solo (109 frente a 116 tokens/s), por lo que no debe usarse en pipelines exclusivamente textuales.

## Benchmarks y rendimiento

Rendimiento medido por el autor en un Apple M4 Pro de 24 GB con LFM3-VL-2B-MLX-8bit como objetivo (tokens por segundo; entre paréntesis, ganancia sobre el objetivo solo):

| Build | Tamaño | Gráficos, thinking on | Gráficos, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin borrador | — | 115 | 116 | 116 | 116 | 3,22 GB |
| 8-bit (este) | 360 MB | 250 (x2,2) | 186 (x1,6) | 148 (x1,3) | 109 (x0,9) | 3,58 GB |
| 6-bit | 275 MB | 252 (x2,2) | 187 (x1,6) | 144 (x1,2) | 107 (x0,9) | 3,49 GB |
| 4-bit | 191 MB | 244 (x2,1) | 188 (x1,6) | 145 (x1,2) | 108 (x0,9) | 3,41 GB |

Aceptación (tokens producidos por pasada del objetivo, thinking off; entre paréntesis, variación frente a BF16):

| Build | Tamaño | Gráficos | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 678 MB | 3,85 | 2,89 | 2,12 |
| 8-bit (este) | 360 MB | 3,83 (-0,4 %) | 2,90 (+0,3 %) | 2,13 (+0,4 %) |
| 6-bit | 275 MB | 3,86 (+0,5 %) | 2,86 (-0,9 %) | 2,15 (+1,3 %) |
| 4-bit | 191 MB | 3,84 (-0,2 %) | 2,81 (-2,9 %) | 2,09 (-1,3 %) |

Metodología: app nativa Swift sobre mlx-swift-lm, sampling recomendado por Liquid AI (temperatura 0,1, top-k 50, penalización de repetición 1,1), 10 prompts por columna (ChartQA, COCO, IFEval), hasta 256 tokens nuevos con thinking y 160 sin thinking, excluyendo el procesamiento de imagen y prompt. Las diferencias de varios puntos porcentuales entre builds se consideran ruido por el muestreo aleatorio. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el borrador ocupa 360 MB en disco; la memoria pico total con el objetivo 8-bit es de 3,58 GB en el M4 Pro de 24 GB (frente a 3,22 GB sin borrador).
- GPU recomendadas: chips Apple Silicon; el autor recomienda DFlash2 para chips más nuevos (M5 no medido) y DSpark para M4 o anteriores, donde DSpark fue más rápido en todas las columnas del test en M4 Pro.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada (medido en M4 Pro de 24 GB); no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: mlx-vlm (probado con 0.8.6) mediante el script generate.py incluido; mlx-swift-lm para apps nativas Swift. No compatible con vLLM, llama.cpp ni Ollama (formato MLX).
- Latencia y throughput: 250 tokens/s en gráficos con thinking on, 186 en gráficos con thinking off, 148 en fotos y 109 en solo texto (M4 Pro, objetivo 8-bit).

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | Velocidad (gráficos, thinking on) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LFM3-VL-2B-DFlash2-MLX-8bit (este) | 360 MB | Borrador DFlash2, 8-bit MLX | 250 tok/s (x2,2) | LFM Open License v1.0 | HF (conversión no oficial) |
| LFM3-VL-2B-DFlash2-MLX-6bit | 275 MB | Borrador DFlash2, 6-bit MLX | 252 tok/s (x2,2) | LFM Open License v1.0 | HF (conversión no oficial) |
| LFM3-VL-2B-DFlash2-MLX-4bit | 191 MB | Borrador DFlash2, 4-bit MLX | 244 tok/s (x2,1) | LFM Open License v1.0 | HF (conversión no oficial) |
| LFM3-VL-2B-DSpark-MLX-6bit | no disponible | Borrador DSpark, 6-bit MLX | Más rápido que DFlash2 en M4 Pro (según el autor) | LFM Open License v1.0 | HF (conversión no oficial) |
| LFM3-VL-2B-DFlash2 (BF16 original) | 678 MB | Borrador DFlash2, BF16 | No medido directamente; aceptación de referencia | LFM Open License v1.0 | HF (LiquidAI, oficial) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere LFM3-VL-2B como modelo objetivo; no puede generar respuestas por sí solo.
- En texto sin imagen es aproximadamente un 7 % más lento que el objetivo solo; no debe emplearse en pipelines exclusivamente textuales.
- En chips M4 o anteriores, el autor recomienda DSpark en lugar de DFlash2 por ser más rápido en todas las condiciones medidas; DFlash2 no se ha medido en M5.
- Conversión no oficial: no está respaldada por Liquid AI; el port Swift del borrador usado en las mediciones no forma parte de este repositorio.
- Licencia LFM Open License v1.0: restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares; revisar antes de uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; dependen del modelo objetivo.
- Idiomas soportados: no disponibles en la ficha.
- El script generate.py no soporta vídeo.
- Las diferencias de velocidad de varios puntos porcentuales entre builds cuantizados son ruido de muestreo según el propio autor.
- El recuento de parámetros de la ficha de HF no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-DFlash2
- Modelo objetivo LFM3-VL-2B: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Variante 4-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- Borrador DSpark 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Licencia (LICENSE en el repositorio): https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit/blob/main/LICENSE
