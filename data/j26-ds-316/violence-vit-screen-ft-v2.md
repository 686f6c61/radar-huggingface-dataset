# j26-ds-316/violence-vit-screen-ft-v2

## Resumen

`violence-vit-screen-ft-v2` es un clasificador de imágenes basado en Vision Transformer (ViT-Base) que etiqueta una captura de pantalla de ordenador como `safe` o `violent`. Lo desarrolla el usuario j26-ds-316 dentro del proyecto de investigación RP-J26-DS-316, un sistema de control parental. El problema que resuelve es concreto: los modelos de detección de violencia entrenados con fotos a pantalla completa fallan cuando la imagen violenta ocupa solo una parte de una página web (un reproductor de vídeo, una imagen de artículo o una publicación en redes sociales).

El modelo es un fine-tune de `jaranohaal/vit-base-violence-detection`, que a su vez deriva de `google/vit-base-patch16-224-in21k` y fue entrenado con el conjunto Real Life Violence Situations (RLVS). El ajuste se hizo sobre las últimas 4 capas del transformer, la layer norm final y el clasificador, con un total de 85,8 millones de parámetros. Mantiene la resolución de entrada de 224×224 píxeles del modelo base.

Su relevancia reside en que demuestra que un ajuste muy ligero (3 épocas, una Tesla T4, unos 5,5 minutos) transforma un detector casi inútil sobre capturas de pantalla (recall del 1,0%) en uno con recall del 54,8% en pantalla completa y del 88,0% combinando recortes, a costa de un aumento controlado de falsos positivos. Incluye controles de fuga entre conjuntos de entrenamiento y test.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Base, patch 16×16, entrada 224×224) |
| Parámetros totales | 85.800.194 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imagen; etiquetas textuales en inglés: `safe`, `violent`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | image-classification (clasificación binaria) |
| Modelo base | jaranohaal/vit-base-violence-detection |
| Tamaño del repositorio | 0,3 GB |
| Embeddings de posición | no disponible |
| Etiquetas de salida | `0: safe`, `1: violent` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ViT-Base estándar heredada de `google/vit-base-patch16-224-in21k`, con preprocesamiento idéntico al modelo base: redimensionado a 224×224 y normalización con media y desviación estándar de 0,5. No se aplicó ningún ajuste intermedio: el fine-tune es directo sobre el modelo preentrenado de detección de violencia.

Se congelaron todas las capas salvo los últimos 4 bloques del transformer, la layer norm final y el clasificador (28.354.562 parámetros entrenables). El entrenamiento usó tasa de aprendizaje 3e-5 con programación coseno, weight decay 0,01, 3 épocas, batch size 16 y fp16, con pérdida de entropía cruzada ponderada (pesos de clase 0,83 / 1,26) y semilla 42. Se llevó a cabo en una Tesla T4 en aproximadamente 5,5 minutos.

Los datos de entrenamiento son compuestos de capturas de pantalla: 6.181 imágenes de entrenamiento (2.104 violentas) y 1.078 de validación (381 violentas), formando un 40% de cada época con fotogramas completos de RLVS (pool de 4.023 imágenes) para preservar el rendimiento sobre imágenes a pantalla completa. La partición se hizo por sitio web y grupo de vídeo antes de crear los compuestos, de modo que ninguna página, sitio o vídeo aparece a la vez en entrenamiento y validación. El conjunto de test de pantallas nunca se usó para entrenar, seleccionar modelo ni fijar umbrales, y se excluyeron fotogramas cercanos a fotogramas de test.

## Capacidades

