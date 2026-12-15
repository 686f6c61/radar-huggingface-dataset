# minodori/so101_tomato_v3_act

## Resumen

`so101_tomato_v3_act` es una política robótica basada en ACT (Action Chunking Transformer) entrenada mediante la librería LeRobot para controlar un brazo robótico SO-101 en una tarea de manipulación concreta: recoger un tomate de PLA de 50 mm y depositarlo en un contenedor. El modelo ha sido publicado por el usuario minodori y corresponde a la tercera ronda de entrenamiento sobre el dataset teleoperado `minodori/so101_tomato_v3`, compuesto por 60 episodios (6 posiciones de tomate × 10 repeticiones).

A diferencia de los modelos de lenguaje, no se trata de un modelo generativo de texto sino de un policy checkpoint de robótica que consume observaciones del estado articular y de dos cámaras (superior a 1280×720 y de muñeca a 640×480) y produce acciones de control para el brazo y la pinza. El checkpoint publicado corresponde al paso 20.000 de entrenamiento y reporta una tasa de éxito en robot real de 7/18 (6 posiciones × 3 ensayos).

Su relevancia es acotada pero representativa del ecosistema open source de robótica: muestra un flujo completo de teleoperación, entrenamiento con LeRobot 0.6.1, evaluación en hardware real y publicación reproducible de código, notas de laboratorio y análisis de sesgos en un repositorio de GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice chunks de acciones futuras a partir de observaciones multimodales. Las entradas declaradas en la model card son `observation.state` con 6 dimensiones, `observation.images.top` a 1280×720 y `observation.images.wrist` a 640×480. El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `minodori/so101_tomato_v3` (ronda 3, 60 episodios teleoperados, 6 posiciones de tomate × 10 repeticiones) y el checkpoint publicado corresponde al paso 20.000.

La model card indica que esta ronda no incluye corrección post-apertura de la sartén y que el mango del líder fue fijado respecto a rondas anteriores. También señala que la variante Diffusion requiere un parche local de LeRobot para apilar cámaras de resoluciones distintas, parche disponible en la carpeta `patches/` del repositorio de GitHub. No se proporcionan detalles sobre número de tokens de entrenamiento, composición del dataset más allá del número de episodios, ni sobre uso de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Control robótico de un brazo SO-101 para una tarea de pick-and-place concreta: recoger un tomate de PLA de 50 mm y colocarlo en un contenedor.
- Consumo de observaciones multimodales: estado articular de 6 dimensiones y dos flujos de imagen (cámara superior y cámara de muñeca).
- Generación de acciones de control para brazo y pinza con límites de paso configurados en despliegue (límite de 10 grados por paso en el brazo, 40 en la pinza).
- Despliegue con ensamblado temporal (coeficiente 0.01) y ventana de 35 segundos por ensayo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en imitación robótica: el modelo sirve como referencia reproducible para estudiar el efecto de rondas de entrenamiento, correcciones de hardware (mango del líder) y ajustes de ensamblado temporal sobre la tasa de éxito en robot real.
- Evaluación comparativa de políticas ACT frente a Diffusion: el repositorio asociado incluye una comparación completa de rondas y análisis de sesgos en `docs/SO101_SUMMARY.md`, lo que permite usar este checkpoint como baseline en experimentos de manipulación con SO-101.
- Docencia y formación en LeRobot: el flujo completo (teleoperación, dataset, entrenamiento con LeRobot 0.6.1, checkpoint en el paso 20.000 y despliegue con parámetros concretos) es un ejemplo práctico para aprender el pipeline de robótica open source.
- Reproducción de experimentos de pick-and-place: la tarea de recoger un tomate de PLA de 50 mm y depositarlo en un contenedor, con 6 posiciones de objeto, es un banco de pruebas acotado para validar controladores y parámetros de despliegue.
- Análisis de sesgos en políticas de imitación: el repositorio incluye análisis de sesgo, útil para estudiar cómo la distribución de posiciones del dataset (6 posiciones × 10 episodios) afecta a la generalización.
- Integración en pipelines de robótica con LeRobot: al estar en formato safetensors y librería LeRobot, el checkpoint puede cargarse directamente en scripts de evaluación y despliegue sobre hardware SO-101.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Éxito en robot real | 7/18 (6 posiciones × 3 ensayos) |
| Condiciones de despliegue | Coeficiente de ensamblado temporal 0.01, límite de paso del brazo 10 grados, pinza 40, 35 s por ensayo |
| Checkpoint | Paso 20.000 |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables a este modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,2 GB y el modelo tiene 51.668.614 parámetros, lo que sugiere que cabe en GPUs de consumo, pero no se confirma en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de pesos (0,2 GB) es plausible en GPUs de consumo, pero no hay dato oficial.
- Opciones de despliegue: LeRobot 0.6.1 (librería declarada), con parche local para la variante Diffusion cuando se apilan cámaras de resoluciones distintas; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; la model card solo indica 35 segundos por ensayo en el despliegue evaluado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| so101_tomato_v3_act | ACT | 51.668.614 | No aplica | 7/18 en robot real | Apache 2.0 | Hugging Face (minodori) |
| Variante Diffusion del mismo proyecto | Diffusion policy | No disponible | No aplica | No disponible en la información | Apache 2.0 (según repo) | Requiere parche local de LeRobot |
| Otras políticas ACT para SO-101 | ACT | No disponible | No aplica | No disponible | No disponible | No disponible en la información |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de otros autores.

## Limitaciones y advertencias

- Tasa de éxito moderada: 7/18 en robot real (aproximadamente 38,9 %), lo que limita su uso en producción sin supervisión.
- Tarea muy acotada: solo recoge un tomate de PLA de 50 mm y lo deposita en un contenedor; no generaliza a otros objetos ni a otras tareas.
- Dependencia de condiciones de despliegue específicas: coeficiente de ensamblado temporal 0.01, límite de paso del brazo de 10 grados, pinza 40 y 35 s por ensayo; cambiar estos parámetros puede alterar el rendimiento.
- Dataset pequeño: 60 episodios teleoperados con 6 posiciones de tomate × 10 repeticiones, lo que puede introducir sesgos hacia esas posiciones y condiciones de iluminación o cámara.
- La variante Diffusion del proyecto requiere un parche local de LeRobot para apilar cámaras de resoluciones distintas; no se indica si la variante ACT tiene la misma dependencia.
- Sin datos de idiomas, cuantización ni benchmarks estándar de lenguaje; no es un modelo de texto y no debe evaluarse como tal.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes, pero el modelo no incluye garantías de rendimiento en entornos distintos al evaluado.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de fallos de manipulación (agarre fallido, colisión) no cubiertos por la evaluación de 18 ensayos.

## Enlaces

- Hugging Face: https://huggingface.co/minodori/so101_tomato_v3_act
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato_v3
- Repositorio de código, notas de laboratorio y análisis: https://github.com/minodori/so101-tomato-act-dp
- Documento de comparación de rondas y análisis de sesgos: `docs/SO101_SUMMARY.md` dentro del repositorio de GitHub
- Parches de LeRobot para la variante Diffusion: carpeta `patches/` dentro del repositorio de GitHub
