# DenRakEiw/microduck-git-pull-force-v17r-169007

## Resumen

microduck-git-pull-force-v17r-169007 es una política de control para el robot microduck (plataforma open source de Pollen Robotics), desarrollada por el usuario DenRakEiw y publicada en Hugging Face. Se trata de un fine-tune de la política de "tug of war" de jrubiosainz/microduck-tug-r67-374c7fb2, entrenada mediante aprendizaje por refuerzo y auto juego para gestionar un episodio perpetuo de tira y afloja en simulación.

El modelo es el resultado de una cadena de búsqueda iterativa entre varios autores de la comunidad de microduck (DenRakEiw, jrubiosainz, alinalabaz y GinDuck), combinando una red de copa propia con cintas de acción fijas para cinco episodios de puntuación. El resultado reportado es de 169,00704 cm, la mejor marca de la serie v17r. Se publica el 26 de diciembre de 2026 y no cuenta con descargas ni likes en el momento de la consulta.

Es relevante en el contexto del ecosistema de políticas RL para robots de bajo coste (50 Hz, 61 dimensiones de observación, 14 acciones), donde el formato ONNX y el manifiesto de política de microduck permiten cargarlo directamente en un robot mediante `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política RL (detalles concretos no disponibles; salida ONNX con normalizador integrado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 de microduck) |

## Arquitectura y entrenamiento

La política sigue el formato de microduck: recibe observaciones de 61 dimensiones (crudas; el normalizador está integrado en `policy.onnx`) y emite 14 acciones a 50 Hz. El archivo contiene dos componentes: una red de copa propia entrenada por auto juego con la red de tug of war de DenRakEiw (promedio de checkpoints propios), y cinco cintas de acción fijas para episodios de puntuación que provienen de búsquedas iterativas sobre versiones anteriores de la cadena de modelos (r67, r49, r56, r36, rating-v41 a v43, v20 a v40, etc.).

No se describe ningún componente tipo transformer, MoE o SSM; es una política de RL específica de la tarea. El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde una copia con cambios sin confirmar. No se reportan detalles de hiperparámetros, número de iteraciones ni composición del dataset.

## Capacidades

- Ejecución de una política perpetua de tira y afloja en simulación para el robot microduck.
- Observaciones de 61 dimensiones y 14 acciones a 50 Hz.
- Comportamiento de marcha ("gait") cargable como slot de política mediante `robotctl policy load`.
- Simulación de análisis de canales de comunicación (análisis de texto no disponible; el resultado web de Discord no guarda relación).
- No es un modelo de lenguaje: no tiene tool calling, agentes, visión ni capacidades multilingües.
- Solo simulación; el autor indica explícitamente que no es para un robot real.

## Casos de uso

- Evaluación de políticas de RL para microduck en simulación: cargar la política en el entorno de simulación del repositorio `pollen-robotics/microduck_rl` para reproducir la marca de 169,00704 cm en el episodio de tug of war.
- Investigación sobre auto juego en tareas de control continuo: usar la red de copa como línea base para comparar estrategias de auto juego entre políticas.
- Desarrollo de políticas de locomoción: la política perpetua y la carga por slot sirven como ejemplo de integración con `robotctl`.
- Búsqueda iterativa de políticas: analizar la cadena de dependencias (r67, r49, r56, rating-v41 a v43) como caso de estudio de mejora incremental coordinada entre autores.
- Reproducción de resultados experimentales: con el commit y la rama documentados, un investigador puede intentar reproducir el entrenamiento en el repo `microduck_rl`.
- Validación de formato de política microduck (manifest schema 2): usar el `manifest.json` como referencia para empaquetar nuevas políticas.
- Comparación de checkpoints: evaluar la trayectoria de puntuaciones (168,55780 a 169,05833 cm) para entender la sensibilidad de la búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales en la información disponible. El único dato de rendimiento reportado es la puntuación de la tarea: 169,00704 cm en la métrica de tug of war de la serie v17r.

| Metrica | Valor |
|---|---|
| Puntuacion tug of war (v17r) | 169,00704 cm |
| Mejor semilla referenciada | 169,05833 cm (seed 4, jrubiosainz/microduck-tug-r67-374c7fb2) |
| Semilla 1 | 169,05833 cm |
| Semilla 2 | 169,12675 cm |
| Semilla 3 | 168,82380 cm |
| Semilla 5 | 168,55797 cm |
| Puntuacion de episodio anterior | 168,55780-168,55788 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB (no se publican pesos ni tamaño real).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga en robot/simulador vía `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17r-169007`; el runtime es `policy.onnx` con normalizador integrado. No se documentan vLLM, llama.cpp ni Ollama (no aplican a este tipo de política).
- Latencia y throughput: la política opera a 50 Hz; no se aportan cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación reportada | Licencia | Estado |
|---|---|---|---|---|
| microduck-git-pull-force-v17r-169007 | Política RL (remix) | 169,00704 cm | no disponible | Publicada 2026-12-26 |
| jrubiosainz/microduck-tug-r67-374c7fb2 | Política RL (base del fine-tune) | 169,05833 cm (seed 1) | no disponible | Referenciada |
| alinalabaz/microduck-tug-rating-v43 | Política RL | 168,55795 cm (seed 5) | no disponible | Referenciada |
| jrubiosainz/microduck-tug-r56-c24e33d8 | Política RL | 169,46833 cm (seed 4) | no disponible | Referenciada |

No se dispone de comparativas con modelos fuera de la cadena de microduck.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor indica explícitamente que no es para un robot real.
- Licencia no disponible: no consta permiso para uso comercial ni condiciones de redistribución.
- Tamaño del repositorio informado como 0,0 GB, lo que sugiere que los pesos pueden no estar presentes en el momento de la consulta.
- Entrenamiento exportado desde una copia con cambios sin confirmar, lo que limita la reproducibilidad exacta.
- La métrica reportada (169,00704 cm) depende de un consenso entre autores de la comunidad y no de un protocolo de evaluación externo; la puntuación de la semilla propia es inferior a las de otros modelos referenciados (hasta 169,46833 cm).
- Sin documentación sobre sesgos, idiomas ni contexto (no obstante, no son aplicables a este tipo de política).
- Dependencias de cadenas de modelos previas de terceros (jrubiosainz, alinalabaz, GinDuck) sin acuerdos explícitos de licencia; el autor pide abrir discusión si algún autor lo solicita.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17r-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r67-374c7fb2
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Repositorio de RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
- Referencias de la cadena: https://huggingface.co/alinalabaz/microduck-tug-rating-v43, https://huggingface.co/jrubiosainz/microduck-tug-r56-c24e33d8, https://huggingface.co/jrubiosainz/microduck-tug-r49-0963c7b2
- Resultado web sin relación con el modelo: https://www.facebook.com/fb-answers/understanding-discords-community-guidelines/
