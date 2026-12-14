# gatheluck/raev2-k7-cambridge-landmarks-probes

## Resumen
`gatheluck/raev2-k7-cambridge-landmarks-probes` es un conjunto de sondas (probes) de evaluación construido sobre el modelo de visión `facebook/dinov3-vitl16-pretrain-lvd1689m`, el ViT-L/16 de DINOv3 preentrenado con el dataset LVD-1689M. Lo publica el usuario gatheluck dentro de una familia de artefactos etiquetada como `vision-model-baselines` y orientada al benchmark Cambridge Landmarks, un conjunto clásico de localización visual de cámara (camera pose regression) en entornos urbanos.

No se trata de un modelo generativo ni de un modelo de lenguaje: es un artefacto de evaluación (probes) que acompaña a un backbone visual congelado o parcialmente ajustado, pensado para medir la calidad de las representaciones de DINOv3 en tareas de localización y reconocimiento de puntos de referencia. El repositorio tiene 0 GB de tamaño declarado y 0 descargas en el momento de la consulta, lo que sugiere un artefacto auxiliar de investigación más que un modelo listo para producción.

La relevancia es acotada pero concreta: permite reproducir líneas base de localización visual con un backbone DINOv3 de escala L, útil para investigadores que comparan cabezas de regresión de pose, estrategias de congelación del backbone o aumentos de datos sobre Cambridge Landmarks. El acceso está restringido (gated) y la licencia es la de DINOv3 (`dinov3`, marcada como `other`), con condiciones que hay que aceptar en Hugging Face antes de descargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Probablemente ViT-L/16 (DINOv3) como backbone con sondas/cabezas de evaluación; arquitectura exacta de las probes no disponible |
| Parametros totales | No disponible (el backbone DINOv3 ViT-L/16 ronda los 300 M, pero el dato no se confirma en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; no hay ventana de tokens de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo visual, sin capacidades lingüísticas declaradas) |
| Licencia | DINOv3 (`license: other`, con acceso gated) |
| Formato de pesos | No disponible (tamaño de repo declarado: 0.0 GB) |

## Arquitectura y entrenamiento
La información disponible indica que el modelo base es `facebook/dinov3-vitl16-pretrain-lvd1689m`, es decir, un Vision Transformer con parches de 16x16 y escala L (ViT-L/16) preentrenado por Meta con el corpus de imágenes LVD-1689M mediante el objetivo de auto-supervisión de DINOv3. Sobre ese backbone, el repositorio publica "probes": cabezas o adaptadores ligeros entrenados para una tarea concreta, en este caso el benchmark Cambridge Landmarks, que evalúa la estimación de pose de cámara (posición y orientación) a partir de una imagen.

No se dispone de detalles sobre el número de tokens de entrenamiento de las probes, la composición exacta del dataset, el uso de RLHF/DPO (no aplicable a un modelo visual de este tipo) ni innovaciones técnicas específicas más allá del propio preentrenamiento DINOv3. Tampoco se confirma si el backbone se congela durante el entrenamiento de las probes o se ajusta parcialmente; el tag `base_model:finetune` sugiere algún grado de ajuste, pero el alcance no está documentado en la información proporcionada.

## Capacidades
- Extracción de características visuales densas mediante el backbone DINOv3 ViT-L/16.
- Evaluación de localización visual de cámara sobre el benchmark Cambridge Landmarks (regresión de pose).
- Servir como línea base reproducible (`vision-model-baselines`) para comparar variantes de probes y estrategias de ajuste.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, thinking mode, visión generativa ni audio.
- No se declara soporte de function calling ni de razonamiento multi-paso.

## Casos de uso
- Reproducción de líneas base en Cambridge Landmarks: cargar el backbone DINOv3 ViT-L/16 y las probes publicadas para obtener métricas de referencia de error de pose (posición y rotación) y comparar contra nuevas propuestas.
- Investigación en localización visual: usar las probes como punto de partida para estudiar el efecto de congelar o ajustar el backbone en la precisión de regresión de pose.
- Evaluación de representaciones auto-supervisadas: medir cuánta información geométrica capturan las features de DINOv3 sin entrenamiento específico de la tarea, comparando con otros backbones.
- Desarrollo de sistemas de realidad aumentada: las probes sirven para validar si un pipeline de estimación de pose basado en DINOv3 es suficientemente preciso antes de integrarlo en un prototipo de AR.
- Navegación de robots en exteriores: usar el artefacto para evaluar la viabilidad de la localización basada en imagen en entornos urbanos conocidos, como paso previo a un despliegue embarcado.
- Docencia y experimentación: material de partida para prácticas sobre transferencia de representaciones visuales y evaluación de modelos de visión en tareas de regresión geométrica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible con precisión; un ViT-L/16 en fp16 suele requerir del orden de 1-2 GB para el backbone, pero el dato no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del backbone, una GPU con al menos 8-16 GB sería razonable, pero no está documentado.
- ¿Cabe en GPU de consumo? Probablemente sí para el backbone ViT-L/16, pero no se confirma para el conjunto completo de probes ni para el pipeline de evaluación.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo visual, el despliegue típico sería PyTorch/TorchScript/ONNX, sin confirmar).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatheluck/raev2-k7-cambridge-landmarks-probes | No disponible (backbone ViT-L/16) | No aplica | Localización visual (Cambridge Landmarks) | DINOv3 (gated) | Hugging Face, acceso restringido |
| facebook/dinov3-vitl16-pretrain-lvd1689m | ~300 M (ViT-L/16, no confirmado) | No aplica | Backbone visual auto-supervisado | DINOv3 | Hugging Face |
| Otras probes de Cambridge Landmarks sobre backbones ViT | No disponible | No aplica | Localización visual | Variable | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias
- Artefacto de investigación: no es un modelo generativo ni un producto listo para producción; su valor está en la evaluación reproducible.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar, lo que puede bloquear pipelines automatizados.
- Licencia DINOv3 (`other`): conviene revisar los términos concretos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Sesgos: no documentados, pero al evaluarse sobre Cambridge Landmarks (entorno urbano concreto) los resultados pueden no generalizar a otras ciudades, condiciones de iluminación o dominios.
- Riesgo de sobreajuste al benchmark: las probes están entrenadas para Cambridge Landmarks, por lo que su rendimiento fuera de ese conjunto no está garantizado.
- Sin datos de benchmarks, cuantización ni hardware: no se puede estimar con rigor el coste de despliegue ni la latencia.
- Repositorio con 0 GB declarados y 0 descargas: posible artefacto incompleto o en fase inicial; verificar el contenido real antes de integrarlo.
- No hay soporte lingüístico ni de texto: no debe usarse para tareas de NLP.

## Enlaces
- Hugging Face: https://huggingface.co/gatheluck/raev2-k7-cambridge-landmarks-probes
- Modelo base: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
