# chenxiaoyang893/Loop-CoT-Qwen3.5-2B-GLM5.4-Growth

## Resumen

Loop-CoT-Qwen3.5-2B-GLM5.4-Growth es un checkpoint de 2,40B parámetros derivado de Qwen3.5-2B-Base mediante un protocolo de adaptación ("retrofit") basado en el estilo de GLM-5.4, con crecimiento no atado (*untied growth*) de capas: la red pasa de una configuración compartida a una de 33 capas (8 + 9×2 no atadas + 7). Lo publica chenxiaoyang893 como parte de un conjunto controlado de 16 modelos de SFT de cadenas de razonamiento largas (*long-CoT SFT*).

El modelo nace del paper *Does Looping Really Reduce Chain-of-Thought Length in Reasoning LLMs?* (arXiv:2612.45939), que estudia si el bucle de capas reduce realmente la longitud de las cadenas de pensamiento. Este checkpoint concreto es la variante de crecimiento no atado con equivalencia logit exacta en el paso 0 respecto a su contraparte compartida (Δ=0,0), lo que permite aislar el efecto del bucle bajo un protocolo de iso-FLOPs estricto.

Es relevante como pieza de investigación reproducible: se entrena sobre el subconjunto de matemáticas de SII-GAIR-NLP/801 con receta y semilla documentadas, y se evalúa sobre seis benchmarks de matemáticas y razonamiento científico con 8.720 trayectorias. No es un modelo para producción generalista, sino un artefacto experimental con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con crecimiento no atado: 8 + 9×2 capas no atadas + 7 = 33 capas (protocolo Method 2, GLM-5.4-Style Retrofit · Untied Growth, iso-FLOPs estricto) |
| Parametros totales | 2.398.402.466 (≈2,40B) |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible en los metadatos; el entrenamiento usa $L \le 32.768$ y la evaluación usa `max_tokens=32.768` |
| Tipos de cuantizacion | no disponible (los pesos se publican en `bfloat16`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bfloat16`), requiere `custom_code` (`trust_remote_code=True`) |

## Arquitectura y entrenamiento

El checkpoint es el contrapunto de crecimiento no atado del Qwen3.5-2B GLM-5.4 Shared. Mientras que la variante compartida reutiliza uno de los bloques 9 veces (8 + 9×2 + 7), la versión Growth desata esos bloques en dos juegos independientes, manteniendo la equivalencia exacta de logits en el paso 0 (Δ=0,0). El objetivo del diseño es poder comparar el bucle de capas sin confundirlo con el aumento de parámetros, de ahí el protocolo de iso-FLOPs estricto. La arquitectura se etiqueta como `qwen35_text_glm54_loop` y `looped-transformer`.

El entrenamiento es un SFT de cadenas de razonamiento largas sobre el subconjunto de matemáticas de `SII-GAIR-NLP/801`, con longitud $L \le 32.768$ y partición *problem-disjoint* de 13.324 ejemplos de entrenamiento, 656 de validación y 1.304 de test. Se realizan 5 épocas, batch global de 128, AdamW con LR coseno de $4\times10^{-5}$ a $4\times10^{-6}$ (10 pasos de calentamiento) y semilla 42. No se menciona uso de RLHF ni de DPO en la información disponible.

## Capacidades

- Generación de cadenas de razonamiento largas (hasta ~32K tokens en evaluación) en matemáticas de competición.
- Razonamiento matemático evaluado en AIME26, HMMT 25F, HMMT 25N, HMMT 26F e IMO-Ans.
- Razonamiento científico de nivel doctoral evaluado en GPQA-D.
- Generación de texto autorregresiva en inglés.
- No se documenta soporte de *tool calling*, agentes, visión, audio ni modo de pensamiento con etiquetas think.
- Capacidades multilingües limitadas al inglés según los metadatos.
- Requiere carga con `custom_code` (`trust_remote_code=True`) por la arquitectura de bucle.

## Casos de uso

- Reproducción de investigación sobre bucles de capas: sirve para replicar la comparativa entre la variante Shared y la Growth bajo iso-FLOPs y medir el efecto del bucle en longitud y precisión de la cadena de pensamiento.
- Ablación de longitud de razonamiento: con 22.480–29.121 tokens de media por respuesta en evaluación, permite estudiar trade-offs entre precisión y longitud en un rango controlado.
- Evaluación de métodos de *verificación matemática*: al generar respuestas de más de 20K tokens, es útil para probar herramientas de grading automático como `math-verify` a escala.
- Baseline para estudios de décodificación especulativa en arquitecturas con parámetros compartidos/no atados: la equivalencia logit en el paso 0 permite estudiar el impacto de peso compartido en el comportamiento de borrado de caché.
- Docencia y estudios de arquitectura: ejemplo concreto de transformer con bucle de 33 capas y 2,40B parámetros para analizar cómo se asignan bloques repetidos frente a bloques independientes.
- Generación de soluciones detalladas de problemas matemáticos de competición en entornos de evaluación offline, aprovechando la licencia Apache 2.0 para distribuir el checkpoint en un banco de pruebas.

## Benchmarks y rendimiento

Resultados publicados en las tablas 1 y 2 del paper, con `temperature=1.0`, `top_p=0.7`, `max_tokens=32.768`, 8.720 trayectorias y grading con `math-verify==0.8.0`:

| Métrica | AIME26 (avg@32) | HMMT 25F (avg@32) | HMMT 25N (avg@32) | HMMT 26F (avg@32) | IMO-Ans (avg@8) | GPQA-D (avg@8) | Macro 6-bench |
|---|---:|---:|---:|---:|---:|---:|---:|
| Precisión (%) | 41,56 | 26,35 | 31,04 | 25,28 | 17,69 | 43,06 | 30,83 |
| Longitud media (tok) | 22.480 | 26.548 | 26.275 | 26.038 | 29.121 | 19.405 | 24.978 |

No se han publicado resultados de benchmarks comparativos frente a modelos similares en la información disponible.

## Requisitos de hardware

- Inferencia en `bfloat16`: pesos de 2,40B en bf16 requieren aproximadamente 4,8 GB, más el espacio de memoria para la caché KV y activaciones; el repositorio ocupa 4,8 GB.
- GPU recomendadas: A100 40/80GB, H100 80GB o cualquier GPU con ≥8 GB de VRAM para bf16 sin cuantizar; una RTX 4090 (24 GB) permitiría además cuantización 4-bit si se dispusiera de formato GGUF (no publicado).
- GPU de consumo: cabe en RTX 3060 12GB, RTX 4070 12GB o superiores en bf16; en 8GB conviene cuantizar a 4-bit (formato no facilitado por el autor).
- Despliegue: el autor solo documenta carga con `transformers` y `trust_remote_code=True`; no hay GGUF, no hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada (el `custom_code` del bucle puede requerir integración específica).
- Latencia y throughput: no disponibles; la longitud media de razonamiento de ~25.000 tokens implica costes de generación elevados en hardware de consumo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos compañeros del paper en la información proporcionada. La comparativa se limita a las características documentadas de la familia:

| Modelo | Parámetros | Contexto | Precisión | Longitud CoT media | Licencia |
|---|---|---:|---|---|---|
| Loop-CoT-Qwen3.5-2B-GLM5.4-Growth | 2,40B | no disponible (evaluación a 32.768 tokens) | Macro 6-bench 30,83% | 24.978 tokens | Apache 2.0 |
| Qwen3.5-2B GLM-5.4 Shared (referencia del paper) | ~2,40B | no disponible | no disponible en esta ficha | no disponible | no disponible |
| Qwen3.5-2B-Base (checkpoint base) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: 0 descargas y 0 likes en el Hub en la fecha de publicación; el autor lo etiqueta como uno de los 16 checkpoints de SFT controlado del paper, no como un modelo listo para producción.
- Requiere `trust_remote_code=True` y `custom_code`, lo que implica ejecutar código del autor y limita el despliegue en entornos con restricciones de seguridad.
- Sobreajuste a matemáticas: entrenado únicamente sobre el subconjunto de matemáticas de SII-GAIR-NLP/801 (13.324 ejemplos), por lo que su competencia en otros dominios no está acreditada.
- Idioma: únicamente inglés según los metadatos; caben degradaciones en castellano u otros idiomas.
- Riesgo de alucinación elevado en un modelo de 2,40B con razonamiento de ~25.000 tokens y precisión macro de 30,83%; la verificación matemática automática es imprescindible al usarlo para generar respuestas.
- Cadenas de pensamiento extremadamente largas (22.480–29.121 tokens de media) que encarecen el coste de inferencia y superan la ventana habitual de muchos despliegues.
- La model card no documenta sesgos, composición exacta del dataset más allá de la fuente, ni resultados de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero no se especifica nada sobre los datos de entrenamiento (SII-GAIR-NLP/801) ni sobre las obligaciones derivadas del código personalizado.

## Enlaces

- Hugging Face: https://huggingface.co/chenxiaoyang893/Loop-CoT-Qwen3.5-2B-GLM5.4-Growth
- Paper: https://arxiv.org/abs/2612.45939
- Código: https://github.com/Lankshdj/Loop
- Dataset: SII-GAIR-NLP/801 (referenciado en la model card; no se proporciona URL directa en la información disponible)
