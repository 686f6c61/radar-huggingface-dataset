# farazjanan/bioe70077-lab9-escape

## Resumen

The Escape es una política neuronal pequeña entrenada con PPO en PyTorch para resolver un entorno de tipo gridworld llamado EscapeEnv, desarrollado como parte del laboratorio 9 del curso BIOE70077 de Imperial College London. El agente debe encontrar una llave, abrir una puerta y alcanzar la Queen's Tower en un mapa de 24 x 24 celdas, operando con observaciones parciales: solo conoce la celda en la que se encuentra y si porta la llave, sin acceso al mapa completo.

El modelo no es un modelo de lenguaje ni un transformer generativo, sino una red actor-critic de dos capas de 128 unidades con activación tanh, entrenada con un objetivo PPO recortado y ventaja generalizada (GAE). Se trata de un artefacto docente reproducible, no de un modelo de propósito general: su relevancia radica en que documenta de forma trazable todo el proceso de entrenamiento (hiperparámetros, hardware, tiempos, checkpoints intermedios) y en que sirve como ejemplo didáctico de RL con observabilidad limitada.

El entrenamiento se realizó únicamente en CPU (4 núcleos de un nodo AMD EPYC Rome) en 2 minutos y 2 segundos de tiempo de pared, con 307.200 pasos y 150 actualizaciones. El repositorio se publica con pesos en formato PyTorch (.pt), código de entorno y entrenamiento, y rollouts de ejemplo; en el momento de la consulta, la model card advierte de que los pesos y archivos grandes se suben en un segundo paso de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red actor-critic (MLP) de 2 x 128 unidades tanh, entrenada con PPO |
| Parametros totales | no disponible (pesos de 1,32 MB por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de estado: celda actual y posesión de llave) |
| Tipos de cuantizacion | no disponible (pesos nativos en fp32 PyTorch) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Código: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La política es una red neuronal de dos capas ocultas de 128 unidades con activación tanh, con cabezas separadas de actor (distribución de política sobre acciones) y crítico (valor del estado). Se entrenó con PPO implementado desde cero en PyTorch, sin librería de RL externa, usando objetivo recortado (clip 0,2) y ventaja generalizada con gamma 0,99 y lambda 0,95. El bucle de entrenamiento empleó 16 entornos paralelos, 128 pasos de rollout por actualización, 150 actualizaciones, 4 épocas por actualización y minibatches de 256, con tasa de aprendizaje 5e-4 decayendo linealmente hasta 1e-4 y recorte de gradiente de 0,5.

El entorno EscapeEnv es un gridworld propio de 24 x 24 con llave, puerta y torre. Durante el entrenamiento se añadió una recompensa guía basada en potencial (progreso hacia la llave y después hacia la torre), que no se usa en la evaluación; las puntuaciones reportadas son las del entorno real sin esa guía. El entrenamiento se ejecutó el 4 de diciembre de 2026 en CPU (4 núcleos AMD EPYC Rome, 8 GB solicitados, sin GPU), con 307.200 pasos totales, una sola semilla (seed 0) y un tiempo de bucle de 52,4 segundos (2 min 2 s de walltime PBS).

## Capacidades

- Navegación en un gridworld de 24 x 24 con observabilidad parcial: el agente solo percibe su celda actual y si lleva la llave.
- Resolución secuencial de una tarea de tres fases: localizar la llave, abrir la puerta y alcanzar la torre.
- Política determinista en evaluación: el cargador selecciona la acción más probable en cada paso.
- Checkpoints intermedios disponibles (update0, update25 y final) para comparar la evolución de la política.
- No soporta tool calling, function calling, agentes multi-paso generales, capacidades multilingües ni visión.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio permite reproducir un pipeline PPO completo (entorno, entrenamiento, evaluación) en minutos y en CPU, ideal para prácticas universitarias.
- Estudio de observabilidad parcial: sirve para analizar cómo una política aprende a navegar sin mapa, comparando los checkpoints update0, update25 y final.
- Análisis de recompensas guía: permite evaluar el efecto de una recompensa basada en potencial durante el entrenamiento frente a la puntuación real del entorno.
- Reproducibilidad y trazabilidad: los registros del clúster y el fichero experiment_cards.json documentan hiperparámetros, hardware y tiempos, útiles como plantilla de buenas prácticas.
- Base para experimentos de currículo: los checkpoints intermedios permiten estudiar el currículo implícito de una sola semilla y diseñar variantes con más semillas o mapas.
- Demostración de despliegue ligero: el script load_and_run.py carga el modelo y ejecuta un episodio en segundos, adecuado para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta el resultado de la comprobación de construcción del repositorio: con la política final, el agente escapa en 63 pasos, con 0 choques y puntuación 10,87; la política de update25 escapa en 173 pasos; las políticas de update0 y update25 no escapan cuando se juega la acción más probable. No hay comparación con otros modelos ni con otras semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia se hicieron en CPU.
- Cabe en cualquier equipo consumer: los pesos ocupan 1,32 MB por checkpoint y el bucle de entrenamiento se completó en 52,4 segundos con 4 núcleos.
- Opciones de despliegue: script propio load_and_run.py con PyTorch 2.7.1; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; el episodio final se resuelve en 63 pasos y el entrenamiento completo en 2 min 2 s de walltime.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas PPO para gridworlds docentes) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- Un solo entrenamiento con una sola semilla (seed 0) y un único mapa fijo; no existe comparación entre semillas.
- La política no se ha probado en ningún otro mapa; su generalización es desconocida.
- Durante el entrenamiento se usó una recompensa guía basada en potencial que no está presente en la evaluación; las puntuaciones reportadas son las reales sin esa guía.
- La model card advierte de que los pesos, el código de entrenamiento y los archivos de datos grandes se suben en un segundo paso; hasta que aparezcan en la lista de archivos, los tres pasos de carga no se pueden ejecutar.
- El modelo no es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite instrucciones.
- Riesgo de alucinación no aplica; el riesgo relevante es el sobreajuste a un mapa y una semilla únicos.
- Licencia: el código es MIT y los pesos CC BY 4.0; se exige atribución a Dr Faraz Janan, Imperial College London.
- El modelo exacto de CPU no se pudo verificar desde los registros del nodo.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-escape
- Repositorio del curso (referenciado en la model card como origen de experiment_cards.json): no disponible como URL directa en la información proporcionada.
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
