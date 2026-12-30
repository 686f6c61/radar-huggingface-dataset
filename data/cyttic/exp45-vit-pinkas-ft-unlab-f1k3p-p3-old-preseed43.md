# cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43

## Resumen

`exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43` es un modelo de visión por computador para reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) entrenado por el usuario `cyttic` sobre el corpus histórico *Pinkas*. Se trata de un lector basado en Vision Transformer (ViT) con cabeza CTC que transcribe líneas de manuscritos hebreos históricos (los *pinkasim*, registros comunitarios de los siglos XVII-XIX) a texto plano mediante reconocimiento óptico sin segmentación previa de caracteres.

El modelo es el resultado de un ajuste fino (*fine-tune*) del checkpoint `cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43` con la semilla 42, sobre 83 líneas reales del corpus Pinkas y con aumento de datos activado (rotación, tipo A1 fold 1). Publica métricas de validación sobre 3 páginas *held-out* (108 líneas): CER 0,1695 y WER 0,5603 con decodificación voraz.

Su relevancia es acotada pero concreta: demuestra un flujo experimental reproducible para HTR histórico sobre el dataset *The Pinkas Dataset* (Zenodo 2019, licencia CC-BY-4.0) con licencia MIT, aunque el elevado WER indica que todavía no está listo para transcripción de producción sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza de decodificación CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, procesa líneas de imagen; no se especifica longitud de secuencia del decoder) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el corpus Pinkas es manuscrito hebreo histórico; no se declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder ligero típico de HTR moderno: un backbone **ViT** como codificador visual de la imagen de línea, seguido de una cabeza **CTC** (*Connectionist Temporal Classification*) que predice la secuencia de caracteres sin necesidad de segmentación explícita. Esta combinación es habitual en HTR desde el trabajo de TrOCR y variantes ViT-CTC, y resulta adecuada para líneas de manuscrito densas y con cursiva variable. No se especifica el número de capas, dimensión de embedding ni resolución de entrada en la model card.

El entrenamiento parte de un preentrenamiento (`exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43`) y se ajusta fino con 83 líneas reales del corpus Pinkas bajo aumento de datos (rotación A1 fold 1, script `exp42_pinkas/pinkas_augment.py`), semilla 42. Las páginas de validación son `Page 130_2`, `Page 115_1`, `Page 121_2`, `Page 130_1`, `Page 107_1` y `Page 122_1`. No se indica el número total de tokens de entrenamiento, la composición completa del dataset, ni el uso de RLHF/DPO (irrelevante en un modelo CTC de reconocimiento de texto).

## Capacidades

- Reconocimiento de texto manuscrito línea a línea (HTR) sobre imágenes de manuscritos históricos.
- Decodificación CTC sin segmentación de caracteres previa.
- Aumento de datos aplicado en entrenamiento: rotación (A1 fold 1), que mejora la robustez ante ligeras inclinaciones del escaneo.
- Robusta frente a variabilidad de tinta, contraste y trazo propios del corpus Pinkas (la model card indica validación con imágenes *contrast-stretched*).
- No se declara soporte de tool calling, function calling, modo agente, razonamiento multi-paso ni capacidades multimodales más allá de la lectura de imagen.
- No se declara capacidad multilingüe; el dominio es manuscrito hebreo histórico.
- No dispone de modo *thinking*, audio, vídeo ni generación libre de texto.

## Casos de uso

- **Digitalización de archivos comunitarios históricos**: transcripción línea a línea de *pinkasim* (registros comunitarios judíos europeos) para su incorporación a catálogos digitales, aprovechando que el modelo se ha ajustado específicamente sobre ese corpus.
- **Investigación en HTR histórico**: uso como baseline cuantitativo (CER 0,1695 / WER 0,5603) para comparar arquitecturas ViT-CTC sobre el dataset Pinkas en trabajos académicos de humanidades digitales.
- **Preanotación para revisión humana**: empleo en un flujo de transcripción asistida donde el modelo produce un borrador y un revisor corrige; el CER moderado lo hace viable con post-edición, pero el WER 0,5603 exige revisión siempre.
- **Búsqueda de nombres y fechas**: extracción aproximada de entidades (nombres propios, fechas, importes) a partir de las transcripciones para indización de archivos, aceptando ruido en las palabras.
- **Reproducción de experimentos de fine-tuning**: el repo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, por lo que sirve como referencia para replicar ajustes finos con semilla 42 sobre el mismo backbone.
- **Punto de partida para nuevos ajustes**: al ser un checkpoint intermedio de la serie `exp45`, puede usarse como inicialización para experimentos con más líneas etiquetadas o con otras particiones de páginas.
- **Evaluación de robustez a rotación**: el aumento A1 fold 1 permite estudiar cómo varía el CER ante inclinaciones del escaneo, comparando con el checkpoint preentrenado.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1695 | Dev: 3 páginas, 108 líneas, contrast-stretched, greedy |
| WER | 0,5603 | Dev: 3 páginas, 108 líneas, contrast-stretched, greedy |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros benchmarks generales no aplican a un modelo HTR y no se reportan).

