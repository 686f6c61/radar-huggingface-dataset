# GwenRB/cosplay-characters

## Resumen

Cosplay-characters es un clasificador de imágenes especializado en identificar qué personaje de ficción está representando un cosplayer a partir de una única fotografía. Lo desarrolla GwenRB, un autor individual, y se distribuye bajo licencia Apache 2.0 a través de Hugging Face. Cubre 583 personajes de anime, videojuegos, cómics y cine, incluyendo variantes de vestuario específicas (por ejemplo, "2B (Christmas version)" o "Kitagawa Marin (Rizu Kyun)"). El modelo reconoce el disfraz, no a la persona: cada clase corresponde a un personaje, nunca a un cosplayer concreto.

Técnicamente es un fine-tuning completo de un Vision Transformer base, concretamente SigLIP 2 ViT-B/16 en resolución 224, con 93,3 millones de parámetros. No es un modelo generativo ni multimodal: es un clasificador de imagen pura con 583 clases de salida. Su relevancia práctica está en que ofrece una precisión del 85,9% top-1 sobre cosplayers no vistos durante el entrenamiento con ese disfraz, una cifra poco habitual en un modelo de autor individual y de este tamaño.

El modelo se publicó en noviembre de 2026 y acumula 162 descargas. El autor mantiene además una aplicación de escritorio de código abierto (cosplay-character-identifier) que descarga el modelo y permite usarlo desde el navegador, lo que reduce la barrera de entrada para usuarios no técnicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2 ViT-B/16), parche 16, resolución 224 |
| Parámetros totales | 93.332.551 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, no texto) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; admite cuantización estándar de timm/PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint `timm/vit_base_patch16_siglip_224.v2_webli`, un ViT-B/16 de la familia SigLIP 2 preentrenado con el objetivo de contraste imagen-texto sobre datos web multilingües. Sobre esa base se realiza un fine-tuning completo (no se especifica congelación de capas) para una tarea de clasificación de 583 clases. La entrada es una imagen RGB de 224×224 píxeles dividida en parches de 16×16; la salida es una distribución de probabilidad sobre los 583 personajes.

El conjunto de entrenamiento de esta versión (24 de noviembre de 2026) consta de 35.304 fotos de 132 cosplayers, con un conjunto de test de 14.053 fotos adicionales. La partición se hace por cosplayer y personaje: todas las fotos de un cosplayer caracterizado de un personaje concreto van íntegramente a entrenamiento o íntegramente a test, nunca se dividen. Esto evita la fuga de información y hace que la métrica refleje generalización real a personas no vistas. Los personajes con un solo cosplayer se entrenan con ese cosplayer y se evalúan con una única foto. El etiquetado se realizó manualmente con ayuda de versiones anteriores del propio modelo. No se documenta el uso de RLHF, DPO ni aumentación de datos específica.

## Capacidades

- Clasificación de imagen en 583 clases de personajes de anime, videojuegos, cómics y cine, incluyendo variantes de vestuario.
- Identificación de disfraz independientemente de la persona que lo lleva.
- Salida top-1 y top-3 con puntuaciones de confianza por clase.
- Funcionamiento sobre una única fotografía, sin necesidad de múltiples vistas ni contexto adicional.
- Integración nativa con la librería timm y con PyTorch.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No procesa texto, audio ni vídeo; es exclusivamente visión.
- No dispone de modo thinking ni de cadena de razonamiento.
- Capacidad multilingüe: no aplica; las etiquetas de clase están en inglés.

## Casos de uso

