# gatheluck/raev2-k7-animalclue-egg-probes

## Resumen

`raev2-k7-animalclue-egg-probes` es un conjunto de clasificadores lineales ("probes") entrenados sobre las representaciones internas del modelo de visión `facebook/dinov3-vitl16-pretrain-lvd1689m` (DINOv3 ViT-L/16, preentrenado con LVD-1689M). Lo publica el usuario `gatheluck` bajo el paraguas del proyecto "vision-model-baselines" y del dataset AnimalClue, y su propósito es servir como línea base de evaluación para tareas de clasificación de imágenes dentro de ese benchmark.

No se trata de un modelo generativo ni de un transformer entrenado de extremo a extremo, sino de sondas de diagnóstico: cabezas de clasificación que se ajustan sobre features congeladas del backbone DINOv3 para medir qué información semántica contiene cada capa. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con pesos de sondas lineales de dimensión reducida, no con un modelo completo.

La relevancia es acotada y metodológica: estos probes permiten comparar la calidad de representaciones de distintos backbones de visión sin reentrenar arquitecturas completas, algo útil en investigación de visión por computador. El acceso está restringido (gated) y la licencia deriva de DINOv3, por lo que no es un artefacto listo para producción sino una herramienta de evaluación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de clasificación (probes) sobre backbone ViT-L/16 congelado (DINOv3) |
| Parametros totales | no disponible (el repositorio ocupa 0,0 GB; se trata de cabezas ligeras, no de un modelo completo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | dinov3 (licencia del modelo base DINOv3; acceso restringido en Hugging Face) |
| Formato de pesos | no disponible |
| Modelo base | facebook/dinov3-vitl16-pretrain-lvd1689m |
| Pipeline | image-classification |
| Dataset asociado | AnimalClue |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El componente subyacente es DINOv3 ViT-L/16, un Vision Transformer de tipo "large" con parches de 16x16 píxeles, preentrenado de forma autosupervisada sobre el corpus LVD-1689M (aproximadamente 1.689 millones de imágenes). DINOv3 emplea destilación autosupervisada con un profesor de mayor tamaño y técnicas de regularización de features (como Gram anchoring) para producir representaciones densas de alta calidad que generalizan bien en tareas downstream sin ajuste fino.

Sobre ese backbone congelado, este repositorio entrena sondas de clasificación (probes) para el benchmark AnimalClue, concretamente para la tarea identificada como "k7" y "egg". No se dispone de información sobre el número de épocas, la composición exacta del dataset de entrenamiento, la resolución de entrada ni si se aplicó algún tipo de aumento de datos; la model card no detalla hiperparámetros. La innovación metodológica es la evaluación lineal sobre features congeladas, que aísla la calidad de la representación del backbone del efecto del ajuste fino.

## Capacidades

- Clasificación de imágenes dentro del dominio AnimalClue (categoría "egg", variante k7), mediante una sonda lineal sobre features DINOv3.
- Extracción de representaciones visuales de alta calidad heredadas del backbone DINOv3 ViT-L/16, útil para tareas densas y de clasificación.
- Evaluación comparativa de backbones: al mantener el backbone congelado, permite medir de forma controlada la utilidad de las features por capa o por configuración.
- No soporta generación de texto, tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- No se documenta un modo "thinking" ni ninguna capacidad especial más allá de la clasificación.

## Casos de uso

- Línea base en investigación de representaciones visuales: usar el probe como referencia para comparar si un nuevo backbone o una nueva estrategia de preentrenamiento mejora la clasificación en AnimalClue manteniendo el mismo protocolo de evaluación lineal.
- Auditoría de capas de DINOv3: entrenar y comparar sondas sobre distintas capas del ViT-L/16 para identificar en qué profundidad se codifica mejor la categoría "egg" y guiar decisiones de extracción de features.
- Validación de pipelines de clasificación de imágenes en dominios biológicos o de biodiversidad, donde AnimalClue actúa como proxy de tareas de identificación fina.
- Reproducibilidad de experimentos: al ser un artefacto pequeño (0,0 GB) y con backbone congelado, facilita la replicación de resultados en entornos con recursos limitados.
- Docencia y formación: ejemplo práctico de evaluación lineal sobre modelos autosupervisados para explicar la diferencia entre preentrenamiento y sonda de clasificación.
- Selección de backbone para producción: si la sonda sobre DINOv3 ViT-L/16 supera a alternativas en la misma tarea, justifica el coste de desplegar ese backbone en un sistema de clasificación real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de sondas ocupa 0,0 GB; la inferencia de las cabezas es trivial y puede ejecutarse en CPU.
- El coste real proviene del backbone DINOv3 ViT-L/16, que debe cargarse para extraer features: se estima en el orden de varios cientos de millones de parámetros, por lo que se recomienda GPU con al menos 16-24 GB de VRAM para lotes moderados a resolución estándar (la cifra exacta no está disponible en la información proporcionada).
- GPU recomendadas: A100, H100 o RTX 4090 para extracción de features por lotes; una RTX 3090 o 4080 también sería suficiente para inferencia con lotes pequeños.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) para inferencia; el entrenamiento de las sondas lineales es ligero una vez precalculadas las features.
- Opciones de despliegue: PyTorch/TorchVision para cargar el backbone y las sondas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| raev2-k7-animalclue-egg-probes | Sondas lineales sobre DINOv3 ViT-L/16 | no disponible (repo 0,0 GB) | no aplica | dinov3 | Gated en Hugging Face |
| DINOv3 ViT-L/16 (base) | Vision Transformer autosupervisado | no disponible en la información | no aplica | dinov3 | Requiere acceso |
| Otros probes de vision-model-baselines | Sondas lineales sobre backbones | no disponible | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de evaluación, no un modelo listo para producción: las sondas solo clasifican dentro del dominio y las clases de AnimalClue para los que fueron entrenadas.
- Acceso restringido: requiere aceptar las condiciones en Hugging Face, lo que puede limitar su uso automatizado o en entornos corporativos.
- Licencia "dinov3": hereda las restricciones del modelo base DINOv3; conviene revisar los términos antes de cualquier uso comercial.
- Sin información sobre sesgos del dataset AnimalClue ni sobre la distribución de clases, por lo que el riesgo de sesgo de dominio es desconocido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas fuera de distribución.
- No hay datos publicados de benchmarks, hiperparámetros ni composición del entrenamiento, lo que dificulta la reproducibilidad completa.
- El rendimiento depende críticamente de la calidad de las features del backbone congelado; cambios en la versión de DINOv3 pueden invalidar las sondas.

## Enlaces

- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-animalclue-egg-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
