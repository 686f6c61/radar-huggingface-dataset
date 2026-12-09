# ishitag925/displayport-rl-policy

## Resumen

`displayport-rl-policy` es un checkpoint de aprendizaje por refuerzo (PPO) entrenado para una tarea de inserción robótica de precisión: introducir un módulo QSFP28 de Mellanox en su puerto mediante un brazo Rizon4s simulado en Isaac Lab con el backend de física PhysX. Lo desarrolla el usuario ishitag925 y se publica como artefacto de investigación, no como modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que emite acciones de control de espacio operacional a partir de observaciones de estado del robot y del puerto.

El modelo parte de una política base de inserción de DisplayPort y se adapta a la tarea QSFP, lo que explica el identificador del repositorio. Se trata de un checkpoint intermedio de entrenamiento (RSL-RL) que incluye actor, crítico, optimizador y normalizador de observaciones, acompañado de ficheros de configuración y de evaluación. Su relevancia es acotada y muy específica: documenta un intento de política de inserción con métricas de simulación medidas, pero sin validación en hardware y con un rendimiento global bajo (18/50 casos de entrada en la abertura).

El repositorio es de tamaño prácticamente nulo (0.0 GB), con cero descargas y cero likes, y no incluye los activos de escena ni la implementación de la tarea, por lo que no es directamente ejecutable de forma autónoma. La licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico con normalización de observaciones, LSTM de dos capas (hidden 256) y MLP ELU con anchos 256, 128 y 64; salida gaussiana heterocedástica de 12 valores |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 18 valores por paso, estado recurrente por episodio |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch `.pt` (`model_1623.pt`), más `policy_config.json`, `evaluation_results.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La política es un actor recurrente entrenado con PPO mediante RSL-RL. El actor consume 18 valores en el marco de la base del robot: posición del extremo efector TCP (3), rotación 6D del extremo efector (6), posición del objetivo de asiento del puerto (3) y rotación 6D del puerto (6). Cada rotación 6D usa las dos primeras filas de su matriz de rotación, aplanadas. El objetivo de asiento del puerto se sitúa 48.2 mm a lo largo del eje +X local desde el dato de la boca del puerto. La red combina normalización de observaciones, una LSTM de dos capas con tamaño oculto 256 y un MLP con activaciones ELU de anchos 256, 128 y 64; la salida son 12 valores que parametrizan una gaussiana heterocedástica.

En despliegue determinista se usan las primeras seis medias de acción, se recortan a [-1, 1] y se multiplican por 0.025 antes del controlador de espacio operacional correspondiente. Se ejecuta una acción por paso de control a 30 Hz, mientras la física corre a 240 Hz, y debe preservarse el estado recurrente dentro de cada episodio y reiniciarse en los límites del mismo. El checkpoint `model_1623.pt` es el estado final del entrenamiento PPO y conserva actor, crítico, optimizador y normalizador. No se documentan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Control de inserción robótica de precisión: genera comandos de espacio operacional para acercar el extremo efector al puerto y entrar en la abertura.
- Percepción de estado geométrico: consume posición y rotación 6D tanto del extremo efector como del objetivo del puerto, en el marco de la base del robot.
- Política recurrente: mantiene estado LSTM a lo largo del episodio, lo que permite corregir la trayectoria con información temporal.
- Salida estocástica: produce una distribución gaussiana heteroscedástica de 12 valores, de la que se usan las seis medias en modo determinista.
- Entrenamiento en simulación con PhysX: la política está adaptada a la tarea QSFP desde una base de DisplayPort.
- No soporta tool calling, function calling, agentes de múltiples pasos, capacidades multilingües ni modos de razonamiento o visión. Es un artefacto de control, no un modelo generativo.

## Casos de uso

- Investigación en inserción de precisión: usar el checkpoint como línea base para comparar políticas de inserción de conectores QSFP28 en Isaac Lab, con las métricas de entrada en abertura ya medidas por distancia inicial.
- Reproducción de experimentos de RL: cargar `model_1623.pt` con el adaptador `CheckpointRNN`/QSFP y el controlador de espacio operacional para reproducir la evaluación de 50 casos descrita en la model card.
- Estudio de robustez ante desalineación: analizar el degradado de rendimiento entre 1 mm (9/10 entradas) y 7.5 mm (0/10) para diseñar estrategias de aproximación o currículos de entrenamiento.
- Desarrollo de controladores híbridos: combinar la política con un controlador clásico de búsqueda o servoing para cubrir los casos de desalineación grande en los que la política falla.
- Docencia y divulgación de RL aplicado a robótica: ejemplo reproducible de pipeline PPO con RSL-RL, observaciones 6D y control a 30 Hz sobre física a 240 Hz.
- Base para fine-tuning en tareas de inserción relacionadas: al derivar de una política de DisplayPort, sirve como inicialización para variantes de la misma familia de conectores.
- Validación de infraestructura de simulación: comprobar la integración de la tarea `IsaacTraining-QSFPInsertion-Rizon4s-TaskSpace-ROS-Inference` y las versiones de runtime registradas en `policy_config.json`.

## Benchmarks y rendimiento

Resultados de evaluación en simulación determinista, 50 casos alineados (diez puertos, cada uno iniciado a 1, 3, 5, 7.5 o 10 mm fuera de la boca del puerto), rollouts de hasta 5.5 segundos:

| Distancia inicial fuera | Entrada en la abertura |
|---|---:|
| 1 mm | 9/10 |
| 3 mm | 5/10 |
| 5 mm | 4/10 |
| 7.5 mm | 0/10 |
| 10 mm | 0/10 |
| Global | 18/50 (36%) |

Los 18 casos de entrada avanzaron al menos 1 mm dentro de la abertura. Dos de los 50 casos mantuvieron el asiento completo nominal durante los últimos 0.5 segundos. La entrada en la abertura significa que la punta del módulo cruza la boca mientras su centro transversal queda dentro de la abertura de la jaula; no establece inserción completa ni enclavamiento. La comparación de tendencia con checkpoints históricos no se completó y el rendimiento en hardware no se ha validado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura (LSTM de 256 y MLP de hasta 256 unidades), el checkpoint es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque el tamaño exacto del fichero no se publica (repo de 0.0 GB).
- GPU recomendadas: no disponible; cualquier GPU compatible con PyTorch y con la simulación Isaac Lab/PhysX es suficiente para la inferencia de la política. La carga computacional real recae en el simulador, no en la red.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte CUDA y memoria suficiente para el simulador Isaac Lab.
- Opciones de despliegue: carga directa con `torch.load(..., weights_only=True)` y el adaptador `CheckpointRNN`/QSFP; requiere el controlador de espacio operacional y la tarea de Isaac Lab `IsaacTraining-QSFPInsertion-Rizon4s-TaskSpace-ROS-Inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; se especifica un paso de control a 30 Hz y física a 240 Hz, pero sin cifras de latencia medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| displayport-rl-policy | Política PPO para inserción QSFP28 | no disponible | no aplica | 18/50 entradas en simulación | no disponible | Hugging Face, repo sin activos de escena |
| Política base DisplayPort (referenciada en la model card) | Política PPO para inserción DisplayPort | no disponible | no aplica | no disponible | no disponible | no disponible |
| Alternativas de RL para inserción robótica | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría; la información proporcionada solo menciona la política base de DisplayPort de la que deriva este checkpoint.

