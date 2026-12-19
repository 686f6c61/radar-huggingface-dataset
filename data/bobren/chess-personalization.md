# bobren/chess-personalization

## Resumen

Chess Personalization 1.0.0 es un modelo de predicción de movimientos humanos de ajedrez desarrollado por el usuario bobren y publicado bajo licencia Apache 2.0. Su objetivo es predecir qué movimiento realizará un jugador humano en una posición dada, actualizar un perfil local tras observar una decisión y clasificar posiciones preanalizadas según el riesgo de error previsto. Se trata de un lanzamiento de investigación que incluye tres modelos "teacher", tres estudiantes portables, pesos base, código fuente, registros de evaluación y un SDK para CPU.

El modelo se distribuye en formatos ONNX y safetensors, con un tamaño de repositorio de 0,5 GB, y está entrenado sobre el conjunto de datos Lichess/standard-chess-games. La recomendación del autor es usar el estudiante FP32 con condicionamiento por rating y sin historial, con corrección de riesgo exacta y acotada; el codificador de historial y la corrección aprendida de riesgo son experimentales. El paquete no incluye motor de ajedrez, generador de tableros ni inferencia alojada: requiere una biblioteca de reglas externa para generar movimientos legales y puntuaciones del llamador para todas las alternativas legales.

La relevancia actual radica en su enfoque de modelado conductual aplicado al ajedrez: no busca jugar mejor que un motor, sino aproximar el comportamiento humano condicionado por el rating del jugador, con métricas de calibración (ECE, Brier) y evaluación en cohortes de jugadores no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor describe modelos "teacher" y estudiantes destilados, sin detallar la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona FP32 para el estudiante recomendado) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el sistema se compone de tres modelos "teacher" y tres estudiantes portables obtenidos por destilación. El entrenamiento utiliza el conjunto de datos Lichess/standard-chess-games. No se especifican en la model card el tipo de arquitectura (transformer, red neuronal feedforward, etc.), el número de parámetros ni el volumen de tokens o posiciones empleadas en el entrenamiento.

Sí se documenta el proceso de destilación: el estudiante destilado con condicionamiento por rating mejora un 1,47% (intervalo 1,33% a 1,62%) respecto a la supervisión directa, aunque mantiene un 12,75% más de macro NLL que el teacher conjunto. El estudiante con historial incorpora un codificador de historial experimental que aporta una mejora del 0,57% sobre su propia ruta sin historial en jugadores con al menos 50 decisiones previas, y un 0,84% sobre historiales barajados equivalentes. El autor señala que estos efectos de historial son experimentales y que el estudiante no alcanzó el umbral prespecificado del 1%.

## Capacidades

- Predicción de movimientos humanos de ajedrez condicionada por el rating del jugador.
- Actualización de un perfil local tras observar una decisión del jugador (interfaz `update`).
- Clasificación de posiciones preanalizadas por riesgo de error previsto (`rank_precomputed`), requiriendo puntuaciones del llamador para todas las alternativas legales.
- Exportación de interfaz versionada con funciones `initialize`, `predict`, `update`, `restore`, `replay` y `rank`.
- Ejecución offline en CPU mediante SDK en Python, con guías para TypeScript, Swift y Kotlin en la documentación móvil.
- Procesamiento por lotes (`predict_batch`).
- No incluye generación de texto, visión, audio, tool calling ni capacidades de agente.

## Casos de uso

- Análisis conductual de jugadores: el modelo permite estimar la distribución de movimientos probables de un jugador con un rating dado, útil para estudiar patrones de decisión en cohortes de ajedrecistas.
- Detección de errores probables en partidas: clasificando posiciones preanalizadas por riesgo de error, un analista puede priorizar qué jugadas revisar en un corpus de partidas.
- Investigación en modelado conductual: el paquete incluye registros de evaluación y benchmarks reproducibles, adecuado para experimentos académicos sobre predicción de decisiones humanas.
- Sistemas de entrenamiento personalizado (con cautela): el perfil local actualizable permitiría, en investigación, estudiar cómo evoluciona la predicción tras observar decisiones, aunque el autor advierte de que no se ha establecido beneficio de aprendizaje.
- Evaluación de calibración de modelos: las métricas ECE y Brier publicadas lo hacen útil como referencia para comparar métodos de predicción probabilística en dominios de decisión.
- Integración en pipelines de análisis offline: al ejecutarse en CPU sin dependencias de inferencia alojada, puede incorporarse a procesos batch de análisis de partidas en entornos desconectados.
- Aplicaciones móviles de análisis: la documentación para TypeScript, Swift y Kotlin facilita su integración en apps de análisis de ajedrez en dispositivo.

