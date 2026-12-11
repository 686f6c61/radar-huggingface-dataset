# manik2375/act_so101_stick_vertical

## Resumen

ACT Policy — SO-101 Vertical Stick Pick and Place es una política de control robótico basada en la arquitectura ACT (Action Chunking with Transformers), entrenada con la librería LeRobot de Hugging Face para una tarea concreta de manipulación: recoger un palo vertical y depositarlo en un contenedor utilizando un brazo seguidor SO-101. No se trata de un modelo de lenguaje, sino de un modelo de imitación que mapea observaciones visuales y propioceptivas a comandos motores de bajo nivel.

El modelo cuenta con 51.668.614 parámetros (aproximadamente 52M) y fue entrenado sobre un dataset propio de 77 episodios que suman 54.432 fotogramas a 30 fps, capturados con dos cámaras (vista superior y vista de muñeca) a resolución 640×480. El entrenamiento se realizó durante 40.000 pasos con un tamaño de lote de 8 y precisión mixta (AMP) sobre una GPU NVIDIA RTX 3050 Laptop con 6 GB de VRAM, lo que demuestra que la tarea es reproducible en hardware de consumo.

Su relevancia radica en que ejemplifica el flujo completo de LeRobot para robótica de imitación de bajo coste: un brazo SO-101 asequible, un dataset pequeño y una política ACT compacta que puede desplegarse en tiempo real mediante `lerobot-rollout`. Es un modelo de nicho, orientado a experimentación y reproducción de tareas concretas, no a propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 (~52M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; usa ventana de observación propia de ACT) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible (modelo robótico, sin procesamiento de lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura ACT (Action Chunking with Transformers) es un transformer que predice trozos ("chunks") de acciones futuras a partir de observaciones multimodales. En este caso, las entradas son dos flujos de imagen (`observation.images.top` y `observation.images.wrist`, ambas a 640×480) más el estado propioceptivo del brazo SO-101, y la salida es una secuencia de comandos motores para el seguidor. ACT emplea un encoder visual, un transformer que fusiona observaciones y un decoder que genera las acciones; el "action chunking" reduce el error de acumulación al predecir varios pasos a la vez en lugar de uno solo.

El entrenamiento se realizó con LeRobot durante 40.000 pasos, con batch_size=8, AMP activado y transformaciones de imagen en GPU, sobre el dataset `manik2375/so101_stick_vertical` (77 episodios, 54.432 fotogramas a 30 fps). No se documenta el uso de RLHF, DPO ni otras fases de alineación, algo esperable en políticas de imitación. En el despliegue se recomienda `temporal_ensemble_coeff=0.05` y `n_action_steps=1`, lo que indica que el autor aplica ensamblado temporal de predicciones para suavizar la ejecución en tiempo real.

## Capacidades

- Control robótico de manipulación: recoger un palo en posición vertical y depositarlo en un contenedor con un brazo SO-101.
- Política de imitación entrenada por comportamiento (behavior cloning) sobre demostraciones humanas.
- Fusión de dos cámaras (vista superior y vista de muñeca) para localización del objeto y del efector final.
- Predicción de chunks de acciones con ensamblado temporal para ejecución continua.
- Despliegue en tiempo real mediante `lerobot-rollout` con estrategia base.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de imitación en robótica de bajo coste: sirve como referencia para validar el pipeline completo de LeRobot (grabación de dataset, entrenamiento ACT y rollout) con un brazo SO-101 y dos cámaras USB.
- Automatización de una celda de pick-and-place concreta: el modelo ejecuta la tarea de recoger el palo vertical y colocarlo en el contenedor, útil para demostrar ciclos repetitivos en un banco de pruebas.
- Docencia y formación en robótica: al entrenarse en una RTX 3050 de 6 GB, es un ejemplo accesible para enseñar behavior cloning, action chunking y ensamblado temporal de predicciones.
- Benchmark interno de hardware asequible: permite medir latencia y tasa de éxito de una política de 52M parámetros en GPUs de consumo antes de escalar a tareas más complejas.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos datasets de manipulación sobre el mismo brazo SO-101 para variantes de la tarea (otra orientación del objeto, otro contenedor).
- Pruebas de integración de sensórica: valida la configuración de cámaras (índices de dispositivo, resolución, fps, formato MJPG) y la calibración del brazo en un entorno real.
- Estudio de robustez de políticas ACT: al ser un dataset pequeño (77 episodios), sirve para analizar sobreajuste y generalización en condiciones de iluminación o posiciones ligeramente distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene ~52M parámetros (unos 0,2 GB en safetensors en fp32) y el repo completo ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU de entrenamiento documentada: NVIDIA RTX 3050 Laptop con 6 GB de VRAM, 40.000 pasos, batch_size=8 y AMP.
- GPU recomendadas para inferencia: cualquier GPU con CUDA, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores; también es viable en CPU para pruebas no críticas, aunque la latencia será mayor.
- Cabe en GPU de consumo: sí, sin problema; incluso en iGPU o CPU con suficiente paciencia.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) con `--policy.device=cuda`; el ecosistema LeRobot es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles de forma numérica; el despliegue sugerido usa `n_action_steps=1` con ensamblado temporal (`temporal_ensemble_coeff=0.05`), pensado para control en tiempo real a 30 fps de captura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_stick_vertical (este) | ~52M | 2 cámaras 640×480 + estado | Pick-and-place de palo vertical en SO-101 | No disponible | Hugging Face (lerobot) |
| Otras políticas ACT en LeRobot | ~50M típicamente | Variables según dataset | Tareas de manipulación específicas | Variable | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | Variable (mayor habitualmente) | Variables según dataset | Manipulación por difusión de acciones | Variable | Hugging Face Hub / LeRobot |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas concretas; la comparación anterior es cualitativa y basada en la categoría de modelo.

## Limitaciones y advertencias

- Modelo de nicho: solo está entrenado para una tarea concreta (palo vertical a contenedor) con un brazo SO-101; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Dataset pequeño: 77 episodios y 54.432 fotogramas implican riesgo de sobreajuste y baja robustez ante cambios de iluminación, posición inicial del objeto o del brazo.
- Sin licencia declarada: no se especifican términos de uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Sin idiomas ni procesamiento de lenguaje: no puede interpretar instrucciones en lenguaje natural; la tarea se pasa como cadena fija en el rollout.
- Dependencia de calibración: el rendimiento depende de la calibración del brazo SO-101, de los índices de cámara y del formato MJPG; pequeñas variaciones en la configuración degradan la ejecución.
- Riesgo de fallos físicos: como toda política de manipulación real, puede colisionar o dejar caer el objeto; requiere supervisión y parada de emergencia.
- Sin métricas publicadas: no hay tasas de éxito ni benchmarks que permitan estimar su fiabilidad antes de desplegarlo.
- Idiomas soportados y cuantizaciones: no disponibles; no aplican en el sentido habitual de modelos de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manik2375/act_so101_stick_vertical
- Dataset de entrenamiento: https://huggingface.co/datasets/manik2375/so101_stick_vertical
- LeRobot (librería): https://github.com/huggingface/lerobot