- Clasificación binaria de imagen: devuelve `safe` o `violent` con una puntuación de probabilidad.
- Detección de violencia en capturas de pantalla de escritorio en las que la escena violenta ocupa solo una región (reproductor de vídeo, imagen de artículo, publicación en redes sociales).
- Detección sobre fotogramas completos, gracias al 40% de datos RLVS incluido en el entrenamiento (recall del 98,6% en el split de test de RLVS).
- Función de recorte y mosaico en el pipeline: el usuario puede combinar la pasada de pantalla completa con recortes 2×2 y de centro para mejorar el recall.
- No dispone de tool calling, function calling, capacidad de agente, razonamiento multi-paso ni modo thinking: es un clasificador de imagen puro.
- No ofrece tipo de violencia ni severidad: únicamente la etiqueta binaria.
- No es un modelo multilingüe en sentido lingüístico: las únicas cadenas de salida son `safe` y `violent`.

## Casos de uso

- Control parental local en el ordenador del menor: se ejecuta sobre capturas de pantalla generadas localmente, y las pantallas marcadas se difuminan o bloquean mientras que solo se transmite un evento JSON pequeño (categoría, puntuación, hora), sin almacenar ni subir capturas. Es adecuado porque el modelo está pensado para funcionar en un único dispositivo y produce una etiqueta con puntuación que el sistema puede usar para aplicar umbrales.
- Detección con umbral grueso de señalización automática (`P(violent) ≥ 0,5`): permite difuminar pantallas sospechosas aplicando la regla de Bayes con costes iguales, y usar un umbral más alto (`≥ 0,95`) para bloquear con una tasa de falsos positivos de como máximo el 1% en pantallas seguras de validación.
- Filtrado previo en navegadores infantiles: se ejecuta sobre la captura del navegador antes de mostrar el contenido; el modelo con recortes alcanza un recall del 88,0% en pantallas de test, lo que resulta adecuado para un filtro que prefiera no dejar pasar contenido violento aunque genere un 18,9% de falsos positivos.
- Análisis de contenido de vídeo mediante fotogramas: al procesar fotogramas individuales de un vídeo, se puede usar junto con un modelo de detección de armas para señalar fotogramas sospechosos; el modelo funciona como señal, no como juicio a nivel de vídeo.
- Integración como componente de un sistema de moderación con revisión humana: se ejecuta junto a un modelo de contenido para adultos y un detector de armas (RF-DETR Nano, MIT), de modo que los progenitores revisan los eventos con su puntuación.
- Investigación sobre clasificación de imágenes con fine-tune ligero: sirve como referencia reproducible de cuánto mejora un ajuste de 3 épocas sobre un ViT-Base preentrenado cuando el dominio de despliegue (capturas de pantalla) difiere del dominio de entrenamiento original (fotografías completas).
- Prototipado rápido en local: con 0,3 GB de pesos y unos 51 ms por captura en Apple M1 con `mps`, permite incrementar la inferencia en un portátil sin recurrir a servidor.

## Benchmarks y rendimiento

Resultados sobre datos de test reservados, con umbral 0,5, según `results/05_model_comparison/` del repositorio de código:

| Conjunto de test | Estrategia | Recall | Falsos positivos | Accuracy |
|---|---|---|---|---|
| Pantallas de test: 520 capturas (208 violentas, 312 seguras) | pantalla completa | 54,8% (114/208) | 9,3% (29/312) | 0,763 |
| Pantallas de test: 520 capturas | pantalla completa + mosaico 2×2 + recorte central | 88,0% (183/208) | 18,9% (59/312) | 0,839 |
| Split de test de RLVS: 1.661 fotogramas completos | fotograma completo | 98,6% | 0 | 99,28% |

Referencias adicionales publicadas por el autor:

| Dato | Valor |
|---|---|
| Modelo base en el test de pantallas (pantalla completa, umbral 0,5) | recall 1,0% (2/208) |
| Recall sobre 38 pantallas con disparos (juegos, películas, noticias) | 2/38 en pantalla completa; 14/38 con recortes |
| Falsos positivos sobre 166 páginas seguras difíciles | 9,6% en pantalla completa; 30,1% con recortes |
| Falsos positivos en páginas de baño y playa | 4/36 |
| Velocidad | ~51 ms por captura (mediana, Apple M1, `mps`) |

