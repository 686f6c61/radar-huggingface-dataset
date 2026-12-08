# CrimsonSnowLLC/act_battery_finetune_locations_2026-11-22_03-35-47

## Resumen

El modelo `CrimsonSnowLLC/act_battery_finetune_locations_2026-11-22_03-35-47` es una política de imitación basada en la arquitectura ACT (Action Chunking Transformer) desarrollada por el equipo CrimsonSnow para el hackathon LeRobot Bilbao 2026. Resuelve una tarea robótica concreta: el control de un brazo SO-101 para recoger una batería y depositarla en una caja, incluyendo posiciones que el modelo base no había visto durante su entrenamiento. Se trata de un ajuste fino del modelo `act_battery_full_100k`, que se entrenó durante 100.000 pasos sobre 281 episodios.

El interés de esta ficha radica en que es un ejemplo representativo de cómo el ecosistema LeRobot permite reutilizar políticas preentrenadas y especializarlas con pocos datos adicionales: solo 12 episodios nuevos (duplicados para darles un peso aproximado del 9 %) y 20.000 pasos de ajuste fino, completados en unos 25 minutos sobre una A100. El resultado es un modelo de demostración que, según el autor, completó con éxito 9 de 11 intentos registrados en la primera pasada.

Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado exclusivamente a robótica de manipulación, no a generación de texto ni a tareas cognitivas generales. Su relevancia es práctica para quienes trabajan con brazos de bajo coste y quieren un punto de partida reproducible para tareas de pick-and-place.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación |
| Parámetros totales | 51.668.614 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Modelo base | CrimsonSnowLLC/act_battery_full_100k |
| Dataset de ajuste | CrimsonSnowLLC/battery-full-plus-locations |
| Tamaño del repositorio | 0,2 GB |
| Hardware de entrenamiento | 1× A100 (Hugging Face Jobs) |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer diseñada para imitación robótica que predice *chunks* de acciones (secuencias de posiciones articulares) en lugar de acciones individuales, lo que reduce el error acumulado y mejora la estabilidad del control. El modelo parte de `act_battery_full_100k`, entrenado durante 100.000 pasos sobre 281 episodios de demostración teleoperada con el brazo SO-101.

El ajuste fino se realizó sobre el dataset `battery-full-plus-locations`, compuesto por los 281 episodios originales más 12 episodios nuevos en los que la batería se distribuye a lo largo de todo el arco de trabajo. Los episodios nuevos se incluyeron dos veces para que representaran aproximadamente el 9 % del total, resultando en 305 episodios y 202.830 fotogramas. El entrenamiento consistió en 20.000 pasos con batch de 8 y tasa de aprendizaje de 1e-5, durante unos 25 minutos en una A100. No se documentan técnicas de RLHF, DPO ni decodificación especulativa; se trata de aprendizaje por imitación supervisado.

## Capacidades

- Control de un brazo robótico SO-101 para tareas de pick-and-place de una batería.
- Predicción de secuencias de acciones (action chunking) a partir de observaciones visuales.
- Procesamiento de dos cámaras simultáneas: `observation.images.front` (vista cenital) y `observation.images.gripper` (vista de muñeca), a 640×480.
- Generalización a posiciones de la batería no vistas por el modelo base (los dos huecos del área de trabajo).
- Ejecución de la política con reintentos automáticos mediante el comando `so demo`, con verificación de éxito por un modelo de visión propio del equipo.
- Modo de ejecución manual (`so try`) para marcar éxito o fracaso tras cada intento.
- No dispone de tool calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- **Automatización de pick-and-place en línea de montaje**: el modelo controla el brazo para recoger una batería y colocarla en una caja, cubriendo posiciones a lo largo de todo el arco de trabajo. Es adecuado porque el ajuste fino amplió la cobertura espacial del modelo base.
- **Prototipado rápido en robótica de bajo coste**: con un SO-101 y dos cámaras USB a 640×480 se puede desplegar una política funcional en minutos, usando `lerobot-rollout` con LeRobot 0.7.0.
- **Investigación en aprendizaje por imitación**: sirve como referencia reproducible para estudiar el efecto del reequilibrado de datos (duplicar episodios nuevos para darles más peso) en el ajuste fino de políticas ACT.
- **Demostraciones educativas en hackathons y talleres**: el repositorio del equipo incluye comandos `so demo` y `so try`, así como vídeos y un registro CSV de intentos, lo que facilita reproducir la experiencia en formación.
- **Evaluación de robustez ante escenarios con clutter**: el autor registra un fallo en una esterilla desordenada que requirió un segundo intento, lo que permite usar el modelo para medir la sensibilidad al entorno.
- **Integración en pipelines de verificación automática**: el comando `so demo` incorpora reintentos y validación con un modelo de visión, un patrón reutilizable para tareas de control con comprobación de resultado.
- **Base para nuevos ajustes finos**: al ser un checkpoint intermedio sobre `act_battery_full_100k`, puede servir de punto de partida para añadir más posiciones u objetos con pocos episodios adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor proporciona una métrica propia de éxito en el brazo real: 9 de 11 intentos registrados colocaron la batería en la caja en la primera pasada, y los otros dos en la segunda (uno de ellos sobre una esterilla desordenada). El registro completo está en `journal/demo.csv` del repositorio del equipo.

