# cogniflex/sepia-image-lite

## Resumen

Sepia Image Lite es un clasificador de imagenes disenado para estimar la probabilidad de que una imagen haya sido generada por IA. Lo desarrolla el equipo Cogniflex y se publica bajo licencia Apache 2.0 en Hugging Face. Es la variante pequena y rapida de la familia Sepia Image: usa un backbone PE-Core ViT-S/16 con 23,4 millones de parametros, frente a los 93 millones del modelo completo.

El modelo resuelve un problema concreto de moderacion y verificacion de contenido: detectar imagenes sinteticas en entornos donde el coste computacional importa. Con un peso de unos 47 MB y una latencia de 96 ms en CPU (p50, dos hilos), esta pensado para filtrar volumen alto antes de recurrir a un detector mas preciso. Su salida es un unico logit que se convierte en probabilidad calibrada mediante dos parametros de `config.json`.

Es relevante ahora porque el ecosistema de generacion de imagenes ha crecido en numero y calidad de generadores, y los detectores tradicionales basados en artefactos de compresion o metadatos dejan de ser fiables. Sepia Image Lite se entrena solo con fuentes permisivamente licenciadas y se evalua sobre un benchmark que normaliza crop, tamano y calidad JPEG para evitar que las propiedades del archivo contaminen la medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (PE-Core ViT-S/16, patch 16) |
| Parametros totales | 23.440.513 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria timm) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer pequeno de la familia PE-Core, concretamente `timm/vit_pe_core_small_patch16_384.fb`, adaptado a clasificacion binaria con una unica salida (logit para "AI"). La imagen completa se redimensiona a 224x224 sin recorte y se procesa con el transform por defecto de timm. La probabilidad calibrada se obtiene aplicando `sigmoid(logit * logit_scale + logit_bias)` con los valores de `config.json`.

El ajuste fino se realizo sobre 142.146 imagenes de fuentes permisivamente licenciadas (CC0, CC BY, CDLA-Permissive, Apache-2.0, MIT). Las imagenes de IA provienen de Community Forensics, Frontier Synthetic Images 2026, Midjourney v6, FLUX-Reason-6M, DALL-E 3 y conjuntos Nano Banana; las reales, de CommonCatalog CC BY, Open Images, PD12M, Megalith CC0, StockImages-CC0, dibujos de Openclipart y capturas de sitios web. Todas las capas se entrenaron con AdamW y layer-wise learning rate decay durante 2,5 epochs de 100.000 muestras, con clases balanceadas y aumento de datos basado en crops aleatorios, redimensionado, recompresion y cambios de color. Se eliminaron near-duplicates de las imagenes del benchmark del conjunto de entrenamiento.

## Capacidades

