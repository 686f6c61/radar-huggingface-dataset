# nasa-cisto-data-science-group/satvision-pix4d-cloud-base

## Resumen

SatVision-Pix4DCloud Base es un modelo de visión por computador para observación de la Tierra desarrollado por el NASA CISTO Data Science Group. Se trata de un autoencoder enmascarado (MAE) de tipo espacio-temporal entrenado sobre radiancias espectrales del instrumento ABI (Advanced Baseline Imager) a bordo de los satélites geoestacionarios GOES-16 y GOES-17. El modelo aprende representaciones de las 16 bandas espectrales (C01–C16) en secuencias temporales de 7 fotogramas separados nominalmente 20 minutos, sobre una rejilla de 1 km y teselas de 512 × 512 píxeles.

La arquitectura es un transformer personalizado en PyTorch (no es un `transformers.AutoModel`), con un encoder de anchura 1024, 24 bloques y 16 cabezas de atención, y un decoder de anchura 512, 8 bloques y 16 cabezas. El modelo completo tiene aproximadamente 336 millones de parámetros, incluyendo el decoder y los parámetros posicionales. Esta release corresponde al checkpoint tras 100 épocas de preentrenamiento (paso de optimizador 56.300) y sustituye a los pesos preliminares de la rama principal.

Su relevancia radica en que proporciona un backbone auto-supervisado específico para imágenes satelitales geoestacionarias multibanda y multitemporales, útil como extractor de características congeladas para tareas meteorológicas posteriores (nowcasting de nubes, reconstrucción, segmentación), sin necesidad de etiquetas durante el preentrenamiento. No incluye ninguna cabeza de tarea meteorológica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MAE espacio-temporal personalizado (encoder + decoder), PyTorch |
| Parametros totales | 336.485.888 (aprox. 336 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Secuencia de 7 fotogramas temporales; tesela de 512 × 512 píxeles con parches de 16 × 16 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de visión; sin capacidades de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con exportación legacy adicional |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de masked autoencoder (MAE) adaptado a datos satelitales multiespectrales y multitemporales. La entrada es un tensor `[batch, time, 16, height, width]` con radiancias ABI Level-1B de las 16 bandas en orden C01–C16, muestreadas a 1 km y teseladas en 512 × 512. Cada fotograma se divide en parches espaciales de 16 × 16 píxeles. El encoder tiene anchura 1024, 24 bloques transformer y 16 cabezas de atención; el decoder tiene anchura 512, 8 bloques y 16 cabezas.

El preentrenamiento utiliza una ratio de enmascaramiento de 0,75 con máscaras que varían entre pasos temporales. La función de pérdida combina pérdida de píxel Charbonnier (peso 0,7), pérdida de gradiente Sobel (0,2) y pérdida SSIM multiescala (0,1), esta última sobre canales visibles/infrarrojo cercano configurados. Se incorporan componentes temporales codificados a partir de marcas UTC reales (`[year − 2000, month − 1, day − 1, hour, minute]`). La normalización es por banda: `(radiance − training_mean) / training_std`. La cabeza opcional de refinamiento de píxel está desactivada en este checkpoint.

## Capacidades

- Reconstrucción enmascarada de radiancias ABI multibanda a resolución completa de 512 × 512, con soporte de uno o varios pasos temporales.
- Extracción de representaciones congeladas del encoder mediante `forward_encoder`, con token de clase inicial y tokens de parches espaciales a lo largo del tiempo.
- Modelado espacio-temporal de secuencias de 7 fotogramas para capturar evolución de nubes y estructuras atmosféricas.
- Reconstrucción condicionada por marcas temporales UTC reales.
- Soporte de máscaras variables por paso temporal durante la reconstrucción.
- No incluye tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.
- No incluye cabeza de tarea meteorológica; las tareas downstream requieren cabezas o adaptadores propios.

## Casos de uso

- Nowcasting de nubes: usar las representaciones del encoder congelado como entrada a una cabeza ligera de predicción de máscaras de nubosidad a corto plazo; la validación del autor reporta IoU medio de lead en downstream nowcasting de 0,485 con el checkpoint de época 100.
- Reconstrucción e interpolación de observaciones faltantes: rellenar píxeles ocultos o ausentes en secuencias ABI usando `reconstruct` con máscaras controladas, útil para corregir huecos en archivos Level-1B.
- Extracción de características para clasificación de fenómenos: emplear `forward_encoder` con `mask_ratio=0.0` para generar embeddings espacio-temporales que alimenten clasificadores de nubes, niebla o estructuras convectivas.
- Preentrenamiento transferido a tareas de teledetección: inicializar modelos downstream de segmentación o detección sobre imágenes geoestacionarias, aprovechando el preentrenamiento auto-supervisado sobre 16 bandas.
- Control de calidad de datos satelitales: detectar anomalías o artefactos comparando la reconstrucción del modelo con la observación real en píxeles no enmascarados.
- Investigación en representaciones auto-supervisadas: estudiar el efecto de la componente temporal y del enmascaramiento variable por paso en el aprendizaje de dinámica atmosférica.
- Prototipado de pipelines de asimilación o preprocesado: generar composites con píxeles observados preservados (`prediction * hidden_mask + input * (1 - hidden_mask)`) para visualización y análisis.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas de validación interna para selección de checkpoint, no benchmarks estándar:

| Medida de validación | Checkpoint anterior ("epoch61") | Época 100 |
|---|---:|---:|
| Objetivo de reconstrucción (menor es mejor) | 0,064512 | 0,060806 |
| IoU medio de lead en nowcasting downstream (mayor es mejor) | 0,482725 | 0,485148 |

La comparación de nowcasting usó la misma semilla, ajustes, límite de 6.000 actualizaciones y umbral fijo de 0,5. Es un experimento de selección de checkpoint solo sobre validación, no un test held-out ni una afirmación de rendimiento downstream universal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y por la naturaleza del modelo (visión satelital) no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 336 M parámetros en float32 los pesos ocupan aproximadamente 1,3–1,4 GB, pero la activación sobre tensores `[B,T,16,512,512]` domina el consumo. El autor recomienda empezar con batch size 1 y dimensionar el dispositivo.
- La codificación completa sin máscara y la reconstrucción con 75 % de enmascaramiento tienen requisitos de memoria distintos; la extracción de los 7 fotogramas sin enmascarar puede requerir memoria sustancial.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño de pesos, cualquier GPU con suficiente VRAM para las activaciones (p. ej. RTX 4090, A100, H100) es candidata; la viabilidad en GPU de consumo depende del tamaño de lote y del número de fotogramas.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no es un modelo de lenguaje). El despliegue es vía PyTorch nativo con el código incluido en `code/` y `load_model.py`.
- Entorno validado por el autor: Python 3.11, PyTorch 2.15.0, torchvision 0.29.2, timm 1.0.30, NumPy 1.26.4, safetensors 0.8.0, yacs 0.1.8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones directas en la información proporcionada. Como referencia cualitativa de la misma categoría (backbones auto-supervisados para teledetección), podrían considerarse modelos como SatMAE o Prithvi, pero no se han facilitado sus cifras para una comparación rigurosa.

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SatVision-Pix4DCloud Base | 336 M | 7 fotogramas × 16 bandas × 512 × 512 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; cualquier uso conversacional es inaplicable.
- Requiere preprocesado estricto: convención de radiancia de entrenamiento, orden de bandas C01–C16, rejilla de 1 km y normalización por banda. Temperaturas de brillo, reflectancias, imágenes RGB o arrays normalizados por imagen no son sustitutos directos.
- La transferencia entre sensores requiere un preprocesado validado por separado.
- El soporte de un solo fotograma no implica rendimiento equivalente a la inferencia con 7 fotogramas.
- No incluye cabeza de tarea meteorológica; el rendimiento downstream depende de cabezas y datos propios.
- Las métricas publicadas son de validación para selección de checkpoint, no un test held-out; no deben interpretarse como garantía de rendimiento universal.
- Riesgo de alucinación en sentido amplio: la reconstrucción puede generar contenido plausible pero incorrecto en regiones enmascaradas; no debe usarse como observación real sin validación.
- Sesgos: no documentados por el autor; el modelo está entrenado sobre una región y sensor específicos (GOES-16/17 ABI), lo que limita su generalización geográfica y a otros instrumentos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y recomienda revisar `load_model.py` y el código incluido antes de ejecutarlo.
- El código de implementación está incluido en el repositorio y aislado de un checkout de desarrollo; conviene fijar la revisión (`330m-epoch100-20261105`) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/nasa-cisto-data-science-group/satvision-pix4d-cloud-base
- Repositorio del modelo (revisión fijada): https://huggingface.co/nasa-cisto-data-science-group/satvision-pix4d-cloud-base/tree/330m-epoch100-20261105
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
