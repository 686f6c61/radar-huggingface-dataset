# generalsubhra/dinov3-vitl16-edited-document-detector-v2

## Resumen

Editor de documentos detectado es un adaptador LoRA sobre el modelo vision transformer DINOv3 ViT-L/16 de Meta (`facebook/dinov3-vitl16-pretrain-lvd1689m`), publicado por el usuario `generalsubhra`. Su tarea es la segmentación de imágenes aplicada a la detección de manipulación documental: marca, parche a parche (16x16 píxeles), qué zonas de una página escaneada o fotografiada han sido editadas y asigna a la página una puntuación global con tres categorías de veredicto (probablemente auténtica, incierta, probablemente editada).

El repositorio no contiene los pesos del modelo base, sino el adaptador LoRA (rango 16 sobre `q_proj` y `v_proj`), una cabeza lineal que produce un logit por parche, los parámetros de calibración y un script de ejemplo (`example.py`). La versión es la segunda, fechada en diciembre de 2026, y frente a la primera mejora el AP medio por parche de 0,49 a 0,63 en el conjunto de validación.

Es relevante porque aborda un caso de uso forense concreto (fraude documental, justificantes, recibos, documentos de empresa) con un modelo pequeño y desplegable en una única GPU de 12 GB, aunque con limitaciones muy marcadas: la licencia es estrictamente no comercial y el modelo falla sistemáticamente ante ediciones manuales o documentos generados íntegramente por un modelo de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (DINOv3) con adaptador LoRA (rango 16, alpha 32, dropout 0,1) sobre `q_proj` y `v_proj` y cabeza lineal por parche |
| Parametros totales | No disponible (el repositorio solo contiene el adaptador LoRA; los pesos del modelo base no se incluyen) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen); procesa la página en mosaicos de 512x512 a su resolución nativa |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el entrenamiento incluye ediciones de texto en seis idiomas, pero no se detalla la lista) |
| Licencia | `dinov3-license` (licencia de DINOv3 de Meta) con restricción explícita de uso no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte del backbone DINOv3 ViT-L/16 preentrenado (`facebook/dinov3-vitl16-pretrain-lvd1689m`) y le añade un adaptador LoRA de rango 16 con alpha 32 y dropout 0,1 aplicado a las proyecciones de consulta y valor (`q_proj`, `v_proj`). Sobre las representaciones resultantes se coloca una cabeza lineal que emite un logit por cada parche de 16x16 píxeles, con dos clases (editado o genuino). La inferencia se realiza troceando la página en mosaicos de 512x512 a resolución nativa, sin redimensionar previamente.

El entrenamiento se hizo en una única GPU de 12 GB, con precisión mixta, semilla 42 y cuatro épocas completadas; el checkpoint publicado es el de la época 4, el mejor en validación. Las páginas que muestran el mismo documento se enlazan y nunca se reparten entre entrenamiento, validación y prueba. La puntuación de página se construye como la media de los cuatro logits de parche más altos menos el percentil 90 de los logits de la propia página; si al menos la mitad de los parches supera un logit de 7,66, la página se evalúa sin esa resta con una calibración alternativa. La probabilidad final se obtiene con una sigmoide calibrada sobre páginas de validación (`sigmoid(0.5042 x score - 2.9403)`), con umbrales 0,1402 y 0,7902.

## Capacidades

- Detección de ediciones en documentos escaneados o fotografiados, con localización espacial por parche de 16x16 píxeles.
- Clasificación de página en tres niveles: probablemente auténtica, incierta y probablemente editada.
- Generación de mapas de calor (`PAGE_heatmap.png`) que distinguen parches por encima de `t_high` y parches entre `t_low` y `t_high`.
- Manejo de páginas de cualquier tamaño mediante mosaicos de 512x512 a resolución nativa, sin redimensionado.
- Detección de ediciones realizadas con modelos de imagen (inpainting de campos concretos) y de recibos redibujados por un modelo de imagen.
- Detección de ediciones programáticas (scripted) en recibos.
- Cierta capacidad de detección de ediciones de texto en seis idiomas, aunque con rendimiento notablemente inferior.
- No identifica el tipo de edición ni la herramienta utilizada, solo si el parche es editado o genuino.
- No dispone de tool calling, modo de razonamiento, capacidades de audio ni generación de texto.

## Casos de uso

- Verificación de justificantes y facturas en flujos de auditoría interna: el modelo marca las zonas de la página con logits elevados por encima del umbral, de modo que un revisor humano puede inspeccionar únicamente los parches señalados en lugar de la página completa. Es adecuado para triaje previo en investigación y docencia.
- Detección de manipulación en recibos de gastos presentados en procesos de evaluación o estudios: el modelo alcanza un AUC de página de 0,9782 en ediciones por inpainting de un solo campo y de 0,9293 en recibos redibujados por modelo de imagen, con tasas de falsos positivos bajas (0,5 % y 0,0 % respectivamente).
- Investigación en forense documental: los mapas de calor por parche permiten analizar patrones de manipulación en corpus de estudio y comparar técnicas de edición; el código de ejemplo y la calibración están incluidos en el repositorio.
- Docencia y evaluación de modelos de detección de manipulación: el modelo es pequeño (cabe en una GPU de 12 GB) y sirve como referencia práctica para estudiar la diferencia entre ediciones generadas por IA y ediciones manuales.
- Construcción de conjuntos de datos anotados: los logits por parche pueden usarse como señal débil para etiquetar regiones sospechosas en corpus de documentos antes de una revisión manual.
- Filtrado de documentos dudosos en pipelines de análisis: como puntuador de página (probabilidad calibrada), puede aplicarse para priorizar qué documentos se revisan primero en un proceso de verificación no comercial.
- Detección de documentos redibujados íntegramente por un modelo de imagen: el modelo detecta páginas enteras que destacan de forma uniforme (al menos la mitad de los parches con logit superior a 7,66) y les aplica la calibración específica, cubriendo así un caso que no se detecta por contraste local.

