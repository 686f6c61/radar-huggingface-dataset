# CypherChen/robotwin-act-place-object-basket-curriculum-v2

## Resumen

Este repositorio contiene un checkpoint de política de imitación basada en ACT (Action Chunking with Transformers) entrenado para la tarea de manipulación robótica `PlaceObjectBasket` dentro del entorno de simulación RoboTwin. El modelo no es un modelo de lenguaje: es una política visomotora que mapea observaciones (imágenes de cámara y estado del robot) a secuencias de acciones de control del efector final. Lo publica el usuario CypherChen y procede de un entrenamiento realizado en el entorno de laboratorio `lab-5070ti`, con un currículo de dificultad en cuatro niveles (L0 a L3).

La relevancia de este artefacto es acotada: se trata de un experimento de investigación sobre aprendizaje por imitación con currículo, no de un modelo de propósito general. El autor reporta tasas de éxito de 24 % en L0, 19 % en L1, 21 % en L2 y 7 % en L3 sobre 100 rollouts por nivel, lo que indica un rendimiento bajo y un deterioro notable al aumentar la dificultad del currículo. El repositorio ocupa 0,7 GB, coherente con un checkpoint ACT con pesos y posibles artefactos de normalización.

La model card es extremadamente escueta y no documenta arquitectura, hiperparámetros, composición del dataset ni procedimiento de evaluación más allá de la tabla de tasas de éxito. Cualquier uso fuera del entorno RoboTwin requeriría reconstruir esa información a partir del código de entrenamiento, que no se incluye aquí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), según el nombre del checkpoint; detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica; política visomotora) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 0,7 GB; probablemente safetensors o PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

El nombre del repositorio indica que se emplea ACT, un método de imitación que predice chunks de acciones (secuencias de varios pasos) en lugar de acciones individuales, con un transformer que atiende conjuntamente a observaciones visuales y estado propioceptivo. El checkpoint corresponde a la variante entrenada sobre el dataset `PlaceObjectBasket_curriculum_v2`, con un esquema de currículo en cuatro niveles (L0 a L3) cuya definición concreta (probablemente variaciones de posición inicial, distractores o precisión requerida) no se documenta en la model card.

No se especifican el número de demostraciones, el número de tokens o pasos de entrenamiento, la composición del dataset, ni si hubo aumento de datos o ajuste fino adicional. Tampoco se detalla la configuración del transformer (capas, dimensión, cabezas) ni la resolución de las cámaras de entrada. La evaluación se realizó con 100 rollouts por nivel, lo que da una estimación de la tasa de éxito con un error estándar aproximado de entre 2 y 4 puntos porcentuales según el nivel, suficiente para concluir que el rendimiento es bajo en todos los casos y especialmente en L3.

## Capacidades

- Ejecución de la tarea de manipulación `PlaceObjectBasket` en el simulador RoboTwin: colocar un objeto en una cesta a partir de observaciones visuales y de estado.
- Predicción de chunks de acciones para control del efector final, lo que reduce la frecuencia de inferencia respecto a políticas paso a paso.
- Generalización limitada entre niveles de currículo: el modelo mantiene cierto rendimiento en L0–L2 y cae drásticamente en L3.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras modalidades más allá de la observación visual de la simulación.

## Casos de uso

- Reproducción de experimentos de imitación en RoboTwin: sirve como punto de partida para comparar variantes de ACT o de currículo sobre la misma tarea, dado que el autor publica las tasas de éxito por nivel.
- Línea base para evaluación de currículos: permite contrastar si un nuevo esquema de entrenamiento mejora los 24 %/19 %/21 %/7 % reportados en L0–L3.
- Estudio de degradación por dificultad: el salto de L2 (21 %) a L3 (7 %) es un caso concreto para analizar por qué el currículo no transfiere a la condición más difícil.
- Depuración de pipelines de simulación: el checkpoint puede usarse para verificar que el entorno RoboTwin, las cámaras y las convenciones de acciones están correctamente configurados antes de entrenar políticas nuevas.
- Docencia e investigación en robótica de manipulación: ejemplo real de un entrenamiento ACT con resultados modestos, útil para discutir expectativas y métricas de evaluación con 100 rollouts.
- Reentrenamiento con ajuste fino: al ser un checkpoint de 0,7 GB, puede recargarse en una GPU de consumo para continuar el entrenamiento sobre el mismo dataset o uno ampliado, siempre que se reconstruya la configuración original.
- No se recomienda su uso en robótica real ni en producción: las tasas de éxito son demasiado bajas y no hay documentación de transferencia sim-to-real.

## Benchmarks y rendimiento

Los únicos datos publicados son las tasas de éxito del autor sobre 100 rollouts por nivel en el simulador RoboTwin:

| Nivel de currículo | Tasa de éxito | Rollouts |
|---|---|---|
| L0 | 24 % | 100 |
| L1 | 19 % | 100 |
| L2 | 21 % | 100 |
| L3 | 7 % | 100 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otras políticas sobre la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un checkpoint ACT de este tipo suele caber holgadamente en 8–16 GB, pero el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible. El nombre del laboratorio de origen (`lab-5070ti`) sugiere que el entrenamiento se realizó en una RTX 5070 Ti, lo que indica que el modelo cabe en GPU de consumo.
- Cabe en GPU de consumo: probablemente sí, dado el origen del entrenamiento, aunque sin confirmación documental.
- Opciones de despliegue: no se documentan. Requiere el entorno RoboTwin y el código de inferencia de ACT; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de ACT para `PlaceObjectBasket` ni resultados de políticas alternativas (por ejemplo, Diffusion Policy o VLA) sobre la misma tarea, por lo que no es posible establecer una comparación rigurosa.

## Limitaciones y advertencias

- Rendimiento bajo: la mejor tasa de éxito reportada es del 24 % (L0), insuficiente para cualquier aplicación práctica.
- Caída severa en L3 (7 %): el currículo no parece producir una política robusta en la condición más difícil.
- Documentación mínima: no hay arquitectura detallada, hiperparámetros, composición del dataset ni instrucciones de uso; la model card remite a un directorio local (`robotwin_sync`) no incluido en el repositorio.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Dependencia del simulador: el modelo está entrenado para RoboTwin y no hay evidencia de transferencia a un robot real.
- Riesgo de sobreajuste al entorno: sin datos de variabilidad de escenas, no se puede descartar que la política explote sesgos de la simulación.
- Idiomas y sesgos: no aplica en el sentido habitual, pero al ser una política visomotora puede heredar sesgos de las demostraciones (posiciones, iluminación, objetos) no documentados.
- Repositorio sin descargas ni likes: no hay señal de validación por parte de la comunidad; los resultados deben tratarse como preliminares.

## Enlaces

- Hugging Face: https://huggingface.co/CypherChen/robotwin-act-place-object-basket-curriculum-v2
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.
