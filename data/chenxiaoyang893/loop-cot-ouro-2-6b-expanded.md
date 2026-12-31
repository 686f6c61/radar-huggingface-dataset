# chenxiaoyang893/Loop-CoT-Ouro-2.6B-Expanded

## Resumen

Loop-CoT-Ouro-2.6B-Expanded es un checkpoint de investigación publicado por chenxiaoyang893 como parte de un conjunto de 16 modelos de SFT controlado con cadenas de razonamiento largas (long-CoT), asociados al artículo "Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?" (arXiv:2612.45939). El modelo parte de `Ouro-2.6B-Base`, un LLM con arquitectura de transformer con bucles (*looped transformer*), y se presenta como su variante "Untied Expanded": en lugar de reutilizar pesos entre iteraciones, expande el modelo a 192 capas independientes con normas de salida independientes, inicializadas mediante copia exacta de pesos (Δ=0.0) y convertidas a BF16.

El objetivo del trabajo es aislar el efecto del bucle en la longitud de las cadenas de razonamiento bajo un protocolo de iso-FLOPs estricto, por lo que este checkpoint debe entenderse como una pieza de ablación experimental y no como un modelo listo para producción. El entrenamiento se limita al subconjunto de matemáticas del dataset `SII-GAIR-NLP/801`, con secuencias de hasta 32.768 tokens.

