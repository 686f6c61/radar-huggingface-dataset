# dvrb-AI/q-Taxi-v4

## Resumen

dvrb-AI/q-Taxi-v4 es un agente de aprendizaje por refuerzo basado en Q-learning, entrenado para resolver el entorno Taxi-v4 de Gymnasium/Toy Text. Lo publica el usuario dvrb-AI en Hugging Face con el pipeline `reinforcement-learning` y una implementación propia (etiqueta `custom-implementation`). No es un modelo de lenguaje: es una tabla Q serializada en un fichero `q-learning.pkl` que se carga desde el Hub y se empareja con el entorno de Gymnasium correspondiente.

El modelo resuelve el problema clásico de Taxi: recoger un pasajero en una de las cuatro paradas y dejarlo en su destino dentro de una cuadrícula de 5x5, maximizando la recompensa acumulada. Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo mínimo reproducible de un agente tabular de RL publicado en el Hub, no como componente para sistemas en producción.

El repositorio ocupa 0,0 GB (esencialmente el fichero `q-learning.pkl`), no declara licencia ni idiomas, y su model card es la plantilla estándar generada automáticamente para agentes de RL. La información técnica disponible es muy limitada: no hay detalle de hiperparámetros, arquitectura de red ni proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q, sin red neuronal); implementación propia |
| Parametros totales | no disponible (tabla Q discreta del entorno Taxi-v4) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; el estado es la observación discreta del entorno Taxi-v4 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | fichero `q-learning.pkl` (pickle de Python, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de un agente de Q-learning tabular, no de un transformer. El espacio de estados de Taxi-v4 es discreto (500 estados: 25 posiciones del taxi, 5 posiciones posibles del pasajero y 4 destinos) y el espacio de acciones tiene 6 valores (norte, sur, este, oeste, recoger y dejar). La política aprendida se almacena como una tabla Q que se serializa en `q-learning.pkl` y se carga con `load_from_hub` desde el repositorio.

La model card no documenta el número de episodios de entrenamiento, la tasa de aprendizaje, la política de exploración (epsilon-greedy u otra), el factor de descuento ni si se empleó un bucle de entrenamiento estándar de Stable-Baselines o una implementación propia. La etiqueta `custom-implementation` sugiere que el bucle de entrenamiento no proviene de una librería estándar, pero no hay más detalle. El autor recomienda comprobar atributos del entorno como `is_slippery=False` al reconstruirlo, lo que indica que el agente se entrenó con una configuración concreta del entorno que debe replicarse al evaluar.

## Capacidades

- Control de política en el entorno Taxi-v4: selecciona acciones discretas (movimiento y recogida/entrega) a partir del estado observado.
- Aprendizaje tabular por refuerzo con recompensa acumulada; no genera texto ni código.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle del entorno de Gymnasium.
- No tiene capacidades multilingües ni de visión o audio.
- Capacidad especial: ninguna documentada; el artefacto es la tabla Q serializada.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo reproducible de Q-learning tabular, cargando la tabla Q y ejecutando el entorno Taxi-v4 en un cuaderno para ilustrar política greedy y valores Q.
- Comparación de algoritmos en entornos Toy Text: servir como línea base de Q-learning tabular frente a implementaciones de DQN o PPO en Taxi-v4 para asignaturas de RL.
- Verificación de reproducibilidad de resultados: comprobar que la carga del fichero `q-learning.pkl` con `load_from_hub` reproduce la recompensa declarada (7,56 ± 2,71) bajo la configuración del entorno indicada por el autor.
- Pruebas de integración de pipelines de `reinforcement-learning` en el Hub: validar el flujo de publicación, carga y evaluación de agentes de RL en Hugging Face.
- Generación de trayectorias sintéticas: extraer episodios del agente para construir conjuntos de datos de demostración de política en Taxi-v4.
- Evaluación de frameworks de RL: usar el agente como caso de prueba para validar librerías de despliegue o evaluación en entornos discretos (Gymnasium, RL Baselines3 Zoo).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| q-Taxi-v3 (nombre declarado en el model-index) | reinforcement-learning | Taxi-v3 | mean_reward | 7,56 ± 2,71 |

No se han publicado otros resultados de benchmarks en la información disponible. La recompensa media de 7,56 ± 2,71 es coherente con un agente que resuelve el entorno de forma intermitente: el máximo teórico por episodio en Taxi es de 20 menos penalizaciones por paso, de modo que el valor declarado indica que el agente completa con éxito una parte de los episodios y falla en el resto. No hay comparación con otros agentes en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; la tabla Q de Taxi-v4 ocupa unos pocos kilobytes (500 estados x 6 acciones en coma flotante).
- GPU recomendadas: ninguna; el agente se ejecuta en CPU.
- Cabe en cualquier equipo, incluido un portátil sin GPU o una Raspberry Pi.
- Opciones de despliegue: Python con `gymnasium` + `pickle`/`huggingface_hub` (`load_from_hub`); no aplica vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: dependen del bucle del entorno, no del modelo; la consulta a la tabla Q es O(1) por paso. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Taxi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvrb-AI/q-Taxi-v4 | Tabla Q discreta | no aplica | 7,56 ± 2,71 (declarado) | no disponible | Hub de Hugging Face, 0 descargas, 1 like |
| q-Taxi-v3 (mencionado en el model-index) | Tabla Q discreta | no aplica | 7,56 ± 2,71 (declarado) | no disponible | no disponible |
| Otros agentes de Taxi-v4 en el Hub | no disponible | no aplica | no disponible | no disponible | no disponible |

No hay información suficiente en la búsqueda web proporcionada para comparar con alternativas concretas (por ejemplo, agentes de Stable-Baselines3 en Taxi-v4) más allá de la referencia interna a q-Taxi-v3 del propio author.

## Limitaciones y advertencias

- Modelo tabular y específico del entorno: solo funciona en Taxi-v4 y con la configuración exacta de entrenamiento (el autor advierte de revisar atributos como `is_slippery=False`).
- Los resultados del model-index están marcados como `verified: false`; son declaraciones del autor sin validación externa.
- La model card menciona Taxi-v4 en el texto pero el model-index declara el dataset Taxi-v3; existe ambigüedad sobre el entorno exacto de evaluación.
- Licencia no disponible: no se puede asumir uso comercial libre ni atribución; conviene contactar con el autor antes de reutilizarlo.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero la política puede fallar en estados poco visitados durante el entrenamiento.
- No debe usarse como componente de un sistema de producción: es un artefacto didáctico de un entorno de juguete.
- El formato de pesos es un pickle de Python; cargar ficheros pickle de origen no verificado conlleva riesgo de ejecución de código arbitrario.
- Repositorio con 0 descargas y 1 like, actualizado el 29 de diciembre de 2026: madurez y mantenimiento no acreditados.

## Enlaces

- Hugging Face: https://huggingface.co/dvrb-AI/q-Taxi-v4
- Entorno Taxi-v4 (Gymnasium): no incluido en la información proporcionada
- Documentación de Q-learning: no incluida en la información proporcionada
- Paper o repositorio adicionales: no disponibles en la búsqueda web proporcionada