- Identificación automática en aplicaciones de fotografía de convenciones: el modelo etiqueta cada foto con el personaje representado, lo que permite organizar automáticamente galerías de eventos con miles de imágenes sin intervención manual.
- Moderación y catalogación de contenido en plataformas de cosplay: clasificar las publicaciones por personaje facilita la búsqueda, el filtrado y la recomendación dentro de comunidades temáticas.
- Etiquetado asistido para creadores de datasets: quien esté construyendo su propio conjunto de datos de cosplay puede usar el modelo para preetiquetar imágenes y revisar solo los casos de baja confianza (por debajo del 50%, según recomienda el autor).
- Herramienta educativa o de demostración de fine-tuning de ViT: sirve como ejemplo reproducible de cómo adaptar un SigLIP 2 ViT-B/16 a una taxonomía cerrada de 583 clases con partición estricta por identidad.
- Integración en aplicaciones de escritorio o móviles: al ser un ViT-B/16 de 93 millones de parámetros, puede ejecutarse en CPU o en GPU de gama media, lo que permite desplegarlo localmente en la app cosplay-character-identifier o en una app propia.
- Análisis de tendencias de personajes en eventos: agregando las predicciones sobre un lote de fotos de una convención se pueden obtener estadísticas de qué personajes son más populares, con la advertencia de filtrar las predicciones de baja confianza.
- Asistencia a fotógrafos de cosplay: clasificación rápida de un portfolio para generar pies de foto o metadatos sin revisar manualmente cada imagen.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 14.053 fotos de test de cosplayers no vistos con ese disfraz:

| Métrica | Valor |
|---|---|
| Top-1 | 85,9% |
| Top-3 | 91,9% |
| Macro-F1 (todas las clases pesan igual) | 70,5% |

Desglose por volumen de datos por personaje:

| Subconjunto | Precisión top-1 |
|---|---|
| Personajes con 10 o más cosplayers en entrenamiento | 94,3% |
| Personajes con un único cosplayer en entrenamiento | 40,2% |

No se han publicado comparaciones con otros clasificadores de cosplay en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,4 GB en fp32 (93,3 M de parámetros × 4 bytes) más el overhead de activaciones; en fp16 aproximadamente 0,2 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos diez años, e incluso en iGPU modernas para inferencia puntual.
- Opciones de despliegue: timm + PyTorch (vía `timm.create_model` con `pretrained=True` o carga de safetensors), exportación a ONNX o TorchScript, y la app oficial cosplay-character-identifier. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por imagen en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de información sobre clasificadores de cosplay comparables publicados. Como referencia arquitectónica, el modelo base SigLIP 2 ViT-B/16 se usa habitualmente como extractor de características y clasificador zero-shot, pero no existe una comparación directa publicada con este fine-tuning concreto.

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| GwenRB/cosplay-characters | 93,3 M | Clasificación de 583 personajes de cosplay | Apache 2.0 | Hugging Face |
| timm/vit_base_patch16_siglip_224.v2_webli (base) | ~93 M | Clasificación zero-shot imagen-texto genérica | Apache 2.0 (según timm) | Hugging Face |
| Clasificadores de cosplay alternativos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo siempre devuelve una de sus 583 clases, incluso ante fotos de personas sin disfraz o de personajes que no conoce. El autor recomienda tratar respuestas con confianza inferior al 50% como "no seguro".
- Rendimiento muy desigual según el personaje: 94,3% para personajes con diez o más cosplayers en entrenamiento frente a 40,2% para los que solo tienen uno. La macro-F1 del 70,5% refleja esa brecha.
- Sesgo de representación: el dataset procede de publicaciones públicas de cosplayers, lo que puede infrarepresentar ciertos personajes, estilos de cosplay, géneros, edades o regiones geográficas.
- Riesgo de confusión entre personajes con vestuarios similares o entre variantes del mismo personaje (por ejemplo, versiones alternativas de 2B o de Marin Kitagawa).
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- Las etiquetas de clase están en inglés; no hay soporte documentado de sinónimos ni de nombres en otros idiomas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base SigLIP 2 y de las imágenes de entrenamiento, cuyo origen son publicaciones públicas de cosplayers.
- No se documentan sesgos demográficos medidos ni evaluaciones de robustez ante cambios de iluminación, oclusión o ángulo de cámara.
- El modelo se publicó en noviembre de 2026 y tiene 162 descargas; el ecosistema de validación externa es todavía muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GwenRB/cosplay-characters
- Listado de etiquetas y estadísticas por personaje: https://huggingface.co/GwenRB/cosplay-characters/blob/main/LABELS.md
- Aplicación de escritorio oficial: https://github.com/GwenRB/cosplay-character-identifier
- Modelo base: https://huggingface.co/timm/vit_base_patch16_siglip_224.v2_webli
- Gráfico de progreso del entrenamiento: https://huggingface.co/GwenRB/cosplay-characters/resolve/main/progress.png
