# DenRakEiw/microduck-sockrates-v20-remix-4373

## Resumen
`microduck-sockrates-v20-remix-4373` es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. Se trata de un "remix" de trayectorias: en lugar de una política entrenada de cero, el modelo almacena cinco cintas de acciones fijas, una por cada semilla oficial de una competición interna, que se seleccionan reconociendo la pose inicial del robot. El objetivo es completar la tarea "sock heist" (recoger un calcetín) en el menor tiempo posible, y esta versión logra 4,373 s, mejorando ligeramente los tiempos de su modelo base, `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` (4,380 s).

El modelo se presenta como una entrada de competición para simulación, no apta para un robot real según el propio autor. La relevancia es acotada a un nicho muy específico: robótica minorista y研究和 de políticas de locomoción de código abierto en 61-D de observación y 14 acciones a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política exportada en ONNX para el framework `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 de manifiesto de políticas microduck) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna de la red neuronal (capas, tipo de red, número de parámetros). La política se distribuye como `policy.onnx` con el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor debe entregar observaciones sin procesar. La interfaz del entorno es de 61 dimensiones de observación, 14 acciones discretas o continuas y una frecuencia de control de 50 Hz.

El entrenamiento parte de un modelo base (`jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8`) y se ha afinado mediante búsqueda propia del autor sobre cinco cintas de acciones fijas. El código de entrenamiento procede del repositorio `pollen-robotics/microduck_rl`, en la rama `denrakeiw-070`, commit `6c0b5d452`, y el autor indica que fue exportado desde una copia con cambios sin confirmar. No se especifican volúmenes de datos ni uso de RLHF o DPO.

## Capacidades
- Ejecución de locomoción bípeda en 5 semillas oficiales, con selección de cinta una vez reconocida la pose inicial.
- Tarea "sock heist": recoger un calcetín en el entorno simulado microduck.
- Política perpetua: ejecuta un patrón de marcha de forma continua hasta recibir una orden de parada.
- Inferencia determinista al estar compuesta por trayectorias fijas (no se describe capacidad de generalizar a estados nuevos).
- Carga directa mediante el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-sockrates-v20-remix-4373`.
- No hay capacidades de visión, lenguaje, tool calling, agentes ni multilingües descritas en la información disponible.

## Casos de uso
- Reproducción de investigaciones de locomoción bípeda: sirve como referencia de política perpetua y determinista para comparar estrategias de marcha con los tiempos reportados (4,373 s).
- Participación en arenas o competiciones simuladas de microduck: la selección por semilla permite evaluar trayectorias competitivas por vía de `robotctl`.
- Banco de pruebas de software de simulación: permite validar la carga de manifiestos (`manifest.json`, esquema 2) y la ejecución de `policy.onnx` en un entorno de desarrollo.
- Integración como baseline en proyectos de RRHH de redes de locomoción: al ser una cinta fija, deja clara la línea base de tiempos frente a políticas aprendidas desde cero.
- Documentación interna de un equipo de robótica: sirve como ejemplo de finetune con mezcla de autores y atribución de linaje de modelos.
- Uso educativo sobre normalización de observaciones: al llevar el normalizador integrado en el ONNX, permite mostrar cómo se adaptan las salidas brutas del robot al formato de entrada esperado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible aparte de los tiempos de finalización por semilla del propio evento, que se detallan a continuación:

| Semilla | Tiempo previo (s) | Tiempo versión 20 (s) |
|---|---|---|
| 1 | 4,215 | 4,210 |
| 2 | 4,680 | 4,670 |
| 3 | 4,285 | 4,275 |
| 4 | 4,345 | 4,340 |
| 5 | 4,375 | 4,370 |

El tiempo de referencia del modelo base `jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8` es 4,380 s y el de `rumezhak/microduck-sock-heist-composite-v21` es 4,480 s.

## Requisitos de hardware
- VRAM estimada: no disponible; la red es una política de dimensión reducida (61-D de entrada, 14 acciones) que presumiblemente ocupa unos pocos megabytes, pero el tamaño exacto del ONNX no se informa.
- GPU recomendadas: no disponible; microduck está orientado a control en tiempo real de un robot pequeño de bajo voltaje, no a cómputo en GPU de datacenter.
- Cabeza en GPU de consumo: no hay datos concluyentes; el tamaño de 0,0 GB reportado sugiere un repositorio muy pequeño, pero no informa del ONNX.
- Opciones de despliegue: `robotctl policy load` sobre un robot microduck (entorno `pollen-robotics`), o inferencia ONNX con cualquier runtime compatible (onnxruntime, etc.), aunque solo el comando `robotctl` aparece documentado.
- Latencia y throughput: inferencia a 50 Hz (20 ms por paso), al ser la frecuencia de control declarada del entorno.

## Comparativa con modelos similares
| Modelo | Parámetros | Formato | Tiempo (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-sockrates-v20-remix-4373 | no disponible | ONNX + manifest | 4,373 | no disponible | HF |
| jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8 | no disponible | no disponible | 4,380 | no disponible | HF |
| DenRakEiw/microduck-sockrates-v17-remix-4466 | no disponible | no disponible | 4,680 (semilla 2, antes de esta versión) | no disponible | HF |
| rumezhak/microduck-sock-heist-composite-v21 | no disponible | no disponible | 4,480 | no disponible | HF |

Las cifras anteriores corresponden a los tiempos que cita la model card; no se ha podido obtener información detallada de arquitectura o parámetros de los modelos comparados.

## Limitaciones y advertencias
- El propio autor declara que es una entrada de arena "simulation only, not for a real robot".
- Modelo compuesto por cinco cintas fijas: fuera de las cinco semillas oficiales no generaliza; según la card, desde otra pose inicial recurre a una red antigua llamada `songkran-duck_6027` que camina sin completar la tarea.
- Licencia no declarada: no hay permiso explícito de uso comercial.
- Idiomas: no aplica; es un modelo de control robótico.
- Sesgo de origen: la trayectoria hereda decisiones de diseños de varios autores (jrubiosainz, rumezhak, alinalabaz, dafrost22), y el autor solicita que cualquier autor afectado abra una discusión; podría haber incertidumbre sobre los derechos de redistribución.
- Código de entrenamiento exportado desde un checkout con cambios no confirmados (commit `6c0b5d452`), sin recetas de datos ni detalles de cómputo, lo que dificulta su reproducción.
- Riesgo de alucinación no aplica: no es un modelo generativo de lenguaje.
- Cero descargas y cero likes en el momento de escribir la ficha; no hay comunidad que haya validado las cifras de rendimiento fuera del propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-sockrates-v20-remix-4373
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sock-heist-relay98-remix-2e60e8b8
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Especificación de manifiesto: `docs/policy-manifest.md` del repositorio del daemon
