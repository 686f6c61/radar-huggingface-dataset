# aegean-ai/picovla-c-clawgrab-bc

## Resumen

PicoVLA-C es un modelo de vision-lenguaje-accion (VLA) de pequeno tamano (aproximadamente 1,06 millones de parametros) desarrollado por aegean-ai. Se ha entrenado mediante clonacion de comportamiento (behavioral cloning) con un experto de acciones basado en flow matching para predecir secuencias de 8 acciones del operador ClawGrab. El modelo esta pensado como material didactico dentro de un curso sobre VLA publicado en la web del autor.

El modelo resuelve el problema de mapear observaciones (presumiblemente visuales y de estado) a acciones de control en un entorno de manipulacion concreto (ClawGrab). Su relevancia radica en que sirve como ejemplo minimo y reproducible de un pipeline VLA completo: dataset de demostraciones, entrenamiento por imitacion y evaluacion de perdida, todo con un coste computacional muy bajo (161 segundos de entrenamiento).

No se dispone de informacion sobre arquitectura detallada, contexto, idiomas ni benchmarks en la documentacion proporcionada. Los pesos se distribuyen en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) con experto de acciones por flow matching; detalles de la columna vertebral no disponibles |
| Parametros totales | 1.056.547 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PicoVLA-C se entrena mediante clonacion de comportamiento sobre el dataset de demostraciones `aegean-ai/clawgrab-operator-demos@v2`. La cabeza de prediccion de acciones es un experto de flow matching que genera chunks de 8 acciones (horizonte = 8) del operador ClawGrab. El entrenamiento se realizo durante 8000 pasos, con una perdida final de 0,0427 y un tiempo total de 161 segundos, lo que indica un modelo muy ligero y un regimen de entrenamiento corto.

No se ha publicado informacion sobre la columna vertebral (encoder visual, transformer o modelo de lenguaje subyacente), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso de flow matching para la generacion de acciones en chunks, un enfoque habitual en VLA modernos para producir trayectorias suaves y multimodales.

## Capacidades

- Generacion de acciones de control para el operador ClawGrab en chunks de 8 pasos.
- Clonacion de comportamiento a partir de demostraciones (imitacion).
- Prediccion de trayectorias de accion mediante flow matching.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, multilingue, thinking mode, audio ni otras modalidades.
- El alcance parece limitado al dominio especifico de ClawGrab; no hay evidencia de generalizacion a otras tareas.

## Casos de uso

- Control de manipulacion en simulacion: el modelo predice chunks de 8 acciones a partir de observaciones, adecuado para tareas de agarre (claw grab) en entornos simulados donde se dispone de demostraciones del operador.
- Reproduccion de un pipeline VLA minimo: por su tamano (1,06 M de parametros) y coste de entrenamiento (161 s), sirve para ensenar o validar el flujo completo de datos, entrenamiento y despliegue de un VLA.
- Prototipado rapido de politicas de imitacion: util para iterar sobre datasets de demostraciones pequenos antes de escalar a modelos mayores.
- Evaluacion de flow matching como cabeza de acciones: permite comparar la perdida (0,0427) y la calidad de trayectorias frente a otras cabezas de prediccion.
- Benchmark docente en cursos de robotica y aprendizaje por imitacion: el modelo y su pagina asociada facilitan ejercicios practicos reproducibles.
- Integracion en entornos de investigacion con recursos limitados: al caber en cualquier GPU consumer, permite experimentar con VLA sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida de entrenamiento (0,0427) tras 8000 pasos en 161 segundos, que no es comparable con benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa dado el tamano de 1,06 M de parametros; no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer y en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors, requeriria un cargador compatible con la arquitectura concreta, que no se especifica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar PicoVLA-C con alternativas concretas de la misma categoria (VLA para manipulacion). Como referencia cualitativa, los VLA publicos habituales (por ejemplo, familias como OpenVLA o RT-2) manejan miles de millones de parametros y contextos multimodales amplios, mientras que PicoVLA-C es un modelo docente de ~1 M de parametros orientado a una tarea especifica. No se han encontrado datos comparativos de parametros, contexto, rendimiento ni licencia para establecer una tabla rigurosa; se indica "no disponible".

## Limitaciones y advertencias

- Alcance muy restringido: entrenado solo para el operador ClawGrab con horizonte de 8 acciones; no hay evidencia de generalizacion fuera de ese dominio.
- Sin benchmarks publicados: no se puede evaluar el rendimiento real frente a otros VLA.
- Documentacion escasa: no se detallan arquitectura, datos de entrenamiento ni requisitos de inferencia.
- Riesgo de sobreajuste a las demostraciones del dataset `clawgrab-operator-demos@v2`; el numero de demostraciones no se indica.
- Sin informacion sobre sesgos, idiomas ni robustez ante entradas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un artefacto docente sin garantias de produccion.
- El repositorio aparece con 0 descargas y 0 likes y un tamano de 0.0 GB, lo que sugiere un artefacto muy pequeno o recien publicado; conviene verificar la integridad de los pesos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-c-clawgrab-bc
- Pagina del curso/libro: https://aegean.ai/aiml-common/lectures/vla/picovla-c
- Dataset de demostraciones: aegean-ai/clawgrab-operator-demos@v2 (referenciado en la model card; no se proporciona URL directa)
