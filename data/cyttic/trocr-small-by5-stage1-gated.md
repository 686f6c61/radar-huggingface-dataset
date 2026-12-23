# cyttic/trocr-small-BY5-stage1-gated

## Resumen

`cyttic/trocr-small-BY5-stage1-gated` es un modelo de reconocimiento óptico de caracteres (OCR) basado en TrOCR en su variante "small", publicado por el usuario `cyttic`. Se trata de un fine-tuning de `cyttic/trocr-hebrew-small-untrained`, un checkpoint TrOCR de arquitectura vision-encoder-decoder orientado a texto hebreo, y el nombre del repositorio sugiere una primera etapa ("stage1") de entrenamiento con algún mecanismo de compuerta ("gated") sobre el conjunto BY5.

El modelo sigue el pipeline `image-text-to-text` de Transformers: recibe una imagen con texto y genera la transcripción correspondiente. Con 235.097.600 parámetros y un repositorio de 2,8 GB en formato safetensors, es un modelo pequeño dentro de la familia TrOCR, pensado para despliegue en entornos con recursos limitados.

Su relevancia es limitada y experimental: la model card está generada automáticamente, no documenta el conjunto de entrenamiento ni el uso previsto, y las métricas reportadas (CER 0,7721 y WER 1,1924) indican un rendimiento muy bajo, propio de un checkpoint intermedio de entrenamiento más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parámetros totales | 235.097.600 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (el checkpoint base está orientado a hebreo según su nombre) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura TrOCR (Transformer-based Optical Character Recognition), un esquema encoder-decoder: un encoder de visión tipo ViT procesa la imagen de entrada y un decoder autorregresivo tipo Transformer genera la secuencia de tokens de texto. En la variante "small" de TrOCR, el encoder y el decoder son compactos, lo que explica los aproximadamente 235 millones de parámetros totales.

El entrenamiento se realizó con el `Trainer` de Transformers sobre un conjunto de datos no especificado ("unknown dataset" según la model card). Los hiperparámetros documentados son: learning rate 5e-05, batch size de entrenamiento 8 con acumulación de gradientes de 2 (batch efectivo 16), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 1550 pasos de warmup, 1,0 época y precisión mixta nativa (AMP), con semilla 42. El entrenamiento alcanzó el paso 15.500. Las versiones de framework fueron Transformers 5.15.0, PyTorch 2.10.0+cu128, Datasets 5.0.1 y Tokenizers 0.22.2.

La evolución de las métricas durante el entrenamiento muestra una pérdida de validación que desciende de 6,5881 (paso 2000) a 6,1414 (paso 15500), con un CER que baja de 0,8174 a 0,7721 y un WER que oscila entre 1,1304 y 1,3414. Estos valores son coherentes con un modelo que aún no ha convergido a una transcripción utilizable.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) mediante generación secuencial de tokens a partir de la imagen.
- Pipeline `image-text-to-text` de Transformers, compatible con `endpoints_compatible`.
- Fine-tuning sobre un checkpoint TrOCR orientado a hebreo; el nombre del modelo sugiere entrenamiento específico para ese alfabeto, aunque no se documenta el conjunto de datos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general (más allá del OCR), audio ni modo de razonamiento extendido.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Digitalización de documentos hebreos: el modelo podría emplearse para transcribir imágenes de texto hebreo escaneado, dado el origen del checkpoint base, aunque el CER reportado (0,7721) indica que la precisión sería insuficiente para producción sin entrenamiento adicional.
- Punto de partida para fine-tuning: al ser un checkpoint de etapa 1 con hiperparámetros documentados, puede servir como base para continuar el entrenamiento sobre un corpus propio de OCR.
- Experimentación académica con TrOCR: útil para reproducir el pipeline de entrenamiento de TrOCR en variantes "small" y comparar curvas de pérdida y CER.
- Evaluación de mecanismos "gated": el sufijo "gated" del nombre sugiere que el checkpoint incorpora alguna técnica de compuerta; puede usarse para estudiar su efecto en la convergencia.
- Prototipado de OCR en entornos con recursos limitados: con 235 millones de parámetros, cabe en GPUs de gama media para inferencia y permite iterar rápidamente en pipelines de visión.
- Generación de datos sintéticos de OCR: si se mejora el modelo, podría usarse para etiquetar imágenes y construir datasets de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de evaluación del entrenamiento reportadas por el autor:

