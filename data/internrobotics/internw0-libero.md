# InternRobotics/InternW0-Libero

## Resumen

InternW0-Libero es un checkpoint de robótica especializado en manipulación, desarrollado por InternRobotics como ajuste posterior (post-training) de InternW0-Base sobre el benchmark LIBERO. Se trata de un modelo de video-acción nativo (`w0`) que combina un planificador lento de vídeo futuro basado en Wan2.2-TI2V-5B (VideoDiT) con un ejecutor rápido ActionDiT, de modo que el sistema puede predecir trayectorias visuales a largo plazo y, a partir de ellas, generar bloques de acciones de control a 20 Hz.

El checkpoint tiene 7.352.528.643 elementos de parámetros en bfloat16 (unos 14,7 GB en disco) y se ha entrenado sobre las suites `libero_goal` y `libero_10` siguiendo la receta R13, con acciones EEF10 nativas, horizonte de acción de 64 pasos dividido en cuatro bloques de 16 y un horizonte de plan de vídeo de 96 ticks. Su relevancia radica en que alcanza un 98,6 % de éxito medio en las cuatro suites oficiales de LIBERO (1.972 de 2.000 rollouts), con 97,0 % en la tarea más difícil, `libero_10`.

No es un modelo de Transformers autónomo: se distribuye como checkpoint nativo `w0` destinado a evaluación en LIBERO o a post-entrenamiento continuado con el código público del proyecto. La licencia MIT facilita su uso tanto en investigación como en desarrollos comerciales de robótica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vídeo-acción híbrida: planificador VideoDiT basado en Wan2.2-TI2V-5B y ejecutor ActionDiT con routing K/V condicionado por observación |
| Parámetros totales | 7.352.528.643 elementos (1.977 tensores) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (horizonte de plan de vídeo de 96 ticks; horizonte de acción de 64 pasos en cuatro bloques de 16) |
| Tipos de cuantización | No disponible (serialización nativa en bfloat16) |
| Idiomas soportados | Inglés (etiqueta del repositorio); el modelo opera sobre observaciones visuales y acciones, no sobre texto libre |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo PyTorch (`InternW0-Libero.pt`, alias `pytorch_model.bin`), bfloat16 |

## Arquitectura y entrenamiento

InternW0 acopla dos componentes de difusión: un planificador lento de vídeo futuro (Wan2.2-TI2V-5B VideoDiT) que genera planes visuales a largo plazo, y un ejecutor rápido ActionDiT que produce bloques de acciones. El mecanismo clave es el routing K/V de chunks condicionado por observación, que adapta el contexto de vídeo futuro almacenado en caché a los estados recién observados; así se reutilizan predicciones de horizonte largo sin sacrificar la reactividad de los bloques de acción.

El post-entrenamiento R13 parte de InternW0-Base (paso de preentrenamiento heterogéneo 30.000) e inicializa desde un checkpoint LIBERO previo en el paso 2.640. Se usan las suites `libero_goal` y `libero_10` con muestreo aleatorio de fotogramas (100.000 muestras por época), 10 épocas, batch size de 48 por proceso, learning rate de 5e-5 con decaimiento coseno y semilla 42. Las acciones y propriocepción son EEF10 nativas a 20 Hz, con offset de acción muestreado en [0, 15], horizonte de 64 y K=8 soft prompts objetivo. Se seleccionó el paso 600 frente al paso final 660 según la evaluación completa de las cuatro suites. El checkpoint embebe configuración de comportamiento, receta de entrenamiento, estadísticas y procedencia (esquema v4), y el cargador público valida el contrato semántico antes de cargar los pesos.

## Capacidades

- Generación de bloques de acción de manipulación robótica (16 acciones por bloque, hasta 64 pasos de horizonte) a partir de observaciones visuales.
- Planificación de vídeo futuro a largo plazo (96 ticks) con un VideoDiT de 5B como planificador.
- Control reactivo de horizonte largo mediante routing K/V condicionado por observación.
- Manipulación de precisión en el dominio LIBERO/Franka con acciones delta EEF10 (10 ranuras nativas, dimensión canónica acción/propriocepción de 37).
- Ejecución de tareas de las suites LIBERO Spatial, Object, Goal y Long (`libero_10`).
- No dispone de generación de texto libre, tool calling, capacidades de agentes conversacionales ni procesamiento de audio.

## Casos de uso

