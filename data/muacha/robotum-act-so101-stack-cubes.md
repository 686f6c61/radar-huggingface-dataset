# muacha/robotum-act-so101-stack-cubes

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica desarrollada originalmente por el equipo de LeRobot (Hugging Face) y entrenada aquí por el usuario muacha sobre el conjunto de datos simulado `robotum-sim-so101-stack-cubes`. El modelo resuelve la tarea de apilar cubos (stack cubes) y su rasgo distintivo es que ha sido entrenado con entradas "embodiment-free": únicamente las tres cámaras embomask (320×240) y un estado TCP canónico de 20 dimensiones, sin información específica del robot. La idea es que el mismo modelo pueda ejecutarse en distintos robots (DK-1 o SO-101) traduciendo las acciones TCP canónicas predichas a comandos articulares mediante la cinemática inversa (IK) de cada plataforma.

El modelo cuenta con 51.646.100 parámetros (unos 51,6 millones) y se distribuye en formato safetensors dentro de la librería LeRobot, con un tamaño de repositorio de 0,2 GB. Se entrenó sobre 50 episodios del dataset simulado mencionado y se evaluó en bucle cerrado sobre 10 escenas de test retenidas por robot.

La relevancia actual del modelo es doble: por un lado, ilustra el enfoque de políticas "cross-embodiment" o independientes del cuerpo robótico; por otro, los resultados publicados son un caso de estudio de fracaso: 0 % de éxito tanto en zero-shot cross-embodiment (DK-1) como en el propio embodiment de entrenamiento (SO-101). Es, por tanto, un artefacto útil como referencia metodológica y negativa, no como política lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación con transformer y decodificación por chunks de acciones |
| Parámetros totales | 51.646.100 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot: un transformer que, a partir de observaciones visuales y de estado, predice secuencias ("chunks") de acciones futuras en lugar de una única acción por paso, lo que reduce el error de compounding y suaviza el control. En esta variante concreta, las entradas son exclusivamente las tres cámaras embomask a resolución 320×240 y el estado TCP canónico de 20 dimensiones; las salidas son acciones TCP canónicas (posición, rotación 6D y cierre por brazo), que cada robot traduce a articulaciones mediante su propia IK.

El entrenamiento utilizó los 50 episodios de entrenamiento del dataset simulado `muacha/robotum-sim-so101-stack-cubes`. No se documentan en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (poco habituales en políticas de imitación). La innovación declarada es precisamente el diseño "embodiment-free": eliminar cualquier señal dependiente del robot para permitir transferencia entre plataformas.

## Capacidades

- Predicción de acciones robóticas en espacio TCP canónico (posición, rotación 6D y cierre de pinza por brazo) a partir de observaciones visuales y de estado.
- Control de manipulación para la tarea concreta de apilar cubos (stack cubes) en simulación.
- Entrada multimodal limitada: tres cámaras embomask (320×240) más estado TCP de 20 dimensiones.
- Ejecución potencial cross-embodiment: las acciones TCP canónicas permiten, en teoría, ejecutar en DK-1 o SO-101 mediante la IK de cada robot.
- Inferencia en bucle cerrado a ≥10 Hz con 3 cámaras sobre una GPU de portátil RTX A3000.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades lingüísticas: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Investigación en políticas cross-embodiment: sirve como línea base reproducible para estudiar por qué la abstracción TCP canónica no basta para transferir una política entre robots; los resultados publicados (0 % en ambos robots) son un punto de partida para análisis de fallos.
- Estudio de fallos en imitación con pocos datos: con solo 50 episodios, el modelo permite analizar sobreajuste, colapso de política y sensibilidad a la distribución de escenas de test.
- Referencia metodológica para pipelines LeRobot: el repositorio de código asociado (runner de evaluación y de robot real) puede reutilizarse como plantilla para entrenar y evaluar otras políticas ACT sobre datasets propios.
- Pruebas de integración de IK: útil para validar la cadena "acción TCP canónica → IK → comandos articulares" en DK-1 y SO-101 antes de invertir en políticas mejores.
- Docencia y divulgación: ejemplo claro de que una arquitectura razonable y una abstracción de embodiment no garantizan éxito; útil en cursos de aprendizaje por imitación.
- Benchmark interno de infraestructura: con 51,6 M de parámetros y 0,2 GB, permite medir latencia y throughput de despliegue en GPUs consumer sin coste elevado.
- No se recomienda su uso en aplicaciones reales de manipulación: el 0 % de éxito en bucle cerrado lo desaconseja para cualquier despliegue productivo.

## Benchmarks y rendimiento

Resultados publicados en la model card (bucle cerrado, simulación, 10 escenas de test retenidas por robot):

| Ejecutado en | Configuración | Éxito |
|---|---|---|
| DK-1 | Zero-shot cross-embodiment | 0 % |
| SO-101 | In-embodiment | 0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni tiene sentido aplicarlos a una política robótica. Tampoco se documentan métricas de éxito en entrenamiento ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,646 M de parámetros en FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que la VRAM necesaria es muy reducida (del orden de 1-2 GB incluyendo activaciones y las tres cámaras).
- GPU recomendadas: el autor reporta inferencia a ≥10 Hz con 3 cámaras en una RTX A3000 (portátil). Cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; A100/H100 no son necesarias.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes; también en portátiles con GPU dedicada modesta.
- Opciones de despliegue: la librería LeRobot y el runner del repositorio del autor (https://github.com/muayad-chalabi/robotum-embodiment-free-sim). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ≥10 Hz con 3 cámaras en RTX A3000 según la model card; no se publican cifras adicionales de throughput ni latencia por componente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotum-act-so101-stack-cubes (este modelo) | 51,6 M | No disponible | Apilar cubos, cross-embodiment | Apache 2.0 | Hugging Face (0 descargas) |
| ACT original de LeRobot | No disponible en la información | No disponible | Políticas de imitación genéricas | Apache 2.0 | Hugging Face / GitHub LeRobot |
| Otras políticas de imitación (p. ej. Diffusion Policy) | No disponible | No disponible | Manipulación por imitación | Varía | Repositorios académicos |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad. Cualquier comparación de éxito en tarea requeriría evaluar cada política sobre el mismo dataset y protocolo.

## Limitaciones y advertencias

- Rendimiento nulo en evaluación: 0 % de éxito tanto en zero-shot cross-embodiment (DK-1) como in-embodiment (SO-101); no es apto para uso real.
- Entrenado con solo 50 episodios simulados: alta probabilidad de sobreajuste y de colapso de política; la varianza entre escenas de test no se documenta.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse únicamente en simulación con una tarea concreta (apilar cubos) no generalizará a otras tareas, objetos ni condiciones de iluminación.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incoherentes o inseguras al ejecutarse en un robot real.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el mal rendimiento hace inviable cualquier despliegue productivo.
- Caveat importante para producción: la cadena de ejecución depende de la IK de cada robot; errores en la IK o en la calibración de cámaras embomask pueden agravar el fallo. No se documentan pruebas en robot real más allá de la evaluación simulada.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad ni mantenimiento conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-so101-stack-cubes
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-so101-stack-cubes
- Código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
- LeRobot (librería base): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
