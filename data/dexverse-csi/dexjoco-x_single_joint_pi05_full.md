# Dexverse-CSI/DexJoCo-X_single_Joint_pi05_full

## Resumen

DexJoCo-X_single_Joint_pi05_full es un checkpoint de política robótica (policy checkpoint) publicado por Dexverse-CSI en el formato `pretrained_model` de LeRobot. Se trata de un modelo de visión-lenguaje-acción (VLA) derivado de la familia pi05, entrenado para manipulación diestra (dexterous manipulation) con un espacio de acciones de ángulos articulares (joint-angle) sobre 21 celdas del benchmark DexJoCo-X single-arm, que combinan 7 manos x 3 tareas.

El modelo se enmarca en la línea "Cross-Dex main table: Joint" sobre pi05, con entrenamiento conjunto sobre las 21 celdas y un espacio de acciones donde las articulaciones de cada mano se rellenan (padding) hasta un ancho común, sin latente compartido. Usa una cabeza de acción básica de pi05 y doble muñeca simulada (simulator wrist x2).

Su relevancia radica en que evalúa la transferencia entre morfologías (cross-embodiment) en manipulación diestra con un único modelo conjunto, alcanzando una tasa de éxito del 57,4 % (603/1050 episodios) en el benchmark, con checkpoints intermedios que documentan la progresión del entrenamiento (27,3 % a 10k pasos, 43,6 % a 20k pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA derivada de pi05 (cabeza de acción básica de pi05, doble muñeca simulada) |
| Parametros totales | 3.616.757.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El checkpoint corresponde a una política de manipulación robótica construida sobre pi05, con una cabeza de acción básica y observaciones de doble muñeca simulada ("simulator wrist x2"). El espacio de acciones es de ángulos articulares (joint-angle): las articulaciones de cada mano se rellenan hasta un ancho común, sin un espacio latente compartido entre morfologías. El repositorio incluye un directorio `latent_space/<name>/{right,left}/` para el espacio de mano compartido en el que actúa la política, cuando existe, y un directorio `normalization/` con estadísticas de normalización de tareas, escala de muñeca y latente del conjunto de entrenamiento.

El entrenamiento se realizó de forma conjunta sobre las 21 celdas de DexJoCo-X single-arm (7 manos x 3 tareas). El checkpoint raíz corresponde al paso 30.000 (convención del autor), y el repositorio incluye checkpoints intermedios de la misma ejecución en `step_010000/` y `step_020000/`. No se dispone de información sobre el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación diestra en el espacio de ángulos articulares para 7 morfologías de mano distintas.
- Política de visión-lenguaje-acción (VLA) derivada de pi05, con observaciones de doble muñeca simulada.
- Transferencia entre morfologías (cross-embodiment) mediante un único modelo conjunto entrenado sobre 21 celdas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de transferencia entre morfologías: el modelo permite medir la tasa de éxito de una única política sobre 7 manos distintas y 3 tareas, usando `eval/metrics.json` para obtener resultados por celda.
- Manipulación diestra en simulación: sirve como política base en entornos simulados con observaciones de doble muñeca para tareas de agarre y manipulación fina.
- Punto de partida para fine-tuning: al ser un checkpoint LeRobot `pretrained_model` con checkpoints intermedios (10k, 20k, 30k), permite continuar el entrenamiento o adaptarlo a nuevas manos o tareas.
- Investigación en espacios de acción articular: el uso de ángulos articulares con padding a ancho común (sin latente compartido) lo hace adecuado para estudiar representaciones de acción entre morfologías.
- Reproducción de resultados del benchmark DexJoCo-X: el repositorio incluye `settings.json`, `CONVENTION.md`, estadísticas de normalización y métricas por celda para replicar la evaluación de 50 episodios por celda.
- Integración en pipelines de robótica con LeRobot: el formato de checkpoint permite cargarlo directamente en el ecosistema LeRobot para inferencia o evaluación.

## Benchmarks y rendimiento

| Benchmark | Tasa de éxito |
|---|---|
| DexJoCo-X single, 21 celdas (checkpoint raíz, paso 30k) | 603/1050 (57,4 %) |
| Checkpoint intermedio, paso 10k | 287/1050 (27,3 %) |
| Checkpoint intermedio, paso 20k | 458/1050 (43,6 %) |

Evaluación realizada con 50 episodios por celda, una ronda. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 43,4 GB y los pesos suman 3.616.757.520 parámetros; una estimación en precisión completa (fp32) rondaría los 14,5 GB solo en pesos, pero no se proporciona la precisión de almacenamiento ni requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: formato de checkpoint LeRobot (`pretrained_model`); no se especifican otros motores (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio benchmark DexJoCo-X incluye variantes por morfología (7 manos) y por tarea (3 tareas), pero no se han publicado resultados de modelos alternativos en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles; el modelo es una política robótica, no un modelo de lenguaje general.
- Tasa de éxito del 57,4 % en el benchmark: implica que aproximadamente 4 de cada 10 episodios fallan en la evaluación conjunta.
- El espacio de acciones articular con padding a ancho común no comparte latente entre morfologías, lo que puede limitar la transferencia a manos con morfologías muy distintas.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto.
- Los resultados provienen de una única ronda de evaluación (50 episodios por celda), sin intervalos de confianza publicados.
- El modelo está orientado a simulación (observaciones de muñeca simulada); su transferencia al mundo real no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_single_Joint_pi05_full
