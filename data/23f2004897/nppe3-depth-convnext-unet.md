# 23f2004897/nppe3-depth-convnext-unet

## Resumen

El modelo `23f2004897/nppe3-depth-convnext-unet` es un estimador de profundidad monoccular (depth estimation) desarrollado por el usuario 23f2004897 y publicado en Hugging Face. Utiliza como encoder ConvNeXt-Tiny preentrenado en ImageNet (variante `convnext_tiny.in12k_ft_in1k`) acoplado a un decoder U-Net que predice profundidad en escala logarítmica expresada en metros sobre recortes del dataset NYU Depth V2. No se utilizó ningún modelo de profundidad preentrenado como base; el autor indica explícitamente que el entrenamiento se realizó desde el encoder de clasificación.

El modelo tiene 35.013.793 parámetros en total y un tamaño de repositorio de 0,1 GB en formato safetensors. La salida es un mapa de profundidad a resolución 416×544 con test-time augmentation (hflip). El autor reporta un RMSE de validación de 0,6519. Es un modelo experimental con 0 descargas y 0 likes en el Hub, sin licencia declarada ni metadatos de pipeline, lo que lo sitúa como un artefacto de investigación temprana más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (encoder, `convnext_tiny.in12k_ft_in1k`) + U-Net (decoder) |
| Parametros totales | 35.013.793 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto); entrada de imagen a 416×544 |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; salida numerica de profundidad) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red totalmente convolucional de tipo encoder-decoder. El encoder es ConvNeXt-Tiny inicializado con pesos de ImageNet (`convnext_tiny.in12k_ft_in1k`), y el decoder es una U-Net que reconstruye la resolución espacial para predecir un mapa de profundidad en escala logarítmica, convertida posteriormente a metros. La salida se produce a 416×544 píxeles y se aplica test-time augmentation con flip horizontal (`tta_hflip: true`).

Según la model card, el entrenamiento se realizó sobre el split `train` de NYU Depth V2 (recortes), con una función de pérdida combinada de SILog (scale-invariant logarithmic loss) + L1 sobre profundidad logarítmica. No se usó ningún modelo de profundidad preentrenado como inicialización del decoder ni del encoder, lo que implica que la cabeza de profundidad se entrenó desde cero sobre las características de ConvNeXt-Tiny. El autor reporta un `val_rmse` de 0,6519. No se dispone de información sobre número de épocas, tamaño de batch, aumentos de datos distintos del flip, ni sobre composición detallada del dataset más allá de la referencia a NYU Depth V2.

## Capacidades

- Estimación de profundidad monoccular en metros a partir de una imagen RGB, con salida a resolución 416×544.
- Predicción en escala logarítmica convertida a metros, lo que favorece el rango dinámico de escenas interiores.
- Test-time augmentation con flip horizontal para mejorar la robustez de la predicción.
- Entrada basada en recortes de NYU Depth V2, orientada a escenas interiores.
- No soporta tool calling, function calling ni agentes (es un modelo de visión, no de lenguaje).
- No tiene capacidades multilingües, de razonamiento textual ni de generación de código.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Reconstrucción 3D de interiores: a partir de imágenes RGB de habitaciones, el modelo genera mapas de profundidad métrica que pueden proyectarse a nubes de puntos para escaneo de espacios. Es adecuado porque su entrenamiento en NYU Depth V2 está alineado con escenas interiores y profundidades en metros.
- Navegación asistida para robots de interior: el mapa de profundidad permite a un robot móvil estimar distancias a obstáculos en pasillos y habitaciones. El modelo es ligero (35M parámetros) y puede ejecutarse en GPUs de consumo.
- Realidad aumentada en interiores: inserción de objetos virtuales con oclusión correcta requiere profundidad por píxel; la salida a 416×544 es suficiente para aplicaciones de AR en móvil o visores.
- Mejora de fotografía computacional: desenfoque de fondo sintético (bokeh) usando el mapa de profundidad como máscara; el modelo produce una estimación densa que permite segmentar primer plano y fondo.
- Evaluación comparativa de decoders de profundidad: al ser una variante experimental (variante A) con encoder estándar y decoder U-Net, sirve como línea base reproducible para comparar contra otras variantes del mismo autor o contra modelos preentrenados de profundidad.
- Generación de datos sintéticos etiquetados: los mapas de profundidad pueden usarse para preetiquetar imágenes de interiores en pipelines de entrenamiento de otros modelos de visión, reduciendo anotación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es el RMSE de validación de 0,6519 sobre NYU Depth V2.

| Metrica | Valor | Conjunto |
|---|---|---|
| val_rmse | 0,6519 | NYU Depth V2 (split de validación, según model card) |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de profundidad estándar (AbsRel, delta1) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en precisión completa (fp32) para los 35M de parámetros, más el activo intermedio de la U-Net a 416×544. Con precisión mixta (fp16) el peso ronda los 70 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problema. En CPU también es viable para inferencia puntual.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo de visión en safetensors, se carga con PyTorch (`torch.load` / `safetensors.torch.load_file`) y se integra en un pipeline propio. No se ha publicado integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de visión de este tipo. Para servicio se recomendaría un servidor FastAPI o TorchServe envolviendo la inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (35M parámetros) y la resolución de salida (416×544), se espera latencia de decenas de milisegundos por imagen en GPU consumer, pero es una estimación no verificada.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables en la documentación proporcionada. No obstante, se puede contextualizar frente a alternativas conocidas del ecosistema de estimación de profundidad monoccular, aunque los datos de estas alternativas no provienen de la búsqueda y deben tratarse como referencia general:

| Modelo | Parametros | Contexto/entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nppe3-depth-convnext-unet | 35.013.793 | Imagen 416×544 | NYU Depth V2, SINo pretrained depth | No disponible | Hugging Face, 0 descargas |
| Depth Anything (referencia) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |
| MiDaS (referencia) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |
| ZoeDepth (referencia) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

Los datos de los modelos de referencia no se han extraído de la información proporcionada para esta ficha, por lo que se indica "no disponible" en lugar de inventar cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se ha publicado análisis de sesgo. El entrenamiento en NYU Depth V2 (escenas interiores de Nueva York) sesga probablemente el modelo hacia interiores y condiciones de iluminación similares, con posible degradación en exteriores.
- Riesgo de alucinación: al ser un modelo de regresión de profundidad, no "alucina" texto, pero puede predecir geometrías plausibles pero incorrectas en regiones ambiguas o fuera de distribución (texturas planas, superficies reflectantes, cristales).
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no aplica idioma. La resolución de salida está fijada a 416×544 y no se documenta soporte para otras resoluciones.
- Restricciones de licencia: la licencia no está disponible en los metadatos del Hub. Sin licencia explícita, no se puede asumir uso comercial; se debe contactar con el autor antes de integrarlo en productos.
- Caveat para producción: modelo experimental con 0 descargas y 0 likes, sin pipeline declarado, sin tests publicados y con una única métrica (RMSE 0,6519) sin comparación con líneas base. No se recomienda su uso en producción sin evaluación propia y verificación de la licencia.
- El decoder U-Net se entrenó sin inicialización de un modelo de profundidad preentrenado, lo que puede limitar la precisión frente a modelos preentrenados a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/23f2004897/nppe3-depth-convnext-unet
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
