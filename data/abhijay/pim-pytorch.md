# abhijay/pim-pytorch

## Resumen

PIM (Perceptual Information Metric) es una métrica de distancia perceptual de referencia completa (full-reference) para imágenes, originalmente propuesta por Bhardwaj, Fischer, Ballé y Chinen en NeurIPS 2020. Este repositorio, publicado por el usuario abhijay, no contiene pesos del modelo vision-language con el que se confunde por el identificador, sino una reimplementación en PyTorch de PIM-1 y PIM-5 entrenada desde cero exclusivamente con vídeos cuyas licencias permiten uso comercial, lo que resuelve el principal obstáculo de la métrica original (entrenada con 40 000 vídeos de YouTube de licencia incierta).

El modelo no genera texto ni responde a prompts: recibe dos imágenes en formato `[B, 3, H, W]` en sRGB dentro del rango `[0, 1]` y devuelve una distancia escalar por par, donde un valor menor indica mayor similitud perceptual. Se entrenó de forma no supervisada, sin valoraciones humanas, usando únicamente pares de fotogramas vecinos de vídeo. Su relevancia actual radica en que ofrece una métrica perceptual alternativa a PSNR/SSIM con pesos de licencia Apache 2.0 y trazabilidad completa de los datos de entrenamiento (1 066 645 pares de fotogramas procedentes de 6 516 vídeos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de distancia perceptual con modelo generativo marginal (mezcla de 5 componentes en PIM-5; 1 componente determinista en PIM-1); implementación en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (uso comercial permitido) |
| Formato de pesos | `.pt` (checkpoints de PyTorch: `pim1.pt`, `pim5.pt`) |

## Arquitectura y entrenamiento

PIM es una métrica de calidad perceptual de referencia completa basada en teoría de la información: modela la distribución marginal de las imágenes mediante una mezcla de componentes (1 en PIM-1, 5 en PIM-5) y calcula la distancia perceptual entre dos imágenes como una divergencia de información entre sus representaciones. PIM-1 produce una distancia determinista; PIM-5 incorpora la mezcla de cinco componentes para una estimación más rica. El repositorio no detalla la arquitectura interna de la red (capas, dimensión de features, número de parámetros).

El entrenamiento siguió el calendario del artículo original: 100 000 pasos, batch 50, optimizador Adam con tasa de aprendizaje 1e-3, reducida a 1e-4 a partir del paso 50 000 y a 1e-5 a partir del 80 000, con β annealing durante 10 000 pasos. A diferencia del trabajo original, se añadieron aumentos no presentes en el paper: volteo horizontal, rotaciones de 90°, intercambio aleatorio del orden de los fotogramas, color jitter, pequeña variación independiente de exposición por fotograma y corrupciones al estilo ImageNet-C (desenfoque, JPEG, pixelado) aplicadas de forma idéntica a ambos fotogramas. Los datos de entrenamiento son 1 066 645 pares de fotogramas vecinos extraídos de 6 516 vídeos procedentes de Wikimedia Commons, Microsoft VCD2, YouTube UGC, Waterloo IVC 4K y REDS, cada uno con su licencia y atribución registradas. No se empleó RLHF, DPO ni valoraciones humanas.

## Capacidades

- Cálculo de distancia perceptual full-reference entre dos imágenes (menor valor = mayor similitud).
- Evaluación de calidad de imagen: comparación de una imagen distorsionada con su referencia.
- Extracción de características de imagen (pipeline declarado en Hugging Face: `image-feature-extraction`).
- Versión determinista (PIM-1) y versión probabilística con mezcla de 5 componentes (PIM-5).
- Entrada en tensor PyTorch `[B, 3, H, W]` en sRGB normalizado a `[0, 1]`; salida como tensor de forma `[B]`.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Evaluación de códecs y pipelines de compresión: usar la distancia PIM-5 como métrica objetiva para comparar la calidad percibida de vídeo/imagen codificada frente al original, en lugar de PSNR o SSIM, ya que PIM-1 retrenado obtiene 69,45 en BAPPS 2AFC frente a los valores nulos de PSNR en esa tarea.
- Superresolución y restauración de imagen: validar modelos de upscaling o denoising midiendo la distancia PIM a la imagen de referencia de alta calidad, alineada con la percepción humana.
- Control de calidad en producción de contenido: detectar automáticamente artefactos de compresión o degradación comparando cada fotograma servido con su máster.
- Selección de hiperparámetros en procesamiento de imagen (filtrado, tonemapping, reducción de ruido): optimizar configuraciones minimizando PIM frente a la referencia.
- Investigación en métricas de calidad perceptual: reproducir y extender los resultados del artículo original con pesos de licencia comercial, útil para empresas que no pueden usar los pesos originales de Google.
- Auditoría de datasets de imagen/vídeo: cuantificar la similitud entre muestras o detectar pares casi duplicados mediante pares de fotogramas.
- Integración en pipelines de CI/CD de visión por computador: añadir una comprobación numérica de no-regresión perceptual cuando se actualiza un modelo de superresolución o compresión.

## Benchmarks y rendimiento

Resultados publicados en la model card (BAPPS validación completa en 2AFC % y JND mAP %; CLIC 2021 perceptual track validación con 5 220 juicios humanos por pares, agreement %):

| Modelo | Datos de entrenamiento | BAPPS 2AFC | BAPPS JND | CLIC 2021 val |
|---|---|---|---|---|
| PSNR | n/a | n/a | n/a | 57,29 |
| PIM-1 original (paper) | 40k vídeos de YouTube | 68,82 | 64,46 | n/a |
| PIM-1 retrenado | 6 516 vídeos de uso comercial | 69,45 | 64,78 | pendiente |
| PIM-5 original (paper) | 40k vídeos de YouTube | 69,11 | 64,40 | n/a |
| PIM-5 retrenado | 6 516 vídeos de uso comercial | 69,23 | 64,39 | 73,33 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indican parámetros totales; el tamaño del repo es de 0,0 GB).
- GPU recomendadas: no disponible; no se publican requisitos específicos.
- Cabe en GPU de consumo: no disponible; al cargarse con `torch.load(..., map_location='cpu')` puede ejecutarse en CPU según el ejemplo de uso.
- Opciones de despliegue: PyTorch con el paquete `pim_torch` del repositorio `abhijay9/pim-pytorch` y descarga de pesos vía `huggingface_hub.hf_hub_download`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | BAPPS 2AFC | BAPPS JND | CLIC 2021 val | Licencia / disponibilidad |
|---|---|---|---|---|---|
| PIM-1 (este repo, retrenado) | Métrica perceptual full-reference | 69,45 | 64,78 | pendiente | Apache 2.0, pesos en HF |
| PIM-5 (este repo, retrenado) | Métrica perceptual full-reference | 69,23 | 64,39 | 73,33 | Apache 2.0, pesos en HF |
| PIM-1 / PIM-5 original (Google Research) | Métrica perceptual full-reference | 68,82 / 69,11 | 64,46 / 64,40 | n/a | Implementación TensorFlow Apache 2.0; pesos entrenados en 40k vídeos de YouTube de licencia incierta |
| PSNR | Métrica clásica full-reference | n/a | n/a | 57,29 | Dominio público (función matemática) |
| SSIM, LPIPS | Métricas perceptuales de referencia | no disponible | no disponible | no disponible | LPIPS Apache 2.0; SSIM de dominio público |

