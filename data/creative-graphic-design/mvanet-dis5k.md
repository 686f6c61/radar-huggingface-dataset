# creative-graphic-design/mvanet-dis5k

## Resumen

MVANet (Multi-view Aggregation Network) es una red neuronal para segmentación dicotómica de imágenes (DIS, *dichotomous image segmentation*), una tarea que consiste en separar con precisión de píxel el sujeto en primer plano del fondo en imágenes de alta resolución. El modelo original fue desarrollado por Qian Yu, Xiaoqi Zhao, Youwei Pang, Lihe Zhang y Huchuan Lu, y se presentó en CVPR 2024 con el artículo "Multi-view Aggregation Network for Dichotomous Image Segmentation". Esta ficha corresponde a un port del checkpoint `Model_80.pth` a la librería `transformers`, publicado por el usuario creative-graphic-design.

El modelo combina vistas lejanas y cercanas de la imagen en un único encoder-decoder para predecir una máscara binaria de primer plano. Por defecto redimensiona la entrada a 1024 × 1024 y aplica test-time augmentation con volteo horizontal y tres escalas, promediando los logits antes de la sigmoide. El resultado se devuelve a las dimensiones originales de la imagen de entrada.

Es relevante para flujos de edición de imagen y diseño gráfico donde se necesita aislar el sujeto de una fotografía sin depender de modelos generativos pesados. El repositorio ocupa 0,4 GB y la licencia declarada en el Hub es MIT, aunque la model card advierte que los pesos originales `Model_80.pth` no tienen licencia explícita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MVANet (Multi-view Aggregation Network), encoder-decoder para segmentación |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (NLP); etiqueta de idioma `en` en el Hub |
| Licencia | MIT (código original); licencia de los pesos `Model_80.pth` no declarada |
| Formato de pesos | safetensors (vía `transformers`) |

## Arquitectura y entrenamiento

MVANet es una red de segmentación con arquitectura encoder-decoder que agrega información de dos vistas de la misma imagen: una vista lejana (imagen completa) y una vista cercana (recortes o regiones ampliadas). Según la model card, la inferencia por defecto redimensiona a 1024 × 1024, aplica volteo horizontal y tres escalas como test-time augmentation, promedia los logits, aplica sigmoide y devuelve la máscara a las dimensiones de entrada. El parámetro `MVANetConfig.input_size` permite fijar otro tamaño cuadrado, siempre que sea al menos 128 y divisible por 32.

El entrenamiento original se realizó sobre el dataset DIS5K, que incluye los subconjuntos de test DIS-TE1 a DIS-TE4 y DIS-VD. La model card no identifica qué subconjunto concreto de entrenamiento se usó para `Model_80.pth`. Este paquete no entrena el modelo: solo convierte los pesos publicados por los autores a un formato compatible con `transformers`, con un modelo, un image processor y un pipeline de segmentación.

## Capacidades

- Segmentación de primer plano: genera una máscara binaria dicotómica a partir de una imagen RGB.
- Procesamiento de imágenes de alta resolución: admite entradas de gran tamaño (se cita una fotografía de 4160 × 3120 en la evaluación de paridad) redimensionando internamente a 1024 × 1024.
- Test-time augmentation integrado: volteo horizontal y tres escalas con promedio de logits.
- Salida a resolución original: la máscara se devuelve con las dimensiones de la imagen de entrada.
- Configuración flexible del tamaño de entrada mediante `MVANetConfig.input_size` (múltiplo de 32, mínimo 128).
- Integración con `transformers`: clases `MVANetModel`, `MVANetImageProcessor` y `MVANetPipeline`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.

## Casos de uso

- Aislamiento de sujeto para edición fotográfica: el modelo genera una máscara de primer plano que se puede usar como canal alfa para recortar un producto o una persona antes de componerla en un diseño.
- Composición gráfica automatizada: en flujos de diseño generativo, la máscara permite colocar el sujeto sobre fondos nuevos sin intervención manual, aprovechando la salida a resolución original.
- Preprocesado para pipelines de segmentación semántica: la máscara dicotómica sirve como paso previo para modelos que sí clasifican categorías de objeto.
- Extracción de recortes para catálogos de e-commerce: se puede procesar lotes de fotografías de producto para obtener fondos transparentes de forma consistente.
- Herramientas de edición tipo "quitar fondo": integrable en una aplicación de escritorio o web que ofrezca sustitución de fondo en un clic.
- Investigación en segmentación dicotómica: sirve como referencia reproducible del checkpoint `Model_80.pth` en formato `transformers` para comparar con otras implementaciones.
- Generación de datasets de máscaras: útil para etiquetar automáticamente imágenes de un dominio concreto antes de una revisión humana.

