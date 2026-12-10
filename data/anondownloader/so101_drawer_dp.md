# anondownloader/so101_drawer_dp

## Resumen

SO101 Drawer DP es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en Hugging Face por el usuario anondownloader bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un modelo de robótica que mapea observaciones visuales y propioceptivas del robot SO-101 a trayectorias de acciones de varios pasos, tratando el control como un proceso generativo de difusión. El repositorio, de 1,1 GB y 266.622.918 parámetros, se ha entrenado y subido con la librería LeRobot de Hugging Face sobre el dataset `anondownloader/so101_drawer_v3`.

La relevancia de esta ficha es acotada: el modelo tiene cero descargas y cero likes en el momento de la consulta, y su model card es prácticamente la plantilla por defecto de LeRobot. Aun así, resulta un ejemplo representativo de cómo se empaqueta y despliega hoy una política de imitación para un robot de bajo coste como el SO-101, con un flujo de entrenamiento y evaluación reproducible mediante los comandos `lerobot-train` y `lerobot-record`.

El modelo está pensado para una tarea concreta de manipulación (la apertura o interacción con un cajón, a juzgar por el nombre `so101_drawer`) y no es un modelo de propósito general. Cualquier uso fuera de ese entorno y esa tarea requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de acciones sobre observaciones; red neuronal, no transformer de lenguaje) |
| Parametros totales | 266.622.918 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre ventanas de observaciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, descrita en el paper arXiv:2303.04137. El modelo aprende una distribución de trayectorias de acción condicionada a observaciones visuales y de estado del robot, y genera acciones mediante un proceso de difusión (denoising iterativo). Este enfoque produce trayectorias multimodales y suaves, y suele funcionar bien en tareas de manipulación con contacto físico rico, como empujar o abrir un cajón. Los 266,6 millones de parámetros corresponden a la red de política, no a un backbone lingüístico.

El entrenamiento se ha realizado con LeRobot sobre el dataset `anondownloader/so101_drawer_v3`, que no está descrito en la información disponible (número de episodios, frecuencia de control, composición de las observaciones y aumentos de datos no se detallan). No se documenta el uso de RLHF, DPO ni ninguna etapa de refinamiento posterior a la imitación. La model card incluye un comando de entrenamiento que, de forma llamativa, especifica `--policy.type=act` en lugar de `diffusion`, lo que apunta a una plantilla sin adaptar al modelo real; conviene verificar el tipo de política antes de reentrenar.

## Capacidades

- Generación de trayectorias de acción multi-paso para control visuomotor del robot SO-101.
- Manipulación con contacto físico (contact-rich manipulation), el punto fuerte declarado de Diffusion Policy.
- Aprendizaje por imitación a partir de demostraciones teleoperadas recogidas en el dataset de entrenamiento.
- Ejecución de políticas en bucle cerrado mediante `lerobot-record` con el robot `so100_follower`.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de la apertura y cierre de cajones en un SO-101: el modelo genera la secuencia de acciones necesaria para aproximarse, agarrar y desplazar el cajón, aprovechando la suavidad de las trayectorias de difusión en una tarea con contacto.
- Banco de pruebas de imitación en robótica de bajo coste: sirve como referencia para comparar Diffusion Policy frente a ACT u otras políticas de LeRobot sobre el mismo robot y dataset.
- Reentrenamiento con datos propios: partiendo de este checkpoint o del pipeline `lerobot-train`, un laboratorio puede adaptar la política a su propia variante de cajón o a otra tarea de manipulación.
- Docencia y prototipado en cursos de aprendizaje por imitación: el flujo completo (dataset, entrenamiento, evaluación con `lerobot-record`) es reproducible en una sola GPU.
- Evaluación de robustez ante variaciones de iluminación o posición del objeto: al ser un modelo pequeño (266 M de parámetros) se pueden ejecutar barridos de evaluación rápidos.
- Integración en un pipeline de investigación que necesite una política de referencia para una tarea de contacto antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,6 M de parámetros en fp32 el peso ronda 1,1 GB, por lo que en fp16 cabría en aproximadamente 0,6 GB más el coste de las observaciones visuales y del bucle de difusión.
- GPU recomendadas: no disponible. Por tamaño, una GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia; el entrenamiento requiere más memoria y no se documenta.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del checkpoint; no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es el flujo documentado; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO101 Drawer DP (este) | 266,6 M | no aplica | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer, LeRobot) | no disponible | no aplica | no disponible | no disponible | integrado en LeRobot |
| Otras políticas Diffusion Policy en LeRobot Hub | variable | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo específico de tarea y robot: entrenado para el SO-101 y un cajón concreto; no generaliza a otros objetos, robots o entornos sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni curvas de aprendizaje que permitan estimar su fiabilidad en producción.
- La model card es una plantilla de LeRobot y contiene inconsistencias (por ejemplo, `--policy.type=act` en el comando de entrenamiento de un modelo de difusión), lo que reduce la confianza en la documentación.
- Riesgo de sobreajuste a las condiciones del dataset de demostración (iluminación, posición inicial, fondo); no se documentan aumentos de datos.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no debe evaluarse como un LLM.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación hace recomendable validar en el entorno real antes de desplegar.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/anondownloader/so101_drawer_dp
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/anondownloader/so101_drawer_v3
