# DenRakEiw/microduck-songkran-duck-roller-0886

## Resumen
`microduck-songkran-duck-roller-0886` es una política de control para el robot educativo microduck de Pollen Robotics, exportada en formato ONNX y publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una red neuronal de control entrenada mediante aprendizaje por refuerzo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz para que el robot se desplace sobre ruedas (rollers) de forma continua.

El modelo se presenta explícitamente como una entrada de arena de simulación ("Arena entry, simulation only, not for a real robot") y como un remix de `jrubiosainz/microduck-roller-d18`. Su funcionamiento se basa en cinco cintas de acción fijas, una por cada semilla oficial, reconocidas a partir de la pose inicial: las semillas 1, 2, 3 y 5 reproducen el modelo base sin cambios, mientras que la semilla 4 corresponde a un entrenamiento propio con un tracker de horizonte deslizante seguido de búsqueda propia.

Los tiempos declarados por el autor son 0,885 s, 0,875 s, 0,880 s, 0,910 s y 0,880 s (media de 0,886 s). La relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes, el tamaño es de 0,0 GB y la licencia no está especificada, por lo que debe tratarse como un experimento de investigación y no como un artefacto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento
El artefacto es una política perpetua para microduck sobre ruedas: 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz. El normalizador de observaciones está incrustado dentro de `policy.onnx`, de modo que la política espera observaciones en bruto. El modelo base declarado es `jrubiosainz/microduck-roller-d18`, que a su vez se construyó sobre `rumezhak/microduck-roller-composite-v1`.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La semilla 4 se obtuvo con un tracker de horizonte deslizante que hizo seguir al pato el movimiento de la ejecución de la semilla 2, seguido de una búsqueda propia; la idea de tracking procede de la model card de `hill-remix-leader5` de rumezhak. Las demás semillas replican el modelo base sin modificación. No se dispone de datos sobre número de pasos de entrenamiento, composición del dataset ni uso de RLHF/DPO (no aplica a este tipo de política).

## Capacidades
- Control locomotor sobre ruedas (rollers) mediante cinco cintas de acción fijas, una por semilla oficial, seleccionadas según la pose inicial.
- Ejecución perpetua: la política funciona de forma continua hasta que se le indica lo contrario.
- Observaciones en bruto de 61 dimensiones y salida de 14 acciones a 50 Hz, con normalizador integrado en el ONNX.
- Integración con el daemon de microduck mediante `robotctl policy load`.
- Respaldo para poses iniciales no reconocidas: entra en juego una red de marcha (walking) antigua del autor, no entrenada sobre rollers.
- No soporta tool calling, function calling, agentes, capacidades multilingües, visión ni audio.

## Casos de uso
- Evaluación de políticas en simulación: el modelo sirve como entrada de arena para comparar tiempos de recorrido entre semillas (0,875 s a 0,910 s) frente a otros participantes.
- Reproducción de experimentos de RL: al fijar las cinco cintas de acción, se puede auditar la reproducibilidad del benchmark oficial de microduck sobre rollers.
- Estudio de técnicas de tracking: la semilla 4 demuestra el uso de un tracker de horizonte deslizante para imitar el movimiento de otra ejecución, útil como referencia metodológica.
- Pruebas de carga de políticas en el daemon: sirve para validar el pipeline `robotctl policy load` y el formato de manifiesto schema 2 en un entorno controlado.
- Análisis de detección de pose inicial: el mecanismo de selección de cinta a partir de la pose de arranque puede estudiarse como caso de clasificación implícita en políticas reactivas.
- Base para remezclas: dado que es un derivado de `microduck-roller-d18`, puede utilizarse como punto de partida para experimentos de fine-tuning en el repositorio `pollen-robotics/microduck_rl`.

## Benchmarks y rendimiento
El autor publica tiempos de recorrido por semilla en simulación:

| Semilla | Tiempo | Origen |
|---|---|---|
| 1 | 0,885 s | Replica de `jrubiosainz/microduck-roller-d18` |
| 2 | 0,875 s | Replica de `jrubiosainz/microduck-roller-d18` |
| 3 | 0,880 s | Replica de `jrubiosainz/microduck-roller-d18` |
| 4 | 0,910 s | Entrenamiento propio (tracker + búsqueda) |
| 5 | 0,880 s | Replica de `jrubiosainz/microduck-roller-d18` |
| Media | 0,886 s | — |

El autor señala que su semilla 4 (0,910 s) es más lenta que la mejor semilla 4 pública (0,890 s). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detallan parámetros, pero por la naturaleza de la tarea (observación de 61 dimensiones, 14 acciones, 50 Hz) se trata previsiblemente de una red pequeña ejecutable en CPU.
- GPU recomendadas: no disponible; no se especifican requisitos.
- Cabe en GPU de consumo: no disponible; no se indica, aunque el formato ONNX y la baja dimensionalidad de entrada/salida sugieren que sí.
- Opciones de despliegue: runtime ONNX y el daemon de microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-roller-0886`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz por requisito del entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Licencia | Disponibilidad | Resultado declarado |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-songkran-duck-roller-0886` | Política RL remix | 61-D / 14 acciones a 50 Hz | no disponible | HF (0 descargas, 0 likes) | Media 0,886 s |
| `jrubiosainz/microduck-roller-d18` | Política RL base | no disponible | no disponible | HF | Replicado en semillas 1, 2, 3 y 5 |
| `rumezhak/microduck-roller-composite-v1` | Política RL compuesta | no disponible | no disponible | HF | Base del anterior |
| `hill-remix-leader5` (rumezhak) | Política RL remix | no disponible | no disponible | HF | Inspiración del tracker |

No se dispone de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias
- Solo para simulación: el autor indica explícitamente que no está pensado para un robot real.
- Trabajo en progreso y en gran medida un remix: cuatro de las cinco semillas reproducen el modelo base sin cambios.
- Peor rendimiento que la mejor entrada pública en la semilla 4 (0,910 s frente a 0,890 s).
- La red de respaldo para poses iniciales no reconocidas no fue entrenada sobre rollers, por lo que su comportamiento en esos casos es incierto.
- Exportado desde un checkout con cambios sin confirmar, lo que dificulta la reproducibilidad exacta del entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sin datos de sesgos, alucinación ni limitaciones de idioma (no aplican a una política de control), pero tampoco hay información sobre robustez ante perturbaciones.
- Cero descargas y cero likes: sin evidencia de validación por parte de la comunidad.
- El autor pide que cualquier autor afectado abra una discusión si tiene objeciones, lo que indica que la situación de atribución y permisos no está cerrada.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-roller-0886
- Modelo base: https://huggingface.co/jrubiosainz/microduck-roller-d18
- Modelo base del anterior: https://huggingface.co/rumezhak/microduck-roller-composite-v1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; URL no disponible en la información proporcionada)
- Referencia de la idea de tracking: model card de `hill-remix-leader5` de rumezhak (URL no disponible en la información proporcionada)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible en la información proporcionada)
