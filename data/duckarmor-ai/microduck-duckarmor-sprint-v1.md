# duckarmor-ai/microduck-duckarmor-sprint-v1

## Resumen

duckarmor-sprint-v1 es una política de aprendizaje por refuerzo (RL) para el robot cuadrúpedo de código abierto Microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador de locomoción que, dado un vector de observación de 61 dimensiones, emite 14 acciones a 50 Hz para hacer que el robot avance en una tarea de sprint de 2 metros. El autor es duckarmor-ai, un proyecto que comercializa kits de armadura imprimibles en 3D para el Microduck.

El modelo se distribuye como `policy.onnx` con el normalizador de observaciones integrado en el propio grafo ONNX, más un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon de Microduck. Se entrenó con el framework mjlab-microduck 0.1.0 sobre el reto `Mjlab-Sprint2m-MicroDuck` del repositorio microduck-challenges, con 4096 entornos paralelos, 1500 iteraciones y semilla 42, y se publica en el checkpoint 750.

Su relevancia es acotada pero clara para la comunidad de robótica: demuestra un flujo de trabajo reproducible de extremo a extremo (entrenamiento con mjlab, exportación a ONNX, carga en un slot de política del daemon mediante `robotctl`) y ofrece una política perpetua lista para desplegar en hardware real sin reentrenamiento. El repositorio de Hugging Face ocupa 0.0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar presentes o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal) exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observación de 61 dimensiones por paso, control a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de Microduck) |

## Arquitectura y entrenamiento

La política se entrenó mediante aprendizaje por refuerzo en simulación con mjlab-microduck 0.1.0 (commit 1efd853be), un entorno de simulación física orientado a robótica. La tarea `Mjlab-Sprint2m-MicroDuck` optimiza una recompensa de avance (`forward_reward` 3.0) para recorrer 2 metros. El entrenamiento empleó 4096 entornos paralelos, 1500 iteraciones máximas, semilla 42 y registro en TensorBoard con el nombre de ejecución `duckarmor_sprint_v1`, partiendo del código del repositorio microduck-challenges en el commit 7b94c73b6. El checkpoint publicado es el 750.

La política es "perpetua": no tiene condición de terminación por sí misma y sigue generando acciones hasta que el daemon la descarga o la sustituye. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones crudas de 61 dimensiones y recibe 14 acciones. La arquitectura concreta de la red (capas, activaciones, tamaño) no se detalla en la model card. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control de locomoción cuadrúpeda del robot Microduck: genera una marcha de sprint a partir de observaciones de 61 dimensiones.
- Salida de 14 acciones a 50 Hz, compatible con el bucle de control del daemon de Microduck.
- Política perpetua: mantiene la marcha indefinidamente hasta que se le indique lo contrario.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración.
- Carga directa en un slot de política del daemon mediante `robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-sprint-v1`.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Demostración de sprint en el Microduck: cargar la política en un slot del daemon y ejecutar la marcha para validar el rendimiento de locomoción del robot en una pista de 2 metros.
- Pruebas de integración del daemon: usar la política como referencia para verificar que el pipeline `robotctl` → ONNX → bucle de control a 50 Hz funciona correctamente con observaciones crudas.
- Punto de partida para ajuste fino: emplear el checkpoint 750 como inicialización para entrenar variantes con otras recompensas (giros, terrenos, velocidades) en mjlab-microduck.
- Reproducción de experimentos de RL: seguir el comando documentado con `uv sync` y los mismos commits para obtener una política comparable y estudiar la varianza entre ejecuciones.
- Benchmark interno de políticas: comparar esta política de sprint con otras políticas cargadas en slots distintos del mismo robot para evaluar tiempo de recorrido y estabilidad.
- Kits educativos y de robótica: integrar la política en talleres o kits de armadura imprimible en 3D de DuckArmor para que los usuarios vean locomoción RL funcionando en hardware real sin entrenar.
- Validación de exportación ONNX: servir como caso de prueba de que el normalizador embebido y el manifiesto de esquema 2 se interpretan correctamente en el daemon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la tarea optimiza `forward_reward` 3.0 y que el entrenamiento alcanzó el checkpoint 750, sin métricas finales de recompensa, velocidad ni tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se detalla el número de parámetros. Al ser una política de control a 50 Hz, es previsible que la inferencia sea muy ligera, pero no hay datos confirmados.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 4096 entornos paralelos, lo que requiere una GPU de gama alta (tipo A100/H100 o similar), aunque el autor no especifica el hardware empleado.
- Cabe en GPU de consumo: no confirmado; por la naturaleza de la tarea es probable que sí, pero no hay información que lo respalde.
- Opciones de despliegue: daemon de Microduck con `robotctl policy load`; el artefacto es ONNX, por lo que puede ejecutarse con cualquier runtime ONNX (ONNX Runtime, etc.) en el propio robot o en un equipo externo.
- Latencia y throughput estimados: no disponibles; el bucle de control opera a 50 Hz (20 ms por paso), pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables del ecosistema Microduck ni de otros modelos de la misma categoría en la información proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duckarmor-sprint-v1 | Política RL ONNX para Microduck | no disponible | no aplica (obs. 61-D) | no disponible | Hugging Face |
| Alternativas Microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- La política está entrenada para una única tarea (sprint de 2 metros) y un único robot (Microduck); no se garantiza su transferencia a otras morfologías o terrenos.
- El entrenamiento no es bit-reproducible: la misma semilla produce políticas comparables, no idénticas, lo que complica la auditoría exacta de resultados.
- No hay métricas publicadas de rendimiento (recompensa final, velocidad, estabilidad), por lo que no se puede evaluar su calidad frente a otras políticas.
- El repositorio figura con 0.0 GB y 0 descargas; conviene verificar que los artefactos (`policy.onnx`, `manifest.json`) están realmente disponibles antes de integrarla.
- Al ser una política perpetua, requiere que el daemon gestione explícitamente su descarga o sustitución; no termina por sí sola.
- No hay información sobre sesgos, alucinación o idiomas porque no es un modelo de lenguaje; esas categorías no aplican.
- La documentación del manifiesto remite a `docs/policy-manifest.md` del repositorio del daemon, que no se incluye en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-sprint-v1
- Repositorio Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Kits de armadura DuckArmor: https://duckarmor.ai/microduck-armor
