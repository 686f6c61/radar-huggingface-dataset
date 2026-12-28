# minodori/so101_tomato_v6_dp

## Resumen

`so101_tomato_v6_dp` es un checkpoint de política de difusión (Diffusion Policy) entrenado con LeRobot 0.6.1 por el usuario minodori para controlar un brazo robótico SO-101 en una tarea concreta: coger un tomate de PLA de 50 mm y depositarlo en una caja. El modelo se publica como pesos safetensors en el Hub, con un total de 277.839.366 parámetros y un tamaño de repositorio de 1,1 GB.

Se entrenó sobre el dataset `minodori/so101_tomato_v6`, compuesto por 60 episodios teleoperados repartidos en 6 posiciones (10 episodios por posición), y corresponde al checkpoint del paso 40.000. La model card reporta 18/18 aciertos en las posiciones demostradas y 1/12 en cuatro posiciones intermedias nunca vistas en entrenamiento.

Su relevancia es acotada pero ilustrativa: es un ejemplo reproducible de policy learning end-to-end para manipulación robótica de bajo coste, con código de entrenamiento, análisis y parche local publicados en GitHub. No es un modelo de lenguaje: el pipeline es `robotics` y las entradas son estado articular e imágenes de dos cámaras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión condicionada por observación; detalles internos del denoiser no disponibles) |
| Parámetros totales | 277.839.366 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de robótica); horizonte de predicción de 64 pasos, de los que se ejecutan 32 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

Datos adicionales de la model card:

| Parámetro | Valor |
|---|---|
| Dataset de entrenamiento | `minodori/so101_tomato_v6` (60 episodios teleoperados, 6 posiciones x 10) |
| Checkpoint | paso 40.000 |
| Entradas | `observation.state` (6), `observation.images.top` 1280x720, `observation.images.wrist` 640x480 |
| Decodificador | DDIM con 10 pasos |
| Ensamble temporal | desactivado |
| Límites de seguridad en despliegue | paso de brazo 10 grados, pinza 40 |
| Tiempo máximo por ensayo | 40 s |
| Ejecución | 32 de los 64 pasos predichos |
| Tarea | SO-101 coge un tomate de PLA de 50 mm y lo deposita en una caja |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy, es decir, una política que genera secuencias de acciones condicionadas por el estado del robot y las observaciones visuales mediante un proceso de denoising iterativo. En despliegue se usa un muestreo DDIM de 10 pasos para reducir el coste de inferencia, y se ejecutan 32 de los 64 pasos predichos antes de volver a planificar. El estado de entrada tiene 6 dimensiones y se combinan dos cámaras con resoluciones distintas (1280x720 en la vista superior y 640x480 en la muñeca).

El entrenamiento se realizó con LeRobot 0.6.1 sobre 60 episodios teleoperados distribuidos en 6 posiciones. No se especifican en la información disponible el número de tokens, la composición del dataset más allá del recuento de episodios, ni si hubo etapas de ajuste con refuerzo o preferencias; el dato del paso 40.000 indica una única ejecución de entrenamiento. La model card advierte de un requisito de despliegue importante: hace falta aplicar un parche local del repositorio de GitHub para redimensionar las cámaras de distinta resolución antes de apilarlas.

## Capacidades

- Generación de acciones de manipulación para el brazo SO-101 a partir de estado articular e imágenes de dos cámaras.
- Política de difusión con predicción de 64 pasos y ejecución parcial de 32 pasos, con DDIM de 10 pasos.
- Percepción visual dual: cámara superior de 1280x720 y cámara de muñeca de 640x480.
- Control de pinza y de movimiento articular con límites configurados (10 grados por paso, pinza a 40).
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de pensamiento: no es un modelo de lenguaje.
- Generalización evaluada parcialmente a posiciones intermedias no demostradas, con resultado limitado.

## Casos de uso