## Requisitos de hardware

- VRAM estimada para inferencia: con 88,5 M de parámetros, el peso en fp32 ocupa aproximadamente 0,35 GB, en fp16 unos 0,18 GB y en int8 unos 0,09 GB, más memoria de activaciones para las imágenes de entrada. El tamaño del repo (0,4 GB) es consistente con pesos fp32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU con latencia mayor por línea.
- Cabe holgadamente en GPU consumer y en GPUs de portátil con 4-6 GB de VRAM; también en Apple Silicon vía MPS.
- Opciones de despliegue: el formato `safetensors` permite carga directa con `transformers` o `timm`; para despliegue en servidor se puede exportar a ONNX o TensorRT. No se incluyen pesos GGUF ni scripts de conversión a `llama.cpp`/Ollama, ya que el modelo no es de tipo generativo de texto.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (HTR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43` | 88,5 M | Imagen de línea (resolución no disponible) | CER 0,1695 / WER 0,5603 en dev Pinkas | MIT | Hugging Face |
| `exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43` (checkpoint previo del mismo autor) | No disponible | No disponible | No disponible (checkpoint de partida) | MIT (presumible, ver repo) | Hugging Face |
| TrOCR (Microsoft) | 62 M (small) / 334 M (base) | Imagen de línea, 384x384 entradas típicas | No evaluado sobre Pinkas | MIT | Hugging Face, transformers |
| Modelos HTR específicos de manuscritos hebreos (p. ej. Kraken o Transkribus) | No disponible | Variable | No disponible en esta búsqueda | Variable | Diversa |

La comparación con TrOCR y con sistemas generalistas es orientativa: no hay métricas cruzadas sobre el corpus Pinkas en la información disponible, por lo que cualquier afirmación de superioridad sería especulativa.

## Limitaciones y advertencias

- **Rendimiento insuficiente para producción sin revisión**: WER 0,5603 implica que más de la mitad de las palabras tienen al menos un error; el CER 0,1695 es aceptable para preanotación, no para transcripción final.
- **Entrenamiento muy pequeño**: solo 83 líneas reales; el modelo puede sobreajustar a las páginas usadas y generalizar mal a otros manuscritos, escribas o resoluciones.
- **Dominio estrecho**: ajustado al corpus Pinkas (manuscrito hebreo histórico). No se garantiza funcionamiento en otros alfabetos, idiomas o documentos impresos modernos.
- **Sesgos y variabilidad del corpus**: el dataset Pinkas procede de un conjunto concreto de archivos; sesgo hacia tinta, soporte y caligrafía de ese corpus. No se analiza en la model card ningún sesgo adicional.
- **Riesgo de alucinación en CTC**: la decodificación greedy puede introducir sustituciones y omisiones en caracteres ambiguos; el WER alto sugiere que el modelo confunde palabras completas.
- **Sin lista de idiomas**: no se declara explícitamente el alfabeto o idioma en los metadatos del Hub; la model card lo infiere del corpus Pinkas (hebreo).
- **Restricciones de licencia**: MIT permite uso comercial y modificación sin restricciones relevantes, pero el dataset de entrenamiento (*The Pinkas Dataset*, Zenodo 2019) es CC-BY-4.0, que exige atribución. Debe cumplirse esa atribución al usar derivados.
- **Caveat de reproducibilidad**: el nombre del run incluye semilla 42 y detalles de augmentación; resultados no reproducidos fuera de este repo. No se reportan métricas en dev de las páginas usadas en entrenamiento, por lo que no se puede aislar sobreajuste.
- **Documentación mínima**: ausencia de parámetros de arquitectura detallados, resolución de entrada, preprocesado exacto y vocabulario (tokenizador) en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f1k3p-p3-old-preseed43
- Checkpoint de preentrenamiento: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f1k3p-p3-preseed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0): Zenodo (referencia citada en la model card; no se proporciona URL exacta)
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento.
