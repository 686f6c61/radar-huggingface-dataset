# khalilLTRS/vjepa21-vitl16-retina-eyepacs-train

## Resumen

V-JEPA 2.1 ViT-L/16 retina es un checkpoint de investigación derivado del codificador EMA `vjepa2_1_vitl_dist_vitG_384` publicado por Meta (facebookresearch/vjepa2, licencia MIT) y reentrenado por el usuario khalilLTRS sobre imágenes de fondo de ojo. El entrenamiento es auto-supervisado, en modalidad exclusivamente de imagen, sobre las 35.126 imágenes del split de entrenamiento de EyePACS a resolución de 256 píxeles durante 50 épocas. El predictor es nuevo respecto al modelo original.

El modelo pertenece a la familia V-JEPA (Video Joint Embedding Predictive Architecture) de Meta, una arquitectura que aprende representaciones prediciendo en el espacio latente en lugar de reconstruir píxeles. En esta variante se aplica a imagen estática de retina, un dominio médico donde los modelos de visión auto-supervisados permiten obtener representaciones útiles sin depender de anotaciones manuales, escasas y costosas en oftalmología.

Es relevante porque demuestra la transferencia de un codificador de vídeo de propósito general a un dominio clínico específico mediante ajuste continuado auto-supervisado, y porque publica los pesos en el formato del repositorio upstream, lo que facilita su reutilización como extractor de características para tareas de retinopatía diabética y otras patologías del fondo de ojo. No obstante, se trata de checkpoints de investigación, no validados para uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | V-JEPA 2.1 (transformer ViT-L/16, codificador-predictor con objetivo de predicción en espacio latente) |
| Parametros totales | no disponible (ViT-L/16, orden de magnitud ~300 M en el codificador; no confirmado en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada 256 px en este checkpoint) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades de texto) |
| Licencia | other (checkpoint derivado; el modelo base es MIT, las imágenes EyePACS tienen sus propios términos de uso) |
| Formato de pesos | `.pt` (PyTorch), ficheros `eNNN.pt` con `ema_encoder`, `encoder` y `predictor` en el layout upstream |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura V-JEPA 2.1 de Meta: un codificador ViT-L/16 que procesa parches de imagen y un predictor que opera sobre representaciones latentes, entrenados con un objetivo de predicción en el espacio de embeddings en lugar de reconstrucción de píxeles. El punto de partida es el codificador EMA `vjepa2_1_vitl_dist_vitG_384` del repositorio facebookresearch/vjepa2, destilado originalmente desde un ViT-G de mayor tamaño.

El reentrenamiento se realizó únicamente con modalidad de imagen sobre 35.126 imágenes de fondo de ojo del split de entrenamiento de EyePACS, a 256 píxeles y durante 50 épocas. El predictor se inicializó de nuevo (no se hereda del modelo base). No se especifica en la información disponible el número total de tokens procesados, la composición exacta del dataset más allá de EyePACS, ni si se aplicaron técnicas adicionales como aumento de datos específico o regularización. Tampoco se detalla la función de pérdida exacta ni hiperparámetros de entrenamiento.

## Capacidades

- Extracción de representaciones visuales auto-supervisadas de imágenes de fondo de ojo (fundus).
- Aprendizaje de características latentes sin necesidad de etiquetas, útil como preentrenamiento para clasificación, segmentación o detección de patologías retinianas.
- Transferencia desde un codificador de vídeo de propósito general (V-JEPA 2.1) a un dominio médico específico.
- El checkpoint incluye codificador EMA, codificador y predictor, lo que permite tanto evaluación con EMA como uso del codificador estándar.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión generalista, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de visión.
- No se documentan capacidades de clasificación directa ni cabezas de tarea específicas; el uso previsto es como backbone o extractor de features.

## Casos de uso

- Preentrenamiento para clasificación de retinopatía diabética: usar el codificador como extractor de características congelado o con fine-tuning ligero sobre EyePACS u otros datasets etiquetados, aprovechando que ya ha visto 35.126 imágenes de fondo de ojo.
- Detección de patologías retinianas (glaucoma, degeneración macular, edema macular): congelar el encoder y entrenar una cabeza lineal o un clasificador poco profundo sobre embeddings latentes.
- Segmentación de estructuras anatómicas (vasos, disco óptico, mácula): emplear los mapas de características del ViT-L/16 como entrada a decodificadores de segmentación.
- Búsqueda y recuperación de imágenes médicas: generar embeddings de fondo de ojo para indexar y recuperar casos similares en un sistema de apoyo al diagnóstico.
- Investigación en representaciones auto-supervisadas en dominio médico: comparar el efecto del ajuste continuado desde un modelo de vídeo frente a entrenamiento desde cero en datasets de retina.
- Control de calidad y detección de artefactos en imágenes de cribado: usar las representaciones para identificar imágenes mal capturadas o fuera de distribución antes de pasarlas a un modelo diagnóstico.
- Aprendizaje auto-supervisado con datos no etiquetados: el propio checkpoint sirve como inicialización para seguir entrenando con grandes volúmenes de fondo de ojo sin anotaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Un ViT-L/16 en precisión completa requiere del orden de varios GB de VRAM; el repositorio ocupa 2,6 GB, lo que sugiere checkpoints en fp32 o mixto.
- GPU recomendadas: no especificadas en la información. Por el tamaño del ViT-L/16, una GPU con al menos 16-24 GB (RTX 4090, A100, H100) es un punto de partida razonable para inferencia en fp32; no confirmado por el autor.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con precisión reducida, aunque no se documenta.
- Opciones de despliegue: no se documentan. Al ser pesos PyTorch en formato `.pt` con el layout de facebookresearch/vjepa2, el despliegue requeriría el código de ese repositorio; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA 2.1 ViT-L/16 retina (este) | ViT-L/16 (~300 M, no confirmado) | Imagen 256 px | Fondo de ojo (EyePACS) | other | Hugging Face, 0 descargas |
| vjepa2_1_vitl_dist_vitG_384 (base) | ViT-L/16 destilado de ViT-G | Imagen/vídeo 384 px | Propósito general | MIT | facebookresearch/vjepa2 |
| Otros backbones de retina auto-supervisados | no disponible | no disponible | Retina | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no es para uso clínico. No debe emplearse en decisiones diagnósticas sin validación externa y regulatoria.
- Licencia `other`: el modelo base es MIT, pero las imágenes EyePACS tienen sus propios términos de uso, lo que puede condicionar el uso comercial del checkpoint derivado. Es necesario revisar ambas licencias antes de cualquier despliegue en producción.
- Entrenado solo con el split de entrenamiento de EyePACS a 256 px; puede no generalizar a otras poblaciones, cámaras, resoluciones o protocolos de captura.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de representaciones ni de rendimiento en tareas downstream.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no soporta tool calling ni agentes.
- Riesgo de sesgo demográfico y de adquisición heredado de EyePACS (distribución de pacientes, etnias y equipos de captura del dataset original).
- El predictor es nuevo y no se documenta su calidad ni su uso previsto más allá de la estructura del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad.
- No se documentan procesos de cuantización ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khalilLTRS/vjepa21-vitl16-retina-eyepacs-train
- Repositorio base V-JEPA 2 (Meta): https://github.com/facebookresearch/vjepa2
- Dataset EyePACS: no disponible enlace directo en la información proporcionada
