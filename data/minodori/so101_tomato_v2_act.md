# minodori/so101_tomato_v2_act

## Resumen

so101_tomato_v2_act es un modelo de política robótica basado en ACT (Action Chunking with Transformers) entrenado con la librería LeRobot 0.6.1 para controlar un brazo robótico SO-101. Su tarea concreta es recoger un tomate de PLA de 50 mm y depositarlo en un contenedor, operando sobre un conjunto de 60 episodios teleoperados (6 posiciones del tomate multiplicadas por 10 repeticiones) del dataset minodori/so101_tomato_v2.

El checkpoint publicado corresponde al paso 10.000 de entrenamiento, con 51,67 millones de parámetros totales y un tamaño de repositorio de 0,2 GB. En pruebas con robot real alcanza una tasa de éxito de 8/18 (6 posiciones por 3 ensayos), superando el checkpoint de 20.000 pasos, que obtuvo 2/18. Es relevante como ejemplo reproducible de entrenamiento de políticas visuomotoras de bajo coste con hardware accesible (SO-101) y código abierto bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política visuomotora, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice "chunks" de acciones futuras a partir de observaciones multimodales. En este caso, las entradas son `observation.state` (vector de 6 dimensiones, presumiblemente las articulaciones del brazo SO-101), una imagen de cámara superior a 1280x720 (`observation.images.top`) y una imagen de cámara en muñeca a 640x480 (`observation.images.wrist`). El modelo se entrenó con LeRobot 0.6.1 durante 10.000 pasos sobre 60 episodios teleoperados con 6 posiciones del tomate (10 episodios por posición).

La model card menciona que la variante Diffusion requiere un parche local de LeRobot para apilar cámaras de distinta resolución (disponible en `patches/` del repositorio de GitHub). El despliegue utiliza un coeficiente de ensemble temporal de 0,01, un límite de paso del brazo de 10 grados, un límite de pinza de 40 y un tiempo máximo de 35 segundos por ensayo. No se especifican detalles sobre número de tokens de entrenamiento, composición del dataset más allá de los episodios descritos, ni uso de RLHF/DPO (no aplica en este tipo de política).

## Capacidades

- Control visuomotor de un brazo robótico SO-101 para una tarea de pick-and-place concreta (recoger tomate de PLA de 50 mm y colocarlo en un contenedor).
- Procesamiento de dos cámaras RGB de resoluciones distintas (1280x720 superior y 640x480 en muñeca) junto con el estado articular de 6 dimensiones.
- Generación de secuencias de acción (action chunking) para control continuo del brazo y la pinza.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües ni modo de razonamiento extendido.
- Generalización limitada a las 6 posiciones del tomate vistas en entrenamiento; el rendimiento fuera de esa distribución no está documentado.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la recogida y depósito de un objeto de geometría y masa conocidas (tomate PLA de 50 mm) sobre el brazo SO-101, con una tasa de éxito medida de 8/18 en robot real.
- Banco de pruebas para investigación en imitación robótica: sirve como referencia reproducible de entrenamiento ACT con LeRobot 0.6.1 sobre 60 episodios, útil para comparar hiperparámetros (paso 10.000 frente a 20.000) y técnicas de despliegue como el ensemble temporal.
- Evaluación de pipelines de teleoperación: el dataset asociado (minodori/so101_tomato_v2) y el modelo permiten validar el flujo completo de captura de datos, entrenamiento y despliegue en un brazo de bajo coste.
- Estudio de análisis de sesgo y fallos: el repositorio de GitHub incluye un análisis de sesgo (`docs/SO101_SUMMARY.md`) que puede reutilizarse para diagnosticar errores sistemáticos en tareas de manipulación.
- Prototipado de manipulación con cámaras de distinta resolución: el parche de LeRobot para apilar imágenes de 1280x720 y 640x480 es directamente aplicable a configuraciones multi-cámara heterogéneas.
- Demostración educativa de políticas visuomotoras: por su tamaño (51,67 M de parámetros, 0,2 GB) y licencia Apache 2.0, es adecuado para docencia y talleres sobre aprendizaje por imitación en robótica.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Éxito en robot real (checkpoint 10.000 pasos) | 8/18 (6 posiciones x 3 ensayos) |
| Éxito en robot real (checkpoint 20.000 pasos) | 2/18 |
| Condiciones de despliegue | ensemble temporal 0,01; límite de paso 10 grados; pinza 40; 35 s por ensayo |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,67 M de parámetros y pesos safetensors en un repo de 0,2 GB, la huella en memoria es reducida y compatible con GPU de consumo.
- GPU recomendadas: no se especifican; por tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no confirmada en la documentación.
- Opciones de despliegue: LeRobot 0.6.1 (librería de entrenamiento e inferencia); para la variante Diffusion se requiere un parche local de LeRobot incluido en `patches/` del repositorio de GitHub.
- Latencia y throughput: no disponibles; el despliegue fija un límite de 35 segundos por ensayo y un límite de paso de 10 grados, pero no se reportan cifras de latencia por inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para SO-101 u otros brazos) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Tasa de éxito limitada: 8/18 en robot real, lo que implica que más de la mitad de los ensayos fallan en las condiciones evaluadas.
- Generalización restringida: entrenado con 6 posiciones del tomate; el comportamiento ante posiciones, objetos o iluminación no vistas no está documentado.
- El checkpoint de 20.000 pasos rinde peor (2/18) que el de 10.000, lo que sugiere sobreajuste o degradación con más entrenamiento; no se explica la causa en la model card.
- Dependencia de un parche local de LeRobot para la variante Diffusion con cámaras de distinta resolución; sin el parche, el despliegue puede fallar.
- Sin capacidades lingüísticas ni multilingües; los campos de idiomas no están disponibles y el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- No se proporcionan datos de sesgos, alucinación (no aplica) ni robustez ante fallos de cámara o cambios de calibración.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minodori/so101_tomato_v2_act
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato_v2
- Código, notas de laboratorio y análisis: https://github.com/minodori/so101-tomato-act-dp
- Resumen comparativo y análisis de sesgo: `docs/SO101_SUMMARY.md` en el repositorio de GitHub
- Parches de LeRobot para cámaras de distinta resolución: carpeta `patches/` en el repositorio de GitHub
