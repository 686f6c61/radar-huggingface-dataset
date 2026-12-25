# fireviewer/convnext-tiny-alert-categories-v2

## Resumen

FireViewer convnext-tiny-alert-categories-v2 es un clasificador de imágenes basado en ConvNeXt-Tiny, desarrollado por el usuario fireviewer, que asigna a una imagen completa una de seis categorías de contexto visual relacionadas con fuego y humo: uso humano controlado, origen doméstico, origen sospechoso o indeterminado, fuego en carretera o entorno urbano, incendio forestal o de área natural, y negativo (sin fuego ni humo visible). A diferencia de un detector de objetos, no dibuja cajas ni localiza el fuego: devuelve una única etiqueta para toda la imagen.

El modelo se apoya en la arquitectura ConvNeXt-Tiny de torchvision, con la cabeza de clasificación adaptada a seis clases, y se distribuye como checkpoint PyTorch (`best.pth`) acompañado de ficheros de arquitectura y mapeo de clases. Se entrenó y evaluó sobre el conjunto de datos `fireviewer/fireviewer_fire_smoke_flame_v3_native`, con 11.237 imágenes de validación etiquetadas, alcanzando un 76,92 % de F1 macro y un 87,72 % de accuracy declarados por el autor.

Su relevancia práctica está en la organización y revisión masiva de imágenes con contenido de fuego o humo: permite priorizar revisiones humanas o filtrar archivos por contexto visual, siempre como herramienta de triaje y no como evaluación de gravedad ni de causa del incendio. La licencia BSD-3-Clause facilita su integración en proyectos comerciales, aunque los derechos de las imágenes del conjunto de datos son independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (torchvision), red neuronal convolucional con bloques ConvNeXt y cabeza lineal a 6 clases |
| Parametros totales | no disponible (arquitectura ConvNeXt-Tiny de torchvision; el autor no declara el recuento exacto en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen RGB redimensionada a 920 × 920 píxeles) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `best.pth` sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (clasificación de imágenes; las etiquetas de clase están en inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (`best.pth`), más `architecture.json` y `class_mapping.json` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ConvNeXt-Tiny de torchvision, una red convolucional moderna que sustituye la cabeza de clasificación original por una capa lineal de seis salidas (`model.classifier[2]`). El preprocesamiento es RGB con redimensionado bilineal directo a 920 × 920 píxeles, píxeles en `[0,1]` y normalización ImageNet (media `[0.485, 0.456, 0.406]`, desviación estándar `[0.229, 0.224, 0.225]`). No se emplea letterboxing tipo YOLO. La predicción es el argmax de los seis logits.

El entrenamiento se realizó sobre el conjunto `fireviewer/fireviewer_fire_smoke_flame_v3_native` y la evaluación se hizo sobre un subconjunto de validación de 11.237 imágenes con etiqueta de contexto, con el mejor checkpoint seleccionado en la época 5. Las etiquetas de referencia provienen de anotaciones denominadas "Luna labels" según la model card. No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición completa del dataset, ni si hubo fases de ajuste fino con RLHF o DPO (no aplicable en un clasificador de visión). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de imágenes completas en seis categorías de contexto visual: `human_useful_fire`, `domestic_origin`, `suspect_origin`, `fire_road_urban`, `forest_natural_area_wildfire` y `negative`.
- Salida de una única etiqueta por imagen (no detección de cajas ni segmentación).
- Distinción entre contextos con fuego o humo y ausencia de estos (`negative`, con F1 de 94,58 % en validación).
- Identificación de contexto urbano o de carretera (`fire_road_urban`, F1 de 86,42 %) y de incendio forestal o de área natural (`forest_natural_area_wildfire`, F1 de 83,68 %).
- Capacidad de señalar contextos de origen indeterminado o sospechoso (`suspect_origin`, F1 de 74,98 %), sin implicar intencionalidad criminal.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés.
- Capacidad especial: salida con puntuación softmax por clase (el ejemplo de la model card muestra una puntuación de 92,2 % para un caso de incendio forestal), utilizable como confianza relativa del modelo, no como accuracy.

## Casos de uso

- Triaje de galerías de imágenes de incendios: procesar lotes de fotografías y etiquetarlas por contexto (forestal, urbano, doméstico, negativo) para priorizar la revisión humana de los casos más relevantes.
- Filtrado de contenido en plataformas de reporte ciudadano: descartar automáticamente imágenes sin fuego ni humo visible (`negative`) antes de enviarlas a un operador.
- Organización de archivos de emergencias y bomberos: clasificar automáticamente material fotográfico histórico o de intervenciones según el entorno visual (carretera, área natural, uso controlado).
- Apoyo a sistemas de monitorización con cámaras: usar la etiqueta de contexto como señal preliminar para activar revisiones o alertas, combinada con otros detectores que sí localicen el fuego.
- Moderación y auditoría de contenidos: identificar imágenes con fuego o humo en repositorios y revisar su contexto antes de su publicación o difusión.
- Análisis de datasets de investigación: etiquetar o depurar conjuntos de imágenes de incendios según seis contextos visuales para estudios de percepción del riesgo o de calidad de datos.
- Enriquecimiento de catálogos fotográficos: añadir metadatos de contexto visual a archivos de agencias, parques naturales o archivos institucionales para facilitar búsquedas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, evaluados sobre el subconjunto de validación etiquetado de `fireviewer/fireviewer_fire_smoke_flame_v3_native` (11.237 imágenes, época 5). No están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| F1 macro (%) | 76,92 |
| Accuracy (%) | 87,72 |

Desglose por clase en validación (datos de la model card):

| Categoria | Precision | Recall | F1 | Imagenes |
|---|---:|---:|---:|---:|
| `human_useful_fire` | 62,39 % | 78,46 % | 69,51 % | 260 |
| `domestic_origin` | 47,46 % | 58,33 % | 52,34 % | 48 |
| `suspect_origin` | 74,71 % | 75,26 % | 74,98 % | 2.292 |
| `fire_road_urban` | 88,35 % | 84,57 % | 86,42 % | 1.121 |
| `forest_natural_area_wildfire` | 80,20 % | 87,47 % | 83,68 % | 1.181 |
| `negative` | 95,76 % | 93,43 % | 94,58 % | 6.335 |

No se han publicado en la información disponible resultados de benchmarks frente a otros modelos (por ejemplo, comparativas con otros clasificadores de la misma tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Por el tamaño de la arquitectura ConvNeXt-Tiny y la entrada de 920 × 920, la inferencia en FP32 con lotes pequeños requiere del orden de pocos gigabytes de VRAM; no se publican cifras medidas.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo se distribuye como checkpoint PyTorch y puede ejecutarse en GPU NVIDIA con PyTorch estándar.
- ¿Cabe en GPU de consumo? No se declara en la model card; ConvNeXt-Tiny es una arquitectura de tamaño pequeño, pero no hay confirmación oficial de requisitos en tarjetas concretas (RTX 4090, RTX 3060, etc.).
- Opciones de despliegue: PyTorch (código de inferencia incluido en la model card con `torch`, `torchvision`, `Pillow` y `huggingface_hub`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables o no publicadas para este clasificador de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos de clasificación de contextos de fuego o humo. Como referencia de la misma familia arquitectónica:

| Modelo | Parametros | Contexto/Entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fireviewer/convnext-tiny-alert-categories-v2 | no disponible (ConvNeXt-Tiny) | Imagen RGB 920 × 920 | F1 macro 76,92 % · accuracy 87,72 % (validación) | BSD-3-Clause | Hugging Face |
| ConvNeXt-Tiny original (torchvision) | no disponible | Imagen RGB 224 × 224 (configuración estándar) | No aplica (clasificación ImageNet, no de contexto de fuego) | BSD-3-Clause (torchvision) | Disponible |
| Alternativas de detección de fuego/humo | no disponible | No disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El output describe la imagen, no la gravedad del incendio ni su causa; `suspect_origin` no establece intención criminal, solo cubre información de origen insuficiente o detalle con fuego o humo potencialmente peligroso.
- Las seis categorías no forman una escala ordinal de severidad.
- Una imagen puede contener varios contextos, pero el modelo devuelve una única clase.
- Los valores de validación miden acuerdo con las etiquetas "Luna", no evaluación real independiente de peligro ni rendimiento en un conjunto de test reservado.
- Las métricas no están verificadas de forma independiente (`verified: false`).
- Clase `domestic_origin` con solo 48 imágenes de validación: pocos errores cambian materialmente su F1 (52,34 %) y su precisión (47,46 %).
- Riesgo de alucinación/clasificación errónea en contextos ambiguos o con múltiples focos; no se documentan estudios de sesgo ni de robustez ante condiciones de iluminación, baja resolución o imágenes sintéticas.
- Licencia del modelo BSD-3-Clause permite uso comercial, pero el conjunto de datos `fireviewer/fireviewer_fire_smoke_flame_v3_native` tiene derechos de imagen separados que deben revisarse antes de su uso.
- No se documentan idiomas ni etiquetas localizadas: las etiquetas de salida están en inglés.
- No se publican requisitos de hardware, latencias ni cuantizaciones oficiales; la integración en producción exige validar el rendimiento en el dominio concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fireviewer/convnext-tiny-alert-categories-v2
- Conjunto de datos: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Perfil del autor: https://huggingface.co/fireviewer
- Catálogo de recursos de FireViewer: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Ejemplo de inferencia publicado en la model card (fichero `assets/public-inference-example.jpg` del repositorio)
- Imagen de ejemplo (U.S. National Park Service, KNP Complex, dominio público): https://npgallery.nps.gov/AssetDetail/704a5870-6772-4288-82f1-f39628facab4
