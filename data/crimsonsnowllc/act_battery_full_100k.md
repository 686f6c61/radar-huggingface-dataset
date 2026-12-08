# CrimsonSnowLLC/act_battery_full_100k

## Resumen

ACT battery picker (SO-101) es una política de control robótico basada en la arquitectura Action Chunking Transformer (ACT), desarrollada por el equipo CrimsonSnow durante el hackathon LeRobot Bilbao (segunda edición, 20-22 de noviembre de 2026). El modelo resuelve una tarea concreta de manipulación: localizar una batería entre otros objetos sobre una mesa, recogerla con un brazo SO-101 y depositarla en una caja. Se entrenó desde cero con LeRobot 0.7.0 durante 100.000 pasos sobre 281 episodios teleoperados.

Con 51,6 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto de imitación (imitation learning) que se ejecuta en hardware modesto. Su relevancia radica en que demuestra un pipeline completo de robótica open source: dataset propio, entrenamiento reproducible en una única A100 en menos de dos horas y un bucle de verificación automática mediante un clasificador ResNet-18 que comprueba el éxito de cada ejecución y permite reintentos sin intervención humana.

No es un modelo de lenguaje ni un modelo multimodal general: es una política visomotora que mapea dos cámaras (cenital y de muñeca) a comandos de articulaciones. Su utilidad es por tanto específica de la robótica de manipulación y del ecosistema LeRobot, no de tareas de texto o generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), transformer con encoder visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación definida por el chunk de acciones, no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo robótico; sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo implementa ACT, un transformer diseñado para imitación visomotora que predice secuencias de acciones (chunks) en lugar de comandos individuales, lo que reduce el error de acumulación y suaviza el control. La entrada son dos flujos de imagen a 640×480: `observation.images.front` (cámara cenital) y `observation.images.gripper` (cámara de muñeca). La salida es la acción del brazo SO-101, condicionada a la calibración concreta del robot usada en las grabaciones (archivo `so100_follower` de SenseCraft Robotics).

El entrenamiento se realizó desde cero con LeRobot 0.7.0 durante 100.000 pasos, con batch de 8 y tasa de aprendizaje de 1e-5, sobre el dataset `CrimsonSnowLLC/battery-full-dataset`: 281 episodios teleoperados y 184.446 fotogramas a 30 fps. El cómputo total fue de 1 hora y 57 minutos en una única GPU A100 mediante Hugging Face Jobs. No se documenta uso de RLHF, DPO ni entrenamiento por refuerzo; es aprendizaje por imitación supervisado puro. Como innovación de despliegue, el sistema incluye un verificador externo (ResNet-18 entrenado en 8 minutos sobre 4.000 fotogramas etiquetados automáticamente desde la señal del gripper, con 99,8 % de acierto en episodios no vistos) que valida cada ejecución y dispara reintentos.

## Capacidades

- Manipulación robótica visomotora: localizar, agarrar y depositar una batería en una caja con un brazo SO-101.
- Control a partir de dos cámaras simultáneas (cenital y de muñeca) a resolución 640×480.
- Predicción de chunks de acciones para control suave y robusto.
- Ejecución autónoma con reintentos: integración con un clasificador ResNet-18 que verifica el éxito de la tarea.
- Retorno automático a la pose inicial tras cada ejecución.
- No soporta tool calling, function calling, agentes de texto, razonamiento multietapa, capacidades multilingües, visión general, audio ni modo de razonamiento. Es exclusivamente una política de control.

## Casos de uso

- Clasificación y recogida automatizada en líneas de montaje: el modelo puede recoger piezas pequeñas (como baterías) de una superficie y depositarlas en un contenedor, integrándose en una celda robotizada con brazo SO-101.
- Demostración reproducible de aprendizaje por imitación: sirve como referencia educativa para entrenar políticas ACT desde cero con LeRobot en menos de dos horas de A100.
- Prototipado rápido en hackathons y laboratorios: su tamaño (51,6 M de parámetros) y su repositorio de 0,2 GB permiten iterar y desplegar en hardware asequible.
- Investigación en verificación de tareas robóticas: el bucle con ResNet-18 ejemplifica cómo cerrar el ciclo percepción-acción-verificación sin intervención humana.
- Automatización de tareas de pick-and-place en entornos controlados con posiciones conocidas, usando la variante fine-tuned para cubrir huecos del área de trabajo.
- Base para fine-tuning en tareas similares: al estar entrenado desde cero y con un dataset propio, puede adaptarse a otras piezas u objetos con nuevas grabaciones teleoperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comportamiento cualitativo en pruebas propias: el modelo falló únicamente en dos huecos del área de trabajo (entre las marcas exteriores) donde no se grabaron datos; esos huecos los cubre la versión fine-tuned. El verificador ResNet-18 asociado reporta 99,8 % de acierto en episodios no vistos, pero es un componente externo, no una métrica del propio ACT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (aproximadamente 0,2 GB de pesos en fp32), la huella es muy reducida y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se validó en una A100.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos (RTX 4090, etc.) en la documentación.
- Opciones de despliegue: LeRobot 0.7.0 (`lerobot-rollout --policy.path=...`) y la CLI del equipo (`so demo`, `so try`) en Windows, macOS y Linux.
- Latencia y throughput: no disponibles; el entrenamiento de 100.000 pasos con batch 8 requirió 1 h 57 min en una A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrimsonSnowLLC/act_battery_full_100k | 51,6 M | no disponible | Pick-and-place de batería con SO-101 | no disponible | Hugging Face (39 descargas) |
| act_battery_finetune_locations_2026-11-22_03-35-47 | no disponible | no disponible | Igual, con cobertura de huecos del área | no disponible | Hugging Face (mismo autor) |
| Otras políticas ACT en LeRobot | no disponible | no disponible | Manipulación genérica | variable | Hugging Face |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otras políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo funciona para la tarea de recoger una batería y dejarla en una caja; no generaliza a otros objetos ni tareas sin reentrenamiento.
- Dependencia de la calibración: requiere la calibración concreta del brazo usada en las grabaciones (`so100_follower`) y las cámaras `observation.images.front` y `observation.images.gripper` a 640×480.
- Cobertura limitada del espacio de trabajo: falla en zonas no representadas en el dataset (dos huecos entre las marcas exteriores); se recomienda usar la versión fine-tuned para esos casos.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de producción.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje.
- Riesgo de sobreajuste al entorno de grabación (iluminación, fondo, posición de la mesa); no se documenta robustez ante cambios de escena.
- Modelo de hackathon con 39 descargas y 0 likes: madurez y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/CrimsonSnowLLC/act_battery_full_100k
- Dataset: https://huggingface.co/datasets/CrimsonSnowLLC/battery-full-dataset
- Versión fine-tuned: https://huggingface.co/CrimsonSnowLLC/act_battery_finetune_locations_2026-11-22_03-35-47
- Repositorio GitHub: https://github.com/SO-101-Hackathon/CrimsonSnow
- Paper ACT: https://huggingface.co/papers/2304.13705
