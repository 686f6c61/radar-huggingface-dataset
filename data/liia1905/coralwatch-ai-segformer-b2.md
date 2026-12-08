# Liia1905/coralwatch-ai-segformer-b2

## Resumen

CoralWatch AI — SegFormer B2 es un prototipo de investigación de segmentación semántica de imágenes submarinas orientado al seguimiento del estado de los arrecifes de coral. Lo desarrolla Liia1905 en el marco de un prácticum de máster del NIIYaU MIFI (Universidad Nacional de Investigación Nuclear, Moscú) dentro de la línea de monitorización de ecosistemas mediante soluciones IT. El modelo parte del checkpoint `nvidia/segformer-b2-finetuned-ade-512-512` y se afina sobre el conjunto Coralscapes V2 para predecir 12 clases ecológicamente relevantes (coral vivo, blanqueado, muerto, cubierto de algas, sustrato, agua, objetos antrópicos, etc.).

La relevancia práctica está en la automatización del análisis de transectos fotográficos: a partir de la máscara predicha se calculan indicadores como la cobertura coralina total, la proporción de coral vivo o la fracción blanqueada, que de otro modo requieren anotación manual por especialistas. Frente a alternativas más grandes como SegFormer B5, la propuesta prioriza la eficiencia: 27,36 millones de parámetros y un tiempo medio de inferencia de 67,84 ms, lo que la hace apta para procesamiento masivo de imágenes en hardware modesto.

