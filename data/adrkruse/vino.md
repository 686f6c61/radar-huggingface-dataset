# adrkruse/VINO

## Resumen

VINO es un backbone preentrenado para comprensión de escenas 3D a partir de nubes de puntos, desarrollado por Adrian Kruse (usuario `adrkruse` en Hugging Face). Se publica como pesos del codificador Volt-B sin cabezas de tarea, es decir, como extractor de representaciones que debe combinarse con cabezas específicas para cada aplicación (segmentación, detección, clasificación de escena, etc.). El modelo se entrena con aprendizaje autosupervisado, lo que permite aprovechar grandes volúmenes de nubes de puntos sin anotaciones manuales.

La relevancia del lanzamiento está en que ofrece checkpoints separados por dominio (interior e exterior) y por etapa de entrenamiento (etapa 1 y etapa 2), lo que facilita el ajuste fino según el tipo de escena. El repositorio ocupa 1,4 GB y contiene cuatro ficheros de pesos en formato PyTorch (`.pth`): `vino_indoor_stage1.pth`, `vino_indoor_stage2.pth`, `vino_outdoor_stage1.pth` y `vino_outdoor_stage2.pth`.

La información pública disponible es limitada: la model card no detalla el número de parámetros, la longitud de contexto (concepto poco aplicable a nubes de puntos), los idiomas ni resultados de benchmarks. La licencia es restrictiva: los checkpoints de exterior están sujetos al acuerdo no comercial del Waymo Open Dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Volt-B para nubes de puntos (backbone sin cabezas de tarea) |
| Parametros totales | no disponible |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (modelo sobre nubes de puntos, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | `vino-checkpoint-licenses` (checkpoints de exterior bajo Waymo Dataset License Agreement for Non-Commercial Use) |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

VINO emplea un codificador Volt-B adaptado a nubes de puntos, dentro del paradigma de aprendizaje autosupervisado para comprensión de escenas 3D. El entrenamiento se organiza en dos etapas por dominio: una primera etapa (stage 1) y una segunda etapa (stage 2), con checkpoints independientes para escenas de interior y de exterior. La model card no especifica el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO, algo esperable dado que no es un modelo generativo de lenguaje.

Los checkpoints de exterior se entrenaron con el Waymo Open Dataset, lo que explica las restricciones de licencia. No se detalla en la información disponible qué innovaciones técnicas concretas (atención lineal, decodificación especulativa u otras) incorpora el backbone más allá de la etiqueta Volt-B.

## Capacidades

- Extracción de representaciones de nubes de puntos 3D para tareas posteriores de comprensión de escena.
- Base para ajuste fino en segmentación semántica o de instancias en escenas 3D.
- Base para detección de objetos 3D en entornos de interior y exterior.
- Clasificación de escenas 3D a partir de representaciones aprendidas de forma autosupervisada.
- Checkpoints especializados por dominio (indoor y outdoor) para adaptar el backbone al tipo de entorno.
- Dos etapas de entrenamiento que permiten elegir el nivel de preentrenamiento según el presupuesto de ajuste fino.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplicable.
- Capacidades multilingües: no aplicable.
- Capacidades especiales (modo thinking, visión 2D, audio): no disponibles.

## Casos de uso

- Segmentación semántica de interiores: usar `vino_indoor_stage2.pth` como codificador congelado y entrenar una cabeza de segmentación sobre datasets de escenas interiores (ScanNet, S3DIS), aprovechando las representaciones autosupervisadas para reducir la necesidad de anotaciones.
- Detección de objetos 3D en exteriores: partir de `vino_outdoor_stage2.pth` y añadir una cabeza de detección para vehículos y peatones en datos tipo Waymo o KITTI, teniendo en cuenta la restricción no comercial.
- Clasificación de escenas para robótica móvil: emplear el backbone para clasificar el entorno (oficina, almacén, calle) y ajustar la política de navegación del robot según el resultado.
- Preanotación de datasets 3D: generar propuestas de segmentación con un modelo ajustado sobre VINO para acelerar el etiquetado humano de nuevas nubes de puntos.
- Búsqueda y recuperación de escenas 3D: extraer embeddings con el backbone y construir un índice vectorial para recuperar escenas similares en un catálogo (por ejemplo, gemelos digitales de edificios).
- Investigación en aprendizaje autosupervisado 3D: comparar las etapas 1 y 2 y los dominios interior/exterior como línea base en experimentos de representación de nubes de puntos.
- Análisis de nubes de puntos industriales: usar el backbone para detectar anomalías o desviaciones en escaneos de plantas o infraestructuras, ajustando una cabeza binaria sobre las representaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio (1,4 GB para cuatro checkpoints) sugiere que cada checkpoint individual es manejable en GPUs de consumo, pero el consumo real de memoria depende del número de puntos de entrada por muestra.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño de los pesos, es plausible su uso en GPUs de consumo tipo RTX 3090 o RTX 4090, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los ficheros, pero no confirmado.
- Opciones de despliegue: el formato `.pth` implica uso con PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VINO | Backbone de nubes de puntos (Volt-B) | no disponible | no aplicable | Restrictiva (Waymo no comercial en exterior) | Hugging Face, pesos `.pth` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros backbones de nubes de puntos (por ejemplo, PointNet++, Point Transformer o modelos autosupervisados tipo PointContrast), ya que la model card no publica parámetros ni resultados.

## Limitaciones y advertencias

- Licencia restrictiva: los checkpoints de exterior están sujetos al Waymo Dataset License Agreement for Non-Commercial Use, lo que prohíbe el uso comercial, el ajuste fino con fines comerciales y la redistribución fuera de los términos del acuerdo.
- Los checkpoints de interior están sujetos a los términos de sus datasets de entrenamiento, que la model card no detalla; es necesario revisar `LICENSE.md` antes de cualquier uso.
- No incluye cabezas de tarea: requiere trabajo adicional de ajuste fino para cualquier aplicación práctica.
- No se publican parámetros, benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su calidad frente a alternativas.
- Riesgo de sesgo de dominio: el backbone de exterior se entrenó con Waymo, por lo que puede generalizar mal a otras ciudades, sensores o condiciones meteorológicas.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- No se especifican requisitos de memoria ni latencia, lo que complica la planificación de despliegues en producción.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy baja y poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/adrkruse/VINO
- Paper: https://arxiv.org/abs/2611.07176
- Página del proyecto: https://adriankruse.github.io/VINO/
- Código: https://github.com/AdrianKruse/VINO
- Términos del Waymo Open Dataset: https://waymo.com/open/terms/
- Licencia del modelo: https://huggingface.co/adrkruse/VINO/blob/main/LICENSE.md
