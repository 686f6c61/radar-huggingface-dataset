# fangfang777/act_M1_wide_v2_scratch_75k

## Resumen

`fangfang777/act_M1_wide_v2_scratch_75k` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), la arquitectura de imitación de LeRobot para control de manipuladores. Lo publica el usuario `fangfang777` en Hugging Face dentro de la librería `lerobot` y con el pipeline `robotics`, lo que indica que su uso previsto es la inferencia de acciones motoras a partir de observaciones sensoriales, no la generación de texto.

El modelo tiene 51.673.736 parámetros (unos 51,7 M) y un repositorio de 0,2 GB en formato `safetensors`, un tamaño coherente con una política ACT de tamaño moderado. El nombre del checkpoint (`M1_wide_v2_scratch_75k`) sugiere un entrenamiento desde cero (*scratch*) con una configuración "wide" de la variante M1 y 75.000 pasos o iteraciones, aunque estos detalles no están confirmados en los metadatos.

Su relevancia es limitada fuera de su contexto experimental: no tiene descargas ni *likes*, el acceso está restringido (*gated*) y no se documentan licencia, idiomas ni resultados de evaluación. Es, por tanto, un artefacto de investigación reproducible solo tras aceptar las condiciones de acceso, útil para quien quiera inspeccionar o reutilizar una política ACT concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), según el tag `act` |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política robótica; no hay ventana de contexto de texto documentada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas documentadas) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |
| Libreria | `lerobot` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0,2 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de *imitation learning* diseñada para manipulación robótica. Combina un codificador visual (normalmente un backbone tipo ResNet o ViT) con un transformer que predice un *chunk* de acciones futuras en lugar de una sola acción, lo que reduce el error de acumulación en tareas de imitación y permite control a mayor frecuencia efectiva. El modelo recibe observaciones (típicamente imágenes de cámara y estado de las articulaciones) y emite secuencias de comandos para el actuador.

Según el nombre del checkpoint, el entrenamiento se habría realizado desde cero (*scratch*) con una variante "wide" y 75.000 pasos o iteraciones. No se dispone de información sobre el dataset de demostraciones utilizado, el número de episodios, la composición de las observaciones, el uso de *data augmentation* ni de técnicas de refinamiento como RLHF o DPO (poco habituales en este tipo de políticas). Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de ACT.

## Capacidades

- Predicción de acciones motoras (*action chunking*) para control de manipuladores robóticos.
- Procesamiento de observaciones visuales y de estado articular como entrada, según la configuración estándar de ACT en LeRobot.
- Ejecución de políticas de imitación entrenadas para una tarea concreta; no es un modelo generalista.
- No se documenta soporte de *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan modos especiales (*thinking*, visión generativa, audio) ni generación de texto.

## Casos de uso

- **Automatización de una tarea de manipulación concreta**: cargar el checkpoint con LeRobot y ejecutar la política sobre un brazo robótico para reproducir la tarea aprendida de las demostraciones. Es adecuado porque ACT está pensado exactamente para imitación de tareas de manipulación con *action chunking*.
- **Punto de partida para *fine-tuning* en un entorno propio**: usar los pesos como inicialización y reentrenar con demostraciones del robot objetivo, aprovechando que el checkpoint ya está en formato `safetensors` compatible con LeRobot.
- **Evaluación comparativa de políticas ACT**: servir como referencia en experimentos que comparen configuraciones "wide" frente a variantes más estrechas, dado el nombre del checkpoint.
- **Reproducción de experimentos de investigación**: al ser un artefacto con 75k pasos declarados en el nombre, permite auditar curvas de entrenamiento o resultados de un *run* concreto si el autor publica la configuración.
- **Integración en pipelines de simulación**: cargar la política en un entorno simulado (por ejemplo, con un *harness* compatible con LeRobot) para validar el comportamiento antes de transferirlo a hardware real.
- **Docencia y estudio de arquitecturas de imitación**: inspeccionar la estructura de pesos de un modelo ACT de ~51,7 M de parámetros para entender el tamaño típico de estas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible. Con 51,7 M de parámetros en `safetensors`, el peso en precisión completa (FP32) ronda los 0,2 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo; sin embargo, el consumo real depende del *backbone* visual y del tamaño de las observaciones, que no se documentan.
- **GPU recomendadas**: no disponible. Por tamaño de pesos, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, pero no hay datos confirmados.
- **GPU de consumo**: probablemente sí, en tarjetas tipo RTX 3060 o superiores, aunque no está verificado.
- **Opciones de despliegue**: LeRobot (librería nativa del checkpoint). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros checkpoints ACT comparables ni resultados de evaluación que permitan una comparación rigurosa.

## Limitaciones y advertencias

- **Acceso restringido**: el repositorio es *gated*; es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- **Licencia no especificada**: sin licencia declarada, el uso comercial y la redistribución son inciertos y deben consultarse con el autor.
- **Sin documentación de evaluación**: no hay métricas de éxito en tarea, lo que impide estimar su rendimiento real.
- **Modelo específico de tarea**: como política de imitación, no generaliza fuera de la distribución de demostraciones con la que se entrenó.
- **Sin información de sesgos**: no se documentan sesgos, pero al ser un modelo visual puede heredar sesgos de los datos de entrenamiento y fallar ante condiciones de iluminación o fondos no vistos.
- **Riesgo en producción**: la ausencia de licencia, benchmarks y documentación de entrenamiento desaconseja su uso en entornos productivos sin una validación exhaustiva previa.
- **Metadatos mínimos**: no se confirman detalles como el número exacto de pasos, el dataset o la configuración de la arquitectura más allá de lo sugerido por el nombre.

## Enlaces

- Hugging Face: https://huggingface.co/fangfang777/act_M1_wide_v2_scratch_75k
- LeRobot (librería): https://github.com/huggingface/lerobot
