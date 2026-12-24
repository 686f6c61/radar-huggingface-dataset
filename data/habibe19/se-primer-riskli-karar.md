# habibe19/se-primer-riskli-karar

## Resumen

SE Primer: riskli karar tahmini (v2.0) es un modelo de clasificación tabular orientado a predecir la probabilidad de que un jugador elija la opción arriesgada en una escena de decisión del juego educativo SE Primer. Lo desarrolla el usuario habibe19 y se distribuye en formato ONNX para su ejecución en navegador mediante `onnxruntime-web`. El modelo resuelve un problema muy acotado de puntuación probabilística en tiempo real dentro del propio juego, no un problema general de clasificación.

Técnicamente es una regresión logística estándar con estandarización previa de las variables de entrada (semilla 42), entrenada sobre un conjunto de 6 características derivadas del comportamiento del jugador en decisiones anteriores. El conjunto de datos combina 15 sesiones reales y 1200 sesiones sintéticas generadas mediante el script `veri.py` incluido en el repositorio del juego. La salida es una probabilidad de dos clases, de la que se usa la segunda columna (probabilidad de elegir la opción arriesgada).

Es relevante únicamente como componente de un sistema educativo concreto: si la probabilidad supera 0,50 el juego plantea una pregunta de equilibrio entre las dos opciones, sin bloquear la decisión del jugador. No tiene aplicación fuera de ese contexto y sus propios autores advierten de un rendimiento pobre sobre jugadores reales no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística con estandarización previa de características (pipeline scikit-learn) |
| Parámetros totales | No disponible (el modelo tiene 6 coeficientes más intercepto y parámetros de estandarización; el tamaño exacto del grafo ONNX no se indica, el repositorio ocupa 0.0 GB) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular fija de 6 características, tensor `input` float32 `[n, 6]`) |
| Tipos de cuantización | No disponible (el artefacto es un modelo ONNX en coma flotante estándar; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | Turco (`tr`) para documentación y contexto de uso; la entrada es numérica |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnxruntime-web` para ejecución en navegador) |

## Arquitectura y entrenamiento

El modelo es una regresión logística sobre seis variables estandarizadas: `seviye` (nivel del jugador, 0-2), `karar_no` (número de decisión, 2 o 3), `onceki_karar_sn` (segundos empleados en la decisión anterior, 0-120), `onceki_okuma_sn` (segundos en la pantalla de explicación anterior, 0-120), `onceki_yardim` (número de ayudas pedidas en la decisión anterior, 0-5) y `onceki_riskli` (número de decisiones arriesgadas tomadas hasta el momento, 0-2). Los coeficientes estandarizados documentados por el autor son 0,15; -0,28; -0,43; -0,52; -0,07 y 0,45 respectivamente, con semilla de entrenamiento 42.

El conjunto de entrenamiento procede de 15 sesiones reales y 1200 sesiones sintéticas generadas proceduralmente con el script `veri.py`. Cada sesión contiene 3 decisiones y el modelo se entrena y evalúa con las decisiones 2 y 3 (n = 608 decisiones en el conjunto de test). La partición de test se hizo por sesión, no por persona. No se indica el uso de técnicas de regularización, calibración adicional, RLHF ni aumentación más allá de la generación sintética descrita; no hay innovaciones técnicas destacables (ni decodificación especulativa, ni atención lineal ni mecanismos equivalentes, dado que no es un modelo de secuencia).

## Capacidades

- Clasificación tabular binaria: estima la probabilidad de que el jugador elija la opción arriesgada a partir de 6 características numéricas.
- Inferencia en navegador mediante ONNX Runtime Web, sin servidor ni dependencias de GPU.
- Procesamiento por lotes: el tensor de entrada es `[n, 6]` y la salida `probabilities` es `[n, 2]`.
- Integración con lógica de juego: el juego compara la probabilidad con el umbral 0,50 para disparar una pregunta de equilibrio.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas avanzadas, visión, audio, tool calling ni capacidades de agente.
- Soporte multilingüe no aplica: la entrada es numérica y la salida son probabilidades; la documentación está en turco.

## Casos de uso

- Ajuste adaptativo de dificultad en SE Primer: el juego usa la probabilidad de elección arriesgada para decidir si intercala una pregunta de equilibrio antes de la decisión, manteniendo al jugador en un nivel de reto adecuado y sin bloquear la elección.
- Investigación educativa sobre toma de decisiones: permite analizar correlaciones entre tiempo de lectura, tiempo de decisión, uso de ayuda y elección de riesgo en sesiones registradas del juego.
- Instrumentación de prototipos de juego serio: el modelo puede sustituirse por otro publicado en el repositorio para comparar el comportamiento de distintos esquemas de intervención educativa con la misma interfaz ONNX.
- Ejemplo docente de despliegue de un clasificador tabular en el navegador: sirve como plantilla didáctica de un pipeline `scikit-learn` -> ONNX -> `onnxruntime-web` con un fichero pequeño y sin backend.
- Generación de sesiones sintéticas para pruebas del motor del juego: el script `veri.py` y los coeficientes publicados permiten crear datos controlados para probar la lógica de ramificación del juego.
- Análisis offline de partidas guardadas: procesar lotes de sesiones (`[n, 6]`) para marcar decisiones de alto riesgo en registros históricos antes de una revisión de diseño de niveles.

## Benchmarks y rendimiento

El autor publica métricas sobre el conjunto de test separado por sesión (n = 608 decisiones) y sobre una prueba con jugadores reales no vistos (n = 30).

| Métrica | Test sintético/real (n = 608) | Jugadores reales no vistos (n = 30) |
|---|---|---|
| ROC AUC | 0,76 | 0,52 |
| Exactitud (accuracy) | 0,71 | 0,50 |
| Línea base de clase mayoritaria | 0,56 | 0,57 |
| Sensibilidad (recall) | 0,65 | No disponible |
| Precisión | 0,67 | No disponible |

El umbral de aceptación declarado por el autor es AUC >= 0,70, que solo se alcanza en el conjunto de test principal. En la prueba con jugadores reales el modelo queda por debajo de la línea base, aunque el propio autor advierte que n = 30 es demasiado pequeña para generalizar. No se publican resultados comparativos con otros modelos ni en conjunto de referencia de benchmarks (MMLU, HumanEval, GSM8K, etc. no aplican al tipo de tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: ninguna. El modelo se ejecuta en CPU y en el navegador; el tamaño de los pesos (6 coeficientes más normalización) está en el orden de kilobytes, y el repositorio completo ocupa 0,0 GB.
- GPU recomendadas: no aplica; no necesita GPU. Cualquier equipo que ejecute un navegador compatible con `onnxruntime-web` es suficiente.
- ¿Cabe en GPU de consumo (RTX 4090, etc.)? Sí, con total holgura, pero sería un uso innecesario del dispositivo. Procede en Raspberry Pi, móviles y equipos sin acelerador.
- Opciones de despliegue: `onnxruntime-web` (escenario principal en tarjeta del navegador), `onnxruntime` de Python o C++ para lotes offline, y cualquier runtime compatible con ONNX (por ejemplo `onnxruntime-node` o TensorFlow.js con conversión). No hay versiones GGUF, ni integración con vLLM, TGI, llama.cpp ni Ollama, porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explícita; por la naturaleza del modelo (una multiplicación de matrices 6x1 y una logística), la latencia esperada es del orden de microsegundos a milisegundos en CPU en un navegador moderno, y el throughput queda limitado por el coste de serialización del tensor de entrada, no por el cómputo.

## Comparativa con modelos similares

No hay comparables publicados ni datos de referencia para una tarea tan específica como predecir la elección de riesgo en un único juego educativo. La tabla siguiente recoge la comparación disponible frente a enfoques alternativos genéricos que podrían resolver el mismo problema.

| Modelo / enfoque | Parámetros | Contexto | Métrica del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| habibe19/se-primer-riskli-karar | No disponible (regresión logística de 6 rasgos) | No aplica | AUC 0,76 (test, n=608); AUC 0,52 (reales, n=30) | MIT | ONNX en Hugging Face |
| Regresión logística genérica (scikit-learn, sin datos propios) | No disponible | No aplica | No disponible | No aplica (se entrena) | Requiere entrenamiento con datos del usuario |
| Modelo degradado de árboles (LightGBM / XGBoost) sobre las mismas 6 variables | No disponible | No aplica | No disponible | No disponible en este contexto | Requiere entrenamiento y sería incompatible con el requisito de ONNX para navegador sin conversión |
| Modelo de lenguaje tabular (no publicado para esta tarea) | No disponible | No aplica | No disponible | No disponible | No existe referencia pública |

Como el modelo es una regresión logística de 6 características y el autor no publica comparativas con alternativas, la única afirmación defendible es que su valor no está en el rendimiento predictivo absoluto sino en que cumple un contrato exacto de formato ONNX `[n, 6] -> [n, 2]` para el juego y se ejecuta en el navegador sin servidor.

## Limitaciones y advertencias

- Sesgo de datos: 1200 de 1215 sesiones del entrenamiento son sintéticas, generadas por `veri.py`, por lo que el modelo aprende la distribución del generador y no el comportamiento humano real. En los 30 casos reales no vistos el rendimiento cae por debajo de la línea base de la clase mayoritaria.
- Fuga potencial de información: 5 de las 15 sesiones reales pertenecen al desarrollador del juego, que conocía de antemano los resultados; esas sesiones pueden no representar a jugadores novatos.
- Partición por sesión, no por persona: si una misma persona jugó varias veces, algunas de sus partidas pueden estar en entrenamiento y otras en test, lo que puede inflar las métricas del test principal.
- Aprendizaje de atajos: el modelo no usa `oyun_no` (número de partida), de modo que no distingue a un jugador que ya sabe el resultado en una repetición y puede estar sesgando la predicción en esas partidas.
- Mala interpretación de patrones temporales: las variables de tiempo (`onceki_karar_sn`, `onceki_okuma_sn`) no distinguen entre un jugador que lee rápido o un jugador que se ha alejado de la pantalla, lo que introduce errores que el autor reconoce explícitamente.
- Validez restringida a un único escenario: los datos provienen de una sola historia del juego; no se demuestra que el modelo funcione en otras escenas ni en otras versiones del contenido educativo.
- Riesgo de alucinación: no aplica en el sentido de los modelos generativos, pero existe riesgo de falsos positivos y falsos negativos en la señal de "riesgo" que dispara la pregunta de equilibrio; la calibración no se ha publicado (no se reporta Brier score ni curvas de fiabilidad).
- Uso prohibido por el propio autor: no debe emplearse para evaluar a personas (calificaciones, selección, evaluación de aptitudes), ni como apoyo a la decisión en contextos de crisis o sistemas hospitalarios, ni para perfilar personas o reconocerlas entre sesiones.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, pero no hay garantía de idoneidad; al ser un proyecto de juego educativo, su aplicación en producción fuera del juego debería acompañarse de una evaluación propia con datos reales.
- Soporte lingüístico: la documentación y las etiquetas están en turco; la interfaz numérica es independiente del idioma pero la interpretación de las características exige conocer el juego.

## Enlaces

- Hugging Face: https://huggingface.co/habibe19/se-primer-riskli-karar
- Repositorio del juego y generador de datos: https://github.com/habibeahishali094-web/se-primer
- Script de generación sintética: `veri.py` dentro del repositorio anterior
- ONNX Runtime Web (runtime de inferencia): https://onnxruntime.ai/docs/tutorials/web/
- Ficha del autor en Hugging Face: https://huggingface.co/habibe19
