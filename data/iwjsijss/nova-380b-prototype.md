# Iwjsijss/NOVA-380B-Prototype

## Resumen

NOVA 380B-Prototype es un repositorio de investigación publicado por el usuario Iwjsijss en Hugging Face que contiene únicamente una implementación en PyTorch de una arquitectura de Transformer decoder con mezcla de expertos (MoE) dispersa, de tamaño deliberadamente reducido, junto con una especificación de diseño para un hipotético modelo de 380 000 millones de parámetros. El autor es explícito: no se incluyen pesos entrenados, tokenizador, corpus de entrenamiento ni servicio de inferencia; el repositorio es una propuesta de arquitectura y un esqueleto de código verificable mediante un test de forward pass con identificadores de token aleatorios.

El proyecto resulta relevante no como modelo utilizable, sino como ejemplo de especificación técnica abierta y de buenas prácticas de transparencia: separa con claridad el prototipo ejecutable del objetivo de diseño (40B de backbone compartido, 320B en redes de expertos y 20B en otros componentes aprendidos, hasta 380B totales) y enumera el trabajo pendiente antes de poder reclamar una release real (tokenizador, datos con licencia, pipelines distribuidos de entrenamiento y evaluación).

En el momento de la consulta el repositorio registra 0 descargas y 0 likes, no declara licencia y no especifica idiomas soportados. Cualquier evaluación de capacidades, rendimiento o despliegue en producción es, por tanto, imposible con la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con self-attention causal y MoE dispersa con enrutado top-k en las capas feed-forward |
| Parametros totales | Prototipo ejecutable: no disponible (dimensionado "tiny"); objetivo de diseño: 380B (40B backbone compartido + 320B expertos + 20B otros componentes) |
| Parametros activos | no disponible (el presupuesto de diseño no detalla cuántos expertos se activan por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | No declarada; el autor indica que los derechos y permisos de reutilización deben aclararse antes de redistribuir |
| Formato de pesos | No hay pesos; el repositorio contiene código fuente (`model.py`, `config.json`, `smoke_test.py`, `requirements.txt`) |

## Arquitectura y entrenamiento

La arquitectura propuesta es un Transformer decoder de tipo causal con atención propia y capas feed-forward sustituidas por una mezcla de expertos con enrutado top-k: cada token se dirige a un subconjunto de expertos, lo que permite desacoplar el número de parámetros totales del coste computacional por token. El `config.json` incluye los ajustes del prototipo minúsculo y, por separado, el presupuesto de parámetros objetivo de 380B. El prototipo incluido es intencionadamente pequeño para poder inspeccionar y probar el forward pass en hardware modesto.

No se ha publicado información sobre datos de entrenamiento, número de tokens, composición del corpus, tokenizador, ni sobre fases de ajuste como RLHF o DPO. El autor lista como trabajo futuro la selección y documentación de un tokenizador y de datos con licencia legalmente utilizables, así como la construcción de pipelines distribuidos de entrenamiento, checkpointing y evaluación. El `smoke_test.py` ejecuta únicamente una comprobación de forward pass con identificadores de token aleatorios y no constituye entrenamiento ni evaluación de precisión.

## Capacidades

- No hay capacidades verificadas: el repositorio no contiene pesos entrenados, por lo que el modelo no genera texto con sentido.
- El prototipo solo demuestra que la arquitectura definida en `model.py` puede ejecutar un forward pass con entradas aleatorias.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio de arquitecturas MoE: el código de `model.py` sirve como referencia didáctica para entender el enrutado top-k y la atención causal en un Transformer decoder, sin necesidad de infraestructura de entrenamiento.
- Pruebas de integración de pipelines de entrenamiento: el esqueleto permite validar el flujo de datos, el forward pass y el cálculo de formas tensoriales antes de escalar a un modelo real.
- Base para especificaciones de diseño: el presupuesto de 380B (40B + 320B + 20B) puede reutilizarse como plantilla para documentar propuestas de modelos grandes en entornos de investigación.
- Docencia y formación: el test de humo con identificadores aleatorios es un ejercicio práctico para explicar qué es y qué no es un modelo entrenado.
- Auditoría de transparencia: el repositorio ejemplifica cómo separar prototipo y objetivo de diseño, útil como referencia en revisiones de model cards.
- Prototipado de infraestructura distribuida: el autor prevé construir pipelines de entrenamiento distribuido, checkpointing y evaluación, pasos que pueden desarrollarse sobre esta base antes de entrenar pesos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el smoke test con identificadores aleatorios no es una evaluación de precisión ni un entrenamiento de lenguaje significativo.

## Requisitos de hardware

- El prototipo minúsculo puede ejecutar su forward pass en hardware modesto (el autor menciona que está pensado para inspección y pruebas en equipos accesibles).
- Un modelo de 380B parámetros requeriría infraestructura distribuida multi-acelerador; el autor señala que no puede ejecutarse en un portátil con 8 GB de RAM.
- VRAM estimada para inferencia: no disponible (no existen pesos).
- GPU recomendadas: no disponible para el objetivo de 380B; para el prototipo, cualquier GPU consumer con PyTorch operativo es suficiente.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no aplicables, no hay checkpoint que servir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| NOVA 380B-Prototype | Prototipo "tiny"; objetivo de diseño 380B | no disponible | No declarada | No (solo código y especificación) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada; la comparativa con alternativas reales de la misma categoría (MoE de gran escala con pesos publicados) no puede elaborarse sin inventar datos.

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos, tokenizador ni corpus; no puede generar texto ni evaluarse en ninguna tarea.
- El objetivo de 380B es un presupuesto de diseño, no un artefacto existente; el prototipo ejecutable es de tamaño minúsculo.
- Licencia no declarada: no se permite asumir derechos de uso comercial o redistribución hasta que el autor los aclare.
- Idiomas soportados no especificados.
- Riesgo de confusión en comunicación: el nombre "380B" puede inducir a error si se cita fuera de contexto; debe acompañarse siempre de la aclaración de que es un objetivo de diseño.
- Sin datos de entrenamiento ni evaluación, no hay base para valorar sesgos, alucinación o calidad lingüística.
- El smoke test con identificadores aleatorios no valida ningún comportamiento lingüístico.
- Para producción no es utilizable en ningún escenario; su valor es exclusivamente de investigación y documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Iwjsijss/NOVA-380B-Prototype
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
