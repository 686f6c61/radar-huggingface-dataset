# mangaba-ai/Mangaba-Carros-BR

## Resumen

Mangaba-Carros-BR es una cabeza de clasificación de imágenes desarrollada por Mangaba AI que identifica 106 modelos de coches del mercado brasileño (Onix, HB20, Strada, Kwid, Gol, Mobi, T-Cross, Hilux, BYD Dolphin, entre otros). El modelo se construye sobre el backbone congelado `openai/clip-vit-large-patch14-336` de OpenAI: los pesos publicados se reducen a la capa final (`head.safetensors`, 106 × 768 más sesgo, unos 324 KB), mientras que el backbone se carga sin modificación desde el repositorio original.

La relevancia del modelo radica en su enfoque de bajo coste: parte de los vectores de texto del CLIP y entrena únicamente una cabeza lineal con regularización hacia los pesos iniciales, lo que permite obtener un clasificador específico de dominio con 300 pasos de AdamW sobre embeddings precalculados. Según la model card, mejora el rendimiento zero-shot del CLIP sobre la misma lista de clases, pasando de 52,2% a 87,6% en top-1 y de 76,5% a 98,6% en top-5 sobre una validación de 1.038 fotos.

El modelo está orientado a tareas de clasificación de vehículos en imágenes de exterior, con soporte para portugués de Brasil e inglés en las etiquetas y textos asociados, y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14-336 congelado más cabeza lineal de clasificación (106 clases) |
| Parámetros totales | No disponible (los pesos publicados son solo la cabeza: 106 × 768 + sesgo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 336 × 336 píxeles según el backbone) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués de Brasil (pt-BR) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head.safetensors`) más `config.json`; el backbone se carga desde `openai/clip-vit-large-patch14-336` |

## Arquitectura y entrenamiento

El modelo reutiliza el codificador de imágenes de CLIP ViT-L/14-336 sin modificar y añade una cabeza lineal de 106 clases sobre el embedding de imagen normalizado. La cabeza se inicializa a partir de los vectores de texto del CLIP generados con plantillas del tipo `"a photo of a {modelo}, a type of car."`, de modo que el clasificador parte del comportamiento zero-shot del backbone. El entrenamiento emplea entropía cruzada junto con una penalización λ·‖W − W₀‖² (λ = 0,01, seleccionado en validación) que mantiene a las clases con pocas muestras cerca de su representación zero-shot.

El conjunto de datos de entrenamiento consta de 5.382 fotos de exterior de coches con licencia libre procedentes de Wikimedia Commons. Las imágenes de interior, motor, emblema y miniaturas se descartaron mediante un filtro zero-shot. El ajuste se realizó con 300 pasos de AdamW sobre embeddings precalculados, lo que según la model card requiere pocos segundos en un Mac. No se menciona el uso de RLHF ni DPO, ni técnicas como decodificación especulativa o atención lineal, dado que el modelo es un clasificador de imágenes y no un modelo generativo de texto.

## Capacidades

- Clasificación de imágenes de vehículos en 106 clases correspondientes a modelos de coches del mercado brasileño.
- Salida de probabilidades por clase (softmax sobre logits escalados por `logit_scale`), con soporte para top-k.
- Integración con detectores de vehículos (por ejemplo, Faster R-CNN COCO) para etiquetar coches en vídeo de calle mediante recortes por vehículo.
- Funciona mejor con recortes del coche con poco fondo.
- Soporte multilingüe en las etiquetas y textos de clase (portugués de Brasil e inglés).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Catalogación automática de inventario en concesionarios y portales de venta de vehículos: el modelo clasifica fotos de exterior de coches en las 106 clases del mercado brasileño, lo que permite etiquetar anuncios de forma automática y reducir la intervención manual.
- Moderación y clasificación de contenido en marketplaces: al integrarse en un pipeline de subida de imágenes, el modelo asigna el modelo de coche a cada anuncio y detecta discrepancias entre la descripción y la foto.
- Análisis de tráfico en vídeo: combinado con un detector de vehículos como Faster R-CNN COCO y un recorte por coche, el modelo etiqueta los vehículos cercanos con confianza superior al 85% según la model card, lo que sirve para estudios de composición del parque automovilístico.
- Sistemas de búsqueda visual de vehículos: el embedding de imagen del CLIP y la cabeza de clasificación permiten construir índices de búsqueda por modelo de coche en bases de datos de imágenes.
- Verificación de flotas y seguros: el modelo puede clasificar fotos aportadas en siniestros o revisiones de flota para comprobar que el vehículo declarado coincide con el modelo identificado.
- Investigación de mercado y estadísticas del parque móvil: al procesar grandes volúmenes de fotos de fuentes abiertas o de cámaras, el modelo permite estimar la distribución de modelos de coches en una región.
- Automatización de tareas de etiquetado en proyectos de visión por computador: el modelo sirve como preetiquetador para acelerar la anotación de datasets de vehículos brasileños.

## Benchmarks y rendimiento

Validación con 1.038 fotos (20% de cada clase, fuera del entrenamiento):

| Modelo | Top-1 | Top-5 |
|---|---|---|
| CLIP zero-shot con la misma lista de clases | 52,2% | 76,5% |
| Mangaba-Carros-BR | 87,6% | 98,6% |

En una prueba adicional con 10 fotos de otros autores sin ninguna foto de ellas en el entrenamiento, el modelo acertó 9 modelos; la décima fue un HB20 clasificado como HB20S (versión sedán), con el HB20 en segunda posición. En un vídeo de calle con detector de vehículos (Faster R-CNN COCO) y un recorte por coche, el modelo etiqueta los coches cercanos con confianza superior al 85%.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del backbone CLIP ViT-L/14-336 (unos 300 millones de parámetros) más la cabeza lineal de 324 KB.
- GPU recomendadas: no disponible en la información proporcionada; el backbone CLIP ViT-L/14-336 puede ejecutarse en GPUs consumer de gama media-alta y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: sí, al cargar el backbone CLIP ViT-L/14-336 en cuantización estándar (fp16 o fp32); no se especifican requisitos exactos.
- Opciones de despliegue: inferencia con PyTorch y `transformers` (CLIPModel y CLIPProcessor) más `safetensors` para la cabeza, según el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El entrenamiento se describe como de pocos segundos en un Mac sobre embeddings precalculados, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Carros-BR | Cabeza de 106 × 768 + sesgo sobre CLIP ViT-L/14-336 congelado | Imagen 336 × 336 | Top-1 87,6% / Top-5 98,6% en validación propia | MIT | Hugging Face (`mangaba-ai/Mangaba-Carros-BR`) |
| CLIP ViT-L/14-336 zero-shot (misma lista de clases) | Backbone CLIP ViT-L/14-336 | Imagen 336 × 336 | Top-1 52,2% / Top-5 76,5% en la misma validación | MIT | Hugging Face (`openai/clip-vit-large-patch14-336`) |
| Otros clasificadores específicos de vehículos brasileños | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible en la model card es frente al propio CLIP zero-shot con la misma lista de clases. No se han identificado en la información proporcionada otros modelos comparables de clasificación de modelos de coches del mercado brasileño.

## Limitaciones y advertencias

- Reconoce solo el modelo del coche, no el año ni la versión.
- Algunas clases tienen menos de 5 fotos de entrenamiento: HB20S, Citroën Basalt, Mitsubishi L200 Triton, BYD Dolphin Mini y BYD King, lo que puede reducir su precisión.
- Wikimedia Commons suele contener varias fotos del mismo coche que pueden caer tanto en entrenamiento como en validación, por lo que la validación tiende a ser algo optimista.
- Los coches vistos de lejos (menos de aproximadamente 110 píxeles de ancho) o muy ocultos tienen baja precisión.
- Riesgo de confusión entre versiones del mismo modelo (por ejemplo, HB20 frente a HB20S).
- El modelo está especializado en el mercado brasileño; su uso fuera de ese dominio no está validado.
- La licencia MIT permite uso comercial, pero la model card indica que el ajuste, los pesos resultantes y el card son propiedad intelectual de Mangaba AI, con titularidad registrada a nombre del fundador hasta la constitución del CNPJ; conviene revisar estos términos antes de un uso comercial en producción.
- El backbone CLIP pertenece a OpenAI y sigue su licencia MIT.
- No se han publicado datos de cuantización ni de latencia, por lo que el despliegue en producción requiere validar el rendimiento en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Carros-BR
- Backbone base: https://huggingface.co/openai/clip-vit-large-patch14-336
- Colección de modelos de tarea de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-de-tarefa-6b0c19c9f9d501e3a87187e4
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio web de Mangaba AI: https://www.mangaba.ia.br
- Sitio web alternativo: https://mangaba.ia.br
