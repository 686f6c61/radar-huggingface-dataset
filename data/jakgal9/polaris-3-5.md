# Jakgal9/Polaris-3.5

## Resumen

Polaris-3.5 es una política de imitación basada en ACT (Action Chunking with Transformers) para el brazo izquierdo de un robot ALOHA 2 en simulación MuJoCo. Lo desarrolla Jakgal9 como proyecto de la asignatura de IA en robótica (UAM, 2026). Resuelve una tarea concreta de clasificación de formas: en cada episodio hay un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe cogerlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre pieza y hueco.

Es la quinta iteración de una familia de modelos (Luna, Vega, Ikar, Polaris) y representa el checkpoint final de Polaris 3.0 tras un entrenamiento adicional de 100 000 a 150 000 pasos. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño orientado a control robótico, no a generación de texto: no es un LLM y no tiene capacidades de lenguaje, visión general ni razonamiento simbólico más allá de la política de control entrenada.

Su relevancia radica en que documenta de forma reproducible un pipeline completo de imitation learning con LeRobot 0.6.1, incluyendo datos, hiperparámetros, resultados por semilla y comparación con checkpoints intermedios, lo que lo convierte en un caso de estudio útil para quien evalúe políticas robóticas ligeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; ResNet18 como backbone visual, d_model 512, 8 cabezas, FFN 3200, encoder de 4 capas, decoder de 1 capa, chunk 100, latente 32, KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de 2 cámaras 224x224 y estado de 7 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura es la ACT por defecto de LeRobot: un transformer con encoder de 4 capas y decoder de 1 capa que predice chunks de 100 acciones, condicionado por un CVAE con latente de 32 dimensiones y peso KL de 10. El backbone visual es ResNet18 preentrenado en ImageNet y procesa dos cámaras (frontal y de muñeca) a 224x224. La entrada de estado y la salida de acción tienen 7 valores: 6 articulaciones más pinza, con acciones expresadas como posiciones objetivo.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 250 episodios y 83 750 fotogramas a 30 fps, durante 150 000 pasos con batch 16 (aproximadamente 29 épocas), usando AdamW con lr 1e-5 también en el backbone, weight decay 1e-4 y grad clip 10, en una RTX 5060 Laptop de 8 GB. Polaris-3.5 es Polaris 3.0 continuado desde el paso 100 000 hasta 150 000; los checkpoints intermedios de 120 000 y 140 000 obtuvieron 79/90 y 81/90, y solo el de 150 000 superó a Polaris 3.0. La mejora principal se dio en la forma circular con semilla 1000 (13/14 frente a 10/14).

## Capacidades

- Control robótico por imitación para el brazo izquierdo de ALOHA 2 en MuJoCo.
- Clasificación e inserción de formas (círculo, cuadrado, rectángulo) con holgura de 3,5 mm.
- Predicción de chunks de 100 acciones a partir de observaciones multimodales (dos imágenes 224x224 y estado de 7 valores).
- Ejecución con temporal ensembling opcional (coeficiente 0,01 y n_action_steps 1) usando los mismos pesos.
- Normalización de entradas y salidas mediante ficheros de preprocesador y postprocesador incluidos en el repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Evaluación de pipelines de imitation learning: sirve como referencia reproducible para comparar configuraciones de ACT en LeRobot con datos, hiperparámetros y métricas por semilla documentados.
- Investigación en manipulación de precisión: el margen de 3,5 mm permite estudiar tolerancias de inserción y estrategias de agarre en simulación antes de transferir a hardware.
- Benchmark interno de checkpoints: su comparativa entre pasos 120 000, 140 000 y 150 000 es útil para decidir criterios de parada temprana en entrenamientos propios.
- Docencia en robótica: proyecto de asignatura con pipeline completo (datos, entrenamiento, evaluación por semilla y por forma) que se puede replicar en equipos con GPU de 8 GB.
- Base para fine-tuning en tareas de clasificación de formas: al estar en formato LeRobot y safetensors, se puede continuar el entrenamiento con nuevos episodios o variaciones de la tarea.
- Pruebas de temporal ensembling: permite medir el efecto del ensamblado temporal (coeficiente 0,01) sobre la tasa de éxito sin cambiar los pesos.
- Simulación de control de pinza y articulaciones: útil para validar espacios de acción en posiciones objetivo antes de integrarlos en un stack de control real.

## Benchmarks y rendimiento

Resultados de la model card (éxito = bloque insertado en el orificio correcto, 30 episodios por semilla):

| Semilla | Éxitos |
|---|---|
| 1000 | 29/30 |
| 2000 | 30/30 |
| 3000 | 27/30 |
| Total | 86/90 (96 %) |

Desglose por forma (semillas 1000 y 3000): semilla 1000, círculo 13/14, rectángulo 8/8, cuadrado 8/8; semilla 3000, círculo 7/8, rectángulo 10/11, cuadrado 10/11.

Checkpoints intermedios de la continuación de Polaris 3.0: paso 120 000 con 79/90, paso 140 000 con 81/90 y paso 150 000 (Polaris-3.5) con 86/90. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros y dos imágenes de 224x224, el modelo es ligero y cabe holgadamente en GPU de consumo.
- GPU de entrenamiento usada: RTX 5060 Laptop con 8 GB.
- GPU recomendadas para inferencia: cualquier GPU de consumo con al menos 8 GB es suficiente según el hardware de entrenamiento; no se especifican requisitos mínimos.
- Cabe en GPU de consumo: sí, según el hardware declarado para el entrenamiento (8 GB).
- Opciones de despliegue: LeRobot 0.6.1 con `ACTPolicy.from_pretrained("Jakgal9/Polaris-3.5")`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris-3.5 | 51,67 M | no aplica | 86/90 (96 %) | no disponible | Hugging Face (Jakgal9/Polaris-3.5) |
| Polaris-3.0 | no disponible | no aplica | inferior a 86/90 (superado en el paso 150 000) | no disponible | Hugging Face (Jakgal9/Polaris-3.0) |
| Vega-2.5 | no disponible | no aplica | no disponible | no disponible | Hugging Face (Jakgal9/Vega-2.5) |
| Ikar-2.6 | no disponible | no aplica | no disponible (ejemplo de sobreentrenamiento) | no disponible | Hugging Face (Jakgal9/Ikar-2.6) |

Los modelos comparables pertenecen a la misma familia del autor; no se dispone de datos de parámetros, licencia ni métricas de las versiones anteriores en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para una tarea y un entorno: brazo izquierdo de ALOHA 2 en MuJoCo con bloques de tres formas; no generaliza a otras tareas ni a hardware real sin validación.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Riesgo de sobreajuste al conjunto de evaluación: los resultados provienen de 90 episodios en tres semillas, sin conjunto de test independiente documentado.
- Dependencia de la versión de LeRobot (0.6.1) y de los ficheros de preprocesador y postprocesador para la normalización correcta.
- Sin soporte de lenguaje, visión general ni razonamiento simbólico; no debe evaluarse como un LLM.
- El temporal ensembling cambia el comportamiento en ejecución (coeficiente 0,01, n_action_steps 1) aunque use los mismos pesos; hay que documentar qué modo se emplea al comparar resultados.
- No se documentan sesgos, límites de contexto ni restricciones de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Jakgal9/Polaris-3.5
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
