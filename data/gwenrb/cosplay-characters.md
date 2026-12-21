# GwenRB/cosplay-characters

## Resumen

GwenRB/cosplay-characters es un clasificador de imágenes basado en un Vision Transformer (SigLIP 2 ViT-B/16) afinado por completo para identificar qué personaje de ficción está interpretando una persona en cosplay a partir de una única fotografía. Lo desarrolla el usuario GwenRB y se distribuye a través de Hugging Face bajo licencia Apache 2.0, con la librería `timm` y pesos en formato safetensors.

El modelo cubre 597 clases de personajes procedentes de anime, videojuegos, cómics y películas, incluyendo variantes de vestuario (por ejemplo, "2B (Christmas version)" o "Kitagawa Marin (Rizu Kyun)"). La tarea es de clasificación de imagen cerrada: reconoce el traje y no a la persona, de modo que cada clase corresponde siempre a un personaje y nunca a un cosplayer concreto. Con 93,3 millones de parámetros y una entrada de 224×224 píxeles, es un modelo ligero que puede ejecutarse en hardware de consumo.

Su relevancia práctica radica en que ofrece una precisión medida del 86,8% en top-1 sobre cosplayers que el modelo nunca vio con ese disfraz, un dato realista para fotos nuevas. Además, el autor publica el desglose por personaje en LABELS.md y mantiene una aplicación de escritorio de código abierto para usarlo sin escribir código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (SigLIP 2 ViT-B/16), parche 16×16, entrada 224×224 |
| Parametros totales | 93.343.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; cuantificación no documentada) |
| Idiomas soportados | no disponible (modelo de imagen; sin capacidades de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería timm) |

## Arquitectura y entrenamiento

El modelo parte de `timm/vit_base_patch16_siglip_224.v2_webli` (SigLIP 2 ViT-B/16) y se ha afinado por completo para clasificación de 597 clases. La arquitectura es un transformer de visión estándar con parches de 16×16 y resolución de entrada 224×224; no emplea mecanismos MoE ni componentes de estado recurrente.

El conjunto de entrenamiento está compuesto por 40.783 fotos de 197 cosplayers, recopiladas de publicaciones públicas y etiquetadas manualmente por personaje con ayuda de versiones anteriores del propio modelo. La evaluación se realizó sobre 17.290 fotos de cosplayers distintos. La partición es estricta por cosplayer y personaje: todas las fotos de un cosplayer con un mismo disfraz van al conjunto de entrenamiento o al de test, nunca se dividen. Los personajes con un solo cosplayer se entrenan con sus fotos y se evalúan con una única imagen de test, lo que explica la brecha de rendimiento entre clases con pocos y con muchos ejemplos.

## Capacidades

- Clasificación de imagen cerrada en 597 clases de personaje, con variantes de vestuario.
- Identificación de cosplay a partir de una sola fotografía, sin necesidad de detección previa de rostro o cuerpo.
- Reconocimiento de traje y no de identidad personal: cada clase es un personaje.
- Devuelve una de las 597 clases siempre, incluso ante imágenes fuera de dominio; el umbral orientativo de confianza es del 50%.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la clasificación de imagen.
- No tiene capacidades multilingües en el sentido de procesamiento de lenguaje; las etiquetas de clase son nombres de personaje.

## Casos de uso

