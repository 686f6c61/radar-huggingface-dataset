# kodaiyen/diffusion_toyblocks_B_baseline

## Resumen

diffusion_toyblocks_B_baseline es una política de control visuomotor entrenada con el algoritmo Diffusion Policy (arXiv:2303.04137) y publicada en el Hub mediante la librería LeRobot de Hugging Face. Lo desarrolla el usuario kodaiyen y está orientado a robótica de manipulación, concretamente a tareas de bloques de juguete (toy blocks) sobre el conjunto de datos taica-physical-ai-2026fw/toy-blocks-demos-B. No es un modelo de lenguaje: es un policy de imitación que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras.

El modelo trata el control visuomotor como un proceso generativo de difusión, de forma que produce trayectorias de acción multimodales y suaves en lugar de una única acción determinista. Esto resulta especialmente útil en manipulación con contactos ricos, donde las políticas regresivas tienden a promediar modos de acción incompatibles. Cuenta con 266.802.560 parámetros en formato safetensors y un repositorio de 1,1 GB, con licencia Apache 2.0.

Es relevante ahora porque forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas de imitación en robots de bajo coste como el SO-100/SO-101. La ficha se basa únicamente en la información pública disponible en el Hub; no se han publicado resultados de benchmarks ni detalles del dataset más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora basada en difusión, según arXiv:2303.04137) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; entradas visuales y de estado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura sigue el planteamiento de Diffusion Policy: un proceso de difusión que modela la distribución condicional de secuencias de acción dada una observación (típicamente imágenes de cámaras y estado de las articulaciones). En lugar de predecir una acción única, el modelo aprende a generar trayectorias de acción mediante un proceso iterativo de eliminación de ruido, lo que permite representar distribuciones multimodales y producir movimientos suaves y coherentes temporalmente. El número exacto de pasos de difusión, el tipo de scheduler y la configuración del backbone (por ejemplo, CNN o transformer) no se detallan en la model card.

El entrenamiento se realizó con LeRobot sobre el dataset taica-physical-ai-2026fw/toy-blocks-demos-B, que presumiblemente contiene demostraciones teleoperadas de manipulación de bloques. No se especifican el número de episodios, el número de tokens o frames, la composición del dataset ni si hubo etapas de RLHF o fine-tuning adicional. La model card incluye un comando de entrenamiento de ejemplo que usa `--policy.type=act`, lo que parece un residuo de plantilla y no refleja necesariamente la configuración real del modelo publicado; conviene verificar el `config.json` del repositorio antes de reentrenar.

## Capacidades

- Generación de trayectorias de acción visuomotoras para robots manipuladores, condicionadas a observaciones visuales y de estado.
- Control de manipulación con contactos ricos, gracias a la naturaleza generativa del proceso de difusión.
- Producción de acciones multimodales y temporalmente suaves, adecuadas para tareas de ensamblaje o apilado.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios (`lerobot-train`, `lerobot-record`).
- Despliegue sobre robots compatibles con LeRobot, como el SO-100 follower (`so100_follower`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento en lenguaje natural ni capacidades multilingües: es una política de control, no un modelo generativo de texto.
- No se documentan modos especiales como thinking, visión general o audio más allá de la entrada visual propia del policy.

## Casos de uso

- Apilado de bloques de juguete: el modelo se emplea para apilar piezas sobre una mesa a partir de demostraciones teleoperadas, aprovechando la difusión para generar trayectorias de aproximación y colocación suaves.
- Manipulación con contactos ricos: en tareas donde el robot debe empujar o encajar piezas, la política generativa evita promediar modos de acción incompatibles y produce movimientos más robustos que una regresión directa.
- Evaluación de políticas de imitación en laboratorio: sirve como baseline (`B_baseline`) para comparar variantes de Diffusion Policy sobre el mismo dataset de toy blocks.
- Reentrenamiento y fine-tuning con LeRobot: el checkpoint puede usarse como punto de partida para nuevos datasets de manipulación mediante `lerobot-train`, ajustando el tipo de política y el dispositivo.
- Despliegue en robots de bajo coste: al integrarse con LeRobot y el SO-100 follower, permite probar políticas en hardware asequible con `lerobot-record` para registrar episodios de evaluación.
- Docencia e investigación en aprendizaje por imitación: el modelo y su dataset asociado permiten reproducir el flujo completo de entrenamiento y evaluación de una política de difusión en un entorno controlado.
- Pruebas de reproducibilidad de Diffusion Policy: al estar publicado con licencia Apache 2.0 y pesos en safetensors, facilita la verificación de resultados por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 266,8 M de parámetros, los pesos en fp32 ocupan aproximadamente 1,07 GB y en fp16 unos 0,53 GB; el consumo real dependerá del backbone visual, del número de pasos de difusión y del tamaño de las observaciones.
- GPU recomendadas: no se especifican. Por tamaño, una GPU consumer con 8-12 GB de VRAM debería ser suficiente para inferencia en fp16, aunque no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí (RTX 3060/4060 o superiores), siempre que el pipeline de LeRobot y las cámaras no añadan requisitos adicionales; no confirmado.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que internamente usa PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La latencia vendrá dominada por el número de pasos de difusión y la frecuencia de control del robot, no por el tamaño del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_toyblocks_B_baseline | 266,8 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| ACT (Action Chunking Transformer) | no disponible | no aplica | no disponible | no disponible | Implementado en LeRobot |
| Otras políticas LeRobot (p. ej. VQ-BeT, TDMPC) | no disponible | no aplica | no disponible | no disponible | Implementadas en LeRobot |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada; la comparación se limita a la categoría y al ecosistema de despliegue.

## Limitaciones y advertencias

- Es una política específica para el dataset y la tarea de toy blocks B; no se espera que generalice a otros objetos, entornos o robots sin reentrenamiento.
- No se documentan sesgos, pero al entrenarse con demostraciones teleoperadas puede heredar los sesgos del operador y del setup de captura (posición de cámaras, iluminación, fondo).
- Riesgo de fallo fuera de distribución: cambios en la iluminación, en la disposición de los objetos o en la cámara pueden degradar el rendimiento sin aviso.
- La model card es una plantilla de LeRobot con un comando de entrenamiento que usa `--policy.type=act`; conviene revisar la configuración real del checkpoint antes de reutilizarlo.
- No hay información sobre el número de episodios, la composición del dataset ni el procedimiento de evaluación, lo que dificulta juzgar su robustez.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda conservar los avisos de licencia y atribución.
- No apto para producción sin una validación exhaustiva en el robot y el entorno objetivo; el número de descargas y likes es cero, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kodaiyen/diffusion_toyblocks_B_baseline
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: https://huggingface.co/datasets/taica-physical-ai-2026fw/toy-blocks-demos-B
