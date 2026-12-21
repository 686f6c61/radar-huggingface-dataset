# cagataydev/microduck-arena-hill-ratchet

## Resumen

Hill Ratchet es una política de control para robots (policy) desarrollada por el usuario cagataydev para el entorno de simulación MicroDuck Arena de Pollen Robotics. Se trata de un controlador entrenado mediante aprendizaje por refuerzo que resuelve una tarea concreta: escalar una pendiente de ocho grados a lo largo de 1,5 metros con un robot cuadrúpedo simulado, completando el recorrido en el menor tiempo posible y de forma consistente en cinco arranques estándar.

El modelo no es un modelo de lenguaje ni una red neuronal de propósito general: es una política de control exportada en formato ONNX que recibe 61 valores de entrada (observaciones del robot y del entorno) y produce 14 objetivos articulares a 50 Hz. La red se entrenó con PPO sobre 4.096 mundos de simulación en mjlab, partiendo de un actor previo denominado Sock Heist, y posteriormente se congeló y se ajustó mediante búsqueda por entropía cruzada de 15 coeficientes de entrada y motor para este circuito específico.

Su relevancia radica en que documenta un resultado reproducible y verificado en el banco de pruebas oficial de la Arena (1,436 s con 5/5 finalizaciones), con datos de evaluación separados, checksums y un pipeline de reproducción completo. Es un ejemplo de política de locomoción simulada con evaluación rigurosa, aunque su alcance es estrictamente de simulación y no está validada para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control neuronal (actor PPO congelado) con controlador de retroalimentación ajustado por búsqueda; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible en los metadatos; el clip renderizado local se comparte bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor entrenado con PPO (Proximal Policy Optimization) que se transfirió desde un actor previo llamado Sock Heist en la actualización 1200 de PPO. El entrenamiento se realizó en 4.096 mundos de mjlab alojados en Hugging Face Jobs, con una función de recompensa que premia la velocidad hacia delante e incluye un objetivo de frenado independiente. La red resultante se congeló y se sometió a un ajuste posterior mediante búsqueda por entropía cruzada sobre 15 coeficientes de entrada y motor: ajustan la petición de avance, la pose y las lecturas de sensores, las ganancias de patas y cuello, y los desplazamientos articulares.

El controlador de retroalimentación resultante es el mismo para todos los arranques y no utiliza tablas de trayectorias precalculadas. La interfaz es fija: 61 valores de entrada y 14 objetivos articulares de salida a 50 Hz. El marco de entrenamiento (`microduck_rl`) y la geometría simulada provienen de Pollen Robotics, y la evaluación se ejecuta con el evaluador de la Arena (versión 0.7.0, runner 5) sobre Python 3.12.

## Capacidades

- Locomoción cuadrúpeda simulada: escalar una pendiente de ocho grados durante 1,5 metros.
- Control reactivo en bucle cerrado a 50 Hz con 61 entradas y 14 salidas articulares.
- Generalización a perturbaciones de pose y de retardo motor: 63/64 finalizaciones en un panel adicional de Apple silicon.
- Estabilidad en continuaciones de un segundo tras cruzar la línea: 0/5 caídas con comando mantenido y 1/5 con comando liberado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión o audio.

## Casos de uso

- Evaluación comparativa de políticas de locomoción en simulación: la política sirve como referencia reproducible en el evento `hill-climb-1m5` de la Arena, con resultados oficiales y datos de evaluación separados que permiten comparar otras políticas bajo las mismas condiciones.
- Investigación en transferencia de políticas entre tareas: el modelo documenta cómo un actor entrenado para otra tarea (Sock Heist) se reutiliza en un circuito nuevo y se ajusta con búsqueda de coeficientes, un flujo útil para estudiar reutilización de políticas.
- Desarrollo de controladores de retroalimentación sin tablas de trayectorias: el enfoque de ajustar 15 coeficientes de entrada y motor mediante entropía cruzada es aplicable a otros circuitos y sirve como plantilla metodológica.
- Validación de pipelines de simulación y reproducibilidad: los ficheros `evaluation.json`, `paired.json`, `manifest.json` y `SHA256SUMS` permiten verificar resultados y reproducir la evaluación en Linux x86-64 con el runner 5.
- Estudio de robustez ante perturbaciones: el panel de 64 arranques con perturbaciones de pose y retardo motor es un caso práctico para medir la tolerancia del controlador antes de plantear transferencia a hardware.
- Benchmarking de entornos de entrenamiento masivo: el uso de 4.096 mundos en mjlab con Hugging Face Jobs sirve como caso de estudio de escalado de entrenamiento por refuerzo para robótica simulada.
- Docencia y divulgación en robótica simulada: el vídeo de carrera, el replay y el clip renderizado permiten ilustrar conceptos de políticas PPO y evaluación en simulador.

