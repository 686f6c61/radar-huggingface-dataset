# mangaba-ai/Mangaba-Carros-BR

## Resumen

Mangaba Carros BR es una cabeza de clasificación de imágenes desarrollada por Mangaba AI que identifica 106 modelos de coches del mercado brasileño (Onix, HB20, Strada, Kwid, Gol, Mobi, T-Cross, Hilux, BYD Dolphin, entre otros). Se construye sobre el backbone congelado `openai/clip-vit-large-patch14-336` y solo publica los pesos de la capa final (`head.safetensors`, 106 × 768 más sesgo, unos 324 KB), por lo que el repositorio ocupa 0.0 GB y requiere descargar el backbone por separado.

El modelo resuelve una tarea concreta de clasificación cerrada: dado un recorte de un vehículo, etiquetarlo con uno de los 106 modelos del listado. La cabeza se inicializa desde los embeddings de texto del CLIP y se entrena con una penalización L2 hacia los pesos originales, de modo que las clases con pocas fotografías conservan parte del comportamiento zero-shot. En la validación interna con 1.038 fotos, pasa de un top-1 del 52,2% en CLIP zero-shot a un 87,6% con la cabeza ajustada.

Es relevante como ejemplo de ajuste ligero y de bajo coste sobre un modelo multimodal: el entrenamiento se hace en 300 pasos de AdamW sobre embeddings precalculados, con datos de Wikimedia Commons, y el resultado se puede integrar en pipelines de visión para catalogación, inventario o análisis de tráfico. La licencia declarada es MIT y los idiomas de la model card son portugués e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14-336 congelado (Vision Transformer) más cabeza lineal de clasificación de 106 clases |
| Parámetros totales | No disponible el total del conjunto; la cabeza es de 106 × 768 + sesgo (unos 324 KB en safetensors) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); ventana de texto del backbone CLIP: 77 tokens |
| Tipos de cuantización | No disponible (el autor solo publica `head.safetensors` en punto flotante) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`head.safetensors`); el backbone se obtiene de `openai/clip-vit-large-patch14-336` |

## Arquitectura y entrenamiento

La arquitectura es un CLIP ViT-L/14-336 utilizado sin modificación como extractor de características de imagen. Sobre el vector de imagen normalizado (768 dimensiones) se aplica una capa lineal con 106 salidas y sesgo, escalada por el `logit_scale` del CLIP y seguida de softmax. La cabeza se inicializa a partir de los vectores de texto del CLIP con la plantilla `"a photo of a {modelo}, a type of car."` y se entrena con entropía cruzada más una penalización λ·‖W − W₀‖², con λ = 0,01 elegida en validación. Este término de regularización mantiene a las clases con pocas muestras cerca del comportamiento zero-shot del CLIP.

Los datos de entrenamiento son 5.382 fotos exteriores de coches con licencia libre procedentes de Wikimedia Commons. Se aplicó un filtro zero-shot para descartar imágenes de interior, motor, emblemas y miniaturas. El entrenamiento se ejecuta en 300 pasos de AdamW sobre embeddings de imagen precalculados, sin descongelar el backbone, por lo que un portátil puede completar el ajuste en pocos segundos.

## Capacidades

- Clasificación cerrada de imagen en 106 clases de modelos de coches del mercado brasileño.
- Generación de un ranking con puntuaciones de probabilidad por clase (top-1, top-5 y ranking completo).
- Funcionamiento como complemento de un detector: con recortes por vehículo (por ejemplo, Faster R-CNN COCO) etiqueta coches en vídeo de calle con confianza superior al 85% en los casos próximos.
- Buen desempeño con recortes cerrados del vehículo y sin mucho fondo.
- Soporte de imágenes únicamente; no procesa texto de usuario salvo en la construcción inicial de la cabeza.
- Capacidades multilingües limitadas a las etiquetas en portugués de la lista de clases.
- No dispone de tool calling, agentes, modo de razonamiento explícito ni otras capacidades conversacionales.

## Casos de uso

- Catalogación de flotas y concesionarios: dado un conjunto de fotos de stock de vehículos en Brasil, el modelo asigna automáticamente la clase por modelo (Onix, HB20, Kwid, etc.) y acelera el etiquetado manual de inventarios.
- Análisis de tráfico en vídeo: combinado con un detector de vehículos como Faster R-CNN, se recorta cada coche y se etiqueta su modelo para construir estadísticas de circulación por franja horaria y vía.
- Tasación preliminar de usados: a partir de un recorte nítido del vehículo se obtiene un modelo candidato con probabilidad, que sirve como primera entrada en un flujo de tasación.
- Moderación de contenidos y catálogos de segunda mano: verificación automática de que la foto subida corresponde al modelo anunciado, filtrando etiquetas erróneas o fraudes sencillos.
- Investigación de mercado de automoción: procesar grandes lotes de fotografías de Wikimedia Commons o de fuentes abiertas para medir la presencia relativa de cada modelo en distintas regiones.
- Demo educativa de ajuste ligero de CLIP: el repositorio y los scripts sirven como plantilla reproducible para entrenar cabezas de clasificación sobre 106 clases con datos limitados y en pocos segundos.
- Integración en apps móviles o web de reconocimiento de coches: al ocupar solo 324 KB la cabeza, puede servirse con un backbone CLIP ya desplegado en el servidor para resolver consultas rápidas de modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre validación interna (1.038 fotos, 20% de cada clase fuera de entrenamiento):