Es relevante ahora porque acompaña a una línea de investigación reciente sobre si el *looping* reduce realmente la longitud del CoT en LLMs de razonamiento, un tema con implicaciones directas en coste de inferencia y latencia. El modelo tiene 10,07 mil millones de parámetros efectivos en pesos completos (frente a los 2,6B nominales de la base), licencia Apache 2.0 y soporte únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*), variante Untied Expanded de Ouro-2.6B-Base (192 capas independientes con normas de salida independientes, inicializadas por copia exacta de pesos Δ=0.0) |
| Parametros totales | 10.067.912.705 (~10,07B) segun metadatos del Hub |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (limite usado en entrenamiento y evaluacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; no se declaran variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con `custom_code` y necesidad de `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es la contraparte "Untied Expanded" de Ouro-2.6B-Base: un transformer con bucles en el que, en lugar de compartir pesos entre las iteraciones del bucle, se despliegan 192 capas independientes con normas de salida también independientes. La inicialización se hace copiando exactamente los pesos de la base (Δ=0.0), de modo que el modelo expandido parte de una función equivalente antes de recibir el ajuste supervisado. El resultado son 10,07B parámetros almacenados en bfloat16, pese al nombre comercial de "2.6B" heredado del checkpoint base. No se dispone de información sobre el mecanismo exacto de *attention* ni sobre innovaciones adicionales como decodificación especulativa.

El entrenamiento consiste en un SFT de cadena de razonamiento larga sobre el subconjunto de matemáticas de `SII-GAIR-NLP/801`, con longitud máxima de 32.768 tokens y una partición disjunta por problema (13.324 de entrenamiento, 656 de validación y 1.304 de test). Se ejecutan 5 épocas con batch global de 128, optimizador AdamW con schedule coseno de learning rate 4e-5 a 4e-6, 10 pasos de calentamiento y semilla 42. No se reporta uso de RLHF ni de DPO; el protocolo se etiqueta como "Method 1 (Pretrained Looped LLM · Untied Expanded SFT, Strict Iso-FLOPs)", es decir, un control experimental con presupuesto de cómputo igualado.

## Capacidades

- Generación de texto en inglés orientada a razonamiento matemático con cadenas de pensamiento largas (hasta 32.768 tokens).
- Resolución de problemas de competición de matemáticas: AIME, HMMT (ediciones 25F, 25N, 26F) e IMO-Ans.
- Razonamiento científico de nivel avanzado: evaluado en GPQA-Diamond.
- Modo de razonamiento extenso implícito en el SFT long-CoT (no se declara un "thinking mode" con etiquetas think controlables).
- No se declara soporte de *tool calling* ni de *function calling*.
- No se declara soporte de agentes ni de razonamiento multi-paso con herramientas.
- Capacidades multilingües: no disponibles; solo inglés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en eficiencia de razonamiento: el checkpoint sirve como brazo de control "Untied Expanded" para medir si el bucle reduce la longitud del CoT frente a modelos con pesos compartidos bajo iso-FLOPs. Es su uso principal y el único claramente respaldado por el autor.
- Reproducción de resultados del paper: permite recalcular las métricas de las tablas 1 y 2 (AIME26, HMMT, IMO-Ans, GPQA-D) con `temperature=1.0`, `top_p=0.7` y `max_tokens=32768`, usando `math-verify==0.8.0` como evaluador.
- Generación de datos sintéticos de matemáticas de alta dificultad: sus trayectorias largas (media de 22.410 tokens en los 6 benchmarks) pueden filtrarse por corrección para construir datasets de CoT destinados a destilar modelos más pequeños.
- Ablación de inicialización (Δ=0.0): útil para estudiar cómo un SFT breve (5 épocas, 13.324 problemas) transforma un modelo con pesos replicados en un solucionador de problemas de competición.
- Análisis de coste de inferencia: las longitudes medias registradas (19.120 a 28.201 tokens según benchmark) permiten modelar el coste real de servir modelos de razonamiento con CoT largo.
- Evaluación de robustez en matemáticas de nivel Olimpiada: IMO-Ans (29,25% avg@8) y HMMT 26F (41,86% avg@32) lo convierten en un banco de pruebas exigente para comparar técnicas de *budget forcing* o truncado de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en las tablas 1 y 2 del artículo, evaluados con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias en 6 benchmarks y corrección con `math-verify==0.8.0`:

| Metrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-Bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precision (%) | 64,38 | 52,71 | 56,15 | 41,86 | 29,25 | 43,06 | 47,90% |
| Longitud media (tokens) | 19.120 | 22.583 | 20.696 | 23.768 | 28.201 | 20.094 | 22.410 |

No se han publicado en la información disponible resultados comparativos con modelos de referencia (por ejemplo, la base Ouro-2.6B o los otros 15 checkpoints del mismo lote); la model card remite a las tablas del artículo para la comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,1 GB solo para pesos en bfloat16 (10,07B parámetros); con caché KV para 32.768 tokens y batch pequeño, cabe esperar un requisito práctico por encima de 24 GB en bf16.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para bf16 a contexto completo; en consumer, una RTX 4090 (24 GB) es marginal en bf16 con contexto de 32K y requeriría cuantización o ventanas más cortas.
- Cabe en consumer GPU: solo con cuantización a 8 o 4 bits (no se distribuyen pesos cuantizados oficiales, por lo que habría que generarlos); en RTX 3090/4090 con 24 GB, la cuantización a 4 bits llevaría los pesos a ~5-6 GB, dejando margen para contexto largo.
- Opciones de despliegue: la model card usa `transformers` con `AutoModelForCausalLM`, `torch_dtype=torch.bfloat16`, `device_map="auto"` y `trust_remote_code=True` (obligatorio por `custom_code`). No se confirma compatibilidad con vLLM, TGI, llama.cpp ni Ollama; el código personalizado puede requerir trabajo de portabilidad.
- Latencia y throughput: no disponibles. Como referencia indirecta, la generación en estos benchmarks promedia 22.410 tokens por respuesta, lo que implica latencias altas en cualquier despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-CoT-Ouro-2.6B-Expanded (este) | 10,07B (pesos completos) | 32.768 | Macro 6-bench 47,90% | Apache 2.0 | Hugging Face, safetensors bf16 |
| Ouro-2.6B-Base | 2,6B nominales | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Checkpoint base citado, no enlazado en la ficha |
| Otros 15 checkpoints del lote Loop-CoT | No disponible | 32.768 (protocolo comun) | No disponible en la informacion | No disponible en la informacion | Anunciados en el mismo paper, no enlazados |

No hay datos suficientes en la información proporcionada para establecer comparaciones numéricas con alternativas de la misma categoría (modelos de razonamiento de ~7-10B con CoT largo); la comparación detallada debe consultarse en las tablas del artículo.

## Limitaciones y advertencias

- Es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por la comunidad.
- El nombre induce a error: se llama "2.6B" pero almacena 10,07B parámetros, por lo que los requisitos de memoria y cómputo son los de un modelo de ~10B.
- Solo inglés: no hay soporte multilingüe declarado, incluido el castellano.
- Entrenado exclusivamente con el subconjunto de matemáticas de `SII-GAIR-NLP/801`; fuera de ese dominio el comportamiento no está caracterizado y el riesgo de alucinación es presumiblemente alto.
- Contexto limitado a 32.768 tokens; no apto para tareas de documentos largos que superen esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incorpora `custom_code` y exige `trust_remote_code=True`, lo que ejecuta código del repositorio del autor en local; auditar ese código antes de cualquier despliegue.
- La evaluación usa `avg@32` y `avg@8`, es decir, múltiples muestras por problema con `temperature=1.0`; las precisiones reportadas no se obtienen con decodificación greedy y suponen un coste de inferencia elevado.
- No se declaran datos de sesgo, ni evaluaciones de seguridad, ni cuantizaciones oficiales.
- El checkpoint está inicializado como copia exacta de la base (Δ=0.0) y ajustado solo 5 épocas; su valor principal es como control experimental, no como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Ouro-2.6B-Expanded
- Articulo (arXiv): https://arxiv.org/abs/2612.45939
- Repositorio de codigo: https://github.com/Lankshdj/Loop
- Dataset: https://huggingface.co/datasets/SII-GAIR-NLP/801