| Métrica | Valor (paso 15500, época 1.0) |
|---|---|
| Loss (validación) | 6,1414 |
| CER | 0,7721 |
| WER | 1,1924 |

Evolución durante el entrenamiento:

| Paso | Época | Validation Loss | CER | WER |
|---|---|---|---|---|
| 2000 | 0,1290 | 6,5881 | 0,8174 | 1,3414 |
| 4000 | 0,2581 | 6,3714 | 0,7781 | 1,1430 |
| 6000 | 0,3871 | 6,3217 | 0,8099 | 1,2750 |
| 8000 | 0,5161 | 6,2336 | 0,7737 | 1,1304 |
| 10000 | 0,6452 | 6,1967 | 0,7865 | 1,1806 |
| 12000 | 0,7742 | 6,1668 | 0,7863 | 1,1763 |
| 14000 | 0,9032 | 6,1480 | 0,7714 | 1,1946 |
| 15500 | 1,0 | 6,1414 | 0,7721 | 1,1924 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,8 GB en safetensors, por lo que la inferencia en fp32 requeriría del orden de 3-4 GB de VRAM; en fp16/bf16, aproximadamente 1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: Transformers (pipeline `image-text-to-text`), endpoints de Hugging Face (marcado como `endpoints_compatible`). No se documentan soportes específicos para vLLM, llama.cpp, Ollama ni TGI, que además no son habituales para arquitecturas vision-encoder-decoder de OCR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-small-BY5-stage1-gated | 235,1 M | No disponible | CER 0,7721 / WER 1,1924 (validación propia) | CC BY-NC-SA 4.0 | Hugging Face |
| microsoft/trocr-small-printed | ~334 M (TrOCR small) | No disponible | No disponible en esta ficha | MIT (según el modelo original de Microsoft) | Hugging Face |
| microsoft/trocr-base-printed | ~558 M (TrOCR base) | No disponible | No disponible en esta ficha | MIT (según el modelo original de Microsoft) | Hugging Face |

La comparación con los TrOCR originales de Microsoft es la más directa por arquitectura y familia. El checkpoint aquí descrito es más pequeño que el TrOCR small estándar (235 M frente a ~334 M), probablemente por diferencias en el tamaño del vocabulario o del decoder, y su licencia CC BY-NC-SA 4.0 restringe el uso comercial, a diferencia de los modelos originales de Microsoft.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,7721 y WER de 1,1924 indican que la mayoría de los caracteres y palabras se transcriben incorrectamente; no es apto para producción.
- Documentación inexistente: la model card está generada automáticamente y no describe el conjunto de datos, el uso previsto ni las limitaciones.
- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia cualquier obra derivada, lo que limita su aplicación en productos.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no es posible evaluar sesgos de dominio, alfabeto o calidad de imagen.
- Idiomas: no se declaran idiomas soportados; el nombre del checkpoint base sugiere hebreo, pero no hay confirmación ni evaluación multilingüe.
- Riesgo de alucinación en OCR: los modelos generativos de OCR pueden producir transcripciones plausibles pero incorrectas, especialmente con texto borroso o fuera de dominio.
- Checkpoint intermedio: el nombre "stage1" y las métricas sugieren que es una etapa intermedia de entrenamiento, no un modelo final.
- Compatibilidad de framework: entrenado con Transformers 5.15.0 y PyTorch 2.10.0, versiones muy recientes; pueden existir problemas de carga en entornos con versiones anteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-small-BY5-stage1-gated
- Modelo base: https://huggingface.co/cyttic/trocr-hebrew-small-untrained
- Repositorio de TrOCR (Microsoft, referencia de arquitectura): https://github.com/microsoft/unilm/tree/master/trocr
- Paper de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