## Limitaciones y advertencias

- Rendimiento bajo y muy dependiente de la alineación inicial: 36% global de entrada en abertura y 0% a partir de 7.5 mm de desalineación.
- Solo dos de 50 casos alcanzaron el asiento completo nominal durante 0.5 segundos; la entrada en la abertura no implica inserción ni enclavamiento.
- Evaluación exclusivamente en simulación determinista con casos alineados; el rendimiento en hardware no se ha validado.
- El repositorio no incluye activos de escena ni la implementación de la tarea, por lo que la inferencia requiere código y recursos externos no publicados.
- Dependencia estricta de versiones de runtime, adaptador y controlador; cambios en cualquiera de ellos pueden invalidar el checkpoint.
- Licencia no declarada: no hay autorización explícita para uso comercial ni para redistribución; debe contactarse con el autor antes de cualquier uso productivo.
- Riesgo de sobreajuste a la distribución de entrenamiento y de fallo silencioso ante configuraciones de puerto o robot distintas de las registradas en `policy_config.json`.
- No aplican sesgos lingüísticos ni alucinación de texto, pero sí el riesgo de generalización indebida a escenarios físicos no cubiertos por la evaluación.
- El identificador de idioma "en" es una etiqueta de repositorio sin relación con capacidades lingüísticas del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ishitag925/displayport-rl-policy
- Isaac Lab (simulador referenciado): https://github.com/isaac-sim/IsaacLab
- RSL-RL (framework de entrenamiento referenciado): https://github.com/leggedrobotics/rsl_rl
- PhysX (backend de física referenciado): https://github.com/NVIDIA-Omniverse/PhysX
- No se han encontrado en la información proporcionada papers, blogs, demos ni repositorios adicionales del autor.