El autor advierte que el resultado de RLVS debe tratarse como una cota superior, ya que los datos de entrenamiento del modelo base solo se describen como «fotogramas RLVS» y podría haber visto fotogramas del test.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 85,8 millones de parámetros en fp16 se sitúa en el orden de los cientos de MB, y el repositorio ocupa 0,3 GB.
- GPU recomendadas: no hay lista publicada; el autor reporta entrenamiento en una Tesla T4 y realización de inferencia en Apple M1 con backend `mps`.
- GPU de consumo: no disponible la lista concreta; por tamaño debería caber en GPUs de consumo con al menos unos pocos GB de VRAM.
- Opciones de despliegue: no disponibles explícitamente (vLLM, llama.cpp u Ollama no aplican a ViT-Base; el pipeline de la imagen usa PyTorch con `mps` o GPU). No se mencionan ONNX, TGI ni otros formatos servidores.
- Latencia: ~51 ms por captura en Apple M1 con `mps` (mediana). No hay datos de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Dominio de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `violence-vit-screen-ft-v2` (esta ficha) | 85,8 M | 224×224 | capturas de pantalla + RLVS | Apache-2.0 | Hugging Face |
| `jaranohaal/vit-base-violence-detection` (modelo base) | no disponible | 224×224 | RLVS | Apache-2.0 | Hugging Face |
| `google/vit-base-patch16-224-in21k` (preentrenamiento) | no disponible | 224×224 | ImageNet-21k | Apache-2.0 | Hugging Face |
| Detector de armas del mismo proyecto (RF-DETR Nano) | no disponible | no disponible | no disponible | MIT | referenciado en el repositorio de código |

No se han identificado otros modelos comparables de detección de violencia en capturas de pantalla en la información disponible.

## Limitaciones y advertencias

- Etiquetas binarias: solo devuelve `safe` o `violent`; no identifica tipo de violencia ni severidad, y no distingue entre gore, armas, amenazas y peleas.
- Sesgo de los datos violentos: los fotogramas de RLVS son mayoritariamente peleas y agresiones reales, por lo que otros tipos de violencia están infrarrepresentados.
- Rendimiento débil en disparos: recall de 2/38 en pantalla completa y 14/38 con recortes sobre pantallas con disparos; el autor recomienda un detector de armas separado (RF-DETR Nano, MIT) para esa categoría.
- Falsos positivos elevados en páginas con piel y actividad: 9,6% en pantalla completa y 30,1% con recortes sobre 166 páginas seguras difíciles (ropa de baño, playa, deporte, danza, arte, salud, tiendas de juegos y carteles); 4/36 en páginas de baño y playa. Deporte, danza y arte clásico (figuras musculadas o en lucha) son falsos positivos típicos.
- No apto para decisiones sobre personas: fuera de alcance la vigilancia, la actuación policial o la moderación de cuentas reales sin revisión humana.
- No es un modelo de nivel de vídeo: solo ve fotogramas individuales.
- Licencia del dataset: RLVS está sujeto a sus propias condiciones en Kaggle, por lo que conviene revisarlas antes de cualquier uso comercial del modelo.
- Ausencia de umbral seguro universal: los umbrales 0,5 y 0,95 se derivaron para el proyecto y deben validarse en el dominio de destino.
- Riesgo de alucinación: no aplicable como texto, pero sí el riesgo de clasificación errónea (falsos positivos y falsos negativos) derivado de la clasificación binaria.
- Sin soporte multilingüe ni de texto: no es un modelo conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/j26-ds-316/violence-vit-screen-ft-v2
- Modelo base: https://huggingface.co/jaranohaal/vit-base-violence-detection
- Preentrenamiento: https://huggingface.co/google/vit-base-patch16-224-in21k
- Repositorio de código del proyecto: https://github.com/rajidush/RP-J26-DS-316 (carpeta `component1_screen_monitoring/`)
- Dataset RLVS: https://www.kaggle.com/datasets/mohamedmustafa/real-life-violence-situations-dataset
