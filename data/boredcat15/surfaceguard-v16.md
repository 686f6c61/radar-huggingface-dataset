# boredcat15/surfaceguard-v16

## Resumen

SurfaceGuard AI v16 es un sistema de segmentación semántica orientado a la detección y delineado de defectos superficiales en imágenes en escala de grises de banda de acero. Lo desarrolla el usuario boredcat15 en el contexto de la competición de Kaggle *SurfaceGuard AI: Industrial Surface Anomaly Segmentation*, y se distribuye como un conjunto de pesos en formato safetensors bajo la librería PyTorch. El modelo resuelve un problema de segmentación multi-etiqueta: para cada imagen de 128 × 800 píxeles y cada uno de los cuatro tipos de defecto (denominados a, b, c y d), produce una máscara a nivel de píxel que puede quedar vacía si el defecto no está presente.

Técnicamente no es una única red neuronal, sino un ensemble de siete redes de segmentación (cuatro DeepLabV3+ con backbone EfficientNet-B3 y tres U-Net con backbone SE-ResNeXt50) combinadas con un clasificador EfficientNet-B3 que actúa como compuerta de presencia. La inferencia aplica test-time augmentation con cuatro vistas (original y tres volteos) y promedia 28 mapas de probabilidad antes de aplicar umbrales de píxel, áreas mínimas y compuertas de clasificador sintonizadas por tipo de defecto.

Su relevancia es doble: por un lado, muestra una metodología completa para inspección visual industrial con métricas de competición; por otro, su model card es explícita sobre el alcance limitado del modelo, que solo ha visto las imágenes de la competición y no debe interpretarse como un sistema de inspección validado en producción. El repositorio ocupa 0,7 GB y acumula 44 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 7 redes de segmentación (4 × DeepLabV3+ con EfficientNet-B3, 3 × U-Net con SE-ResNeXt50) más clasificador EfficientNet-B3 |
| Parametros totales | no disponible (no se publica el recuento agregado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 128 × 800 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precisión original) |
| Idiomas soportados | no aplica (modelo de segmentación de imágenes, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`member_0` a `member_6.safetensors`, `classifier.safetensors`, `config.json`) |

## Arquitectura y entrenamiento

El sistema combina dos familias de segmentadores densos. DeepLabV3+ emplea convoluciones dilatadas y un módulo de pooling piramidal para capturar contexto multi-escala, mientras que U-Net aporta un camino encoder-decoder con conexiones skip que preserva detalle fino en defectos pequeños. Los backbones son EfficientNet-B3 (preentrenado) y SE-ResNeXt50 con módulos de squeeze-and-excitation. La model card traza la evolución del desarrollo: una U-Net desde cero alcanzó 0,5817 en validación; una U-Net sobre ResNet-34 preentrenada subió a 0,6787; un DeepLabV3+ sobre EfficientNet-B3 preentrenado llegó a 0,7073; y el ensemble final de siete redes con compuerta de clasificador alcanzó 0,7605 sobre 2.279 imágenes de validación reservadas.

La innovación principal no está en la arquitectura sino en el post-procesado orientado a la métrica de la competición, que pondera 0,70 × Dice de primer plano, 0,20 × puntuación de falsos positivos y 0,10 × precisión en imágenes vacías. Para maximizar ese 30 % ligado a no predecir nada cuando no hay defecto, el sistema incorpora una compuerta de clasificador a nivel de imagen, umbrales de píxel ajustados por tipo y áreas mínimas de máscara. El test-time augmentation con cuatro vistas (original y tres volteos) promedia 28 mapas de probabilidad por imagen. No se detalla en la información disponible el volumen de tokens, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de aumento más allá del volteo.

## Capacidades

- Segmentación semántica multi-etiqueta: genera una máscara de 128 × 800 píxeles por cada uno de los cuatro tipos de defecto (a, b, c, d), pudiendo devolver máscaras vacías.
- Clasificación de presencia a nivel de imagen: el clasificador EfficientNet-B3 estima la probabilidad de que cada tipo de defecto esté presente, usada como compuerta.
- Detección de imágenes limpias: el diseño de umbrales y áreas mínimas está orientado a no emitir falsos positivos en imágenes sin defecto.
- Procesamiento de imágenes en escala de grises de banda de acero con resolución fija de 128 × 800.
- Test-time augmentation integrado: inferencia sobre cuatro vistas volteadas con promediado de probabilidades.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de segmentación.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Inspección visual de banda de acero en línea de producción: el modelo segmenta defectos superficiales en imágenes de 128 × 800 píxeles y permite localizar su extensión espacial, lo que facilita el marcado de zonas afectadas para revisión manual.
- Estudio y reproducción de pipelines de segmentación industrial: el repositorio incluye el código de inferencia (`app/` y `src/`), lo que permite reproducir el ensemble, el test-time augmentation y el post-procesado con umbrales ajustados.
- Prototipado de sistemas de control de calidad con métricas de competición: sirve como referencia para implementar la lógica de compuerta de clasificador y áreas mínimas que prioriza la ausencia de falsos positivos en imágenes limpias.
- Docencia e investigación en segmentación semántica: el ensemble de DeepLabV3+ y U-Net con distintos backbones es un ejemplo didáctico de combinación de arquitecturas y de ajuste de post-procesado a una métrica compuesta.
- Benchmark de comparación de arquitecturas: la model card documenta la progresión de puntuaciones desde una U-Net desde cero hasta el ensemble final, útil para evaluar el impacto de backbones preentrenados y del ensemble.
- Filtrado previo en cadenas de inspección: la compuerta de clasificador puede usarse como primer filtro para descartar imágenes limpias antes de un análisis más costoso, reduciendo carga computacional en el resto del pipeline.
- Análisis de defectos raros: aunque con menor fiabilidad, permite estudiar el comportamiento del modelo en los tipos a y b, que alcanzan F1 a nivel de imagen de 0,62 y 0,58 respectivamente, frente a 0,85 y 0,86 de los tipos c y d.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la métrica compuesta de la competición (0,70 × Dice de primer plano + 0,20 × puntuación de falsos positivos + 0,10 × precisión en imágenes vacías), evaluada sobre 2.279 imágenes de validación reservadas.