- Recogida automatizada de piezas pequeñas en banco de trabajo: el modelo toma estado y visión y produce trayectorias de brazo para coger un objeto de 50 mm y soltarlo en un contenedor, dentro de un ciclo de hasta 40 s por ensayo.
- Prototipado de manipulation policies con LeRobot: sirve como referencia reproducible de extremo a extremo, con dataset, checkpoint y scripts de análisis publicados en GitHub.
- Evaluación de generalización posicional en un SO-101: las posiciones intermedias no demostradas permiten cuantificar el alcance real de la política fuera de la distribución de entrenamiento (1/12 de acierto).
- Reentrenamiento y ajuste fino con nuevos episodios teleoperados: la licencia Apache 2.0 y el formato safetensors de LeRobot facilitan reutilizar el pipeline con otros objetos o tableros.
- Comparación de estrategias de inferencia en robótica: el repo documenta la configuración sin ensamble temporal, DDIM de 10 pasos y ejecución de 32 de 64 pasos, útil como línea base para experimentos de coste y latencia.
- Enseñanza e investigación en aprendizaje por imitación: caso de estudio de policy learning con 60 episodios y dos cámaras de resoluciones distintas, incluyendo el manejo del parche de preprocesado.

## Benchmarks y rendimiento

La model card reporta únicamente éxito en robot real, con 3 ensayos por posición y una ejecución de entrenamiento:

| Evaluación | Éxito |
|---|---|
| 6 posiciones demostradas | 18/18 |
| 4 posiciones intermedias nunca demostradas | 1/12 |

No se han publicado resultados de benchmarks en la información disponible para métricas habituales de modelos de lenguaje (MMLU, HumanEval, GSM8K u otras). No hay cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra en la información proporcionada; el repositorio ocupa 1,1 GB con 277.839.366 parámetros en safetensors.
- GPU recomendadas: no disponible. La model card solo indica que se requiere un parche local del repositorio de GitHub para redimensionar las cámaras de distinta resolución.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible.
- Opciones de despliegue: paquete LeRobot (versión de entrenamiento 0.6.1), con el parche del repositorio `minodori/so101-tomato-act-dp` y la configuración de inferencia descrita (sin ensamble temporal, DDIM 10 pasos, 32 de 64 pasos ejecutados). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el único límite temporal indicado es de hasta 40 s por ensayo.
- Hardware objetivo declarado: brazo SO-101 y dos cámaras (top 1280x720, wrist 640x480).

## Comparativa con modelos similares

No se han publicado en la información disponible comparables concretos con cifras propias. A continuación se resumen las alternativas del mismo ecosistema presentes en el repositorio del autor, sin datos de rendimiento comparativos:

| Modelo | Entorno | Tarea | Parámetros | Licencia |
|---|---|---|---|---|
| so101_tomato_v6_dp (este) | LeRobot 0.6.1, Diffusion Policy | Coger un tomate de PLA de 50 mm y llevarlo a la caja | 277.839.366 | Apache 2.0 |
| Políticas ACT del repo `so101-tomato-act-dp` | LeRobot | Misma tarea de tomate con SO-101 | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados son de un único entrenamiento y 3 ensayos por posición; el propio autor indica que el resultado solo es válido para ese robot, tablero, cámara y tomate concretos.
- Generalización muy limitada: en 4 posiciones intermedias nunca demostradas el acierto cae a 1/12.
- Requiere aplicar un parche local del repositorio de GitHub para redimensionar cámaras de distinta resolución antes de apilarlas; sin él, el despliegue es incorrecto.
- El despliegue documentado fija límites específicos (paso de brazo 10 grados, pinza 40, 40 s por ensayo, 32 de 64 pasos, DDIM 10 pasos, sin ensamble temporal); cambiar estas condiciones no está validado.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos, pero no hay certificaciones de seguridad ni garantías asociadas.
- No es un modelo de lenguaje: no hay idiomas, contexto textual ni sesgos lingüísticos evaluables; los datos de sesgo y alucinación en ese sentido no están disponibles.
- Riesgo de fallos físicos en el entorno real y ausencia de evaluación de seguridad del brazo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minodori/so101_tomato_v6_dp
- Dataset: https://huggingface.co/datasets/minodori/so101_tomato_v6
- Repositorio con scripts y análisis: https://github.com/minodori/so101-tomato-act-dp
- Librería LeRobot (requerida, versión de entrenamiento 0.6.1): no se incluye enlace en la información disponible