## Benchmarks y rendimiento

El autor publica un benchmark bloqueado de junio sobre una cohorte de 202.729 decisiones de 6.369 partidas y 2.456 jugadores focales. NLL en nats; menor es mejor.

| Forecast | Macro NLL | NLL | Top 1 | Top 3 | Top 5 | Brier | ECE |
|---|---:|---:|---:|---:|---:|---:|---:|
| Uniforme legal | 3,2366 | 3,2126 | 6,09% | 15,66% | 22,66% | 0,9344 | 0,0063 |
| Empírico | 3,0356 | 3,0260 | 13,80% | 26,49% | 34,05% | 0,8955 | 0,0189 |
| Teacher de rating preentrenado | 1,5365 | 1,4815 | 51,97% | 79,94% | 89,15% | 0,6166 | 0,0043 |
| Teacher conjunto | 1,5219 | 1,4679 | 52,36% | 80,24% | 89,34% | 0,6127 | 0,0040 |
| Estudiante directo | 1,7416 | 1,7042 | 46,61% | 74,44% | 84,83% | 0,6738 | 0,0055 |
| Destilado, solo rating | 1,7214 | 1,6832 | 46,80% | 75,05% | 85,41% | 0,6721 | 0,0081 |
| Destilado, con historial | 1,7160 | 1,6781 | 46,92% | 75,13% | 85,47% | 0,6707 | 0,0082 |

Datos adicionales publicados: el estudiante solo rating redujo el macro NLL un 43,29% frente a movimientos empíricos suavizados (intervalo bootstrap del 42,87% al 43,69%). En 41.283 decisiones completamente puntuadas de 1.970 jugadores obtuvo 1,7728 frente a 2,5681 de una línea base de motor condicionada por rating ajustada en validación, una mejora del 30,97%. En el subconjunto más estricto de 107.295 consultas con claves y continuaciones normalizadas no vistas, el par destilado alcanzó 1,7774 de macro NLL y 45,18% de top-1. El benchmark time-forward sobre 1.530.656 decisiones de 16.576 jugadores de entrenamiento reportó macro NLL de 1,4380 para el teacher conjunto, 1,6561 para el estudiante destilado con historial y 1,6642 para el estudiante solo rating.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,5 GB y la inferencia recomendada se ejecuta en CPU en FP32.
- GPU recomendadas: no disponibles; el autor enfatiza el despliegue en CPU y menciona que el teacher grande ofrece mayor precisión cuando la memoria y la latencia de CPU lo permiten.
- GPU de consumo: no se documenta soporte GPU específico; el paquete está orientado a CPU.
- Opciones de despliegue: SDK propio en Python (`chess_personalization`), exportación ONNX, guías para TypeScript, Swift y Kotlin; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El propio benchmark del autor compara contra líneas base internas (uniforme legal, empírico, línea base de motor condicionada por rating), no contra modelos externos de predicción de movimientos humanos.

## Limitaciones y advertencias

- El autor advierte explícitamente que estas son predicciones de movimientos humanos y que no se ha establecido ninguna estimación de fuerza, efecto de aprendizaje ni beneficio pedagógico.
- El codificador de historial y la corrección aprendida de riesgo son experimentales; el estudiante con historial no alcanzó el umbral prespecificado del 1% de mejora y sigue por detrás del teacher no personalizado.
- El paquete no incluye motor de ajedrez, generador de tableros ni generador de lenguaje; requiere una biblioteca de reglas externa para movimientos legales.
- La clasificación por riesgo requiere que el llamador proporcione puntuaciones para todas las alternativas legales.
- El autor recomienda evitar asistencia en partidas en vivo y decisiones sobre individuos.
- Licencia Apache 2.0: permite uso comercial con atribución, pero las advertencias éticas del autor sobre uso en vivo y perfilado de personas deben tenerse en cuenta.
- Solo soporta inglés como idioma declarado.
- No hay pipeline de inferencia alojada ni demo; el despliegue requiere instalación local verificada con SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/bobren/chess-personalization
- Guía de despliegue: model_cards/deployment.md (referenciada en la model card)
- Guía móvil: mobile/README.md (referenciada en la model card)
- Benchmarks: benchmarks/test-policy.json, benchmarks/returning-policy.json, benchmarks/policy.svg, benchmarks/history.svg (referenciados en la model card)
- Dataset: Lichess/standard-chess-games