| Modelo | Top-1 | Top-5 |
|---|---|---|
| CLIP zero-shot con la misma lista de 106 clases | 52,2% | 76,5% |
| Mangaba Carros BR | 87,6% | 98,6% |

Pruebas cualitativas adicionales reportadas:

| Prueba | Resultado |
|---|---|
| 10 fotos de autores no usados en entrenamiento | 9 modelos correctos; un HB20 clasificado como HB20S con el HB20 en segundo lugar |
| Vídeo de calle con detector Faster R-CNN COCO y recorte por coche | Etiquetado correcto de coches próximos con confianza superior al 85% |

No se han publicado resultados de benchmarks estandarizados (ImageNet, COCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone CLIP ViT-L/14-336 ronda los 430 millones de parámetros en fp32 (unos 1,7 GB de pesos) y ~1,3 GB si se carga en fp16/bf16; en ejecución con activaciones el consumo típico ronda los 2-3 GB de VRAM.
- La cabeza de clasificación es marginal: 324 KB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM. Para cargas por lotes o vídeo en tiempo real se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en GTX 1650 Super (4 GB) o superiores y en Apple Silicon con memoria unificada a partir de 8 GB.
- Opciones de despliegue: `transformers` (CLIPModel + CLIPProcessor) con `head.safetensors` cargado con `safetensors.torch`; es posible exportar el pipeline a ONNX o TorchScript para producción; llama.cpp y Ollama no aplican (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles; el autor no publica medidas sistemáticas. En una GPU moderna se espera del orden de milisegundos por imagen y decenas de imágenes por segundo con batching, pero no está medido en la documentación.
- El ajuste se puede repetir en un portátil: 300 pasos de AdamW sobre embeddings precalculados, en segundos según el autor.

## Comparativa con modelos similares

| Modelo | Base | Clases | Top-1 en validación | Contexto/modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mangaba Carros BR | CLIP ViT-L/14-336 (congelado) | 106 modelos del mercado brasileño | 87,6% (validación propia) | Imagen; ventana de texto 77 tokens | MIT | Hugging Face |
| CLIP ViT-L/14-336 zero-shot | OpenAI CLIP ViT-L/14-336 | Cualquier texto en inglés | 52,2% con la misma lista de 106 clases | Imagen; ventana de texto 77 tokens | MIT | Hugging Face (`openai/clip-vit-large-patch14-336`) |
| Otros clasificadores especializados de vehículos brasileños | No disponible | No disponible | No disponible | No disponible | No disponible | No disponibles en la información consultada |

El modelo comparte backbone con `openai/clip-vit-large-patch14-336`, pero sustituye la cabeza zero-shot por una capa lineal entrenada sobre el vocabulario cerrado de 106 modelos del mercado brasileño. En la comparación directa reportada por el autor gana 35,4 puntos de top-1 y 22,1 puntos de top-5 a la versión zero-shot del mismo backbone.

## Limitaciones y advertencias

- Reconoce solo el modelo del vehículo, no el año ni el acabado o versión concreta.
- Cinco clases tienen menos de 5 fotos de entrenamiento: HB20S, Citroën Basalt, Mitsubishi L200 Triton, BYD Dolphin Mini y BYD King.
- Datos de entrenamiento proceden de Wikimedia Commons, donde varias fotos suelen ser del mismo vehículo, por lo que la validación interna tiende a ser optimista y las cifras de 87,6% / 98,6% pueden sobreestimar el rendimiento real en producción.
- Rendimiento bajo con coches alejados, con anchura inferior a unos 110 px, o con oclusión importante.
- Riesgo de confusión entre modelos muy parecidos (ya observado entre HB20 y HB20S), propio de una tarea de clasificación cerrada.
- La lista de clases es fija: no incluye modelos no presentes en el conjunto de entrenamiento ni vehículos no vendidos en Brasil.
- Sesgos geográficos y de dominio: el modelo está entrenado con fotos etiquetadas de Brasil y puede degradar su precisión con vehículos o condiciones de iluminación distintas de las presentes en Wikimedia Commons.
- No dispone de modo de rechazo o clase "desconocida"; un vehículo fuera de la lista se asignará a la clase más próxima con probabilidad alta.
- En producción conviene acompañar la salida con un umbral de probabilidad y con reglas de negocio antes de actuar (tasaciones, denuncias, etc.).
- La titularidad de los pesos se atribuye a Mangaba AI con registro a nombre del fundador; se recomienda revisar el aviso de propiedad intelectual del repositorio si el uso previsto es comercial o sensible, aunque la licencia declarada es MIT.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Carros-BR
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14-336
- Colección de modelos de tarefa de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organización en Hugging Face: https://huggingface.co/mangaba-ai
- Web de Mangaba AI: https://mangaba.ia.br
- Espacio de README y assets: https://huggingface.co/spaces/mangaba-ai/README