## Limitaciones y advertencias

- Es una métrica de distancia, no un modelo generativo ni un modelo de lenguaje: no admite prompts, tool calling ni generación de texto.
- El identificador `pim-pytorch` no corresponde al modelo PIM de texto/visión de otros autores; no confundir con modelos homónimos.
- El repo tiene 0 descargas y 0 likes en el momento del registro, por lo que no existe validación comunitaria del estado de los checkpoints.
- La separación entre PSNR y el código del autor no está validada en CLIC 2021 para PIM-1 retrenado (valor "pendiente").
- Los datos de entrenamiento heredan las licencias de los vídeos fuente (CC BY 2.0/3.0/4.0, CC0, CDLA-Permissive-2.0, Waterloo IVC 4K database notice, REDS CC BY 4.0); la model card indica explícitamente que su resumen no es asesoramiento legal.
- No se especifican parámetros totales, tamaño exacto en disco ni requisitos de hardware, lo que impide estimar con precisión el coste de despliegue.
- Las métricas perceptuales pueden presentar sesgos hacia las características de vídeo dominantes en el conjunto de entrenamiento (contenido de Wikimedia Commons, VCD2, YouTube UGC, IVC 4K y REDS) y degradarse en dominios muy distintos (imágenes médicas, gráficos sintéticos, HDR).
- Al no estar entrenada con juicios humanos, la métrica puede discrepar de las preferencias humanas en casos no representados por los pares de fotogramas vecinos.
- Se recomienda fijar la versión de `torch` y el estado del repositorio `abhijay9/pim-pytorch` antes de integrarlo en producción, dado el bajo nivel de mantenimiento observado.
- Riesgo de alucinación: no aplica directamente (no genera texto), pero sí riesgo de valores de distancia no calibrados fuera de la distribución de entrenamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abhijay/pim-pytorch
- Dataset de entrenamiento: https://huggingface.co/datasets/abhijay/pim-video-pairs
- Repositorio de código: https://github.com/abhijay9/pim-pytorch
- Implementación original (TensorFlow, Google Research): https://github.com/google-research/perceptual-quality
- Paper: Bhardwaj, Fischer, Ballé, Chinen, "An Unsupervised Information-Theoretic Perceptual Quality Metric", NeurIPS 2020 (referencia bibtex en la model card)
