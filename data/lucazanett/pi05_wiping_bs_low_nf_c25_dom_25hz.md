# lucazanett/pi05_wiping_bs_low_nf_c25_dom_25hz

## Resumen

π₀.₅ (Pi05) es un modelo Vision-Language-Action (VLA) desarrollado originalmente por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face a partir de su repositorio OpenPI. El checkpoint publicado por el usuario lucazanett (`lucazanett/pi05_wiping_bs_low_nf_c25_dom_25hz`) es un ajuste fino de esa política para una tarea concreta de robótica: limpiar o fregar (wiping) sobre un montaje experimental concreto, entrenado con el dataset `lucazanett/new_setup_baseline_low_no_force_25hz`.

El modelo resuelve el problema de la generalización en robótica: en lugar de programar trayectorias, aprende una política que mapea observaciones visuales y de estado del robot a acciones motoras. La relevancia de π₀.₅ radica en su diseño para generalizar a entornos y situaciones no vistas durante el entrenamiento, algo que las políticas robóticas tradicionales no consiguen.

Se trata de un modelo de 4.143.404.816 parámetros (unos 4,1 mil millones) en formato safetensors, con un repositorio de 9,4 GB. El nombre del checkpoint indica condiciones de entrenamiento específicas: baja fuerza (`low_nf`, low no force), una ventana de contexto o configuración `c25`, control `dom` y frecuencia de 25 Hz (`25hz`). No se dispone de información sobre la arquitectura interna detallada, la longitud de contexto en tokens ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA); implementación LeRobot adaptada de OpenPI; detalles internos no disponibles |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia π₀.₅ de Physical Intelligence, una evolución de π₀ orientada a la generalización en entornos abiertos. La implementación disponible es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. Se trata de un modelo Vision-Language-Action, es decir, combina un codificador visual y un modelo de lenguaje para producir acciones motoras directamente, pero la información proporcionada no detalla la arquitectura interna (transformer, mezcla de expertos, etc.) ni el número de tokens de entrenamiento.

El checkpoint concreto ha sido ajustado con el dataset `lucazanett/new_setup_baseline_low_no_force_25hz`, que por su nombre sugiere un montaje experimental nuevo, sin señal de fuerza y con control a 25 Hz. El sufijo `wiping` indica la tarea de limpieza o fregado. No se documentan en la información disponible detalles sobre el proceso de entrenamiento (número de episodios, composición del dataset, uso de RLHF/DPO u otras técnicas).

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales y de estado del robot (política VLA).
- Ejecución de tareas de manipulación robótica, en este caso concreto la tarea de wiping (limpieza/fregado).
- Control a 25 Hz según indica el nombre del checkpoint.
- Generalización a entornos no vistos, según la motivación declarada de π₀.₅.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio especial: no disponible.

## Casos de uso

- Automatización de tareas de limpieza en entornos controlados: el modelo puede ejecutar políticas de wiping sobre superficies en un montaje experimental, sustituyendo la programación manual de trayectorias por una política aprendida.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar cómo se comporta π₀.₅ en una tarea concreta y comparar con otras políticas del ecosistema LeRobot.
- Evaluación de generalización: al estar entrenado con un montaje "nuevo" (`new_setup`), permite medir la capacidad del modelo para adaptarse a configuraciones no vistas previamente.
- Reproducción de experimentos: con el dataset asociado y LeRobot, un investigador puede reentrenar o evaluar la política para validar resultados.
- Desarrollo de pipelines de robótica con LeRobot: el checkpoint se integra con `lerobot-record` y `lerobot-train`, lo que facilita incorporarlo a flujos de trabajo existentes.
- Estudio de control a baja fuerza: el sufijo `low_nf` sugiere un escenario sin señal de fuerza, útil para investigar políticas que operan con información sensorial reducida.
- Base para ajuste fino en tareas similares: al ser un checkpoint especializado, puede servir como inicialización para otras tareas de manipulación con características parecidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,1 mil millones de parámetros y pesos en safetensors (9,4 GB de repositorio), la inferencia en precisión completa requeriría del orden de 8-10 GB de VRAM, aunque este cálculo es orientativo y no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de parámetros podría ser viable en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`) según la model card; otras opciones no disponibles.
- Latencia y throughput estimados: no disponible; el control a 25 Hz sugiere requisitos de tiempo real, pero no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅ (este checkpoint) | 4.143.404.816 | no disponible | VLA, wiping | apache-2.0 | Hugging Face |
| π₀ (Physical Intelligence) | no disponible | no disponible | VLA general | no disponible | OpenPI |
| Políticas ACT en LeRobot | no disponible | no disponible | Imitación robótica | no disponible | LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint está especializado en una tarea concreta (wiping) y un montaje experimental específico; su generalización fuera de ese contexto no está garantizada.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con un dataset propio y limitado, puede heredar los sesgos de esa distribución.
- Riesgo de alucinación: en el contexto de políticas robóticas, el equivalente sería generar acciones no válidas o inseguras fuera de la distribución de entrenamiento; no hay evaluación publicada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo depende de la implementación LeRobot y de OpenPI, cuyas condiciones deben verificarse por separado.
- Para producción: al ser un checkpoint de investigación con 20 descargas y sin benchmarks publicados, no se recomienda su uso en entornos críticos sin una validación exhaustiva.
- El nombre del checkpoint sugiere condiciones de baja fuerza (`low_nf`), lo que puede implicar limitaciones en tareas que requieran control de fuerza preciso.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/lucazanett/pi05_wiping_bs_low_nf_c25_dom_25hz)
- [Blog de Physical Intelligence sobre π₀.₅](https://www.physicalintelligence.company/blog/pi05)
- [Repositorio OpenPI](https://github.com/Physical-Intelligence/openpi)
- [LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Guía de entrenamiento de LeRobot](https://huggingface.co/docs/lerobot/il_robots#train-a-policy)
- [Dataset de entrenamiento](https://huggingface.co/datasets/lucazanett/new_setup_baseline_low_no_force_25hz)
