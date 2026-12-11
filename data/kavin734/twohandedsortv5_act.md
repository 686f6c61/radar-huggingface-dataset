# kavin734/twohandedsortv5_act

## Resumen

`kavin734/twohandedsortv5_act` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un algoritmo de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario kavin734 en Hugging Face mediante la librería LeRobot de Hugging Face, y está asociado al dataset `kavin734/twohandedsortv5`, lo que sugiere una tarea de clasificación o manipulación con dos brazos.

El modelo resuelve el problema del control robótico a partir de demostraciones teleoperadas: en lugar de programar trayectorias a mano, se aprende una política que imita al operador humano. ACT es relevante porque consigue tasas de éxito altas con datasets relativamente pequeños y una arquitectura compacta, lo que abarata el ciclo de entrenamiento y despliegue en robots de bajo coste.

Con 34.330.192 parámetros (unos 34,3 millones) y un repositorio de 0,1 GB, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware modesto. La información pública disponible no incluye detalles sobre el número de episodios del dataset, la configuración exacta de la arquitectura ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ACT (Action Chunking with Transformers) |
| Parametros totales | 34.330.192 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de aprendizaje por imitación presentada en el paper arXiv:2304.13705. Combina un codificador visual y un transformer que procesa el estado de las articulaciones y las observaciones para predecir un *chunk* de acciones futuras de forma conjunta, en lugar de una acción por paso. Esta predicción por bloques reduce el error de acumulación y mitiga el problema de las paradas intermitentes típicas de las políticas paso a paso.

El entrenamiento se realiza sobre el dataset `kavin734/twohandedsortv5`, compuesto por demostraciones teleoperadas. No se dispone de información pública sobre el número de episodios, la composición exacta de las observaciones (cámaras, estados de las articulaciones) ni si se aplicaron técnicas adicionales como aumento de datos o regularización específica. La model card únicamente documenta el flujo de entrenamiento con `lerobot-train` y la evaluación con `lerobot-record`.

## Capacidades

- Control robótico por imitación: genera comandos de acción a partir de observaciones visuales y del estado del robot.
- Predicción de chunks de acción: emite secuencias cortas de acciones coherentes temporalmente.
- Manipulación con dos brazos: el nombre del dataset (`twohandedsortv5`) apunta a tareas de clasificación o manipulación bimanual.
- Integración con LeRobot: entrenamiento, evaluación y despliegue mediante las herramientas de Hugging Face.
- Ejecución en tiempo real: el tamaño reducido (34,3 M de parámetros) permite inferencia de baja latencia.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües: es un modelo de política motora, no un modelo de lenguaje.

## Casos de uso

- Clasificación automatizada de objetos: el modelo puede ordenar piezas en contenedores según su tipo, usando las observaciones de cámara y el estado de los brazos aprendidos del dataset de demostración.
- Manipulación bimanual en línea de montaje: adecuado para tareas que requieren coordinación de dos brazos, como recoger, orientar y colocar piezas.
- Prototipado rápido de políticas robóticas: con 34,3 M de parámetros y 0,1 GB de pesos, se puede entrenar y desplegar en pocas horas sobre un robot SO-100/SO-101.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT o de aumento de datos.
- Automatización de tareas de picking en almacén: la predicción por chunks reduce las paradas y mejora la fluidez del movimiento en cintas transportadoras.
- Evaluación de hardware de bajo coste: al caber en GPU de consumo, permite validar políticas en estaciones de trabajo sin clúster.
- Educación y demos: modelo ligero para enseñar el ciclo completo teleoperación-entrenamiento-despliegue con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 (34,3 M de parámetros); en FP16, en torno a 70 MB solo para pesos, más memoria para activaciones y buffers de cámara.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependerá del robot, la frecuencia de control y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kavin734/twohandedsortv5_act` | 34,3 M | no disponible | Manipulación bimanual (ACT) | apache-2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | variable (decenas de M) | no disponible | Manipulación genérica | apache-2.0 | Hugging Face |
| Diffusion Policy (LeRobot) | variable | no disponible | Manipulación por difusión | apache-2.0 | Hugging Face |
| SmolVLA (Hugging Face) | cientos de M | no disponible | VLA generalista | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea y un robot concretos (clasificación bimanual); no generaliza a otras tareas sin reentrenamiento.
- Dependencia del dataset: el rendimiento está acotado por la calidad y cobertura de `kavin734/twohandedsortv5`, cuyos detalles no son públicos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez ante cambios de iluminación, posición de objetos o del propio robot.
- Riesgo de sobreajuste al entorno de demostración: cambios en la cámara, la mesa o los objetos pueden degradar el comportamiento.
- Sin información sobre sesgos: no se documentan sesgos, pero al ser un modelo de control físico, los fallos pueden provocar colisiones o daños materiales.
- Licencia apache-2.0: permite uso comercial y modificación, pero no se ofrece garantía alguna sobre el comportamiento del modelo.
- No apto para entornos de seguridad crítica sin supervisión humana y protocolos de parada de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/twohandedsortv5_act
- Dataset asociado: https://huggingface.co/datasets/kavin734/twohandedsortv5
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