| Modelo | Puntuación de validación |
|---|---|
| U-Net desde cero | 0,5817 |
| U-Net sobre ResNet-34 preentrenada | 0,6787 |
| DeepLabV3+ sobre EfficientNet-B3 preentrenado | 0,7073 |
| Ensemble final de siete redes con compuerta de clasificador | 0,7605 |

| Medida adicional | Valor |
|---|---|
| Validación con ajuste en una mitad y evaluación en la otra | 0,7547 |
| Leaderboard público | 0,70908 |
| F1 a nivel de imagen, tipo a | 0,62 |
| F1 a nivel de imagen, tipo b | 0,58 |
| F1 a nivel de imagen, tipo c | 0,85 |
| F1 a nivel de imagen, tipo d | 0,86 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de segmentación visual.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,7 GB de pesos, pero el ensemble de siete redes más el clasificador y el test-time augmentation con cuatro vistas multiplican el coste de activaciones y memoria durante la inferencia.
- GPU recomendadas: no se especifican en la información disponible. Por el tamaño de los backbones (EfficientNet-B3 y SE-ResNeXt50) y el ensemble de siete redes, se requiere una GPU con memoria suficiente para cargar simultáneamente todos los miembros; una GPU de datacenter (A100, H100) o una consumer de gama alta (RTX 4090) serían opciones razonables, aunque no hay confirmación del autor.
- Compatibilidad con GPU consumer: no confirmada. El tamaño de los pesos (0,7 GB) sugiere que cabría en GPUs consumer con suficiente VRAM, pero el pico de memoria durante la inferencia del ensemble no está documentado.
- Opciones de despliegue: el modelo se carga mediante PyTorch y el código del repositorio (`app.pipeline.load_system`, `predict`, `prepare`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de segmentación de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SurfaceGuard AI v16 | Ensemble de segmentación (DeepLabV3+ y U-Net) | no disponible | 128 × 800 píxeles en grises | 0,7605 en validación propia | no disponible | Hugging Face, 44 descargas |
| U-Net sobre ResNet-34 (misma model card) | Segmentación | no disponible | 128 × 800 píxeles | 0,6787 en la misma validación | no disponible | Referencia interna del autor |
| DeepLabV3+ sobre EfficientNet-B3 (misma model card) | Segmentación | no disponible | 128 × 800 píxeles | 0,7073 en la misma validación | no disponible | Referencia interna del autor |

No se dispone de datos de modelos externos comparables en la información proporcionada; las alternativas mostradas son las etapas intermedias documentadas por el propio autor bajo la misma métrica y conjunto de validación.

## Limitaciones y advertencias

- Alcance restringido: el modelo solo ha visto las imágenes de la competición. En otras cámaras, aceros, tamaños o condiciones de iluminación, su salida muestra qué hace el modelo, no su precisión real.
- No es un sistema de inspección validado para producción: la model card lo describe explícitamente como modelo de demostración y estudio.
- Debilidad en defectos pequeños y raros: los tipos a y b alcanzan F1 a nivel de imagen de 0,62 y 0,58, frente a 0,85 y 0,86 de c y d. La mayoría de errores son defectos no detectados, no confusiones entre tipos.
- Dependencia de umbrales sintonizados: los umbrales de píxel, áreas mínimas y compuertas del clasificador están ajustados sobre el conjunto de validación; la puntuación cae de 0,7605 a 0,7547 cuando se ajustan en una mitad y se evalúan en la otra.
- Brecha entre validación y leaderboard: 0,7605 en validación frente a 0,70908 en el leaderboard público, lo que indica cierta sobreoptimización al conjunto de validación.
- Licencia no disponible: no se especifican términos de uso comercial, lo que impide asumir permiso para explotación comercial sin consultar al autor.
- Idiomas no aplicables: el modelo no procesa texto; cualquier expectativa de capacidades lingüísticas es incorrecta.
- Riesgo de alucinación en sentido visual: puede generar máscaras espurias en imágenes fuera de distribución, aunque la compuerta de clasificador y las áreas mínimas mitigan parcialmente este efecto.
- Dependencia del código del repositorio: los pesos requieren el código de `app/` y `src/` para construir las redes; no son cargables de forma autónoma sin esas definiciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/boredcat15/surfaceguard-v16
- Demo en vivo (Hugging Face Spaces): https://huggingface.co/spaces/boredcat15/surfaceguard-ai
- Competición de Kaggle: *SurfaceGuard AI: Industrial Surface Anomaly Segmentation* (referenciada en la model card; no se proporciona URL directa en la información disponible)