| Métrica | Resultado |
|---|---|
| Intentos registrados | 11 |
| Éxito en primera pasada | 9 de 11 |
| Éxito tras reintento | 2 de 11 |
| Tasa de éxito final | 11 de 11 |
| Entrenamiento de ajuste fino | 20.000 pasos, ~25 min en 1× A100 |

## Requisitos de hardware

- **Inferencia**: el modelo tiene 51,7 M de parámetros y el repositorio pesa 0,2 GB, por lo que la inferencia es muy ligera; no se especifica VRAM exacta, pero cabe holgadamente en cualquier GPU consumer moderna.
- **GPU recomendadas**: para entrenamiento, una A100 fue suficiente (25 minutos para 20.000 pasos). Para inferencia, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; también es viable en CPU para pruebas.
- **GPU consumer**: sí cabe en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no se publican cifras de latencia.
- **Despliegue**: LeRobot 0.7.0 mediante `lerobot-rollout --policy.path=...`; también los comandos propios del equipo `so demo` y `so try`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles.
- **Requisitos de entorno**: cámaras `observation.images.front` y `observation.images.gripper` a 640×480, y la calibración del brazo usada en las grabaciones (archivo `so100_follower` de SenseCraft Robotics).

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrimsonSnowLLC/act_battery_finetune_locations_2026-11-22_03-35-47 | 51,7 M | Pick-and-place de batería con SO-101 | No aplica | No disponible | Hugging Face (43 descargas) |
| CrimsonSnowLLC/act_battery_full_100k | No disponible | Pick-and-place de batería con SO-101 (modelo base) | No aplica | No disponible | Hugging Face |
| Otras políticas ACT de LeRobot | Variable | Manipulación genérica | No aplica | Variable | Hugging Face / LeRobot |

No se dispone de datos de benchmarks comparativos con otras políticas ACT en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- **Licencia no especificada**: no se indica licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- **Alcance muy restringido**: la política está entrenada exclusivamente para recoger una batería y depositarla en una caja con un brazo SO-101; no generaliza a otros objetos, tareas ni robots.
- **Dependencia de calibración y cámaras**: requiere la calibración exacta del brazo (`so100_follower`) y las dos cámaras a 640×480; cambios en la disposición o en la iluminación pueden degradar el rendimiento.
- **Sensibilidad al entorno**: el propio autor registra un fallo en una esterilla desordenada que necesitó un segundo intento, lo que sugiere fragilidad ante clutter.
- **Riesgo de alucinación**: no aplica en el sentido lingüístico, pero la política puede generar trayectorias incorrectas o inseguras sin aviso; se recomienda supervisión humana y límites de par en el brazo.
- **Sesgos**: no documentados; el dataset procede de demostraciones teleoperadas de un único equipo, por lo que puede reflejar sesgos de estilo de manipulación.
- **Idioma y contexto**: no aplica, al no ser un modelo de lenguaje.
- **Madurez**: es un modelo de hackathon con 43 descargas y sin validación externa; no debe tratarse como un componente listo para producción sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrimsonSnowLLC/act_battery_finetune_locations_2026-11-22_03-35-47
- Modelo base: https://huggingface.co/CrimsonSnowLLC/act_battery_full_100k
- Dataset de ajuste: https://huggingface.co/datasets/CrimsonSnowLLC/battery-full-plus-locations
- Repositorio del equipo: https://github.com/SO-101-Hackathon/CrimsonSnow
- Registro de intentos: https://github.com/SO-101-Hackathon/CrimsonSnow/blob/main/journal/demo.csv
- Vídeo de demostración: https://github.com/SO-101-Hackathon/CrimsonSnow/blob/main/docs/presentation/video/final_model_3x.mp4
