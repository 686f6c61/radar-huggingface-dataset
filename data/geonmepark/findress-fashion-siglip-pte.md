# geonmepark/findress-fashion-siglip-pte

## Resumen

Findress FashionSigLIP PTE es una conversión del codificador visual del modelo Marqo/marqo-fashionSigLIP a formato ExecuTorch PTE, pensada para ejecutar extracción de embeddings de imágenes de moda en dispositivos móviles (iOS y Android) sin depender de un servidor. El autor del artefacto es geonmepark (proyecto Findress) y el modelo original pertenece a Marqo. El repositorio no incluye el codificador de texto, el tokenizador ni el código de preprocesado: solo el grafo de visión en un único archivo `fashion_siglip.pte` de 178,51 MiB.

El modelo original es un SigLIP de tipo ViT-Base (parche 16, resolución 224) adaptado al dominio de la moda mediante entrenamiento contrastivo imagen-texto, lo que permite comparar imágenes de prendas con descripciones textuales en un espacio vectorial común. La conversión preserva únicamente la rama visual y produce vectores de 768 dimensiones sin normalizar, que deben normalizarse L2 antes de calcular similitud coseno frente a embeddings de texto calculados por separado.

Su relevancia actual radica en que demuestra un pipeline realista de despliegue on-device de un modelo de visión contrastivo: cuantización mixta fp16/fp32, delegación parcial a XNNPACK y verificación numérica contra el modelo original en ONNX fp32 con una fidelidad de coseno mínima de 0,999995 sobre 45 imágenes de prueba. No es un modelo nuevo ni reentrenado, sino un artefacto de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP ViT-Base, parche 16, resolución 224 (solo codificador visual, exportado con timm `vit_base_patch16_siglip_224`) |
| Parámetros totales | no disponible de forma explícita; el PTE contiene 184.587.264 bytes en pesos fp16 más 2.362.368 bytes en fp32, coherente con un ViT-Base de ~86 M de parámetros en la rama visual |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija 224×224) |
| Tipos de cuantización | fp16 mixto con promociones puntuales a fp32 (LayerNorm portable fp32, atención y softmax en XNNPACK fp32, filtros y bias de la convolución en fp32) |
| Idiomas soportados | no disponible (la rama visual no procesa texto; los prompts de texto se vectorizan fuera del PTE) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch PTE (`fashion_siglip.pte`), backend XNNPACK + portable |

## Arquitectura y entrenamiento

El modelo subyacente es un SigLIP con torre visual ViT-Base de 12 bloques y dimensión oculta 768, con parches de 16×16 sobre imágenes de 224×224. La conversión extrae exclusivamente los tensores `visual.trunk.*` del checkpoint `open_clip_model.safetensors` del repositorio original (revisión fijada `c56244cc94f92419e8369fa71efdaf403b124ce8`) y los carga de forma estricta en la implementación de timm. No hay entrenamiento adicional ni ajuste fino: es una conversión de formato y precisión.

El grafo exportado contiene 53 capas lineales delegadas a XNNPACK en fp16, una convolución con filtros y bias almacenados en fp32, 26 LayerNorm ejecutadas en kernels portables fp32 (con conversión explícita de dtype antes y después), 26 matrices de atención y 13 softmax promovidas a fp32 durante la exportación, y 13 GELU en portable fp16. La decisión de mantener LayerNorm en fp32 responde a un error detectado en el kernel fp16 de ExecuTorch 1.4.1 en Windows x86_64: un PTE puramente fp16 mostraba discrepancias en 45 imágenes y una correlación coseno de ~0,79 en pruebas aisladas de LayerNorm. El artefacto se generó con Python 3.12, PyTorch 2.15.0, timm 1.0.31 y ExecuTorch 1.4.1.

## Capacidades

- Extracción de embeddings de imágenes de moda: produce un vector float32 de 768 dimensiones por imagen (salida sin normalizar).
- Búsqueda y recuperación visual: al compartir espacio con el codificador de texto del modelo original, permite comparar imágenes con descripciones textuales mediante similitud coseno.
- Clasificación y filtrado por similitud: útil para etiquetar prendas, agrupar estilos o descartar imágenes irrelevantes en un catálogo.
- Inferencia on-device: el formato PTE está diseñado para ejecutarse en iOS y Android mediante el runtime de ExecuTorch, sin backend remoto.
- Preprocesado definido: entrada RGB en NCHW, 224×224, con redimensionado stretch (sin recorte central), interpolación bicúbica y normalización `pixel * (1/255/0.5) - 1`.
- No incluye generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales de audio o vídeo.

## Casos de uso

- Búsqueda visual en aplicaciones de moda: el usuario fotografía una prenda y la app calcula su embedding on-device para recuperar artículos similares de un catálogo preindexado, sin enviar la imagen a un servidor.
- Etiquetado automático de catálogo: procesar lotes de imágenes de producto en el dispositivo o en un servicio de escritorio para asignar categorías comparando el embedding visual contra vectores de texto de categorías precalculados.
- Recomendación por similitud estética: agrupar prendas por estilo o paleta comparando embeddings entre sí, útil en feeds personalizados o en la construcción de colecciones.
- Moderación y filtrado de imágenes subidas por usuarios: descartar fotos que no correspondan a prendas comparando su similitud con prompts de texto de referencia.
- Deduplicación de imágenes de producto: detectar fotos repetidas o casi idénticas en un inventario mediante umbrales de similitud coseno sobre los embeddings.
- Prototipado de funciones de visión en móvil: validar pipelines de ExecuTorch y XNNPACK antes de invertir en un modelo mayor o en infraestructura de servidor.
- Asistente de armario personal: indexar las prendas del usuario en local y sugerir combinaciones comparando embeddings, manteniendo las imágenes en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (recuperación, clasificación) en la información disponible. Los únicos datos numéricos son de fidelidad de conversión y de velocidad en un equipo concreto:

