# airoa-org/yubi-real2sim-policies

## Resumen

Yubi real2sim policies es una colección de políticas de visión-lenguaje-acción (VLA) publicada por airoa-org, construida sobre la arquitectura pi0.5 y el framework openpi. El modelo resuelve el problema de transferir habilidades aprendidas en simulación a robots reales (real-to-sim-to-real), un cuello de botella clásico en robótica de manipulación, donde el gap entre dominios sintético y físico degrada drásticamente el rendimiento de las políticas entrenadas.

La relevancia actual del modelo radica en su enfoque de adaptación de dominio: en lugar de entrenar directamente sobre datos reales escasos, aprovecha datos simulados masivos y los alinea con las condiciones del robot físico Yubi. Esto permite reducir el coste de recolección de datos reales, que es el principal limitante económico en el despliegue de robots manipuladores.

El repositorio ocupa 37,3 GB y está bajo licencia Gemma con acceso restringido (gated). La información pública disponible es limitada: no se detallan el número de parámetros, la longitud de contexto ni la composición exacta del dataset de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5, framework openpi |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | no disponible (repo de 37,3 GB, librería openpi) |

## Arquitectura y entrenamiento

El modelo se apoya en pi0.5, la evolución de la familia pi0 de políticas VLA que combinan un backbone de visión-lenguaje preentrenado con un cabezal de acciones para control robótico. La integración con openpi indica que sigue el stack de inferencia y entrenamiento de Physical Intelligence, con flujo de observaciones multimodales (imágenes de cámaras + instrucción en lenguaje natural) hacia secuencias de acciones de control.

El componente real2sim del nombre sugiere un pipeline de adaptación de dominio que traslada políticas entrenadas en simulación al robot Yubi real, presumiblemente mediante aleatorización de dominio, ajuste fino con datos reales limitados o técnicas de alineación de observaciones. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Control robótico de manipulación guiado por instrucciones en lenguaje natural.
- Percepción visual multimodal a partir de cámaras del robot.
- Transferencia real-to-sim-to-real de políticas entrenadas en simulación.
- Ejecución de tareas de manipulación aprendidas por imitación.
- Integración con el ecosistema openpi para entrenamiento e inferencia.
- Soporte de instrucciones en inglés.
- No se documenta soporte de tool calling, agentes multi-paso ni modo thinking.

## Casos de uso

- Manipulación robótica en laboratorio: el modelo ejecuta tareas de pick-and-place sobre el robot Yubi a partir de instrucciones en lenguaje natural, aprovechando la alineación real2sim para reducir el ajuste manual.
- Investigación en transferencia sim-to-real: sirve como base para estudiar el gap de dominio entre simulación y hardware físico, comparando políticas entrenadas en distintos regímenes de aleatorización.
- Prototipado de habilidades nuevas: al estar integrado en openpi, permite reentrenar o ajustar políticas sobre nuevas tareas con datos simulados antes de desplegar en el robot.
- Evaluación comparativa de políticas VLA: el repositorio publica varias políticas (policies en plural), lo que facilita comparar variantes sobre el mismo robot y conjunto de tareas.
- Automatización de tareas repetitivas en entornos controlados: manipulación de objetos en celdas de trabajo donde la variabilidad del entorno es acotada y el modelo ha sido adaptado.
- Docencia y divulgación en robótica: como ejemplo reproducible de pipeline VLA completo, desde simulación hasta ejecución física, útil en cursos de aprendizaje por imitación.
- Benchmarking interno de infraestructura: permite medir latencia y throughput de inferencia VLA sobre el stack openpi en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo (37,3 GB) sugiere pesos de gran volumen y probablemente requiere GPU de datacenter para inferencia sin cuantizar.
- GPU recomendadas: no disponibles de forma explícita; por el tamaño del repositorio, se espera A100 o H100 para inferencia en precisión completa.
- Viabilidad en GPU de consumo: no confirmada; una cuantización agresiva podría permitir su ejecución en RTX 4090 (24 GB), pero no hay datos publicados que lo garanticen.
- Opciones de despliegue: stack openpi (librería declarada en el repo); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas VLA con cabezal de acciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yubi real2sim policies | no disponible | no disponible | Gemma (gated) | Hugging Face, acceso restringido |
| pi0 (Physical Intelligence) | no disponible en esta ficha | no disponible | no disponible | no disponible |
| OpenVLA | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar las condiciones de la licencia Gemma en Hugging Face antes de descargar.
- Licencia Gemma: impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de un despliegue en producción.
- Idiomas: solo inglés documentado; las instrucciones en castellano no están soportadas oficialmente.
- Especificidad de hardware: las políticas están adaptadas al robot Yubi, por lo que su transferencia a otras plataformas requiere reentrenamiento o ajuste.
- Riesgo de fallo en el gap real2sim: la transferencia a entornos físicos distintos de los de entrenamiento puede degradar el rendimiento de forma no documentada.
- Sin benchmarks publicados: no es posible estimar la tasa de éxito de las tareas sin evaluación propia.
- Idiomas y sesgos: al ser un modelo de control robótico, los sesgos relevantes son de distribución visual y de tareas, no lingüísticos.
- Fecha de creación futura (2026) en los metadatos: conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/airoa-org/yubi-real2sim-policies
- Paper referenciado (arXiv 2610.17521): https://arxiv.org/abs/2610.17521
- Framework openpi (referencia de la librería): no disponible en la información proporcionada.
