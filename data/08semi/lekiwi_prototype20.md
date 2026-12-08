# 08semi/lekiwi_prototype20

## Resumen

`08semi/lekiwi_prototype20` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario 08semi y publicado en Hugging Face Hub mediante la librería LeRobot de Hugging Face. Se trata de un prototipo orientado al robot móvil manipulador LeKiwi, concretamente a la variante `lekiwi_client`.

El modelo no es un modelo de lenguaje: es una política visomotora que consume el estado articular del robot (9 dimensiones) junto con dos flujos de imagen (cámara frontal a 480x640 y cámara de muñeca a 640x480) y produce un vector de acción de 9 dimensiones a 30 FPS. Con 51,67 millones de parámetros y un repositorio de 0,6 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto.

Su relevancia radica en que ejemplifica el flujo de trabajo actual de LeRobot para robótica de imitación: grabación de datos teleoperados, entrenamiento con ACT y despliegue directo con `lerobot-rollout`. No obstante, el entrenamiento registrado es extremadamente corto (11 pasos con batch size 8), por lo que debe considerarse un prototipo experimental y no una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.674.761 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política por imitación, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes por cámara) con un transformer que fusiona las observaciones (estado articular de 9 dimensiones y las dos imágenes) y genera un chunk de acciones futuras de forma autorregresiva sobre ese horizonte. La predicción por chunks reduce el error de compounding y mejora la estabilidad frente a políticas paso a paso. La entrada `observation.state` tiene forma `(9,)`, las imágenes `observation.images.front` con forma `(3, 480, 640)` y `observation.images.wrist` con forma `(3, 640, 480)`, y la salida `action` tiene forma `(9,)`.

El entrenamiento se realizó sobre el dataset `08semi/dataset_neo_arm`, con 93 episodios, 69.732 frames a 30 FPS y una única tarea descrita genéricamente como "My task description". La configuración reportada es de solo 11 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, sobre LeRobot 0.7.1. No se documenta composición del dataset, aumentación de datos, ni uso de RLHF/DPO (no aplicable en este paradigma). El número de pasos es insuficiente para una convergencia significativa, lo que sugiere que el checkpoint es un artefacto de prueba del pipeline más que un modelo entrenado.

## Capacidades

- Control visomotor de un robot LeKiwi: mapea estado articular e imágenes a acciones de 9 dimensiones.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acción, lo que aporta suavidad y reduce el error acumulado.
- Uso de dos cámaras simultáneas (frontal y de muñeca) para percepción multimodal.
- Inferencia en tiempo real a 30 FPS sobre hardware de consumo.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Prototipado de políticas de manipulación en LeKiwi: sirve como plantilla para validar el pipeline completo de LeRobot (grabación, entrenamiento, despliegue) antes de invertir en entrenamientos largos.
- Investigación en aprendizaje por imitación: permite reproducir el flujo ACT con un dataset pequeño (93 episodios) y comparar variantes de arquitectura o hiperparámetros.
- Docencia y formación en robótica: el modelo y su comando `lerobot-rollout` ofrecen un ejemplo mínimo y ejecutable de política visomotora.
- Pruebas de integración de hardware: útil para verificar cámaras, calibración y puertos del robot antes de entrenar políticas definitivas.
- Benchmark interno de latencia: con 51,7 M de parámetros, sirve para medir throughput de inferencia en GPUs de consumo dentro de un pipeline robótico.
- Base para fine-tuning: puede reentrenarse sobre un dataset mayor o distinto (otra tarea, otro robot de la misma familia) partiendo de estos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (51,7 M de parámetros), holgada en cualquier GPU moderna.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia en tiempo real; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, incluso en GPUs de gama baja y probablemente en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), scripts Python con la librería `lerobot`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles; el sistema está diseñado para operar a 30 FPS, pero no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 08semi/lekiwi_prototype20 | 51,7 M | no aplica | ACT para LeKiwi | no disponible | Hugging Face (0 descargas) |
| Políticas ACT de referencia en LeRobot | ~50 M (configuración típica) | no aplica | Manipulación genérica | Apache 2.0 (LeRobot) | Hugging Face / GitHub |
| Diffusion Policy (referencia) | variable | no aplica | Imitación visomotora | MIT (repo original) | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparables para este checkpoint concreto; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento insuficiente: 11 pasos con batch size 8 no permiten convergencia; la política probablemente no ejecuta la tarea de forma fiable.
- Sin evaluación: no hay resultados de éxito en robot real, ni en simulación.
- Dataset mínimo y de una sola tarea: 93 episodios con descripción genérica ("My task description"), lo que limita la generalización.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor.
- Sesgos: al ser un modelo de imitación, hereda los sesgos de las demostraciones (posiciones, iluminación, objetos y operador concretos).
- Riesgo de alucinación en el sentido robótico: puede generar acciones plausibles pero incorrectas ante estados fuera de distribución.
- Dependencia de hardware específico: cámaras y robot LeKiwi con nombres de observación concretos; no es portable a otros robots sin reentrenamiento.
- Sin soporte multilingüe ni de texto: no debe emplearse para tareas de lenguaje.
- Fecha de creación inusual (2026-12-08) y cero descargas/likes: tratar como artefacto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/08semi/lekiwi_prototype20
- Dataset de entrenamiento: https://huggingface.co/datasets/08semi/dataset_neo_arm
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=08semi/dataset_neo_arm
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