- Evaluación estandarizada en LIBERO: el checkpoint está pensado para reproducir los resultados de las cuatro suites oficiales con el cargador y las configuraciones públicas, lo que permite comparar recetas de post-entrenamiento con una referencia de 98,6 % de éxito medio.
- Investigación en modelos de vídeo-acción: sirve como punto de partida para estudiar el efecto del routing K/V de chunks sobre el rendimiento en tareas de manipulación de horizonte largo.
- Post-entrenamiento continuado en nuevos dominios: al ser un checkpoint `w0` nativo con contrato semántico y estadísticas de normalización incluidas, se puede reentrenar sobre otros entornos robóticos partiendo de una base ya ajustada a LIBERO.
- Manipulación de objetos en robótica de laboratorio: las acciones EEF10 a 20 Hz y el control por bloques de 16 permiten ejecutar tareas de agarre y colocación con un Franka en configuraciones de evaluación reproducibles.
- Tareas de horizonte largo (`libero_10`): el planificador de vídeo de 96 ticks y el ejecutor con routing K/V están diseñados para encadenar subtareas, lo que resulta adecuado para secuencias de manipulación de varios pasos.
- Benchmarking de sistemas de control basados en mundo: el modelo puede integrarse en pipelines de evaluación que midan éxito por tarea y detecten degradación entre checkpoints, gracias a los ficheros `evaluation_summary.json` y `evaluation_meta.json` incluidos.
- Estudio de eficiencia planificador/ejecutor: la separación entre un VideoDiT lento y un ActionDiT rápido permite analizar compromisos entre frecuencia de replanificación y latencia de control.

## Benchmarks y rendimiento

Resultados de la evaluación oficial del paso 600 sobre las cuatro suites de LIBERO (40 tareas, 50 ensayos por tarea, 2.000 rollouts, semilla de entorno e inicialización 42, 30 pasos de asentamiento, ejecución de las 16 acciones por bloque):

| Suite | Éxito |
|---|---:|
| Spatial | 99,4 % |
| Object | 99,4 % |
| Goal | 98,6 % |
| Long (`libero_10`) | 97,0 % |
| Media | 98,6 % |
| Éxitos totales | 1.972 / 2.000 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K y similares) ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint en bfloat16 ocupa 14,7 GB en disco, por lo que se necesita al menos esa cifra de memoria más el espacio de activaciones y del búfer de vídeo del planificador.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encajan GPU de centro de datos como A100 o H100 de 40/80 GB.
- Cabe en GPU de consumo: no disponible; con 14,7 GB de pesos en bfloat16 no cabría en tarjetas de 16 GB sin cuantización, y no se documentan formatos cuantizados.
- Opciones de despliegue: cargador público del repositorio `InternW0` (GitHub) con las configuraciones `evaluation_config.yaml` y `posttrain_config.yaml`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la ejecución usa 30 pasos de asentamiento y bloques de 16 acciones con 10 inferencias por chunk según la configuración citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternW0-Libero | 7,35 B (bfloat16) | Plan de vídeo de 96 ticks; acción de 64 en 4×16 | 98,6 % medio (2.000 rollouts) | MIT | Hugging Face, checkpoint nativo PyTorch |
| InternW0-Base | No disponible | No disponible | No disponible (es el preentrenamiento heterogéneo del que deriva) | No disponible en la información | Hugging Face (`InternRobotics/InternW0-Base`) |
| Otros modelos de manipulación LIBERO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos numéricos de modelos de terceros para una comparación rigurosa; la única referencia directa es el checkpoint base del propio proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo está entrenado exclusivamente con datos de simulación LIBERO/Franka, lo que limita la transferencia a entornos reales sin ajuste adicional.
- Riesgo de alucinación: no aplica en el sentido textual, pero existe el riesgo habitual de planes de vídeo irreales que producen acciones no ejecutables físicamente.
- Limitaciones de dominio: el checkpoint está post-entrenado para el dominio `libero/franka`; su uso fuera de LIBERO requiere reentrenamiento.
- Idiomas: la etiqueta es `en`, pero el modelo no procesa instrucciones de texto libre; opera sobre observaciones visuales y acciones.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo deriva de Wan2.2-TI2V-5B y no se detallan en la información disponible las condiciones de ese componente base; conviene verificarlas antes de producción.
- Formato no estándar: no es un modelo de Transformers y no carga con `AutoModel`; requiere el cargador del proyecto con validación de contrato semántico.
- Reproducibilidad: la evaluación se realizó con semilla de política sin fijar y 10 inferencias por chunk, por lo que la reproducción exacta puede variar.
- Rendimiento en hardware: no se publican requisitos de memoria ni latencias, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/InternRobotics/InternW0-Libero
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Base
- Paper: https://arxiv.org/abs/2609.27656
- Proyecto: https://internrobotics.github.io/internw0
- Código: https://github.com/InternRobotics/InternW0
