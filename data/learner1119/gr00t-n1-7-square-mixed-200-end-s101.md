# learner1119/gr00t-n1.7-square-mixed-200-end-s101

## Resumen

`gr00t-n1.7-square-mixed-200-end-s101` es un checkpoint de ajuste fino del modelo fundacional de robótica NVIDIA GR00T N1.7 (3B) publicado por el usuario `learner1119` en Hugging Face. El modelo está especializado en la tarea Square de robomimic, una tarea de manipulación simulada con un solo brazo robótico en la que debe insertarse una pieza cuadrada en el orificio correspondiente.

El ajuste se realizó sobre 200 demostraciones: 100 generadas con un código de recolección reparado con ruido aplicado a las acciones y 100 del código de recolección original. El entrenamiento usa dos cámaras (exterior y de muñeca), la pose de la mano y la apertura de los dedos como estado, la etiqueta de encarnación LIBERO_PANDA, acciones a 20 Hz y un horizonte de 16 acciones.

Es relevante como ejemplo de flujo de trabajo de "fine-tuning de un modelo fundacional de robótica" con un dataset pequeño mixto y con un tratamiento específico del padding de secuencias (repetición de la última acción más allá del final de la demostración), algo poco habitual en el ecosistema robomimic. El repositorio pesa 12,6 GB y no incluye model card completa ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en el repositorio (modelo base: NVIDIA GR00T N1.7) |
| Parametros totales | 3B segun el nombre del modelo base (nvidia/GR00T-N1.7-3B); el repo no detalla la suma |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tarea | Manipulacion robotica (robomimic Square), 2 camaras, 16 acciones a 20 Hz |
| Encarnacion | LIBERO_PANDA |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica de NVIDIA. El repositorio no documenta la arquitectura interna del base; se basó en el nombre del modelo con 3B parámetros. El ajuste se realizó sobre la tarea Square de robomimic, en simulación, con un robot de un solo brazo y la etiqueta de encarnación LIBERO_PANDA.

El procedimiento de entrenamiento descrito por el autor es:
- 200 demostraciones: 100 del código de recolección reparado con ruido en las acciones y 100 del primer código de recolección.
- Cada paso de cada demostración se usa como entrada; las acciones más allá del final repiten la última acción (el loader público excluye los últimos 15 pasos).
- Entradas: dos cámaras (exterior y de muñeca), pose de la mano y apertura de los dedos como estado.
- Horizonte de 16 acciones, frecuencia de 20 Hz, batch de 64, learning rate 1e-4.
- No se mencionan RLHF, DPO ni composición adicional del dataset.

La innovación destacable es el manejo del padding de acciones: en lugar de enmascarar los pasos posteriores al final de la demostración, se repite la última acción, lo que permite usar el paso final del episodio como entrada sin desalinear el horizonte de predicción.

## Capacidades

- Generación de acciones de manipulación robótica a 20 Hz con horizonte de 16 pasos.
- Política condicionada por visión (dos cámaras: exterior y de muñeca) y estado propioceptivo (pose de mano, apertura de dedos).
- Específico para la tarea Square de robomimic en simulación con un solo brazo.
- Soporte de etiqueta de encarnación LIBERO_PANDA.
- No se documentan capacidades de generación de texto, visión general, código, matemáticas, tool calling, agentes o multilingüismo.
- No se documenta thinking mode, audio ni otras capacidades especiales.

## Casos de uso

- Reproducción de la tarea Square en simulación: usar el checkpoint dentro de robomimic para evaluar la tasa de éxito de la política entrenada en el entorno simulado, con las cámaras configuradas como exterior y de muñeca.
- Estudio del efecto de datos mixtos y ruido de acciones: permite comparar políticas entrenadas con 100 demostraciones ruidosas y 100 originales frente a políticas entrenadas solo con datos limpios, cambiando el número de episodios de cada grupo.
- Análisis de padding de acciones: sirve como referencia para investigar el impacto de repetir la última acción en lugar de enmascarar pasos finales en el entrenamiento de políticas a horizonte fijo.
- Base para transferencia a tareas de inserción: el checkpoint puede usarse como inicialización para ajuste fino en otras tareas de robomimic o en tareas similares de inserción peg-in-hole, aprovechando el preentrenamiento de GR00T N1.7.
- Evaluación de encarnaciones LIBERO_PANDA: ideal para probar cómo se comporta el modelo base cuando se condiciona con esta etiqueta y datos de un solo brazo.
- Reproducción de experimentos: dado el pequeño tamaño del dataset (200 demostraciones), es viable reproducir el ajuste en una GPU de gama alta en horas, no días.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Con 3B parámetros en bf16 el checkpoint pesa aproximadamente 6 GB más extras (el repo ocupa 12,6 GB), por lo que la inferencia requiere del orden de 8-12 GB de VRAM como mínimo en precisión mixta.
- GPU recomendadas: no disponibles. Por tamaño, se esperaría que funcione en RTX 4090, A6000, A100 y H100; el repositorio no lo confirma.
- ¿Cabe en GPU consumer?: probablemente sí en RTX 4090 de 24 GB o superior, aunque no está documentado.
- Opciones de despliegue: no documentadas. Por el formato safetensors, sería integrable en frameworks de robótica estándar, pero el repo no indica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-square-mixed-200-end-s101 | 3B (base) | Square, sim | No disponible | No disponible | Público en HF |
| nvidia/GR00T-N1.7-3B (base) | 3B | Manipulacion general | No disponible | No disponible en el repo citado | Público |
| Otras politicas robomimic específicas | No disponible | Square, sim | No disponible | No disponible | No disponible |

La comparación detallada con otras políticas de la tarea Square no está disponible a partir de la información proporcionada. Frente al modelo base, este checkpoint está altamente especializado en una única tarea y requiere el mismo hardware que el original.

## Limitaciones y advertencias

- Especialización muy estrecha: la política solo está entrenada para la tarea Square en simulación con un brazo; fuera de ese dominio se espera un rendimiento pobre.
- Dataset muy pequeño (200 demostraciones), lo que aumenta el riesgo de sobreajuste y de baja generalización a condiciones no vistas.
- No hay licencia declarada en el repositorio, lo que impide asumir permisos de uso comercial.
- No hay model card completa: se desconocen los datos del modelo base, la composición del dataset y las métricas de evaluación.
- No se documentan sesgos ni riesgos de alucinación en el sentido de lenguaje, pero existe el riesgo típico de políticas entrenadas en simulación de fallar al transferir a robots reales.
- El tratamiento de las acciones posteriores al final (repetición de la última) puede introducir sesgos en la política si los episodios evaluados terminan de forma distinta a la de entrenamiento.
- No se especifican requisitos de hardware ni procedimientos de inferencia; el uso en producción requeriría pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-mixed-200-end-s101
- Modelo base citado en la model card: nvidia/GR00T-N1.7-3B (https://huggingface.co/nvidia/GR00T-N1.7-3B)
- Tarea Square de robomimic: https://robomimic.github.io/
- No se encontraron otros enlaces (papers, blogs, demos) en la información disponible.
