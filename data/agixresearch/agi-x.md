# AGIXResearch/AGI-X

## Resumen

AGI-X es una plataforma de investigación open source publicada por AGIXResearch en Hugging Face bajo licencia Apache 2.0. El proyecto se presenta explícitamente como un marco experimental para investigar inteligencia autónoma, razonamiento neuro-simbólico, memoria cognitiva persistente, verificación formal en Lean 4 y orquestación distribuida de agentes, y no como un modelo de lenguaje con pesos entrenados al uso. La model card insiste en que no debe interpretarse como una prueba de inteligencia general artificial alcanzada.

El repositorio ocupa 0,4 GB y no declara pipeline, idiomas ni arquitectura de red neuronal concreta. Su contenido se organiza en componentes modulares (cognición, memoria, planificación, agentes, verificación, runtime, sistemas distribuidos y evaluación) en lugar de exponer parámetros, contexto o datos de entrenamiento. Por tanto, la ficha describe el proyecto tal como está documentado, marcando como "no disponible" todos los datos técnicos que el autor no publica.

Su relevancia actual es limitada pero informativa: sirve como referencia de una propuesta de arquitectura para agentes autónomos con verificación formal y evaluación reproducible, útil para investigadores que quieran revisar o reproducir el enfoque, pero no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plataforma modular de componentes (cognición, memoria, planificación, agentes, verificación, runtime, sistemas distribuidos, evaluación); arquitectura de red neuronal no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repositorio: 0,4 GB) |

## Arquitectura y entrenamiento

La model card describe AGI-X como una plataforma de investigación modular con ocho componentes independientes: cognición (razonamiento y estado cognitivo), memoria (conocimiento y experiencia persistentes), planificación (descomposición y ejecución de tareas), agentes (roles de investigación especializados), verificación (evaluación independiente de evidencias), runtime (gestión del ciclo de vida autónomo), sistemas distribuidos (coordinación multi-nodo) y evaluación (medición del rendimiento de la investigación).

No se proporcionan datos sobre arquitectura de red (transformer, MoE, SSM u híbrida), número de parámetros, tokens de entrenamiento, composición del dataset ni métodos de alineación como RLHF o DPO. El proyecto declara objetivos de investigación como razonamiento autónomo, cognición neuro-simbólica, gestión de creencias epistémicas, experimentación científica autónoma, investigación multi-agente adversarial, verificación formal en Lean 4, aprendizaje recursivo y ejecución tolerante a fallos. La metodología propuesta sigue el ciclo hipótesis, implementación, sandbox, benchmark, comparación, aprobación y despliegue, pero no se publican resultados de ese ciclo.

## Capacidades

- Razonamiento autónomo y toma de decisiones (objetivo declarado, sin métricas publicadas).
- Cognición neuro-simbólica y gestión de creencias epistémicas.
- Memoria cognitiva persistente.
- Planificación y descomposición de tareas mediante el componente de planificación.
- Orquestación de agentes especializados y sistemas multi-agente adversariales.
- Verificación formal con Lean 4 como componente de verificación independiente.
- Aprendizaje recursivo y evaluación de estrategias.
- Ejecución distribuida multi-nodo con tolerancia a fallos y recuperación.
- Soporte de tool calling, function calling y modo thinking: no disponible.
- Capacidades multilingües, visión o audio: no disponible.

## Casos de uso

- Investigación académica en agentes autónomos: el proyecto puede servir como base para estudiar orquestación multi-agente y evaluación reproducible, dado que separa explícitamente los componentes de agentes, verificación y evaluación.
- Experimentación en verificación formal: el componente de verificación con Lean 4 permite integrar pruebas formales en pipelines de investigación, aunque no se documentan interfaces concretas.
- Revisión de arquitecturas neuro-simbólicas: investigadores pueden auditar el diseño modular (cognición, memoria, planificación) como propuesta de referencia para sistemas híbridos.
- Pruebas de reproducibilidad: el proyecto solicita explícitamente pruebas de reproducibilidad y benchmarking experimental, por lo que puede usarse como banco de pruebas para metodologías de evaluación.
- Estudio de sistemas distribuidos para IA: el componente de coordinación multi-nodo y ejecución tolerante a fallos es aplicable a laboratorios que investiguen runtime autónomo.
- Formación y docencia: como ejemplo documentado de separación entre hipótesis, implementación, sandbox y benchmark en proyectos de IA open source.
- Integración en producción: no recomendada con la información disponible, al no existir pesos, pipeline ni métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el proyecto se describe como plataforma de investigación, no como modelo servible.
- Latencia y throughput: no disponible.
- Tamaño del repositorio: 0,4 GB, lo que sugiere que no contiene pesos de un modelo de gran tamaño, aunque el contenido exacto no está detallado.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría (plataformas de investigación neuro-simbólica con verificación formal) ni ofrece métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- El propio autor advierte de que AGI-X no debe interpretarse como prueba de inteligencia general artificial alcanzada.
- Proyecto en estado experimental y en desarrollo continuo; la arquitectura y los objetivos pueden cambiar sin aviso.
- Ausencia total de datos de entrenamiento, parámetros, contexto, idiomas y benchmarks, lo que impide evaluar su rendimiento real.
- Sin pipeline declarado ni formato de pesos publicado: no es desplegable como modelo de inferencia estándar con la información disponible.
- Riesgo de alucinación y sesgos: no evaluables al no existir métricas ni documentación sobre datos.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el estado experimental desaconseja su uso en producción sin validación propia.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de adopción ni de revisión independiente publicada.

## Enlaces

- Hugging Face: https://huggingface.co/AGIXResearch/AGI-X
- Repositorio GitHub del proyecto: mencionado en la model card como "AGI-X", sin URL concreta disponible.
