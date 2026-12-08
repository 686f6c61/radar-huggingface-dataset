# milab-robot/act-alm1-r13-s300k-eb32

## Resumen

`act-alm1-r13-s300k-eb32` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking with Transformers), publicado por el usuario milab-robot en Hugging Face. No se trata de un modelo de lenguaje generativo, sino de un modelo de control visuomotor que mapea observaciones (habitualmente imágenes de cámara y estado del robot) a secuencias de acciones motoras. El repositorio ocupa 2,3 GB y contiene pesos derivados de un entrenamiento de 300.000 pasos sobre el dataset `milab-robot/alm1-1204-1207lab-trim-fixed-r13`.

La relevancia de este checkpoint es acotada: se publica como artefacto de investigación reproducible, con métricas de error de seguimiento (MAE 0,0102 y RMSE 0,0254) y una configuración de entrenamiento documentada (2 GPU, batch efectivo 32, learning rate 1e-5, weight decay 1e-4, semilla 1000, checkpoint en el paso 290.000). No hay indicios de que sea un modelo de propósito general ni de que esté pensado para uso fuera del entorno robótico para el que fue entrenado.

La información pública es muy limitada: no se declara licencia, idiomas, pipeline ni arquitectura detallada más allá de la política ACT. Cualquier evaluación de idoneidad para producción debe partir de la premisa de que se trata de un artefacto experimental sin garantías de soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política visuomotora |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repo de 2,3 GB; presumiblemente safetensors o PyTorch, sin confirmar) |

## Arquitectura y entrenamiento

La política es ACT, un transformer diseñado para imitación robótica que predice fragmentos de acciones (action chunks) en lugar de acciones individuales, lo que reduce el error acumulado y suaviza el control. El entrenamiento se realizó sobre el dataset `milab-robot/alm1-1204-1207lab-trim-fixed-r13` durante 300.000 pasos, con 2 GPU, batch de 16 por GPU (batch efectivo 32), learning rate 1e-5, weight decay 1e-4 y semilla 1000. El checkpoint publicado corresponde al paso 290.000.

La model card indica que la configuración completa de entrenamiento y de política reside en los ficheros `train_config.json` y `config.json` de cada rama del modelo. No se especifican el número de tokens, la composición del dataset, el número de episodios de demostración ni si hubo etapas de refinamiento posteriores. Tampoco se documentan innovaciones técnicas adicionales más allá del propio esquema de action chunking inherente a ACT.

## Capacidades

- Control visuomotor: genera secuencias de acciones a partir de observaciones del entorno robótico.
- Imitación de demostraciones: aprende políticas a partir de episodios teleoperados del dataset de entrenamiento.
- Predicción por chunks: emite bloques de acciones, lo que mejora la estabilidad frente a la predicción paso a paso.
- Evaluación cuantitativa: incluye métricas de error de seguimiento (MAE y RMSE) sobre el conjunto evaluado.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos especiales (thinking, visión general, audio) más allá del uso previsto en robótica.

## Casos de uso

- Investigación en imitación robótica: servir como punto de partida reproducible para comparar variantes de ACT sobre el mismo dataset, gracias a la configuración de entrenamiento documentada.
- Manipulación de laboratorio: desplegar la política en el robot para el que se recogieron las demostraciones y evaluar el error de seguimiento en tareas de pick-and-place.
- Reproducción de experimentos: reentrenar desde cero con la misma semilla y batch efectivo para validar la curva de aprendizaje reportada.
- Ajuste fino sobre nuevos datasets: usar el checkpoint del paso 290.000 como inicialización para dominios similares y reducir el coste de entrenamiento.
- Análisis de estabilidad de políticas: comparar MAE y RMSE frente a otras variantes de ACT para estudiar el efecto del número de pasos y del batch efectivo.
- Docencia y formación: ilustrar el flujo completo de entrenamiento y evaluación de una política visuomotora en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE | 0,0102 |
| RMSE | 0,0254 |
| Episodios evaluados | 2 |
| Checkpoint | paso 290.000 |
| Pasos de entrenamiento | 300.000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. La evaluación se limita a las métricas de error de seguimiento reportadas por el autor sobre 2 episodios, una muestra muy reducida que limita la significación estadística.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo (2,3 GB) sugiere que la inferencia cabe en GPU de consumo, pero no se confirma.
- GPU recomendadas: el entrenamiento usó 2 GPU (modelo no especificado); para inferencia se desconoce el mínimo.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint, sin confirmación oficial.
- Opciones de despliegue: no documentadas; al ser una política ACT, requeriría el stack de entrenamiento original (probablemente PyTorch con lerobot u otro framework de imitación).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-alm1-r13-s300k-eb32 | no disponible | no disponible | MAE 0,0102 / RMSE 0,0254 | no disponible | Hugging Face |
| Otras variantes ACT | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset concreto de laboratorio, la política heredará los sesgos de esas demostraciones.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede generar acciones fuera de distribución ante observaciones no vistas.
- Limitaciones de contexto o idioma: no aplica; es un modelo de control, no de lenguaje.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Evaluación muy limitada: solo 2 episodios evaluados, insuficiente para estimar robustez.
- Reproducibilidad: se documenta la semilla y la configuración, pero no el dataset completo ni el código de evaluación.
- Uso en producción: no recomendado sin validación adicional en el robot objetivo y sin una licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/milab-robot/act-alm1-r13-s300k-eb32
- Dataset: https://huggingface.co/datasets/milab-robot/alm1-1204-1207lab-trim-fixed-r13
- Paper de ACT: no disponible en la información proporcionada
- Repositorio de código: no disponible
- Demo: no disponible
