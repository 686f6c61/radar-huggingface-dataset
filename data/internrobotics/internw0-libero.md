# InternRobotics/InternW0-Libero

## Resumen

InternW0-Libero es un checkpoint de postentrenamiento de tarea del modelo InternW0, desarrollado por InternRobotics y especializado en el benchmark LIBERO de manipulación robótica. Deriva del checkpoint de preentrenamiento heterogéneo InternW0-Base y se ha postentrenado de forma conjunta en las cuatro suites de LIBERO (Spatial, Object, Goal y Long) durante 50 épocas en una única etapa. El objetivo es resolver tareas de manipulación de franka con acciones EEF10 nativas a 20 Hz.

La arquitectura es un modelo vídeo-acción que acopla un planificador lento Wan2.2-TI2V-5B VideoDiT con un ejecutor rápido ActionDiT. Incorpora enrutamiento K/V de chunks condicionado por observación, lo que permite reutilizar predicciones de vídeo de largo horizonte adaptándolas a estados recién observados y generar chunks de acción con baja latencia.

Es relevante porque ofrece un checkpoint nativo de 7.350 millones de parámetros con licencia MIT, configuraciones de entrenamiento y evaluación reproducibles, y resultados publicados cercanos al 99 % de éxito en LIBERO, lo que lo convierte en una referencia práctica para investigación y desarrollo de políticas robóticas entrenadas por flow matching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo video-accion con planificador VideoDiT (Wan2.2-TI2V-5B) lento y ejecutor ActionDiT rapido; enrutamiento K/V de chunks condicionado por observacion |
| Parametros totales | 7.352.528.643 (1.977 tensores) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en ventana de tokens; horizonte de planificacion de video de 96 ticks de accion, horizonte de accion de 64 con chunks de 16, offset maximo 15, 0 frames de historial |
| Tipos de cuantizacion | No disponible; serializacion en bfloat16 |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Checkpoint nativo PyTorch (`InternW0-Libero.pt`, alias LFS `pytorch_model.bin`), 14.705.436.947 bytes, bfloat16 |

## Arquitectura y entrenamiento

InternW0-Libero no es un modelo de Transformers independiente, sino un checkpoint nativo `w0`. La arquitectura combina un planificador de vídeo lento Wan2.2-TI2V-5B VideoDiT con un ejecutor ActionDiT rápido. El mecanismo de enrutamiento K/V de chunks condicionado por observación adapta la caché de contexto de vídeo futuro a los estados nuevos, permitiendo reutilizar predicciones de largo horizonte mientras se generan chunks de acción de respuesta rápida. Las especificaciones del checkpoint indican un horizonte de plan de vídeo de 96 ticks de acción, stride vídeo/acción de 8, horizonte de acción de 64 dividido en cuatro chunks de 16 acciones, dimensión canónica de acción/propriocepción de 37, 37 slots EEF10 nativos de 10, K=8 soft prompts objetivo y acciones delta EEF10 alineadas por filas.

El entrenamiento parte de los pesos de InternW0 en el paso 30.000 del preentrenamiento y se ejecuta en una sola etapa con una interfaz `libero/franka` de acción y propiocepción inicializada desde cero. Se entrenan conjuntamente `libero_spatial`, `libero_object`, `libero_goal` y `libero_10` durante 50 épocas, con muestreo aleatorio de frames y 100.000 muestras por época, batch de 48 por proceso, learning rate de 5e-5 con decaimiento coseno y semilla 42. Las acciones y propiacepción nativas son EEF10 a 20 Hz, con offset de acción muestreado en `[0, 15]`, horizonte de 64 en cuatro chunks de 16 y K=8 soft prompts objetivo. Los pesos publicados se guardaron en el paso 9.000; la configuración resuelta está en `training_config.yaml` y las estadísticas de normalización en `normalization.json`.

## Capacidades

- Generacion de acciones roboticas para manipulacion: produce acciones EEF10 nativas a 20 Hz compatibles con el entorno LIBERO y el robot franka.
- Planificacion por modelo de mundo de video-accion: genera un plan de video de hasta 96 ticks y lo convierte en chunks de accion.
- Postentrenamiento y evaluacion en LIBERO: cubre las suites Spatial, Object, Goal y Long (`libero_10`).
- Ejecucion en chunks: 4 chunks de 16 acciones por horizonte de accion, con regeneracion del plan de video en cada chunk.
- Inferencia con flow matching: el checkpoint emplea flow matching para la generacion de acciones, segun las etiquetas del autor.
- Condicionamiento por observacion y propiacepcion: usa estado observado y propiacepcion con estadisticas de normalizacion propias del dominio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso de proposito general: no disponible.
- Capacidades multilingues: solo etiquetado en ingles; no aplica a generacion de lenguaje general.
- Capacidades especiales: prompts suaves K=8, binarizacion de pinza en tiempo de ejecucion, transporte PNG sin perdida.

## Casos de uso