El modelo se distribuye en formato SafeTensors para PyTorch/Transformers, con entrada de 512 × 1024 píxeles y licencia `other` (heredada del checkpoint NVIDIA), lo que en la práctica restringe el uso a fines educativos y de investigación. No hay resultados publicados de benchmarks de propósito general (MMLU, HumanEval, etc.), ya que se trata de un modelo puramente de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer B2 (transformer jerárquico con decoder MLP ligero) |
| Parametros totales | 27 355 852 (27,36 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada 512 × 1024 px |
| Tipos de cuantizacion | no disponible en la model card (pesos en precisión original SafeTensors) |
| Idiomas soportados | ruso (metadato `language: ru`); el modelo no procesa texto |
| Licencia | other (checkpoint base NVIDIA SegFormer con cláusula de uso no comercial/investigación) |
| Formato de pesos | SafeTensors |
| Numero de clases | 12 (más etiqueta ignorada 255) |
| Framework | PyTorch, Transformers |
| Dataset de entrenamiento | josauder/coralscapesV2 |
| Mejor epoca | 16 |

## Arquitectura y entrenamiento

SegFormer combina un encoder transformer jerárquico sin positional encodings explícitos (atención con sesgo posicional implícito) con un decoder MLP ligero que fusiona características multiescala. En esta variante B2 el encoder y el decoder se inicializan desde el checkpoint afinado en ADE20K de NVIDIA y se adaptan al dominio submarino con una resolución de entrada de 512 × 1024 y 12 clases de salida.

El ajuste se realizó en dos fases: primero se congeló el encoder y se entrenó únicamente el decoder, y después se afinó la red completa con tasas de aprendizaje diferenciadas para encoder y decoder. Se emplearon entropía cruzada ponderada para mitigar el desequilibrio de clases, optimizador AdamW, schedule coseno con warmup, aumentos de datos y parada temprana guiada por mIoU de validación. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 5080 con precisión mixta BF16. El dataset Coralscapes V2 aporta 2433 imágenes (1790 de entrenamiento, 170 de validación y 473 de test), con 95 clases originales colapsadas en 12 categorías ecológicas y píxeles sin etiqueta excluidos de la función de pérdida.

## Capacidades

- Segmentación semántica densa de imágenes submarinas en 12 clases ecológicas.
- Distinción de estados de salud del coral: vivo, blanqueado, muerto, cubierto de algas e indeterminado.
- Identificación de sustrato, sustrato con algas, vegetación marina, agua, fauna y objetos antrópicos.
- Cálculo derivado de métricas ecológicas por imagen: cobertura coralina total, proporción de coral vivo, blanqueado, muerto y cubierto de algas, y distribución de estados.
- Procesamiento por lotes de imágenes a 512 × 1024 píxeles con latencia media de 67,84 ms por imagen.
- Integración con el pipeline `image-segmentation` de Transformers y compatibilidad con endpoints.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente de visión.
- No dispone de modo thinking, visión generativa, audio ni capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Monitorización de arrecifes a partir de transectos fotográficos: procesar lotes de imágenes de buceo científico y obtener máscaras por clase para calcular la evolución temporal de la cobertura coralina en una estación concreta.
- Detección temprana de blanqueamiento: comparar la proporción de píxeles de coral blanqueado frente a coral vivo entre campañas y activar alertas cuando el ratio supere un umbral definido por el equipo científico.
- Evaluación de programas de restauración: medir la fracción de coral vivo y de sustrato desnudo antes y después de trasplantes o viveros, con la máscara como indicador cuantitativo reproducible.
- Análisis de impacto antrópico: cuantificar la presencia de la clase de objetos antrópicos (ID 10) en imágenes de zonas costeras para documentar vertidos, estructuras o residuos.
- Docencia y formación en ecología marina: generar visualizaciones de máscaras coloreadas por estado de salud para explicar la composición del arrecife en asignaturas de monitorización ambiental.
- Preetiquetado asistido para anotadores humanos: usar las predicciones como borrador inicial y reducir el coste de anotación manual en nuevos conjuntos de imágenes, dado el bajo coste de inferencia (67,84 ms por imagen).
- Investigación en eficiencia de modelos de segmentación: servir como referencia ligera (27,36 M de parámetros) frente a variantes B5 para estudiar el compromiso precisión/latencia en dominios especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 473 imágenes de test de Coralscapes V2, comparados con SegFormer B5 afinado en el mismo dominio:

| Metrica | CoralWatch AI B2 | SegFormer B5 |
|---|---:|---:|
| mIoU | 52,62 % | 62,72 % |
| Coral Health mIoU | 46,92 % | 56,55 % |
| Parametros | 27,36 M | 84,67 M |
| Tiempo medio de inferencia | 67,84 ms | 175,85 ms |
| MAE de cobertura coralina | 5,48 p.p. | 2,79 p.p. |

El B2 es aproximadamente 3,09 veces más pequeño y 2,59 veces más rápido que el B5, a costa de unos 10 puntos de mIoU y del doble de error absoluto medio en la estimación de cobertura. La comparación no aísla el efecto de la arquitectura, ya que B5 opera a 1024 × 2048 píxeles frente a 512 × 1024 del B2. No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en FP32/BF16 para lotes pequeños, dado el reducido tamaño de 27,36 M de parámetros; el consumo real depende del tamaño de lote y de la resolución.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 5080 con BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores; también en GPUs integradas con suficiente memoria compartida para lotes unitarios.
- Opciones de despliegue: pipeline `image-segmentation` de Transformers, TorchScript/ONNX para exportación, y servidores de inferencia compatibles con Transformers (por ejemplo, TGI no aplica a visión; usar un servicio REST propio o un endpoint de Hugging Face).
- Latencia y throughput: 67,84 ms por imagen de 512 × 1024 en la configuración medida por el autor; el throughput escala de forma aproximadamente lineal con el tamaño de lote hasta saturar la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mIoU (Coralscapes V2) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CoralWatch AI SegFormer B2 | 27,36 M | 512 × 1024 | 52,62 % | other (uso educativo/investigación) | Hugging Face, 0 descargas |
| SegFormer B5 (EPFL-ECEO) | 84,67 M | 1024 × 2048 | 62,72 % | no disponible en la información | Hugging Face |
| SegFormer B2 base (NVIDIA, ADE20K) | 27,36 M | 512 × 512 | no aplica (otro dominio) | other (NVIDIA) | Hugging Face |

La alternativa natural es el SegFormer B5 especializado en Coralscapes, con mayor precisión pero 3,09 veces más parámetros y 2,59 veces más latencia. El checkpoint original de NVIDIA sirve como referencia de arquitectura, pero no está afinado para el dominio marino.

## Limitaciones y advertencias

- Confusión documentada entre arena, detritos y coral vivo o muerto, lo que puede inflar o desinflar las métricas de cobertura.
- La calidad de segmentación depende fuertemente de la iluminación, la turbidez del agua y las condiciones de la toma submarina.
- El desequilibrio de clases del dataset limita el rendimiento en categorías poco representadas (por ejemplo, objetos antrópicos o fauna).
- Las proporciones de píxeles no equivalen a áreas físicas del arrecife: requieren calibración con la geometría de la cámara y la distancia de captura.
- Es un prototipo de investigación: no sustituye la evaluación experta de un ecólogo marino ni debe usarse como única fuente en decisiones de conservación.
- Licencia `other` heredada de NVIDIA SegFormer, con cláusula de uso no comercial e investigador; la aplicabilidad de esa restricción a los pesos redistribuidos requiere confirmación legal adicional.
- El metadato de idioma (`ru`) es engañoso: el modelo no procesa texto, solo imágenes.
- Con 0 descargas y 1 like en el momento de la consulta, no hay evidencia de uso en producción ni validación independiente por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Liia1905/coralwatch-ai-segformer-b2
- Modelo base NVIDIA SegFormer B2: https://huggingface.co/nvidia/segformer-b2-finetuned-ade-512-512
- Dataset Coralscapes V2: https://huggingface.co/datasets/josauder/coralscapesV2
- SegFormer B5 afinado en Coralscapes V2: https://huggingface.co/EPFL-ECEO/segformer-b5-finetuned-coralscapesv2-1024-1024-95_class
- Paper SegFormer (arXiv:2105.15203): https://arxiv.org/abs/2105.15203
- Repositorio oficial SegFormer: https://github.com/NVlabs/SegFormer
- Licencia NVIDIA SegFormer: https://github.com/NVlabs/SegFormer/blob/master/LICENSE