## Benchmarks y rendimiento

Resultados en páginas de validación en color (3.871 páginas), medidos fuera de pliegue (cada mitad de páginas se puntúa con una calibración ajustada en la otra mitad). Las páginas de prueba reservadas no se evaluaron para esta versión.

| Tipo de edición | Páginas editadas / genuinas | AUC de página de P(editado) | AP por parche | Editadas clasificadas como probablemente editadas | Genuinas clasificadas como probablemente editadas |
|---|---|---|---|---|---|
| Inpainting con IA de un solo campo | 422 / 422 | 0,9782 | 0,9472 | 86,0 % | 0,5 % |
| Recibo redibujado con un modelo de imagen | 36 / 22 | 0,9293 | 0,9927 | 91,7 % | 0,0 % |
| Ediciones programáticas en recibos | 26 / 22 | 0,9808 | 0,9272 | 69,2 % | 0,0 % |
| Ediciones de texto reales y hechas por IA, seis idiomas | 726 / 560 | 0,9347 | 0,6574 | 70,5 % | 3,9 % |
| Documentos de empresa editados con tres niveles de compresión (no usados para ajustar la calibración) | 412 / 147 | 0,7644 | 0,5228 | 15,3 % | 0,7 % |
| Imágenes de texto manipuladas manualmente | 595 / 313 | 0,6379 | 0,2392 | 8,1 % | 0,0 % |
| Ediciones hechas a mano en recibos | 32 / 158 | 0,5703 | 0,0986 | 9,4 % | 0,0 % |

Frente a la primera versión, en estas mismas páginas de validación y solo con logits por parche sin calibración, el AP medio por parche en los siete grupos es de 0,63 frente a 0,49 de la primera versión.

## Requisitos de hardware

- Entrenamiento realizado en una única GPU de 12 GB con precisión mixta y semilla 42, lo que indica que el entrenamiento es asequible en GPU de consumo.
- El adaptador LoRA es de tamaño reducido (donde la página del repo indica 0,0 GB de tamaño) y no incluye los pesos del modelo base, por lo que el requisito real de VRAM viene de cargar `facebook/dinov3-vitl16-pretrain-lvd1689m` completo (ViT-L/16) junto con el adaptador.
- No se publican estimaciones de VRAM para inferencia ni de latencia o throughput.
- Detalles concretos de GPU recomendadas (A100, H100, RTX 4090, etc.): no disponibles.
- Opciones de despliegue: el repositorio usa `torch`, `transformers`, `peft`, `safetensors`, `pillow` y `numpy`, con un script `example.py`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son aplicables directamente a un modelo de segmentación de imagen.
- El modelo procesa las páginas en mosaicos de 512x512 a resolución nativa, por lo que la memoria y el tiempo crecen con el tamaño de la página.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto o resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-L/16 + LoRA (este modelo) | Vision Transformer con LoRA para detección de edición documental | Mosaicos de 512x512 a resolución nativa | AP por parche de 0,63 en validación (media de siete grupos, versión 2) | DINOv3 License, solo no comercial | Hugging Face (pesos base en la página de Meta; adaptador en este repositorio) |
| Primera versión del mismo autor | Mismo backbone, adaptador LoRA anterior | Misma metodología | AP por parche de 0,49 en las mismas páginas (sin calibración) | No disponible | No disponible en la información proporcionada |

No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- "Incierta" es la calificación de casi toda página genuina (del 87 % al 100 % según el grupo); no es indicio de edición y el modelo rara vez confirma que una página sea auténtica.
- Las ediciones hechas a mano y la manipulación manual de texto se detectan en muy pocos casos (AUC de página 0,6379 y 0,5703; porcentaje de editadas marcadas como probables de 8,1 % y 9,4 %).
- Una página generada íntegramente por un asistente conversacional actual pasó desapercibida en el único caso probado: se clasificó como incierta, porque nada destaca respecto al resto de la página.
- Las páginas creadas por ordenador (un PDF exportado por software y renderizado a imagen) están fuera de los datos de entrenamiento; sus puntuaciones deben leerse con cautela.
- P(editado) asume la mezcla de validación (58 % de páginas editadas); debe interpretarse como una puntuación, no como la probabilidad de que un documento concreto esté editado.
- Las páginas grandes generan más falsas alarmas: el 3,6 % del tercio más grande de páginas genuinas de validación se clasificó como probablemente editado, frente al 0,2 % del tercio más pequeño.
- Un documento falso creado desde cero no contiene ninguna edición y no puede ser detectado por este modelo.
- Licencia estrictamente no comercial: investigación, docencia, evaluación y estudio personal. Prohibido su uso en productos, servicios de pago o cualquier entorno comercial.
- El adaptador deriva de DINOv3 y queda también sujeto a la DINOv3 License de Meta.
- Una calificación del modelo es una puntuación, no una prueba: no debe usarse como único fundamento para decisiones sobre una persona o un documento.
- El repositorio no incluye los pesos del modelo base, que deben descargarse aparte aceptando previamente la licencia en Hugging Face y autenticándose con `hf auth login`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/generalsubhra/dinov3-vitl16-edited-document-detector-v2
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3 de Meta: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Script de ejemplo incluido en el repositorio: `example.py`
- Papers, blogs, repos adicionales o demos: no disponibles en la información proporcionada