- Organización automática de galerías de fotos de cosplay: el modelo etiqueta cada imagen con el personaje correspondiente y permite agrupar o filtrar por clase sin revisión manual, gracias a su precisión del 86,8% en top-1 sobre cosplayers no vistos.
- Aplicaciones de escritorio para fans: el autor publica `cosplay-character-identifier`, una app local que descarga el modelo y nombra el personaje de cada foto arrastrada, sin requerir conexión a servicios externos.
- Moderación y etiquetado en plataformas de contenido: clasificación automática de publicaciones de convenciones o redes sociales para indexar por personaje y detectar contenido fuera de temática.
- Sistemas de recomendación de vestuario: a partir de una foto de referencia, sugerir personajes o variantes de traje relacionados, usando la salida top-3 (93,0% de acierto) para ofrecer alternativas.
- Investigación en visión por computador: conjunto de clases con partición por cosplayer que sirve como benchmark de reconocimiento de vestuario con generalización controlada a identidades no vistas.
- Automatización de concursos o eventos: preclasificación de participantes por personaje antes de la evaluación humana, reduciendo el tiempo de catalogación en convenciones con cientos de fotos.
- Integración en pipelines de datos: el modelo se puede invocar desde Python con la librería `timm` y procesar lotes de imágenes para construir datasets etiquetados de personajes.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 17.290 fotos de test de cosplayers no vistos con ese disfraz:

| Metrica | Valor |
|---|---|
| Top-1 | 86,8% |
| Top-3 | 93,0% |
| Macro-F1 | 70,4% |

Desglose por cantidad de datos por personaje:

| Subconjunto | Precision |
|---|---|
| Personajes con 10 o mas cosplayers de entrenamiento | 94,1% |
| Personajes con un solo cosplayer de entrenamiento | 35,2% |

No se han publicado resultados comparativos frente a otros modelos de clasificación de personajes en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 93,3 millones de parámetros; en torno a 400-500 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU con latencia aceptable para uso interactivo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso integradas con soporte adecuado.
- Opciones de despliegue: librería `timm` en Python, la app de escritorio `cosplay-character-identifier` del autor, o exportación a ONNX/TorchScript para servicios de inferencia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo y la resolución 224×224 se espera inferencia en decenas de milisegundos por imagen en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GwenRB/cosplay-characters | 93,3 M | 597 personajes | Imagen 224×224 | Apache 2.0 | Hugging Face, timm |
| timm/vit_base_patch16_siglip_224.v2_webli (base) | ~93 M | Clasificación general ImageNet | Imagen 224×224 | Apache 2.0 | Hugging Face, timm |
| CLIP ViT-B/16 | ~150 M | Zero-shot abierto | Imagen 224×224 + texto | MIT | Hugging Face |
| Otros clasificadores de personajes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros clasificadores específicos de personajes de cosplay no está disponible en la información proporcionada. Frente al modelo base SigLIP 2, la diferencia es el afinado completo sobre 597 clases de personaje con partición por cosplayer; frente a CLIP, la ventaja es la especialización y la precisión medida en el dominio, a cambio de un vocabulario cerrado de 597 clases.

## Limitaciones y advertencias

- Sesgos de datos: el rendimiento depende fuertemente de la cobertura por personaje; clases con un solo cosplayer alcanzan solo el 35,2% de precisión frente al 94,1% de las que tienen diez o más.
- Riesgo de alucinación: el modelo siempre devuelve una de las 597 clases, incluso ante imágenes fuera de dominio o de personajes no incluidos; el autor recomienda tratar respuestas con confianza inferior al 50% como "no seguro".
- Limitaciones de idioma: no aplica, es un modelo de imagen sin procesamiento de texto; las etiquetas son nombres de personaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el vocabulario es cerrado (597 clases) y no se puede ampliar sin reentrenar; la precisión cae en personajes poco representados; no hay información sobre calibración de probabilidades ni sobre sesgos demográficos en la selección de cosplayers del dataset.
- El conjunto de entrenamiento procede de publicaciones públicas de cosplayers, lo que puede introducir sesgos de representación geográfica y de estilo fotográfico.

## Enlaces

- Hugging Face: https://huggingface.co/GwenRB/cosplay-characters
- Listado de etiquetas: https://huggingface.co/GwenRB/cosplay-characters/blob/main/LABELS.md
- Aplicación de escritorio: https://github.com/GwenRB/cosplay-character-identifier
- Modelo base: https://huggingface.co/timm/vit_base_patch16_siglip_224.v2_webli
