# Miosp/charm-onnx

## Resumen

Charm (ONNX) es una exportación a formato ONNX de los modelos de evaluación de estética y calidad de imagen Charm, presentados en CVPR 2025 por F. Behrad, T. Tuytelaars y J. Wagemans. El modelo original, disponible en el repositorio `FatemehBehrad/Charm`, emplea un esquema de tokenización para Vision Transformers (ViT) que preserva composición, alta resolución, relación de aspecto e información multiescala, usando DINOv2 como backbone.

Esta exportación, publicada por Miosp, convierte los checkpoints PyTorch originales a ONNX con operaciones estándar, de modo que la inferencia solo requiere `onnxruntime`, `numpy` y `pillow`. El repositorio incluye siete variantes, una por conjunto de datos de entrenamiento (aesthetics: `aadb`, `ava`, `baid`, `para`, `tad66k`; quality: `koniq10k`, `spaq`), cada una con su `model.onnx` en fp32 y la tabla de embeddings posicionales de DINOv2.

La relevancia de esta ficha radica en que permite desplegar evaluación automática de estética y calidad fotográfica en entornos sin PyTorch, con paridad numérica cercana al modelo original (diferencias inferiores al 1e-6 con los mismos tokens y del 0,5 % del rango de puntuación de extremo a extremo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2) con esquema de tokenización Charm (multiescala, alta resolución, relación de aspecto) |
| Parametros totales | No disponible en la model card (backbone DINOv2-small en 6 variantes y DINOv2-large en `ava`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada por parches de 14×14 px y tokens multiescala) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en fp32 |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, fp32, operaciones estándar) + `pos_embed.npy` |

## Arquitectura y entrenamiento

Charm es un esquema de tokenización para ViT que, a diferencia del recorte y redimensionado convencional, conserva la composición original, la relación de aspecto, la alta resolución y la información multiescala de la imagen. El backbone es DINOv2, y la selección de parches de alta resolución se realiza mediante un ranking basado en FFT (implementado en la exportación solo en su variante `frequency`, la recomendada por los autores). La cabeza de predicción produce una puntuación de estética o calidad según el conjunto de datos: salida directa de la cabeza en `aadb`, `baid`, `koniq10k`, `spaq` y `tad66k`; media de una distribución 1-10 en `ava`; media de una distribución 1-5 en `para`.

La exportación a ONNX reescribe el forward pass con operaciones trazables y pliega las capas LayerScale de DINOv2 en las lineales previas, lo que es numéricamente equivalente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La precisión frente a los modelos PyTorch originales es de menos de 1e-6 con los mismos tokens y de hasta un 0,5 % del rango de puntuación de extremo a extremo, debido a la sensibilidad del ranking FFT a errores de redondeo en punto flotante.

## Capacidades

- Evaluación de estética de imágenes (variantes `aadb`, `ava`, `baid`, `para`, `tad66k`).
- Evaluación de calidad de imagen (variantes `koniq10k`, `spaq`).
- Clasificación de imágenes con salida de distribución (`prediction [batch, classes]`) y puntuación agregada (`score [batch]`).
- Tokenización Charm reimplementada en NumPy, sin dependencia de PyTorch.
- Inferencia por lotes, siempre que las imágenes compartan el mismo número de tokens (no hay máscara de atención).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Filtrado automático de imágenes en plataformas de stock o bancos de fotos: puntuar cada imagen con la variante `ava` o `aadb` para ordenar o descartar candidatas antes de revisión humana.
- Control de calidad en pipelines de generación de imágenes: usar `koniq10k` o `spaq` para detectar artefactos o degradación en imágenes sintéticas antes de publicarlas.
- Moderación de contenido visual en redes sociales: combinar la puntuación de estética con reglas de negocio para priorizar revisiones.
- Selección de miniaturas o portadas: puntuar con `para` (media de distribución 1-5) para elegir la imagen más atractiva de un conjunto.
- Investigación en estética computacional: reproducir resultados de CVPR 2025 en entornos sin PyTorch usando `onnxruntime`.
- Integración en servicios serverless: al requerir solo `onnxruntime`, `numpy` y `pillow`, el modelo se despliega en funciones ligeras sin GPU dedicada.
- Evaluación de datasets de entrenamiento para modelos generativos: puntuar lotes con `tad66k` o `baid` para caracterizar la calidad estética de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la paridad numérica frente a los modelos PyTorch originales: coincidencia inferior a 1e-6 con los mismos tokens y desviación de hasta el 0,5 % del rango de puntuación de extremo a extremo en imágenes completas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,5 GB en total y cada variante se carga por separado. El backbone DINOv2-small (6 variantes) es sustancialmente más ligero que DINOv2-large (`ava`).
- GPU recomendadas: no disponibles en la información proporcionada; al ser ONNX con operaciones estándar, funciona en CPU con `onnxruntime` y en GPU con el proveedor CUDA de ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí para las variantes DINOv2-small, aunque no se especifica VRAM exacta.
- Opciones de despliegue: `onnxruntime` (CPU o GPU), integración vía el paquete `charm-onnx` (`pip install git+https://github.com/Miosp/charm-onnx`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Charm (ONNX) | No disponible (DINOv2-small/large) | Parches 14×14 multiescala | Estética y calidad | Apache-2.0 | ONNX en HF |
| Charm (PyTorch original) | No disponible (DINOv2-small/large) | Parches 14×14 multiescala | Estética y calidad | Apache-2.0 | PyTorch en HF |
| NIMA | No disponible | Imagen redimensionada | Estética | No disponible | Disponible |
| MUSIQ | No disponible | Imagen multiescala | Calidad | No disponible | Disponible |

No se dispone de datos cuantitativos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No hay máscara de atención: el batching solo es posible con imágenes del mismo número de tokens.
- Solo se implementa la selección de parches `frequency`; otras variantes del tokenizador original no están disponibles.
- La tokenización basada en FFT puede diferir ocasionalmente en una de las 64 regiones de alta resolución por redondeo en punto flotante.
- No se especifican sesgos conocidos ni riesgo de alucinación (no es un modelo generativo).
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia.
- El modelo puntúa estética y calidad según los datasets de entrenamiento; los sesgos de esos datasets (por ejemplo, preferencias culturales o de composición) se heredan.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Miosp/charm-onnx
- Modelo base: https://huggingface.co/FatemehBehrad/Charm
- Código y script de exportación: https://github.com/Miosp/charm-onnx
- Repositorio original Charm: https://github.com/FBehrad/Charm
- Paper CVPR 2025: Charm: The Missing Piece in ViT Fine-Tuning for Image Aesthetic Assessment (Behrad, Tuytelaars, Wagemans), páginas 7815-7824.