## Benchmarks y rendimiento

La model card declara un único resultado en el `model-index`, que no es una métrica de calidad de segmentación sino una comprobación de paridad con el proveedor:

| Tarea | Dataset | Métrica | Valor | Verificado |
|---|---|---|---|---|
| Detección de saliencia | DIS5K (MVANet fixed-image fixture, split test) | Mask parity (maximum error and binary agreement) | not-verified | No |

La evaluación de paridad se realizó sobre tres entradas: una imagen sintética determinista de 1024 × 1024, una imagen sintética determinista de 517 × 381 y una fotografía natural de bosque de 4160 × 3120 de Wikimedia Commons (CC0 1.0). La model card indica explícitamente que no se reclaman métricas a nivel de dataset. No se han publicado resultados de benchmarks de calidad (IoU, F-measure, MAE) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 0,4 GB, lo que sugiere que los pesos caben holgadamente en GPUs de consumo, pero no se confirma el pico de memoria en inferencia a 1024 × 1024.
- GPU recomendadas: no disponible. El código de ejemplo usa `.to("cuda")` sin especificar modelo de GPU.
- GPU de consumo: probablemente viable en tarjetas con suficiente VRAM para una entrada de 1024 × 1024, pero el dato no está confirmado.
- Opciones de despliegue: `transformers` con `MVANetModel`, `MVANetImageProcessor` y `MVANetPipeline`; el paquete se instala desde el repositorio `design-generators` (extra `mvanet`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, MVANet pertenece a la familia de modelos de segmentación dicotómica evaluados sobre DIS5K, pero esta ficha no dispone de cifras de otros modelos para establecer una comparación rigurosa de parámetros, contexto o rendimiento.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MVANet (este port) | no disponible | no aplica | paridad no verificada | MIT (código) / pesos sin licencia declarada | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No identifica categorías de objeto ni comprende la semántica de la imagen; solo produce una máscara binaria de primer plano.
- No garantiza máscaras precisas en todos los dominios; el rendimiento fuera del dominio de imágenes reportado es desconocido.
- La model card no identifica el subconjunto de entrenamiento usado para `Model_80.pth`, lo que dificulta reproducir el protocolo de evaluación.
- La licencia de los pesos originales `Model_80.pth` no está declarada por los autores; la licencia MIT del Hub aplica al código, no necesariamente a los pesos.
- La paridad con el checkpoint original está marcada como `not-verified`; conviene validar las máscaras en el dominio de producción antes de usarlas.
- Riesgo de sesgos: no documentado en la información disponible; al entrenarse sobre DIS5K, puede heredar los sesgos de composición de ese dataset.
- No hay métricas de calidad publicadas (IoU, MAE) en esta ficha; no se deben asumir resultados de segmentación a partir del `model-index`.
- El pipeline requiere convertir los pesos manualmente siguiendo `REPRODUCING.md`; no es un `from_pretrained` directo desde el Hub en el momento de la publicación.

## Enlaces

- Hugging Face: https://huggingface.co/creative-graphic-design/mvanet-dis5k
- Repositorio MVANet: https://github.com/qianyu-dlut/MVANet
- Artículo (arXiv 2404.07445): https://arxiv.org/abs/2404.07445
- Pesos originales `Model_80.pth`: https://drive.google.com/file/d/1_gabQXOF03MfXnf3EWDK1d_8wKiOemOv/view?usp=sharing
- Instrucciones de reproducción: https://github.com/creative-graphic-design/design-generators/blob/main/models/mvanet/REPRODUCING.md
- Repositorio de conversión: https://github.com/creative-graphic-design/design-generators
- Imagen de evaluación (Wikimedia Commons, CC0): https://commons.wikimedia.org/wiki/File:Image_of_a_forest.jpg