- Evaluacion de referencia en LIBERO: el checkpoint esta disenado para ejecutar el protocolo del paper, con 50 ensayos por tarea y semilla 42, lo que permite reproducir y comparar la tasa de exito de 98,6 % de media.
- Investigacion en politicas de manipulacion: sirve como punto de partida para experimentos de flow matching y planificacion video-accion sobre las cuatro suites LIBERO.
- Postentrenamiento continuado en dominios de manipulacion: al partir de InternW0-Base y conservar configuracion y estadisticas normalizadas, puede adaptarse a nuevas tareas o entornos `libero/franka` con una interfaz de accion propia.
- Investigacion en modelos de mundo para robotica: el planificador VideoDiT y el enrutamiento K/V permiten estudiar la reutilizacion de predicciones de video de largo horizonte en entornos fisicos.
- Desarrollo de pipelines roboticos con MuJoCo: el protocolo publicado usa MuJoCo 3.3.2 con limites de 400 pasos para Spatial, Object y Goal y 700 pasos para `libero_10`, lo que facilita integrar el checkpoint en simulacion.
- Planificacion de trayectorias con horizonte largo: los chuncks de accion de 16 pasos y el plan de video de 96 ticks son utiles para tareas de manipulacion encadenada en `libero_10`.
- Transferencia a robot franka real: el checkpoint define acciones delta EEF10 alineadas por filas y normalizacion especifica de LIBERO, lo que permite usarlo como base para experimentos de despliegue en franka con la media de supervision correspondiente.

## Benchmarks y rendimiento

Resultados publicados en la tabla 2 del paper para esta configuracion de entrenamiento:

| Spatial | Object | Goal | Long (`libero_10`) | Media |
|---:|---:|---:|---:|---:|
| 99,4 % | 99,4 % | 98,6 % | 97,0 % | 98,6 % |

El protocolo de evaluacion ejecuta 50 ensayos en cada una de las 40 tareas, con semilla de entorno e inicializacion 42, semilla de difusion de politica sin definir, 30 pasos de asentamiento, ejecucion de las 16 acciones por chunk, 10 pasos de inferencia, binarizacion de pinza en tiempo de ejecucion, transporte PNG sin perdida, limite de 400 pasos para Spatial/Object/Goal y 700 pasos para `libero_10`, con MuJoCo 3.3.2. El plan de video se regenera para cada chunk de accion. No se ha incluido aun el registro de evaluacion por tarea de este checkpoint. No hay comparacion publicada en la informacion disponible con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el checkpoint ocupa 14,7 GB en bfloat16, por lo que cabe en GPUs de al menos 16 GB en bfloat16 sin margen para estados intermedios de VideoDiT y ActionDiT.
- GPU recomendadas: no disponibles; por tamano de checkpoint, son razonables GPUs de centro de datos como A100 (40/80 GB) o H100, asi que la recomendacion concreta no esta confirmada por el autor.
- Cabe en GPU de consumo: no confirmado; en bfloat16 el peso de 14,7 GB deja poco margen en RTX 4090 (24 GB) para las activaciones de los dos componentes DiT.
- Opciones de despliegue: checkpoint nativo PyTorch cargado con la libreria publica de InternW0 y comprobacion de contrato semantico; compatible con evaluation_config.yaml y posttrain_config.yaml. vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica 10 pasos de inferencia, 4 chunks de 16 acciones por horizonte de accion y regeneracion del plan de video por chunk.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos de la misma categoria en la informacion disponible. Dentro del propio proyecto, el punto de partida es InternW0-Base, preentrenado de forma heterogenea y usado en el paso 30.000 como base para este postentrenamiento, pero no se ofrecen metricas comparativas de ambos checkpoints.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InternW0-Libero | 7.352.528.643 | Horizonte de accion 64, plan de video 96 ticks | 98,6 % de media en LIBERO | MIT | Hugging Face |
| InternW0-Base | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El checkpoint no es autocontenido: requiere obtener por separado y cumplir licencias de recursos externos, segun la model card que aparece truncada.
- No es un modelo de Transformers independiente; esta pensado para evaluacion LIBERO o postentrenamiento continuado compatible.
- Solo se ha entrenado para `libero/franka` con acciones EEF10 nativas a 20 Hz; fuera de LIBERO o franka no se garantiza su comportamiento.
- Las estadisticas de normalizacion son especificas de LIBERO; usarlas fuera de ese dominio introduce un riesgo de desalineacion de acciones y propiacepcion.
- El registro de evaluacion por tarea no se incluye aun; la tasa de exito publicada agregada no permite auditar tareas individuales.
- La evaluacion depende de MuJoCo 3.3.2, 30 pasos de asentamiento, binarizacion de pinza y limites de 400/700 pasos; cambiar el protocolo invalida la comparabilidad.
- Solo se declara ingles como idioma; no hay capacidades de lenguaje general, tool calling ni razonamiento simbólico.
- No se dispone de datos de sesgos, tasas de alucinacion fisica ni degradacion fuera de distribucion. No hay advertencias explicitas de uso comercial en la licencia MIT, pero el uso en robotica real debe validarse por su cuenta.
- La versión de la model card disponible esta truncada en la seccion de recursos externos, por lo que puede haber requisitos adicionales no visibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InternRobotics/InternW0-Libero
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Base
- Paper: https://arxiv.org/abs/2609.27656
- Proyecto InternW0: https://sage-physicalai.github.io/internw0/
- Codigo en GitHub: https://github.com/Sage-PhysicalAI/InternW0
