# Ivandragon03/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Ivandragon03/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno ViZDoom `health_gathering_supreme`. El objetivo es que el agente sobreviva en un laberinto con suelo ácido recogiendo botiquines (medikits) para mantener su salud. El entrenamiento se realizó con Sample Factory durante aproximadamente 7,1 millones de fotogramas y se ejecutó en CPU.

Es el ejercicio de la unidad 8 del Deep RL Course de Hugging Face. Se trata de un artefacto de tipo política entrenada para el pipeline `reinforcement-learning`, no de un modelo de lenguaje: no genera ni comprende texto, y su única función es seleccionar acciones (desplazamiento y disparo) a partir de observaciones de píxeles del juego. Su interés para la comunidad es didáctico: sirve como referencia reproducible de entrenamiento asíncrono con Sample Factory y como punto de partida para experimentar con ViZDoom.

La licencia no está declarada en el repositorio y los idiomas no son aplicables. El tamaño del repositorio es de aproximadamente 0,1 GB, lo que corresponde a los pesos del agente y a los ficheros de resultados y código adjuntos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (agente de RL entrenado con APPO en Sample Factory; tipo de red no especificado en la ficha) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; agente de control) |
| Tipos de cuantización | No aplica / no disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de Sample Factory; ficheros no detallados en la ficha) |

## Arquitectura y entrenamiento

El agente se cosntruye conforme al pipeline de Sample Factory (librería `sample-factory`), que implementa entrenamiento asíncrono de refuerzo profundo para entornos como ViZDoom. El algoritmo declarado es APPO, la variante asíncrona de Proximal Policy Optimization (PPO) que combina política de actor-crítico con ejecución paralela de rollouts. El entorno es `health_gathering_supreme` de ViZDoom, un laberinto con suelo ácido en el que el agente debe recolectar botiquines para mantener la salud; la recompensa de entrenamiento incluye bonificaciones adicionales distintas del puntaje real del juego.

El entrenamiento se llevó a cabo durante unos 7,1 millones de fotogramas y en CPU. La evaluación reportada en la model card se realizó sobre 30 partidas, calculando el puntaje verdadero del juego (sin los premios extra usados en entrenamiento) y seleccionando siempre la acción más probable de la política. La model card indica que el código plano está en `doom.py` y que los puntajes por partida están en `results.json`. No se proporcionan detalles sobre la arquitectura de red, el tamaño de la política, las características de observación (píxeles, resolución, número de entradas) ni hiperparámetros concretos.

## Capacidades

- Política de control para el entorno `doom_health_gathering_supreme` de ViZDoom: selección de acciones a partir de observaciones del juego.
- Evitación/recolección: aprende a navegar por un laberinto con suelo dañino y localizar botiquines.
- Evaluación determinista (acción más probable) reportada sobre 30 partidas.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas ni visión general.
- No tiene soporte de tool calling, function calling, agentes de software ni modos de razonamiento.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No hay modo «thinking» ni capacidades de audio o visión general; la entrada es la observación del entorno ViZDoom.

## Casos de uso

- Reproducción del ejercicio de la unidad 8 del Deep RL Course: validar el pipeline de Sample Factory y comprobar que el agente alcanza la recompensa media reportada (~10,71) en `health_gathering_supreme`.
- Punto de partida para experimentación en RL: iniciar nuevas variantes (cambio de arquitectura, hiperparámetros o recompensas) a partir de los ficheros `doom.py` y de los pesos del repositorio.
- Análisis de robustez de políticas de RL: evaluar el rendimiento con la acción más probable frente a muestreo estocástico y estudiar la varianza (desviación de ±4,13 en 30 partidas).
- Docencia y demostración: mostrar, en un aula o taller, un agente entrenado en CPU con APPO y cómo enmarcar la evaluación con la recompensa real del juego.
- Investigación sobre recompensas y alineación de objetivos: comparar el comportamiento cuando se premia con recompensas extra (entrenamiento) frente a la puntuación verdadera del juego (evaluación).
- Integración en pipelines de RL: utilitas el agente como referencia de driving de un entorno ViZDoom dentro de frameworks de sindemia de entrenamiento, verificación de compatibilidad de Sample Factory y monitorización de recompensas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el sitio):

| Modelo / Algoritmo | Entorno | Métrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | `doom_health_gathering_supreme` | mean_reward | 10.71 ± 4.13 | No |
| APPO | `doom_health_gathering_supreme` | Peor partida (30 partidas) | 3.52 | No |
| APPO | `doom_health_gathering_supreme` | Mejor partida (30 partidas) | 21.01 | No |

La evaluación se realizó sobre 30 partidas, con el puntaje real del juego y elegindo siempre la acción más probable.

## Requisitos de hardware

- Entrenamiento: la model card indica que se entrenó en CPU durante ~7,1 millones de fotogramas; no se detalla el hardware concreto.
- Inferencia: al ser una política de ViZDoom de tamaño no disponible y entrenada en CPU, el agente es ligero; no se dispone de cifras de VRAM.
- GPU recomendadas: no disponible (no se especifican GPU; el entrenamiento reportado fue en CPU).
- Cabida en GPU de consumo: no disponible explícitamente; por las características de Sample Factory en ViZDoom, cabe razonablemente en hardware de consumo, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: Sample Factory (`sample-factory`) y el entorno ViZDoom; no se indican exportaciones a ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un agente de RL).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre otros agentes comparables en la información proporcionada; se indica «no disponible».

| Modelo | Parámetros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ivandragon03/rl_course_vizdoom_health_gathering_supreme` | No disponible | No disponible | APPO, mean_reward 10.71 ± 4.13 | No disponible | Hugging Face (repo 0,1 GB) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos y generalización: la política está entrenada solo para `doom_health_gathering_supreme`; no se espera que funcione en otros mapas o entornos ViZDoom.
- Riesgo de sobreajuste al entorno: no hay datos sobre generalización ni robustez ante variaciones de escenario.
- Rendimiento modesto y alta varianza: 10,71 ± 4,13 en 30 partidas, con rango entre 3,52 y 21,01; los resultados no están verificados y son autoinformados.
- Entrenamiento en CPU: no se especifica el hardware; la reproducibilidad del entrenamiento no está garantizada.
- Licencia no declarada: no se especifica licencia en el repositorio; antes de cualquier uso comercial o derivado habría que contactar con el autor y aclarar los términos (los del repositorio y de la propia Hugging Face para el curso, así como la licencia de ViZDoom y Sample Factory cuentan aparte).
- Idiomas: no aplicable; no es un modelo de lenguaje.
- Contexto idiomático/o de la ficha: la model card está redactada en italiano y no incluye detalles de arquitectura ni de datos de entrenamiento más allá de los indicados.
- Caveat para producción: es un artefacto didáctico de un curso de RL, no un sistema listo para producción; requiere el entorno ViZDoom y la librería Sample Factory compatibles.
- Sin verificación externa: la métrica `mean_reward` está marcada como `verified: false` en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/Ivandragon03/rl_course_vizdoom_health_gathering_supreme
- Sample Factory: https://www.samplefactory.dev/
- Deep RL Course (Hugging Face): https://huggingface.co/learn/deep-rl-course
- Ficheros adjuntos en el repositorio (según la model card): `doom.py` (código) y `results.json` (puntajes de las partidas)