## Benchmarks y rendimiento

| Modelo | Arena | Finalizaciones | Mediana en éxitos | Media en todos los arranques |
|---|---:|---:|---:|---:|
| Hill Ratchet | 1,436 s | 244/256 | 1,435 s | 4,183 s |
| High Step | 1,185 s | 244/256 | 1,435 s | 4,183 s |

Datos adicionales de evaluación:

| Prueba | Resultado |
|---|---|
| Evaluación Linux, cinco arranques estándar | 1,436 s, 5/5 finalizaciones |
| Validación separada | 30/30 finalizaciones, media 1,439 s |
| Panel Apple silicon adicional (64 arranques) | 63/64 finalizaciones, media con penalizaciones 2,359 s |
| Continuación de 1 s, comando mantenido | 0/5 caídas |
| Continuación de 1 s, comando liberado | 1/5 caídas |

Las 256 pruebas comparativas se ejecutaron en simulaciones separadas (arranques 8668201 a 8668456) en Arena 0.7.0, runner 5, Linux x86-64. Según la model card, ambos controladores devolvieron tiempos y resultados idénticos en esos arranques, y la ventaja de High Step en los cinco arranques de la Arena procede de su entrenamiento específico en el circuito. La velocidad de comando seleccionada es de 1,00 m/s, un valor de control independiente de la velocidad real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un `policy.onnx` de tamaño muy reducido (el repositorio ocupa 0,0 GB según los metadatos), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; la evaluación oficial se ejecutó en Linux x86-64 y existe un panel comparativo en Apple silicon.
- Cabe en GPU de consumo: sí, por el tamaño del artefacto; no se detallan modelos concretos.
- Opciones de despliegue: evaluación mediante el CLI de la Arena (`uv run arena score policy.onnx --event hill-climb-1m5`) y ejecución del ONNX con el runner 5 sobre Python 3.12; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: el control opera a 50 Hz (14 objetivos articulares por paso); no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Arena | Finalizaciones (256) | Mediana en éxitos | Media en todos los arranques | Licencia |
|---|---|---:|---:|---:|---:|---|
| Hill Ratchet | Política PPO + ajuste CEM | 1,436 s | 244/256 | 1,435 s | 4,183 s | no disponible |
| High Step | Política de control | 1,185 s | 244/256 | 1,435 s | 4,183 s | no disponible |

Ambos modelos pertenecen al mismo autor y comparten la misma evaluación comparativa. En los 256 arranques adicionales los resultados fueron idénticos; la diferencia en la Arena se atribuye al entrenamiento específico de High Step en el circuito. No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente que la exportación de competición no está validada para robots físicos.
- Específica de un circuito: la política está ajustada para una pendiente de ocho grados y 1,5 metros; no hay evidencia de generalización a otros terrenos o distancias.
- Dependencia del entorno: requiere el runner 5 y la Arena 0.7.0 sobre Python 3.12; los resultados pueden variar con otras versiones.
- Licencia no disponible en los metadatos: no se puede confirmar si el uso comercial de la política está permitido; el clip renderizado se distribuye bajo CC BY-NC-SA 4.0, que excluye el uso comercial.
- Sin datos de sesgo ni de alucinación aplicables, al no ser un modelo de lenguaje; el riesgo relevante es la fragilidad ante perturbaciones no cubiertas por el panel de evaluación.
- El CLI de la Arena busca velocidades de comando para las carreras, por lo que puede seleccionar un ajuste distinto al empleado en la evaluación oficial.
- El repositorio no incluye información sobre parámetros, arquitectura de capas ni cuantizaciones, lo que limita el análisis técnico detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/evaluation.json
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/paired.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/SHA256SUMS
- Resultados oficiales de los cinco arranques: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-hill-ratchet/tree/10cbb0ced2a0859e49b1bf6cafa3b294ba2d652b
- Arena de Pollen Robotics: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABA2MWPTQZBPQ8VWKF9
- Modelo comparado High Step: https://huggingface.co/cagataydev/microduck-arena-high-step/tree/dbad72362ea3bb663fd089e68b2077284bbad481
- Marco de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Retos de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia del clip renderizado: https://creativecommons.org/licenses/by-nc-sa/4.0/
