# lakshyajain06/ultra-yor-act-handover

## Resumen

Ultra-yor-act-handover es un artefacto de robótica publicado en Hugging Face por el usuario lakshyajain06 bajo el pipeline `robotics`. No se trata de un modelo de lenguaje, sino de un conjunto de políticas de control visual basadas en ACT (Action Chunking Transformer) para los robots bimanuales Ultra y YOR, orientadas a tareas de handover (transferencia de objetos entre brazos o entre robots). El repositorio incluye una auditoría de reinicio de simulación (`evaluation/recorded_starts.json`) que resume los estados iniciales registrados para cada dirección de handover y permite reproducir el estado del simulador a partir de un episodio de entrenamiento por dirección.

La información pública disponible es extremadamente escasa: cero descargas, cero likes, sin licencia declarada, sin idiomas declarados y una model card de apenas dos frases. No se especifican parámetros, arquitectura detallada, contexto, cuantizaciones ni formatos de pesos. Por tanto, esta ficha debe leerse como una descripción de un artefacto de investigación en robótica, no como la de un modelo de propósito general evaluable con los criterios habituales de LLM.

Su relevancia actual es limitada y circunscrita al ámbito de la manipulación bimanual y el aprendizaje por imitación: documenta políticas ACT separadas por robot y por dirección de handover, junto con un mecanismo de auditoría de estados iniciales que facilita la reproducibilidad de experimentos en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), políticas visuales separadas para robots bimanuales Ultra y YOR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card únicamente indica que Ultra y YOR son robots bimanuales con políticas ACT visuales separadas. ACT (Action Chunking Transformer) es una arquitectura de aprendizaje por imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales, habitualmente entrenada con datos de teleoperación. No se especifica el número de parámetros, la resolución o codificador visual, el tamaño de los chunks de acción, ni la composición del dataset de entrenamiento.

El repositorio incluye una auditoría de reinicio de simulación (`evaluation/recorded_starts.json`) que resume los estados iniciales registrados para cada dirección de handover e identifica un episodio de entrenamiento por dirección para reproducir el estado inicial del simulador. Este es el único detalle técnico concreto disponible y sugiere un flujo de evaluación en simulación con condiciones iniciales controladas. No hay información sobre RLHF, DPO ni sobre innovaciones técnicas adicionales.

## Capacidades

- Control robótico bimanual mediante políticas ACT visuales para los robots Ultra y YOR.
- Ejecución de tareas de handover en ambas direcciones, con políticas separadas por robot y por dirección.
- Predicción de acciones a partir de observaciones visuales en entornos simulados.
- Reproducibilidad de estados iniciales de simulación mediante el registro de arranques auditados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de experimentos de handover: usar `evaluation/recorded_starts.json` para restaurar el estado inicial del simulador correspondiente a cada dirección y repetir la evaluación con condiciones idénticas.
- Investigación en manipulación bimanual: comparar el comportamiento de las políticas ACT separadas de Ultra y YOR en tareas de transferencia de objetos.
- Aprendizaje por imitación: servir como referencia de pipeline ACT visual aplicado a robots bimanuales con múltiples políticas especializadas.
- Auditoría de datos de entrenamiento: el registro de episodios por dirección permite rastrear qué episodio origina cada estado inicial y detectar desajustes entre entrenamiento y evaluación.
- Docencia y divulgación en robótica: ejemplo mínimo de estructura de repositorio con políticas por robot, evaluación en simulación y trazabilidad de estados iniciales.
- Base para extensión a nuevos objetos o direcciones de handover: replicar el esquema de política separada por dirección para añadir nuevas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al no conocerse el tamaño del modelo ni el codificador visual.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con los datos publicados.
- Opciones de despliegue: no se documentan; por el pipeline `robotics` y el uso de ACT, el despliegue típico sería mediante el stack de entrenamiento e inferencia asociado a políticas ACT en simulación, no mediante servidores de inferencia de LLM como vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de políticas ACT bimanuales para handover con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Información pública mínima: la model card no documenta arquitectura detallada, datos de entrenamiento, métricas ni limitaciones.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni modificación; debe contactarse con el autor antes de cualquier uso productivo.
- Sesgos conocidos: no documentados; en robótica por imitación los sesgos provienen de la distribución de demostraciones, que aquí se desconoce.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero existe riesgo de generalización deficiente fuera de los estados iniciales registrados.
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; el alcance se limita a las tareas y direcciones de handover documentadas.
- Dependencia de la simulación: la evaluación se apoya en estados iniciales registrados, por lo que los resultados fuera de esos estados no están validados.
- Sin evidencia de uso en hardware real: no se documenta transferencia sim-to-real.
- Repositorio sin tracción: cero descargas y cero likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lakshyajain06/ultra-yor-act-handover
- Registro de estados iniciales de evaluación: https://huggingface.co/lakshyajain06/ultra-yor-act-handover/blob/main/evaluation/recorded_starts.json
