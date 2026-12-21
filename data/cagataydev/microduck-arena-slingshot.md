# cagataydev/microduck-arena-slingshot

## Resumen

Slingshot es una política de control robótico en formato ONNX desarrollada por el usuario cagataydev para la competición MicroDuck Arena, concretamente para la prueba "2 m Roller Sprint" en simulación. El modelo actúa como especialista de trayectoria: optimiza las cinco salidas puntuables del circuito y, en estados no familiares, delega en un controlador de realimentación aprendido (Edge Control) del mismo autor.

La política recibe una observación estándar de 61 valores (gravedad proyectada, ángulos articulares medidos y acciones previas) y emite 14 objetivos articulares a 50 Hz. Su resultado oficial en la Arena es de 1,420 s con 5/5 llegadas a meta, aunque en 256 salidas no vistas iguala a Edge Control (255/256 llegadas, mediana de 2,310 s), lo que indica que la ventaja oficial depende de las trayectorias usadas en entrenamiento.

Es relevante como ejemplo de política híbrida (búsqueda de trayectoria fuera de línea más controlador reactivo de respaldo) para robótica simulada, y por su empaquetado reproducible en ONNX con manifiesto, checksums y datos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal en ONNX con búsqueda de horizonte decreciente (receding-horizon cross-entropy search) para optimizar secuencias de 14 objetivos motores; respaldo mediante controlador de realimentación Edge Control |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 valores de entrada y salida de 14 objetivos articulares a 50 Hz |
| Tipos de cuantizacion | No disponible (exportación ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible (la model card no especifica licencia del modelo; el vídeo local se distribuye bajo CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política se entrenó con búsqueda de entropía cruzada de horizonte decreciente (receding-horizon cross-entropy search) sobre secuencias de 14 objetivos motores dentro del modelo físico de la Arena. Las cinco salidas puntuables formaron parte del entrenamiento, de modo que el modelo memoriza trayectorias para esos estados iniciales concretos.

En cada paso de control, la política ONNX compara la gravedad proyectada, los ángulos articulares medidos y las acciones previas con las observaciones de entrenamiento. Si la distancia ponderada es inferior a 0,003, aplica la acción demostrada más cercana; en cualquier otro estado, recurre al controlador de realimentación Edge Control. La única entrada es la observación estándar. El marco de entrenamiento y la geometría simulada provienen de Pollen Robotics (`microduck_rl`), con Python 3.12 y runner versión 5.

## Capacidades

- Control de locomoción en simulación para el evento roller-sprint-2m de MicroDuck Arena.
- Salida de 14 objetivos articulares a 50 Hz a partir de una observación de 61 valores.
- Conmutación automática entre acción memorizada (distancia ponderada < 0,003) y controlador de realimentación de respaldo.
- Ejecución determinista en inferencia mediante exportación ONNX.
- Reproducibilidad verificable con manifiesto, checksums SHA256 y ficheros de evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en MicroDuck Arena: ejecutar `uv run arena score policy.onnx --event roller-sprint-2m` para obtener la puntuación oficial del evento y comparar variantes de política.
- Investigación en optimización de trayectorias: usar la política como línea base para estudiar cómo la búsqueda de entropía cruzada sobre secuencias de 14 motores se traduce en tiempos de carrera.
- Desarrollo de controladores híbridos: emplear el esquema memorización más respaldo como plantilla para políticas que combinan trayectorias optimizadas con control reactivo en estados no vistos.
- Validación de pipelines de simulación: aprovechar `evaluation.json`, `manifest.json` y `SHA256SUMS` para comprobar reproducibilidad entre máquinas (Linux x86-64 y Apple silicon).
- Análisis de robustez: reproducir las extensiones de un segundo tras la línea de meta para medir inclinaciones superiores a 60° con el comando mantenido o liberado.
- Benchmarking de políticas de robótica simulada: comparar Slingshot frente a Edge Control en las 256 salidas no vistas (49051307 a 49051562) con resultados emparejados en `frozen.json`.

## Benchmarks y rendimiento

| Modelo | Arena | Llegadas | Mediana en éxitos | Media en todas las salidas |
|---|---:|---:|---:|---:|
| Edge Control | 2,307 s | 255/256 | 2,310 s | 2,459 s |
| Slingshot | 1,420 s | 255/256 | 2,310 s | 2,459 s |

Resultados adicionales publicados:

| Prueba | Resultado |
|---|---|
| Evaluación Linux, 5 salidas estándar | 1,420 s, 5/5 llegadas |
| Validación separada, 256 salidas | 254/256 llegadas, media 2,601 s |
| Prueba en Apple silicon, 64 salidas | 64/64 llegadas, media 2,309 s con penalizaciones |
| Extensiones de 1 s tras meta, inclinación > 60° | 5/5 con comando mantenido; 5/5 con comando liberado |

Las pruebas de 256 salidas se ejecutaron en Arena 0.7.0, runner 5, sobre Linux x86-64, con ambas políticas congeladas antes del test. La media incluye la penalización de tiempo por salida fallida. El comando forward seleccionado es de 0,30 m/s (entrada de control, independiente de la velocidad real).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX pequeño, ejecutable en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia.
- Compatibilidad con GPU de consumo: sí, por tamaño del artefacto, aunque no se publica requisito específico.
- Opciones de despliegue: runtime ONNX dentro del evaluador de Arena (`uv run arena score policy.onnx --event roller-sprint-2m`), con Python 3.12 y runner versión 5.
- Latencia y throughput: no disponibles; la salida se emite a 50 Hz según la especificación del entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Arena | Llegadas (256 salidas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Slingshot | Política ONNX con respaldo Edge Control | 61 valores / 14 objetivos a 50 Hz | 1,420 s | 255/256 | No disponible | Hugging Face |
| Edge Control | Política ONNX de realimentación | No disponible en esta ficha | 2,307 s | 255/256 | No disponible | Hugging Face |

No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo validada en simulación: la model card indica explícitamente que no ha sido validada para robots físicos.
- La ventaja oficial (1,420 s frente a 2,307 s) es específica de las cinco salidas usadas en entrenamiento; en 256 salidas no vistas iguala a Edge Control.
- En estados no familiares el comportamiento depende casi por completo del controlador de respaldo, con tiempos medios de 2,601 s en la validación separada.
- Se observaron inclinaciones superiores a 60° en todas las extensiones de un segundo tras la meta; ninguna prueba establece estabilidad en hardware.
- Licencia del modelo no especificada; el vídeo local está bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- No es un modelo de lenguaje: no tiene capacidades multilingües, de generación de texto ni de razonamiento general.
- Los resultados dependen de la versión del entorno (Arena 0.7.0, runner 5) y de la máquina empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-slingshot
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/SHA256SUMS
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/frozen.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-slingshot/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-slingshot/tree/56edd20e6b7e5fd174a3093604885d1a207feda1
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABCBMHDG6WADCT1JHSN
- Política Edge Control: https://huggingface.co/cagataydev/microduck-arena-edge-control/tree/34aac6d992efa00fdfba4ffef2408790ad251531
- Marco de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Reto MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