| Métrica | Valor |
|---|---|
| Coseno mínimo frente a ONNX fp32 (45 imágenes, 23 categorías) | 0,9999953671364991 |
| Imágenes con coseno ≥ 0,99 | 45/45 |
| Coincidencia del top-1 | 45/45 |
| Coincidencia del conjunto top-3 | 45/45 |
| Carga del PTE mixto (Ryzen 7 8700F, 4 hilos) | 0,103 s |
| Inferencia de 45 imágenes, PTE mixto | 7,511 s |
| Carga del PTE fp32 | 0,186 s |
| Inferencia de 45 imágenes, PTE fp32 | 3,956 s |
| Reducción de tamaño frente a fp32 | ~49,64 % |

El propio autor advierte que la inferencia mixta resultó más lenta que la fp32 en ese equipo y que la causa no está determinada (posible coste de conversión de kernels fp16 en x86 y de operaciones portables). No se midió el rendimiento en dispositivos ARM.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 178,51 MiB; en ejecución hay que sumar los búferes intermedios del grafo, no cuantificados en la documentación.
- GPU de escritorio: no se requieren; el artefacto está orientado a CPU mediante XNNPACK. Para el modelo original en PyTorch, una GPU con al menos 4-6 GB de VRAM es suficiente para inferencia en fp16.
- GPU de consumo: cualquier RTX con 6 GB o más puede ejecutar el modelo original; el PTE está pensado para CPU móvil.
- Despliegue: runtime de ExecuTorch (versión 1.4.1 usada en la conversión), con backend XNNPACK. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan PTE.
- Latencia: 7,511 s para 45 imágenes en un Ryzen 7 8700F con 4 hilos de PyTorch (~0,167 s por imagen, incluyendo overhead de llamada); el rendimiento en ARM (iOS/Android) no está verificado.
- Almacenamiento en app: ~178,5 MiB solo para el codificador visual; el codificador de texto y los 52 vectores de prompt se gestionan por separado.

## Comparativa con modelos similares

| Modelo | Parámetros (rama visual) | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Findress FashionSigLIP PTE | ~86 M (ViT-Base) | Imagen 224×224 | ExecuTorch PTE | Apache-2.0 | Hugging Face |
| Marqo/marqo-fashionSigLIP (original) | ~86 M (ViT-Base) + torre de texto | Imagen 224×224 + texto | safetensors (OpenCLIP) | Apache-2.0 | Hugging Face |
| SigLIP base de Google (siglip-base-patch16-224) | ~93 M (rama visual) | Imagen 224×224 + texto | safetensors | Apache-2.0 | Hugging Face |
| CLIP ViT-B/32 de OpenAI | ~88 M (rama visual) | Imagen 224×224 + texto | safetensors | MIT | Hugging Face |

La diferencia principal frente a los alternativas es el formato: el PTE es el único ejecutable directamente en móvil con ExecuTorch, mientras que los demás requieren conversión previa. En calidad de dominio, FashionSigLIP está ajustado a moda y supera a CLIP genérico en recuperación de prendas según la documentación del modelo original, aunque no se aportan cifras en esta ficha.

## Limitaciones y advertencias

- Solo incluye el codificador visual: no genera texto ni procesa lenguaje; los embeddings de texto deben calcularse con otro artefacto (en Findress, un codificador de texto ONNX fp32).
- La salida no está normalizada: es imprescindible aplicar normalización L2 antes de calcular similitud coseno.
- No se ha medido el rendimiento ni el consumo de memoria en dispositivos iOS o Android reales; los únicos datos son de Windows x86_64.
- La verificación de fidelidad se hizo con 45 imágenes de 60×80 px; no cubre HEIC, metadatos EXIF, otras implementaciones bicúbicas ni dispositivos ARM.
- El preprocesado usa redimensionado stretch sin recorte central, lo que puede degradar la calidad en imágenes con relaciones de aspecto muy distintas a la cuadrada.
- Riesgo de sesgo del modelo original hacia el dominio de moda occidental y hacia las categorías presentes en su dataset de entrenamiento; no se documentan sesgos específicos en esta conversión.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y el NOTICE del modelo original de Marqo.
- El autor no garantiza el funcionamiento del artefacto y no incluye scripts de conversión ni imágenes de evaluación en el repositorio.

## Enlaces

- Repositorio del artefacto: https://huggingface.co/geonmepark/findress-fashion-siglip-pte
- Modelo original: https://huggingface.co/Marqo/marqo-fashionSigLIP
- Revisión fijada del original: https://huggingface.co/Marqo/marqo-fashionSigLIP/tree/c56244cc94f92419e8369fa71efdaf403b124ce8
- Configuración de preprocesado original: https://huggingface.co/Marqo/marqo-fashionSigLIP/blob/c56244cc94f92419e8369fa71efdaf403b124ce8/preprocessor_config.json
- Model card original: https://huggingface.co/Marqo/marqo-fashionSigLIP/blob/c56244cc94f92419e8369fa71efdaf403b124ce8/README.md
- Licencia del proyecto Marqo FashionCLIP: https://github.com/marqo-ai/marqo-FashionCLIP/blob/main/LICENSE
- Documentación de ExecuTorch: https://pytorch.org/executorch/
