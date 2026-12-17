# Carlosssmart/Open-JEPA-VEM

## Resumen

Open-JEPA-VEM es un conjunto de checkpoints de investigación publicados bajo el identificador Carlosssmart/Open-JEPA-VEM, orientados a manipulación robótica simulada en el entorno LIBERO-10. No se trata de un modelo de lenguaje ni de un transformer generativo al uso: son diccionarios de entrenamiento (training dictionaries) que requieren la arquitectura y el preprocesado de un paquete Python concreto, y que no son cargables mediante AutoModel de Transformers.

El proyecto se enmarca en la línea de world models basados en JEPA (Joint Embedding Predictive Architecture) aplicados a robótica, con variantes de política denominadas Markov, local, prefix y surprise-gated, evaluadas sobre arranques de desarrollo. El autor advierte explícitamente de que no se ha establecido fiabilidad en el mundo real ni rendimiento en pruebas ciegas.

Su relevancia actual es limitada pero específica: sirve como referencia reproducible para investigadores que trabajan en planificación y control con world models en simulación, siempre que dispongan del código de inferencia y del pipeline de preprocesado asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (world model tipo JEPA con políticas Markov, local, prefix y surprise-gated; no es un transformer AutoModel) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha de Hugging Face; la model card indica que la licencia MIT cubre el código del proyecto y recomienda revisar los términos de los datos y modelos subyacentes |
| Formato de pesos | Diccionarios de entrenamiento PyTorch (no safetensors ni GGUF); requieren arquitectura y preprocesado específicos |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un world model enmarcado en el enfoque Open-JEPA-VEM y de que las políticas evaluadas son cuatro variantes: Markov, local, prefix y surprise-gated. La model card menciona además dos intervenciones opcionales de inferencia: filtrado de memoria (memory filtering) y puente de apagón (blackout bridge). No se especifican número de parámetros, capas, dimensión de embeddings ni mecanismo de atención.

Tampoco se publican datos sobre el número de tokens o pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste por refuerzo o preferencias. El entorno de evaluación declarado es LIBERO-10, un benchmark de manipulación simulada, y las políticas se evaluaron sobre arranques de desarrollo (development starts), no sobre pruebas ciegas. Los checkpoints se distribuyen como diccionarios de entrenamiento que exigen la arquitectura y el preprocesado coincidentes del paquete Python del proyecto.

## Capacidades

- Control y planificación en manipulación robótica simulada dentro del entorno LIBERO-10.
- Cuatro variantes de política evaluadas: Markov, local, prefix y surprise-gated.
- Intervenciones opcionales de inferencia: filtrado de memoria y puente de apagón (blackout bridge).
- Integración mediante un paquete Python con script de descarga que verifica checksums.
- No es un modelo de lenguaje: no hay generación de texto, código, matemáticas ni capacidades multilingües documentadas.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en world models para robótica: los checkpoints permiten reproducir experimentos de planificación y control en LIBERO-10 usando el paquete Python del proyecto y su script de descarga con verificación de checksums, lo que facilita la comparación entre las cuatro variantes de política.
- Evaluación comparativa de políticas: las variantes Markov, local, prefix y surprise-gated se pueden contrastar sobre los mismos arranques de desarrollo para medir el efecto de cada diseño de política en tareas de manipulación simulada.
- Estudio de intervenciones de inferencia: el filtrado de memoria y el puente de apagón se pueden activar o desactivar para analizar su impacto en el comportamiento del agente sin reentrenar.
- Reproducibilidad académica: al publicarse como diccionarios de entrenamiento con checksums, el artefacto sirve para replicar resultados de investigación y auditar la correspondencia entre pesos y preprocesado.
- Línea base para nuevos desarrollos: un equipo que construya su propio world model puede usar estos checkpoints como referencia inicial en el mismo entorno simulado antes de escalar a otros benchmarks.
- Docencia y formación en robótica simulada: el conjunto permite ilustrar el ciclo completo de carga de pesos, preprocesado y evaluación de políticas en un entorno estandarizado como LIBERO-10, con la advertencia de que no hay validación en mundo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que las políticas se evaluaron sobre arranques de desarrollo en LIBERO-10 y que no se ha establecido rendimiento en pruebas ciegas ni fiabilidad en el mundo real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que los checkpoints son ligeros, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repositorio (0,3 GB) es compatible con GPUs de consumo en términos de almacenamiento, pero no se confirma el requisito de cómputo.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza mediante el paquete Python del proyecto y su script de descarga con verificación de checksums.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (world models JEPA para manipulación robótica en LIBERO-10) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se ha establecido fiabilidad en el mundo real: los checkpoints están orientados a manipulación simulada y la model card lo advierte explícitamente.
- No hay rendimiento en pruebas ciegas: las políticas solo se evaluaron sobre arranques de desarrollo, lo que limita la generalización de los resultados.
- No son pesos AutoModel de Transformers: requieren la arquitectura y el preprocesado exactos del paquete Python del proyecto; cargarlos con APIs estándar no funcionará.
- Licencia: la ficha de Hugging Face no indica licencia; la model card señala que la MIT cubre el código del proyecto, pero recomienda revisar los términos de los datos y modelos subyacentes antes de redistribuir. El uso comercial no está confirmado.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no hay información sobre modos de fallo del agente en simulación.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Caveat de producción: el artefacto se presenta como checkpoints de investigación, no como un modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/Carlosssmart/Open-JEPA-VEM
- Repositorio del proyecto (paquete Python): https://github.com/ada-jh4026/Open-JEPA-VEM