- Clasificacion binaria de imagenes: estima la probabilidad de que una imagen sea generada por IA.
- Deteccion de imagenes sinteticas de generadores multiples (Midjourney, FLUX, DALL-E 3, entre otros).
- Deteccion de deepfakes y contenido manipulado, segun las etiquetas del modelo.
- Funcionamiento robusto frente a recompresion JPEG, reduccion a la mitad del tamano, recorte y capturas de pantalla simuladas (AUROC estable entre 0,933 y 0,947 en esas condiciones).
- Inferencia en CPU con latencia baja (96 ms p50 en dos hilos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de imagen puro.

## Casos de uso

- Moderacion de contenido en plataformas: filtrado previo de imagenes subidas por usuarios para marcar posibles sinteticas antes de revision humana, aprovechando los 96 ms de latencia en CPU para procesar volumen alto.
- Verificacion en medios y fact-checking: senal probabilistica para priorizar que imagenes de una noticia o red social requieren analisis mas profundo con el modelo completo Sepia Image (AUROC 0,953).
- Deteccion de deepfakes en redes sociales: aplicacion sobre imagenes de Reddit, Tumblr y Bluesky, donde el modelo mantiene AUROC de 0,926-0,938 en los slices correspondientes del benchmark.
- Pipelines de ingesta de datasets: etiquetado automatico de imagenes sinteticas para limpiar corpus de entrenamiento antes de usarlos en otros modelos.
- Auditoria de catalogos de stock: identificacion de fotos sinteticas mezcladas en bancos de imagenes, con la salvedad de que las fotos de stock muy pulidas son la principal fuente de falsos positivos.
- Sistemas de confianza en marketplaces: analisis de imagenes de producto para detectar renders o generaciones que simulan fotografia real.
- Clasificacion a gran escala en entornos sin GPU: despliegue en contenedores CPU para escaneo masivo de archivos historicos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el benchmark `cogniflex/sepia-image-bench` (16.616 imagenes no usadas en entrenamiento, con crop, tamano y calidad JPEG normalizados):

| Slice | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| Todos (16.616 imagenes) | 0,938 | 51,9% | 77,1% |
| Core (7.866, 18 generadores no vistos) | 0,954 | 69,2% | 83,2% |
| Wild (3.943, Reddit) | 0,938 | 48,8% | 78,9% |
| Social (4.245, Reddit/Tumblr/Bluesky) | 0,926 | 22,7% | 70,4% |
| Fresh (562, modelos actuales) | 0,796 | 18,7% | 48,4% |

Comparativa con otros detectores sobre una muestra fija de 6.097 imagenes del benchmark:

| Detector | AUROC | TPR@1%FPR | TPR@5%FPR |
|---|---:|---:|---:|
| sepia-image v1.0 | 0,953 | 67,8% | 82,0% |
| sepia-image-lite v1.0 | 0,929 | 49,4% | 75,2% |
| Smaug | 0,902 | 57,3% | 73,3% |
| Community Forensics 384 | 0,819 | 28,1% | 46,2% |
| sienna-image v1.0 | 0,581 | 3,5% | 9,7% |

Calibracion a umbral 0,5 sobre el 20% del benchmark reservado para calibracion: con archivos originales, 15,4% de imagenes reales marcadas y 89,8% de imagenes de IA detectadas; con normalizacion del benchmark, 16,7% y 89,7% respectivamente. En el slice Core, los generadores mas dificiles fueron FLUX.2 Klein (AUROC 0,80), Recraft v3 (0,88) y GPT Image 2 (0,93).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (23,4M de parametros, ~94 MB de pesos mas activaciones); en CPU con RAM convencional funciona sin problema.
- GPU recomendadas: no requiere GPU; cualquier NVIDIA consumer (RTX 3060, RTX 4090) acelera la inferencia pero no es necesaria para throughput alto en batch.
- Cabe en cualquier consumer GPU y en CPU: latencia p50 de 96 ms en CPU con dos hilos y un unico forward pass.
- Opciones de despliegue: timm con `hf-hub:cogniflex/sepia-image-lite@v1.0`; tambien exportable a ONNX o TorchScript aunque la model card no lo documenta explicitamente. No se menciona soporte nativo en vLLM, llama.cpp ni Ollama (no aplica a clasificadores de vision de este tipo).
- Latencia y throughput: 96 ms p50 en CPU (dos hilos); throughput en GPU no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Peso | CPU p50 | AUROC | TPR@5%FPR | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| sepia-image v1.0 | PE-Core ViT-B/16 | 93M | 186 MB | 315 ms | 0,953 | 82,0% | apache-2.0 |
| sepia-image-lite v1.0 | PE-Core ViT-S/16 | 23M | 47 MB | 96 ms | 0,929-0,938 | 75,2-77,1% | apache-2.0 |
| Smaug AI Image Detector | no disponible | no disponible | no disponible | "lento" segun el autor | 0,902 | 73,3% | no disponible |
| Community Forensics 384 | no disponible | no disponible | no disponible | no disponible | 0,819 | 46,2% | no disponible |
| sienna-image v1.0 | dos ResNet-18 | 2 x 11M | 90 MB | 45 ms (sin detector de caras) | 0,581 | 9,7% | apache-2.0 |

Sepia Image Lite ocupa el punto intermedio de la familia: es 3,2 veces mas rapido que sepia-image con 4 veces menos parametros, sacrificando unos 1,5-2,4 puntos de AUROC. Frente a Smaug y Community Forensics mantiene ventaja en AUROC y en TPR@5%FPR con una huella mucho menor.

## Limitaciones y advertencias

- La salida es una senal probabilistica, no una prueba de que la imagen sea real o generada.
- Los generadores mas recientes se detectan peor: AUROC de 0,80 en FLUX.2 Klein, 0,88 en Recraft v3 y 0,93 en GPT Image 2 dentro del slice Core; en el slice Fresh el AUROC cae a 0,796.
- Falsos positivos frecuentes en fotos de stock y estudio muy pulidas, pinturas digitales y comics.
- Las imagenes parcialmente editadas o manipuladas no fueron objetivo de entrenamiento.
- Los umbrales calibrados asumen una mezcla equilibrada de imagenes reales e IA; en entornos donde dominan las reales hay que usar un umbral mas estricto (a 0,5 se marcan como IA un 15,4-16,7% de imagenes reales).
- El benchmark se uso tambien para elegir entre ejecuciones de entrenamiento, por lo que el rendimiento en otras imagenes puede ser algo inferior.
- La evaluacion se limita a los pixeles de la imagen; no procesa metadatos EXIF ni otra informacion asociada.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios; sin restricciones adicionales conocidas.
- No disponible informacion sobre sesgos por demografia, estilo artistico o resolucion mas alla de los falsos positivos citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogniflex/sepia-image-lite
- Modelo completo Sepia Image: https://huggingface.co/cogniflex/sepia-image
- Modelo base sienna-image: https://huggingface.co/cogniflex/sienna-image
- Dataset de entrenamiento: https://huggingface.co/datasets/cogniflex/sepia-image-train
- Benchmark: https://huggingface.co/datasets/cogniflex/sepia-image-bench
- Repositorio de codigo: https://github.com/duckysmacky/cogniflex (directorio `model/image_v2`)
- Modelo base en timm: https://huggingface.co/timm/vit_pe_core_small_patch16_384.fb
- Comparativa Smaug: https://huggingface.co/abacusai/Smaug-AI-Image-Detector
- Comparativa Community Forensics 384: https://huggingface.co/OwensLab/commfor-model-384
