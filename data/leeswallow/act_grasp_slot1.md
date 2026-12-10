# leeswallow/act_grasp_slot1

## Resumen

`act_grasp_slot1` es una política de imitación (imitation learning) entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot de Hugging Face. La desarrolla el usuario `leeswallow` para el robot móvil manipulador Gongubot, equipado con un brazo OMX, y está especializada en una única tarea: agarrar objetos colocados en la ranura o compartimento número 1 de una bandeja de herramientas.

No se trata de un modelo de lenguaje ni de un modelo fundacional multimodal, sino de una política de control robótico de extremo a extremo que mapea observaciones (presumiblemente imágenes de cámara y estado de las articulaciones) a secuencias de acciones motoras. Con 51.596.934 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en el bucle de control de un robot real.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de cómo entrenar y desplegar una política ACT con LeRobot para una tarea de manipulación de precisión (pick de un objeto en una posición fija), y como pieza de un pipeline mayor de robótica móvil donde el movimiento hasta la ranura y la entrega del objeto se resuelven mediante rutas de coordenadas programadas, no aprendidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de extremo a extremo |
| Parametros totales | 51.596.934 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT, un transformer que aprende a predecir "chunks" de acciones (secuencias de acciones futuras) a partir de observaciones, lo que reduce el error de acumulación típico de las políticas paso a paso. En este caso se entrenó con `chunk_size` de 30 y `n_action_steps` de 15, es decir, predice bloques de 30 acciones y ejecuta 15 antes de recalcular, un compromiso habitual entre suavidad y reactividad.

El entrenamiento se realizó durante 60.000 pasos sobre el dataset `local/gongubot_grasp_ros`, compuesto por 75 episodios (del 75 al 149) de demostraciones de agarre en la ranura 1. La model card recomienda usar un ensamblado temporal (temporal ensembling) de 0,01, técnica que promedia predicciones solapadas para estabilizar la ejecución. No hay información sobre composición del dataset, aumentos de datos, ni sobre si se aplicó RLHF o ajuste posterior; en políticas de imitación como esta, el aprendizaje es supervisado por comportamiento (behavior cloning).

## Capacidades

- Ejecución de una tarea de agarre (grasp) sobre objetos situados en la ranura 1 de una bandeja de herramientas.
- Control de un brazo manipulador OMX montado sobre una base móvil (robot Gongubot).
- Generación de trayectorias de acción en bloques (action chunking) para movimientos suaves y consistentes.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni generación de texto.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento explícito.
- Tarea única y especializada: no generaliza a otras ranuras ni a otros objetos fuera de la distribución de entrenamiento.

## Casos de uso

- Automatización de picking en una celda de montaje: la política se ejecuta en el nodo `il_policy_node.py` del repositorio del autor para que el brazo OMX agarre la herramienta de la ranura 1 tras un posicionamiento previo por coordenadas.
- Banco de pruebas para investigación en imitation learning: sirve como referencia reproducible de un entrenamiento ACT con LeRobot sobre un dataset pequeño (75 episodios) y una tarea acotada.
- Base para transferencia a otras ranuras: el mismo pipeline de entrenamiento puede reutilizarse cambiando el dataset para aprender las ranuras 2, 3, etc.
- Prototipado de robots móviles manipuladores: combinado con la navegación y la ruta de coordenadas del repositorio `gongubot_mobile_robot`, permite validar la integración percepción-acción en un robot real.
- Docencia y demostraciones de robótica: ejemplo didáctico de cómo una política de 51,6 M de parámetros cabe en hardware modesto y ejecuta una tarea de manipulación en tiempo real.
- Evaluación de técnicas de estabilización: permite comparar configuraciones de temporal ensembling (por ejemplo, 0,01 frente a otros valores) sobre la misma política y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,6 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM, e incluso es viable en CPU para pruebas.
- GPU recomendadas: RTX 3060/4060 o superiores para ejecución en tiempo real; A100/H100 no son necesarias para inferencia, aunque pueden acelerar el reentrenamiento.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: LeRobot (librería nativa), con el nodo `il_policy_node.py` del repositorio del autor; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen del hardware, de la frecuencia de control del robot y del tamaño del chunk (30 acciones, 15 ejecutadas por inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_grasp_slot1 | 51,6 M | Grasp en ranura 1 (Gongubot/OMX) | no aplica | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable (típicamente 10-80 M) | Manipulación diversa según dataset | no aplica | según repositorio | Hugging Face |
| Políticas Diffusion Policy | variable | Manipulación visomotora | no aplica | según repositorio | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: solo agarra objetos en la ranura 1; no generaliza a otras posiciones, objetos ni tareas.
- Dataset pequeño (75 episodios): alta probabilidad de sobreajuste a las condiciones exactas de iluminación, posición y objetos de las demostraciones.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Sin información sobre sesgos, aunque en robótica los sesgos se manifiestan como fallos sistemáticos ante cambios de entorno (fondo, iluminación, variaciones del objeto).
- Riesgo de fallo silencioso: una política de imitación puede ejecutar acciones plausibles pero incorrectas sin señal de error; se recomienda supervisión humana y paradas de seguridad.
- Dependencia del pipeline externo: el movimiento hasta la ranura y la entrega se resuelven con rutas de coordenadas programadas, no con esta política; sustituirla sin adaptar ese pipeline romperá la tarea completa.
- Documentación mínima (model card breve en coreano): faltan detalles de dataset, preprocesado y métricas de éxito.
- Fecha de creación futura (2026-12-10) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leeswallow/act_grasp_slot1
- Repositorio del robot: https://github.com/JunYeoby/gongubot_mobile_robot
- Nodo de política: `mobile_robot_arm/scripts/il_policy_node.py` (dentro del repositorio anterior)
- LeRobot (framework): https://github.com/huggingface/lerobot
