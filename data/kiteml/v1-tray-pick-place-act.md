# kiteml/v1-tray-pick-place-act

## Resumen

kiteml/v1-tray-pick-place-act es una política de robótica basada en ACT (Action Chunking with Transformers, paper arXiv:2304.13705) entrenada desde cero por kiteml para una tarea concreta de pick-and-place de bandejas con un brazo robótico SO-101. El modelo se distribuye en formato LeRobot y consume observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB de 480×640) para producir comandos de acción de 6 dimensiones.

Se trata de un checkpoint de política especializada, no de un modelo de lenguaje: su propósito es controlar el brazo SO-101 en la tarea de recoger y colocar bandejas definida en el dataset `kiteml2/so101-pickup-tray`. Con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, está pensado para ejecutarse en hardware modesto junto al stack LeRobot.

Es relevante como ejemplo de flujo de entrenamiento de políticas robóticas de extremo a extremo con Kite y LeRobot, aunque el autor no publica tasa de éxito ni licencia, lo que limita su evaluación objetiva y su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política robótica, no LM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT, un transformer con encoder de observaciones (imágenes y estado) y decoder de acciones que predice "chunks" de acciones futuras en lugar de una sola acción por paso. Esto reduce el error de compounding y mejora la estabilidad en tareas de manipulación. Las entradas son `observation.state` (vector de 6), `observation.images.top` (3×480×640) y `observation.images.gripper` (3×480×640); la salida es `action` (vector de 6).

El entrenamiento se realizó desde cero sobre el dataset `kiteml2/so101-pickup-tray` durante 30.000 pasos con batch size 8, usando la plataforma Kite. No se especifican detalles sobre aumentos de datos, composición del dataset ni si hubo fases de ajuste adicionales. Tampoco se publica tasa de éxito del checkpoint.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo SO-101.
- Percepción multimodal: procesa dos cámaras RGB (vista superior y de pinza) junto con el estado articular.
- Ejecución de una tarea específica: pick-and-place de bandejas según el dataset de entrenamiento.
- Integración con LeRobot: carga mediante `get_policy_class("act").from_pretrained(...)` y pre/post-procesadores estándar.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de capacidades de audio o visión general fuera del dominio de la tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede controlar un SO-101 para recoger y colocar bandejas en un entorno controlado, aprovechando las dos cámaras para localizar el objeto y la pinza.
- Prototipado de políticas robóticas con LeRobot: sirve como referencia para validar el pipeline de carga, preprocesado y ejecución de políticas ACT antes de entrenar variantes propias.
- Investigación en aprendizaje por imitación: útil como baseline reproducible (30.000 pasos, batch 8) para comparar configuraciones de ACT sobre el mismo dataset.
- Generación de datos sintéticos de demostración: al ejecutar la política sobre el brazo real o simulado se pueden recoger trayectorias adicionales para reentrenamiento.
- Integración en celdas de manipulación de bajo coste: al tener 51,6 M de parámetros y 0,2 GB de pesos, puede desplegarse en equipos con GPU consumer junto al brazo SO-101.
- Educación y demostraciones de robótica: ejemplo práctico de extremo a extremo (dataset, entrenamiento con Kite, despliegue con LeRobot) para cursos o talleres.
- Evaluación comparativa de políticas ACT: punto de partida para medir el efecto de cambios en el dataset o en hiperparámetros sobre la tarea de bandejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en fp32 serían aproximadamente 0,2 GB de pesos, más el coste de los dos encoders de imagen a 480×640 (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: LeRobot (librería oficial del checkpoint); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de otros checkpoints comparables en la información proporcionada. Como referencia cualitativa, cualquier política ACT entrenada sobre el mismo dataset `kiteml2/so101-pickup-tray` sería directamente comparable, pero no se han identificado alternativas concretas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/v1-tray-pick-place-act | 51,6 M | no aplica | no publicado | no disponible | Hugging Face (LeRobot) |
| Alternativas ACT sobre el mismo dataset | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otras políticas robóticas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se publica tasa de éxito: no hay evidencia objetiva del rendimiento del checkpoint en la tarea.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Especialización extrema: la política está entrenada para una única tarea (pick-and-place de bandejas) y un único robot (SO-101); no generaliza a otras tareas ni morfologías.
- Dependencia del entorno de entrenamiento: cambios en iluminación, cámara, posición de la bandeja o calibración del brazo pueden degradar el rendimiento.
- Sesgos y alucinaciones: no aplican en el sentido de un LM, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Sin información sobre seguridad: no se documentan límites de par, paradas de emergencia ni protocolos de seguridad para el brazo.
- Dataset y detalles de entrenamiento poco documentados: solo se indican pasos y batch size; no hay información sobre número de episodios, diversidad de objetos ni validación.
- Repositorio con muy poca tracción (6 descargas, 0 likes) y actualizado en diciembre de 2026; conviene verificar la vigencia del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v1-tray-pick-place-act
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (librería): https://github.com/huggingface/lerobot
- Kite (plataforma de entrenamiento): https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
