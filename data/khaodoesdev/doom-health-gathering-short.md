# KhaoDoesDev/doom-health-gathering-short

## Resumen

`KhaoDoesDev/doom-health-gathering-short` es un agente de aprendizaje por refuerzo entrenado con Sample Factory sobre el entorno ViZDoom `doom_health_gathering_supreme`. Lo publica el usuario KhaoDoesDev en Hugging Face como un repositorio de 0,6 GB con librería `custom`, orientado a la pipeline `reinforcement-learning`. No es un modelo de lenguaje: es una política neuronal que controla al jugador en un escenario de Doom en primera persona.

El agente se entrenó con el algoritmo APPO (Asynchronous Proximal Policy Optimization) durante 4 millones de pasos de entorno y se evaluó de forma determinista en 50 episodios, obteniendo una recompensa media verdadera de 10,30 con una desviación estándar de 0,93. El autor declara el objetivo de superar el umbral de recompensa media menos desviación estándar de 5, y el resultado reportado (9,37) lo cumple.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente que resuelve una tarea de supervivencia y recolección de recursos en ViZDoom, útil para comparar configuraciones de Sample Factory, estudiar el escalado de pasos de entrenamiento o servir de política base en experimentos de RL sobre entornos Doom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (algoritmo APPO de Sample Factory); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones del entorno, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible; repositorio de 0,6 GB con librería `custom` |

## Arquitectura y entrenamiento

El agente se entrenó con Sample Factory, un framework de aprendizaje por refuerzo distribuido de alto rendimiento, usando el algoritmo APPO. El entrenamiento cubrió 4 millones de pasos de entorno sobre `doom_health_gathering_supreme`, un escenario de ViZDoom en el que el agente debe recoger objetos de salud mientras sobrevive. La evaluación se realizó de forma determinista sobre 50 episodios, midiendo la recompensa verdadera del entorno (no una recompensa conformada).

La model card no detalla la arquitectura concreta de la red (capas, canales, tamaño de la representación), ni la composición de los datos de entrenamiento más allá del propio entorno, ni si se aplicaron técnicas adicionales como normalización de recompensas o currículos. El repositorio incluye trazas de TensorBoard (`tensorboard` entre las etiquetas), lo que sugiere que el autor registró curvas de entrenamiento, pero no se han publicado los detalles en la información disponible.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones del juego.
- Política entrenada para maximizar la recompensa verdadera del entorno (recolección de salud y supervivencia).
- Evaluación determinista reproducible en 50 episodios según el autor.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no soporta tool calling, ni agentes multi-paso, ni capacidades multilingües.
- No dispone de modo de pensamiento, visión general fuera del entorno de juego, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de experimentos de RL: sirve como política de referencia entrenada con APPO en Sample Factory para comparar curvas de aprendizaje y configuraciones de hiperparámetros en `doom_health_gathering_supreme`.
- Línea base en investigación sobre ViZDoom: permite medir la brecha entre un agente entrenado 4 millones de pasos y nuevas propuestas (por ejemplo, PPO, IMPALA o métodos con memoria recurrente) sobre el mismo entorno.
- Estudio de la varianza de evaluación: el autor reporta recompensa media 10,30 ± 0,93 en 50 episodios, lo que permite analizar la estabilidad de la política bajo evaluación determinista.
- Docencia y demostraciones de RL: el agente puede cargarse en un entorno ViZDoom para ilustrar cómo una política neuronal resuelve una tarea de recolección de recursos en un juego 3D.
- Generación de datos de comportamiento: las trayectorias de la política pueden usarse para imitación, análisis de estados visitados o entrenamiento de modelos auxiliares de predicción.
- Integración en pipelines de evaluación automática: al estar empaquetado como repositorio de Hugging Face con librería `custom`, puede descargarse y evaluarse de forma programática en scripts de benchmark de RL.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset / entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | doom_health_gathering_supreme | mean_reward | 10.30 +/- 0.93 |
| Reinforcement Learning | doom_health_gathering_supreme | mean_reward - std (derivado) | 9.37 (objetivo: 5) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,6 GB, pero no se especifica el tamaño de la política ni el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se indica si la política cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: no disponible; el paquete usa librería `custom` y está asociado a Sample Factory y ViZDoom, pero no se documentan comandos de carga ni formatos de exportación (por ejemplo, ONNX o TorchScript).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KhaoDoesDev/doom-health-gathering-short | Agente RL (APPO, Sample Factory) | doom_health_gathering_supreme | 10.30 ± 0.93 (50 episodios) | no disponible | Hugging Face, 69 descargas |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un agente de RL sobre un entorno concreto, su comportamiento está limitado a la dinámica de `doom_health_gathering_supreme`.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo relevante es que la política falle fuera de la distribución de estados vista durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el agente no procesa lenguaje ni tiene ventana de contexto textual.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no puede asumirse permiso de uso comercial sin consultar al autor.
- Caveats para producción: los resultados de benchmark están declarados por el autor y marcados como no verificados (`verified: false`); la evaluación se realizó en 50 episodios deterministas, una muestra pequeña; no se documentan la arquitectura de la red, los hiperparámetros ni el procedimiento de carga, lo que dificulta la reproducción independiente.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/doom-health-gathering-short
- Sample Factory (framework de entrenamiento): no disponible en la información proporcionada
- ViZDoom (entorno): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
