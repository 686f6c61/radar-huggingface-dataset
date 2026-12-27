# Daniele-04/Reinforce-Pixelcopter-PLE-v0

## Resumen
Reinforce-Pixelcopter-PLE-v0 es una política de aprendizaje por refuerzo desarrollada por Daniele-04 para el entorno Pixelcopter-PLE-v0 del videojuego Pixelcopter incluido en PyGame Learning Environment (PLE). El modelo resuelve el problema de control continuo de un helicóptero en un entorno 2D con obstáculos de separación aleatoria, combinando un algoritmo REINFORCE de Monte Carlo con un extractor de características híbrido basado en física y en imagen RGB.

La política emplea una red neuronal pequeña (dos capas ReLU de 64 y 128 unidades) que recibe nueve características calculadas por un planificador de corto alcance. Este planificador proyecta continuaciones candidatas a través de alturas discretizadas y estima holguras, transformada inversa y espacio libre a tres horizontes temporales (42 pasos con terreno visible y 16 pasos con una estimación conservadora de frenado). El modelo no clona ni avanza estados del simulador para estas proyecciones.

Es relevante como ejemplo de integración de representación basada en modelo (planificación de corto horizonte) con una política aprendida muy ligera, entrenada desde pesos aleatorios en tan solo 28 actualizaciones (168 episodios, 61.219 pasos de entrenamiento). Su comportamiento está fuertemente acoplado a las constantes del entorno fijado (pantalla de 48 × 48, velocidad de scroll, tamaños de sprites y dinámicas del PLE), por lo que no es transferible a otros entornos sin rediseñar el extractor de características.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (MLP) con dos capas ReLU de 64 y 128 unidades, sobre un extractor de características híbrido basado en física con memoria corta de imagen RGB; política de salida softmax sobre 2 logits de acción |
| Parametros totales | no disponible (red de 9 entradas → 64 → 128 → 2; el conteo exacto no está declarado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica como contexto de texto; memoria corta de un bloque previo y ventana de proyección de 58 pasos (42 visibles + 16 de estimación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de RL, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | State dictionary de PyTorch (librería `pytorch`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento
El agente combina un planificador determinista de corto alcance con una política neuronal aprendida. En cada paso, el agente observa la altura actual, la velocidad vertical, las distancias al terreno, el siguiente bloque y las paredes visibles; retiene brevemente el bloque anterior porque la observación numérica cambia antes de que el bloque salga completamente de la pantalla del helicóptero. Descarta imágenes obsoletas y reinicia su memoria entre episodios. Para cada una de las dos acciones posibles, el extractor proyecta continuaciones candidatas sobre un conjunto discretizado de alturas y conteos de empuje, y estima holgura en cuellos, transformada inversa y espacio medio disponible en tres horizontes: los primeros 42 pasos usan el terreno visible y los 16 restantes usan una estimación conservadora del espacio necesario para frenar. Estas nueve características alimentan una red compartida con dos capas ReLU (64 y 128 unidades) y una softmax sobre dos logits.

El entrenamiento parte de pesos aleatorios e implementa REINFORCE de Monte Carlo en PyTorch: se muestrean trayectorias completas de hasta 1.000 pasos, se calcula el retorno descontado con γ = 0,99 y se estandarizan los retornos dentro de un lote de seis trayectorias. Adam actualiza la red con temperatura 1, tasa de aprendizaje 0,003 y recorte de gradiente. Se realizaron 56 actualizaciones y los pesos seleccionados son los de la actualización 28, tras 168 episodios y 61.219 pasos. El entrenamiento repetido desde cero hasta esa actualización produjo un state dictionary idéntico en la configuración de CPU de referencia. No hubo trayectorias expertas, pesos externos ni recompensas extra. En evaluación, los pesos y la temperatura se fijaron antes de las pruebas; las acciones se muestrean con temperatura 0,01, lo que concentra la probabilidad cerca del logit más alto.

## Capacidades
- Control de políticas en el entorno Pixelcopter-PLE-v0: la política selecciona entre dos acciones discretas (empuje/no empuje) para mantener el helicóptero vivo y puntuar.
- Planificación de corto alcance basada en modelo: proyección de continuaciones candidatas sobre alturas discretizadas y conteos de empuje, sin clonar ni avanzar el simulador.
- Representación híbrida con memoria corta: combina la observación numérica del entorno con el frame RGB actual y un recuerdo temporal del bloque anterior.
- Inferencia sobre entornos Gym con la API antigua de cuatro valores (implementación PLE fijada por commit).
- No soporta tool calling, function calling, agentes multi-paso generales, capacidades multilingües ni razonamiento en texto: el modelo es específico de control en Pixelcopter.
- No dispone de modo "thinking", visión general ni audio; la componente visual se limita a la extracción de características sobre el frame de 48 × 48 del entorno.

## Casos de uso
- Investigación en aprendizaje por refuerzo: reproducir el experimento REINFORCE con representación basada en modelo y comparar con la política de siete entradas del laboratorio de la unidad 4 del curso deep-rl-class.
- Estudio de extracción de características basada en física: analizar cómo las holguras proyectadas a tres horizontes afectan el aprendizaje en entornos con obstáculos de espaciado aleatorio.
- Docencia en cursos de RL: usar la política como ejemplo didáctico de combinación de planificación determinista con política neuronal ligera y de cómo evitar el uso de información futura o scripts.
- Evaluación de generalización: reproducir las 512 muestras independientes (256 por muestra) para medir la variabilidad de la política ante semillas no vistas durante el desarrollo.
- Análisis de sensibilidad a la temperatura de muestreo en evaluación: comparar la distribución de acciones con temperatura 1 (entrenamiento) frente a 0,01 (evaluación) y cuantificar el efecto sobre la tasa de supervivencia.
- Referencia para pipelines de RL reproducible: usar el state dictionary, los hiperparámetros y el historial de entrenamiento publicados como base para validar reproducibilidad en CPU con Adam, recorte de gradiente y lotes de seis trayectorias.
- Punto de partida para extensiones del laboratorio: adaptar el extractor `pixel.py`/`horizon.py` a variantes del entorno con distinta velocidad de scroll, tamaño de sprite o pantalla, siempre que se reentrene la red.

## Benchmarks y rendimiento

| Grupo | Vuelos completos | Recompensa media | SD poblacional | Media − SD |
|---|---:|---:|---:|---:|
| Desarrollo, agente seleccionado | 101 / 104 | 1.741,65 | 129,15 | 1.612,50 |
| Curso, primeros diez vuelos consecutivos | 10 / 10 | 1.761,40 | 2,01 | 1.759,39 |
| Primera muestra independiente | 256 / 256 | 1.760,77 | 1,85 | 1.758,92 |
| Muestra aleatoria adicional | 252 / 256 | 1.747,00 | 109,33 | 1.637,68 |
| Ambas muestras independientes | 508 / 512 | 1.753,89 | 77,62 | 1.676,27 |

El resultado declarado en el model-index es `mean_reward = 1761.40 +/- 2.01` sobre Pixelcopter-PLE-v0 (marcado como no verificado por el autor). La puntuación del curso es 1.759,39 (media − SD de los diez vuelos consecutivos). Los diez vuelos completados obtuvieron entre 1.757 y 1.765 puntos; cada uno incluyó 1.615 puntos por terreno desplazado y entre 142 y 150 por bloques superados. El umbral de superación de 5 es un mínimo.

Además, la model card documenta:
- Una variante temprana con lookahead más corto completó 100 de los 104 vuelos de desarrollo, frente a 101 del agente seleccionado.
- Un control con el mismo extractor y pesos sin entrenar completó 0 de los primeros 40 inicios de desarrollo.
- El entrenamiento se repitió desde cero hasta la actualización 28 y el state dictionary resultante fue idéntico en la configuración de CPU de referencia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; la red tiene dos capas ReLU (64 y 128 unidades) sobre 9 entradas, por lo que el consumo de memoria es mínimo y cabe en cualquier GPU consumer o incluso en CPU.
- GPU recomendadas: no se especifican. Por el tamaño de la red, cualquier GPU (RTX 4090, A100, H100, o GPUs integradas) es suficiente; el cuello de botella es el simulador PLE, no la red.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual; también en CPU.
- Opciones de despliegue: inferencia directa en PyTorch cargando el state dictionary, tal como se describe en la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de una comparativa con otros modelos en la información proporcionada. La model card menciona un control interno con el mismo extractor y pesos sin entrenar (0/40 vuelos completados frente a los vuelos del agente seleccionado) y una variante con lookahead más corto (100/104 frente a 101/104 en desarrollo), pero no compara con políticas públicas de terceros ni con checkpoints de otros autores. Para el modelo base de siete entradas del laboratorio de la unidad 4 del curso deep-rl-class no se publican cifras en esta información.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Reinforce-Pixelcopter-PLE-v0 (Daniele-04) | no disponible (MLP 9→64→128→2) | 58 pasos de proyección | mean_reward 1.761,40 ± 2,01 en 10 vuelos de curso; 508/512 vuelos independientes | no disponible | Hugging Face, 0 descargas |
| Política del laboratorio de la unidad 4 (7 entradas) | no disponible | no aplica | no disponible en la información | no disponible | referenciada en la model card |
| Variante con lookahead corto (mismo autor) | no disponible | menor que 58 pasos | 100/104 vuelos en desarrollo | no disponible | no disponible |

## Limitaciones y advertencias
- Acoplamiento fuerte al entorno fijado: la política asume pantalla de 48 × 48, velocidad de scroll, tamaños de sprite y dinámicas del entorno PLE concreto (commit de gym-games y commit de PLE referenciados). No se transfiere a otros entornos sin rediseñar el extractor.
- Las proyecciones de holgura son aproximadas; las oclusiones cerca de uniones de terreno pueden introducir pequeñas discrepancias.
- La región de recuperación más allá de las paredes visibles es una heurística, no una estimación fiable.
- El planificador usa una estimación conservadora del espacio necesario para frenar en los últimos 16 pasos del horizonte; su calibración depende del entorno asumido.
- El umbral de superación de 5 puntos es un mínimo; las puntuaciones de otros conjuntos de diez vuelos pueden diferir de las aquí reportadas.
- El resultado declarado en el model-index está marcado como no verificado.
- La licencia no está declarada, por lo que el uso comercial queda sujeto a la confirmación del autor.
- El repositorio no incluye pesos en formatos estándar de inferencia (safetensors, GGUF) y el tamaño del repo se reporta como 0.0 GB, lo que sugiere que los artefactos principales pueden no estar publicados en el repositorio o están referenciados solo desde la model card.
- La comparación entre la variante con lookahead corto y el agente seleccionado cambia también semillas de entrenamiento, por lo que no aísla el efecto causal de la característica modificada.
- La evaluación en producción debe ejecutarse con la temperatura de muestreo 0,01 usada por el autor; temperaturas mayores alteran la distribución de acciones.
- Sesgos conocidos: no se documentan sesgos aparte de la dependencia del entorno; el modelo no procesa lenguaje ni datos humanos, por lo que no aplican sesgos sociales típicos de modelos de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0
- Reproducción en vídeo: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/resolve/main/replay.mp4
- Resultados de diez episodios de evaluación: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/results.json
- Primer test: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/holdout.json
- Segundo test: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/generalization.json
- Comparativa de siete entradas: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/baseline.json
- Resultados de desarrollo: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/validation.json
- Historial de entrenamiento: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/training.json
- Hiperparámetros: https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/blob/main/hyperparameters.json
- Código del pipeline de observación (`pixel.py`, `horizon.py`): https://huggingface.co/Daniele-04/Reinforce-Pixelcopter-PLE-v0/tree/main
- Laboratorio unidad 4 del curso deep-rl-class: https://huggingface.co/learn/deep-rl-course/en/unit4/hands-on
- gym-games (commit f31695e4ba028400628dc054ee8a436f28193f0b): https://github.com/simoninithomas/gym-games/tree/f31695e4ba028400628dc054ee8a436f28193f0b
- PyGame Learning Environment, pixelcopter.py (commit 3dbe79dc0c35559bb441b9359948aabf9bb3d331): https://github.com/ntasfi/PyGame-Learning-Environment/blob/3dbe79dc0c35559bb441b9359948aabf9bb3d331/ple/games/pixelcopter.py
