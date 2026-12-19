# GinDuck/microduck-sock-heist-6m-daily-1-j

## Resumen

microduck-sock-heist-6m-daily-1-j es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo aprende una marcha (gait) que permite al robot desplazarse aproximadamente 6 metros en unos 10 segundos, dentro de la tarea "Sock Heist" del conjunto de retos microduck-challenges.

Se distribuye como un artefacto ONNX (policy.onnx) con el normalizador de observaciones integrado, acompañado de un manifest.json conforme al esquema 2 del manifiesto de políticas de microduck. La política es perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se le indique lo contrario.

Es relevante como ejemplo de flujo completo de entrenamiento RL para robótica con simulación GPU (mjlab-microduck), incluyendo reproducibilidad documentada (commit, seed, checkpoint) y despliegue directo en robot mediante robotctl. El repositorio no contiene pesos de un modelo de lenguaje, sino una política de control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (RL) para control robótico; arquitectura de red neuronal no especificada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control perpetua, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) con normalizador integrado; manifest.json esquema 2 |

Datos adicionales del artefacto: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, tamaño del repositorio 0.0 GB según la plataforma, checkpoint 100, seed 3.

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación GPU usando mjlab-microduck 0.1.0 (commit 1efd853be) sobre la tarea Mjlab-SockHeist6m-MicroDuck del repositorio pollen-robotics/microduck-challenges, rama daily-1, commit 32c69bc64. El entrenamiento se inició el 2026-12-15T07:43:15Z y corresponde al checkpoint 100 con seed 3. El comando de entrenamiento emplea 4096 entornos paralelos y 600 iteraciones máximas del agente, con registro en TensorBoard.

La arquitectura concreta de la red neuronal (capas, activaciones, tamaño) no está documentada en la información disponible. El autor indica que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo seed produce una política comparable, no los mismos pesos. El normalizador de observaciones está embebido en policy.onnx, de modo que el robot debe alimentar observaciones en bruto.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera una marcha continua que recorre aproximadamente 6 metros en unos 10 segundos.
- Política perpetua: se ejecuta de forma indefinida hasta recibir una orden de parada, sin episodios finitos.
- Entrada de 61 dimensiones de observación y salida de 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el artefacto ONNX (no requiere preprocesado externo).
- Despliegue directo en robot mediante el comando robotctl policy load con el identificador del modelo.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Competición de robótica "Sock Heist": la política sirve como participante en las carreras y copas de la Arena de microduck, ejecutándose de forma continua durante toda la prueba.
- Despliegue en robot físico microduck: cargar el modelo en una ranura de política con robotctl y ejecutar la marcha en el hardware real sin reentrenamiento.
- Evaluación de pipelines de RL en simulación: usar el checkpoint como referencia reproducible (commit, seed, configuración de 4096 entornos) para comparar métodos de entrenamiento.
- Desarrollo de controladores por refuerzo: partir de este artefacto ONNX como línea base para entrenar políticas más rápidas o con mayor distancia recorrida en la misma tarea.
- Integración en aplicaciones de seguimiento: el autor menciona QuackPack como aplicación de iPhone para seguir carreras y copas de la Arena, lo que permite usar la política como contenido de demostración en dicha aplicación.
- Validación de despliegue ONNX en robótica: el artefacto sirve para probar el flujo completo de exportación ONNX, manifiesto de política y carga en el daemon robotctl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es cualitativo y aproximado: la marcha recorre "about 10 s over 6 m" (aproximadamente 6 metros en unos 10 segundos), lo que equivale a una velocidad media de alrededor de 0,6 m/s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y la arquitectura de la red no está documentada, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible. El entrenamiento se realizó en simulación GPU con 4096 entornos paralelos, pero no se especifica el hardware utilizado.
- Ejecución en GPU de consumo: no disponible. Dado el reducido tamaño aparente del artefacto ONNX, es plausible su ejecución en CPU o en GPU de gama baja, pero no hay datos que lo confirmen.
- Opciones de despliegue: carga en robot mediante robotctl; inferencia mediante runtime ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de control).
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz por diseño, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (políticas RL para microduck u otros robots cuadrúpedos) con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifican términos de uso, por lo que el uso comercial requiere contactar con el autor.
- Arquitectura y número de parámetros no documentados, lo que dificulta estimar requisitos de cómputo y memoria.
- El entrenamiento no es bit-reproducible: replicar el comando con el mismo seed produce pesos distintos, aunque comparables.
- Rendimiento documentado únicamente de forma aproximada (unos 6 metros en unos 10 segundos); no hay métricas formales de éxito, estabilidad ni robustez.
- Política perpetua sin mecanismo de parada documentado más allá de la orden externa; no se describen comportamientos de recuperación ante caídas o perturbaciones.
- Específica del robot microduck y de la tarea Sock Heist; no es transferible a otros robots ni tareas sin reentrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de validación por parte de la comunidad.
- Sin datos de sesgos, alucinación o idioma por no tratarse de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-j
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
