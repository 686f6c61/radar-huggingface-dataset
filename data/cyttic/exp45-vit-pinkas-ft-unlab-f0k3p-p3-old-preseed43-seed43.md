# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed43

## Resumen

`exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed43` es un modelo de visión por computador desarrollado por el usuario `cyttic` (repositorio de Hugging Face) para lectura de texto manuscrito histórico (reconocimiento óptico de escritura, HTR) sobre el dataset Pinkas. Se trata de un lector CTC basado en Vision Transformer (ViT) afinado (`finetune`) a partir del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43`, con semilla 43 y 108 líneas reales del dataset Pinkas repartidas en 3 páginas de adaptación.

El modelo pertenece a la serie experimental `exp45` del autor y no está orientado a uso general, sino a validar la técnica de adaptación con datos etiquetados frente a datos no etiquetados (de ahí las variantes `unlab` y `f0k3p`). Su relevancia es experimental dentro de la línea de investigación del autor sobre lectura de manuscritos históricos con arquitecturas ViT+CTC, no como modelo de producción generalista.

Por tamaño (88,5 millones de parámetros y 0,4 GB en el repositorio) y por su arquitectura de reconocimiento de texto en imágenes, no debe confundirse con un LLM: no genera texto libre ni mantiene conversaciones, sino que transcribe secuencias de caracteres a partir de imágenes de líneas manuscritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con decodificacion CTC para reconocimiento de texto en imagen |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; cuantizaciones publicadas no disponibles) |
| Idiomas soportados | no disponibles en metadatos; el dataset Pinkas contiene manuscritos en hebreo |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Arquitectura de tipo Vision Transformer combinada con una cabeza de decodificación CTC (Connectionist Temporal Classification) para reconocimiento de secuencias de caracteres. El modelo es un `finetune` del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43` con semilla 43, entrenado sobre 108 líneas reales del dataset Pinkas correspondientes a 3 páginas de adaptación (variante `f0k3p` / `p3`).

El entrenamiento incorpora aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). La partición reportada es un pliegue de rotación A1 con páginas de validación retenidas: `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. No se indican el número de pasos de entrenamiento, el tamaño de lote, la tasa de aprendizaje ni la composición completa del dataset de entrenamiento. No consta el uso de RLHF ni de DPO (no aplica a un modelo CTC).

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea sobre imágenes de documentos históricos del dataset Pinkas.
- Transducción de imagen de línea a secuencia de caracteres mediante decodificación CTC (greedy en la evaluación reportada).
- Adaptación con datos etiquetados reducidos: 108 líneas y 3 páginas para el ajuste fino.
- Evaluación con métricas CER y WER sobre páginas de desarrollo.
- Capacidades de generación de texto libre, razonamiento, matemáticas, código, visión general (VQA), audio, tool calling, function calling y agentes multi-paso: no disponibles / no soportadas por el diseño del modelo.
- Multilingüismo general: no disponible; el dominio es escritura hebrea histórica.

## Casos de uso

- Digitalización de libros de cuentas históricos (Pinkas comunitarios): el modelo transcribe líneas manuscritas de página completa divididas en imágenes de línea, sirviendo como primer paso de un pipeline de HTR.
- Etiquetado asistido en proyectos de archivo: integrar el CTC reader sobre lotes de líneas recortadas para pregenerar transcripciones que luego se corrigen manualmente.
- Investigación comparativa sobre adaptación con pocas muestras: el modelo es directamente reproducible como línea base de la serie `exp45` (preentrenamiento `unlab` frente a adaptación con datos reales), con partición de páginas documentada.
- Benchmark interno de reconocimiento de escritura histórica: medir CER/WER sobre las páginas retenidas indicadas en la model card para comparar variantes del autor.
- Integración en entornos con recursos limitados: con 88,5 millones de parámetros y 0,4 GB de pesos puede desplegarse en GPU de consumo para transcripción por lotes, pero no está validado para producción por la ausencia de métricas y de documentación de robustez fuera de su pliegue.
- Construcción de un conjunto de evaluación local: reutilizar `dev_predictions.tsv` y `results.json` como referencia para validar cambios en preprocesado (recorte de líneas, contraste) sobre las mismas tres páginas de desarrollo.

## Benchmarks y rendimiento

Métricas publicadas por el autor en la model card (páginas de desarrollo, 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1742 |
| WER (Word Error Rate) | 0,5622 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de modelo) ni tablas comparativas con otras variantes en la información disponible. No se inventan cifras no proporcionadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35-0,4 GB en `fp32` para 88,5 millones de parámetros, más el espacio activado de imágenes de línea; con `fp16`/`bf16` alrededor de 0,18-0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en lotes moderados; modelos como RTX 3060, RTX 4090, A100 o H100 son válidos aunque sobredimensionados. También es viable ejecución en CPU para lotes pequeños.
- GPU de consumo: sí, cabe sin problemas en GPU de consumo (por ejemplo, GTX 1650, RTX 3050 o superior) gracias al tamaño reducido del modelo.
- Opciones de despliegue: no se documentan en la model card herramientas específicas como vLLM, llama.cpp, Ollama o TGI (no aplican a un ViT+CTC). El uso natural es con `transformers`/PyTorch cargando `model.safetensors` y el código de la serie `exp45`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed43` (este) | ViT + CTC | 88,5 M | no aplica | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) | CER 0,1742 / WER 0,5622 |
| `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43` (checkpoint de partida) | ViT + CTC | no disponible | no aplica | MIT (según repositorio del autor, no disponible en la información) | Hugging Face | no disponible |
| Otros modelos HTR del dataset Pinkas | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría; los modelos comparables dentro de la serie del autor no tienen métricas publicadas en esta consulta.

## Limitaciones y advertencias

- Modelo experimental de la serie `exp45` del autor: no está documentado para uso en producción ni fuera del dominio del dataset Pinkas.
- Riesgo de error alto: CER de 0,1742 y WER de 0,5622 sobre 3 páginas de desarrollo indican que más de la mitad de las palabras contienen errores; exigiría revisión humana en cualquier flujo real.
- Evaluación muy limitada: solo 3 páginas y 108 líneas, con contraste estirado y decodificación greedy; no hay estimación de varianza ni validación cruzada completa en la información disponible.
- Sesgos de dominio: entrenado y evaluado sobre manuscritos del dataset Pinkas (hebreo histórico, CC-BY-4.0); no hay garantías sobre otros corpus, idiomas, estilos de escritura ni calidades de escaneo.
- La licencia MIT cubre el modelo, pero el dataset Pinkas tiene licencia CC-BY-4.0, lo que implica obligación de atribución al usar datos derivados.
- Sin información sobre idiomas soportados en los metadatos del Hub; el pipeline (`pipeline`) y la tarea están marcados como no disponibles.
- Al ser un modelo de salida fija por CTC, no soporta instrucciones, tool calling ni conversación; cualquier uso fuera de reconocimiento de líneas no está contemplado.
- No se especifican requisitos de preprocesado (recorte de líneas, estirado de contraste) además de lo indicado en la model card; los resultados dependen fuertemente de estos pasos.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-preseed43-seed43
- Checkpoint base citado: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43
- Dataset Pinkas (referencia bibliográfica citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL concreta de descarga no disponible en la información proporcionada.
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
