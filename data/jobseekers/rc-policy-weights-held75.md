# JobSeekers/rc-policy-weights-held75

## Resumen

`rc-policy-weights-held75` es un modelo de percepción para robótica publicado por el usuario JobSeekers en Hugging Face. A pesar del nombre del repositorio (que sugiere pesos de política), la model card describe un estimador de pose de tipo "fixture" basado en una red ResNet-18 con un FPN y una cabeza de detección de keypoints con DSNT (soft-argmax). El modelo localiza 10 puntos clave en la parte superior de una pieza de fijación (tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque) a partir de la imagen de muñeca en el paso 0 de una tarea de manipulación.

El modelo está pensado para un pipeline de robótica concreto: a partir de los keypoints detectados, se retroproyectan sobre el plano superior de 115 mm y se ajusta una pose rígida 2D (posición y orientación). El repositorio es muy pequeño (0,2 GB) y el recuento de parámetros reportado por safetensors es de 49, un dato que no es coherente con una ResNet-18 y que probablemente refleja un error de metadatos o un artefacto del proceso de subida.

Es relevante para desarrolladores e investigadores en robótica que necesiten un componente de percepción ligero y reproducible para estimación de pose de objetos con geometría conocida, con métricas de validación explícitas y una licencia permisiva (CC BY 4.0). No es un modelo de lenguaje ni un modelo generativo: es un modelo de visión específico de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors; no coherente con ResNet-18, dato no fiable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional ResNet-18 inicializada con pesos de ImageNet de torchvision (BSD-3-Clause), aumentada con un FPN y una cabeza de detección de keypoints que emplea DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax para producir coordenadas subpíxel de 10 puntos clave. La entrada es una imagen de muñeca de 480x270 píxeles. El modelo reporta el epoch 28 como punto de checkpoint.

Los datos de entrenamiento fueron generados por el motor `rc_engine` (pack de concursante a4979fcf) con `record_gt` de la versión B35, cubriendo 31 tareas públicas más tareas extra, por 4 salas, con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. No se especifica el número de tokens ni la composición detallada del dataset más allá de esta descripción de renderizado sintético. No se menciona RLHF, DPO ni técnicas de alineación, lo cual es esperable en un modelo de percepción.

## Capacidades

- Detección de 10 keypoints en la cara superior de una pieza de fijación: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Retroproyección de keypoints sobre el plano superior de 115 mm y ajuste de pose rígida 2D (posición xy y ángulo yaw).
- Funcionamiento sobre imágenes de muñeca de 480x270 en el paso 0 de una tarea de manipulación.
- Integración con el pipeline `policy/perception/learned_fixture.py` mediante la clase `LearnedFixtureEstimator`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Estimación de pose de piezas en células de montaje: el modelo detecta los keypoints de la pieza y permite calcular su posición y orientación para que un brazo robótico la agarre con precisión; es adecuado por su error mediano de 0,19 mm en xy y 0,02° en yaw sobre el conjunto de validación.
- Alineación de precisión en tareas de inserción: con un error p95 de 0,57 mm en xy y 0,16° en yaw, sirve para operaciones que requieren tolerancias submilimétricas.
- Verificación de presencia y orientación de fixture: la tasa de detección reportada es del 100% (930 de 930) sobre semillas de entrenamiento reservadas, lo que lo hace útil como comprobación previa al movimiento.
- Automatización de células de fabricación con geometría conocida: al retroproyectar sobre un plano de altura fija (115 mm), se simplifica el cálculo de pose sin necesidad de reconstrucción 3D completa.
- Prototipado e investigación en percepción robótica: el repositorio ligero (0,2 GB) y la licencia CC BY 4.0 permiten reutilizarlo y adaptarlo en entornos académicos.
- Integración en pipelines de simulación a realidad: al haberse entrenado con renders que incluyen `real_cell`, puede emplearse como punto de partida para transferencia a célula real, aunque requerirá validación adicional.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los de validación sobre semillas de entrenamiento reservadas (n=930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Tasa de deteccion | 1,0 (930/930) |
| Error xy mediano | 0,1884 mm |
| Error xy p95 | 0,5697 mm |
| Error xy maximo | 0,8947 mm |
| Error yaw mediano | 0,0217° |
| Error yaw p95 | 0,1582° |
| Error yaw maximo | 0,2082° |
| Falsos positivos con alta confianza | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo cual es esperable al tratarse de un modelo de visión específico de dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para una ResNet-18 con FPN; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-held75 | 49 (dato no fiable) | no aplica | Keypoints y pose 2D de fixture | CC BY 4.0 | Hugging Face |
| Otros modelos de keypoint detection (p. ej. HRNet, HigherHRNet) | no disponible | no aplica | Keypoints generales | varía | Disponibles en repositorios públicos |
| Pose estimation específicos de robótica (p. ej. FoundationPose, DenseFusion) | no disponible | no aplica | Pose 6D de objetos | varía | Disponibles en repositorios públicos |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas en la información proporcionada. La comparativa se limita a categoría y licencia.

## Limitaciones y advertencias

- El recuento de parámetros reportado por safetensors (49) es incompatible con una ResNet-18; probablemente sea un error de metadatos y no debe usarse para estimar el tamaño real del modelo.
- El modelo está entrenado exclusivamente sobre renders sintéticos del motor `rc_engine`; el rendimiento en células reales no está cuantificado en la información disponible, pese a incluir `real_cell` en el entrenamiento.
- La validación se realizó sobre semillas de entrenamiento reservadas, no sobre un conjunto de test independiente de dominio, lo que puede sobreestimar el rendimiento.
- La tarea es muy específica: 10 keypoints de una pieza concreta sobre un plano de 115 mm; no generaliza a otras geometrías sin reentrenamiento.
- No se documentan sesgos conocidos ni riesgo de alucinación en el sentido de modelos generativos, pero sí existe riesgo de detecciones erróneas con alta confianza en condiciones de iluminación u oclusión no representadas en el renderizado.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario conservar la atribución a "SimReady Hardware" de projectsim y a los pesos de ImageNet de torchvision (BSD-3-Clause).
- No se especifican limitaciones de idioma ni de contexto porque no aplican.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-held75
- Dataset de atribución "SimReady Hardware" de projectsim: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos de ImageNet de torchvision (BSD-3-Clause): no se proporciona enlace directo en la información disponible.
