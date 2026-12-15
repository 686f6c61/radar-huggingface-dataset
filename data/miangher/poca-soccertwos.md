# miangher/poca-SoccerTwos

## Resumen

`miangher/poca-SoccerTwos` es un modelo de aprendizaje por refuerzo entrenado con el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) sobre el entorno `ML-Agents-SoccerTwos`, un simulador de fútbol 2 contra 2 de Unity ML-Agents. Lo publica el usuario `miangher` como práctica de la unidad 7 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluación automatizados localmente y pesos entrenados desde cero.

El artefacto es un archivo ONNX exportado con Unity ML-Agents 1.1.0 y evaluado con ONNX Runtime, orientado a ejecutar políticas de agente dentro del simulador oficial. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que produce acciones a partir de observaciones del entorno. Su relevancia es exclusivamente educativa y de demostración de un flujo completo de entrenamiento con autojuego, exportación a ONNX y evaluación reproducible.

El resultado declarado tras 361.722 pasos de entrenamiento es una recompensa media de -0.1465 (desviación estándar poblacional 0.5314) en 30 episodios, lo que equivale a -0.6779 puntos al restar la desviación. La práctica no fijaba un umbral mínimo de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de agente para ML-Agents entrenada con MA-POCA (multiagente, autojuego); topología de red no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado con Unity ML-Agents 1.1.0) |

## Arquitectura y entrenamiento

El modelo se entrenó con MA-POCA, un algoritmo de aprendizaje por refuerzo multiagente con asignación póstuma de crédito, pensado para entornos cooperativos donde varios agentes comparten recompensa. En este caso se empleó autojuego: la política se enfrenta a sí misma en el escenario SoccerTwos de Unity ML-Agents, con dos agentes por equipo. El entrenamiento partió de pesos inicializados desde cero y se ejecutó durante 361.722 pasos.

La evaluación se realizó con el archivo ONNX sobre ONNX Runtime, usando acciones estocásticas en el simulador oficial del curso. La métrica registrada es la recompensa colectiva del equipo 0, con una observación por partido frente a la misma política. El repositorio incluye un archivo `eval.json` con los retornos individuales de los 30 episodios y la suma SHA-256 de los pesos. No se documenta el número de tokens ni composición de dataset porque no aplica: el entrenamiento es por interacción con el simulador, no supervisado sobre texto.

## Capacidades

- Control de agentes en el entorno `ML-Agents-SoccerTwos` (fútbol 2 contra 2) a partir de observaciones del simulador.
- Política multiagente entrenada con autojuego mediante MA-POCA.
- Exportación a ONNX para inferencia con ONNX Runtime.
- Ejecución con acciones estocásticas en el simulador oficial.
- Evaluación reproducible con retornos por episodio y verificación de integridad de pesos (SHA-256).
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni agentes basados en lenguaje.

## Casos de uso

- Práctica educativa del curso de RL de Hugging Face: sirve como referencia completa de la unidad 7, cubriendo entrenamiento, exportación a ONNX y evaluación con métricas registradas.
- Reproducción de experimentos de autojuego: el `eval.json` con retornos individuales y el hash de pesos permite replicar la evaluación y comparar ejecuciones con otras semillas.
- Integración en pipelines de Unity ML-Agents: el archivo ONNX se carga con ONNX Runtime dentro del simulador oficial para ejecutar la política entrenada.
- Línea base para comparar algoritmos multiagente: al estar entrenado con MA-POCA y documentar pasos y recompensa, sirve como punto de partida frente a otros algoritmos o configuraciones en SoccerTwos.
- Docencia de aprendizaje por refuerzo multiagente: ilustra conceptos de crédito compartido, autojuego y evaluación estocástica en un entorno cooperativo-competitivo sencillo.
- Validación de flujos de exportación ONNX: útil para comprobar que un checkpoint de ML-Agents se exporta y ejecuta correctamente con ONNX Runtime antes de llevarlo a otros entornos.
- Demostración de automatización de entrenamiento: el autor documenta que el entrenamiento y la evaluación se automatizaron localmente con asistencia de OpenAI Codex, lo que sirve de ejemplo de flujo reproducible.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-SoccerTwos | Mean reward | -0.1465 +/- 0.5314 |

Contexto de la medición: 30 episodios tras 361.722 pasos de entrenamiento; recompensa colectiva del equipo 0, una observación por partido frente a la misma política; acciones estocásticas. Al restar la desviación estándar poblacional se obtienen -0.6779 puntos. El autor indica que los resultados corresponden a esa ejecución concreta y pueden variar con otras semillas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y no se documenta el número de parámetros de la política.
- GPU recomendadas: no disponible; al ser una política pequeña de ML-Agents ejecutada con ONNX Runtime, es previsible que funcione en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible (sin datos de tamaño de red).
- Opciones de despliegue: ONNX Runtime dentro del simulador oficial de Unity ML-Agents 1.1.0; no se documentan otros runners.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, el propio autor cita el curso de RL de Hugging Face y el entorno `ML-Agents-SoccerTwos`, pero no se aportan otros modelos entrenados en ese escenario con los que comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/poca-SoccerTwos | no disponible | no aplica | Mean reward -0.1465 +/- 0.5314 (30 episodios) | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política entrenada por autojuego en un simulador concreto, su comportamiento está sobreajustado a las dinámicas de `ML-Agents-SoccerTwos`.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero la política puede producir acciones poco fiables fuera de la distribución de observaciones del simulador.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- El rendimiento declarado es negativo en media (-0.1465) y con alta varianza (desviación 0.5314); no debe interpretarse como una política competitiva, sino como el resultado de una práctica educativa sin objetivo mínimo de rendimiento.
- Los resultados son de una única ejecución y pueden variar con otras semillas, según el propio autor.
- No se incluyen los recursos del entorno; el modelo solo funciona con el simulador SoccerTwos de ML-Agents.
- El model-index marca los resultados como no verificados (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/miangher/poca-SoccerTwos
- Curso de aprendizaje por refuerzo de Hugging Face (unidad 7): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
