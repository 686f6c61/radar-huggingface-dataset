# MISLab-MiiSLab/pi05_grasp-fan_Le-012_15k_v1_Lora

## Resumen

`MISLab-MiiSLab/pi05_grasp-fan_Le-012_15k_v1_Lora` es un adaptador LoRA (Low-Rank Adaptation) publicado en Hugging Face por el grupo MISLab-MiiSLab. No se trata de un modelo de lenguaje completo, sino de un conjunto de pesos de ajuste fino que se aplican sobre el modelo base `lerobot/pi05_base`, un modelo de política visuomotora (vision-language-action, VLA) del ecosistema LeRobot, orientado al control de robots manipuladores a partir de observaciones visuales e instrucciones.

El nombre del repositorio sugiere un ajuste para una tarea concreta de agarre y manipulación («grasp-fan», probablemente el agarre de un ventilador o pieza denominada fan) sobre un conjunto de datos de demostraciones etiquetado como Le-012 con 15 000 pasos de entrenamiento en su versión 1. El adaptador se distribuye en formato PEFT con pesos safetensors y ocupa 0,2 GB, lo que es coherente con un adaptador de bajo rango y no con un modelo completo.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación de nicho, con cero descargas y cero «likes» en el momento de la consulta, cuya model card es la plantilla por defecto de Hugging Face sin rellenar. Por tanto, la mayor parte de los datos técnicos no están disponibles y deben tratarse como desconocidos en cualquier evaluación de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base `lerobot/pi05_base` (política visuomotora VLA); arquitectura interna del base no disponible |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no se distribuye en este repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,2 GB |
| Libreria | peft (PEFT 0.21.0) |
| Modelo base | `lerobot/pi05_base` (adapter) |
| Fecha de creacion | 2026-12-11 |
| Ultima actualizacion | 2026-12-11 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, técnica descrita en el paper arXiv:1910.09700 (Hu et al., «LoRA: Low-Rank Adaptation of Large Language Models»), que congela los pesos del modelo base e inserta matrices de bajo rango entrenables en determinadas capas. Esto permite ajustar el modelo base `lerobot/pi05_base` a una tarea específica con un coste de almacenamiento muy reducido (0,2 GB) y sin necesidad de redistribuir el modelo completo.

No se dispone de información sobre la arquitectura interna del modelo base `lerobot/pi05_base`, ni sobre el número de tokens de entrenamiento, la composición del dataset de demostraciones (etiquetado Le-012), el régimen de precisión (fp32, bf16, etc.) ni si se aplicaron técnicas de RLHF o preferencias. El nombre del repositorio indica 15 000 pasos de entrenamiento («15k») en su versión 1, pero no se especifican hiperparámetros como rango LoRA, alpha, tasa de aprendizaje ni capas objetivo.

## Capacidades

- Control visuomotor de un robot manipulador: el adaptador ajusta el modelo base para ejecutar una política de agarre/manipulación concreta a partir de observaciones visuales.
- Especialización en una tarea: el sufijo «grasp-fan» apunta a una habilidad específica de agarre, no a capacidades generales.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe (el modelo base es de robótica, no de NLP).
- No se ha documentado modo «thinking», visión general, audio ni otras capacidades más allá de la política robótica para la que fue ajustado.
- Al ser un adaptador LoRA, requiere cargar el modelo base `lerobot/pi05_base` para funcionar; no es autónomo.

## Casos de uso

- Investigación en manipulación robótica: reproducir el ajuste fino sobre `lerobot/pi05_base` para una tarea de agarre concreta y comparar con otras políticas del ecosistema LeRobot. Adecuado por su bajo coste de almacenamiento y su integración con PEFT.
- Prototipado en laboratorio: cargar el adaptador junto al base en un entorno LeRobot para evaluar el comportamiento de agarre sobre un objeto tipo «fan» antes de escalar a un modelo completo.
- Aprendizaje por imitación: usar el adaptador como punto de partida para un nuevo ajuste LoRA sobre demostraciones adicionales de la misma tarea, aprovechando que los pesos base permanecen congelados.
- Docencia y formación: ilustrar el flujo completo de un pipeline VLA (dataset de demostraciones, ajuste LoRA, evaluación en simulador o robot real) con un artefacto pequeño y manejable.
- Evaluación comparativa de adaptadores: servir como referencia en estudios que comparen distintos adaptadores LoRA entrenados sobre el mismo base para tareas de manipulación.
- Integración en pipelines de robótica con LeRobot: desplegar el adaptador en un bucle de control que consuma observaciones visuales y emita acciones, siempre que se disponga del modelo base y del entorno de ejecución adecuado.

No se recomienda su uso en producción sin validación previa, dada la ausencia de documentación, métricas y licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el adaptador LoRA en sí ocupa 0,2 GB en disco y un tamaño similar en memoria al cargarse.
- GPU recomendadas: no disponible. Depende enteramente del modelo base `lerobot/pi05_base`, cuyos requisitos no se documentan en este repositorio.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el tamaño y la arquitectura del base.
- Opciones de despliegue: carga mediante la librería `peft` (versión 0.21.0 según la model card) junto con el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (adaptadores LoRA para políticas visuomotoras sobre `lerobot/pi05_base`) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Model card sin rellenar: todos los campos de la plantilla están como «More Information Needed», incluidos autoría, licencia, datos de entrenamiento y evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sesgos conocidos: no documentados; al ser un adaptador robótico, los sesgos relevantes serían los del dataset de demostraciones (condiciones de iluminación, objetos, entorno), que no se describen.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero sí existe riesgo de comportamiento errático de la política fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas.
- Dependencia del modelo base: el adaptador no es funcional por sí solo; requiere `lerobot/pi05_base`, cuyos términos y disponibilidad pueden cambiar.
- Cero descargas y cero «likes»: artefacto sin validación comunitaria; tratar como experimental.
- Fecha de creación futura respecto a la fecha habitual de consulta (2026-12-11): conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-012_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper LoRA (arXiv:1910.09700): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact#compute
- Repositorio LeRobot (ecosistema del modelo base): https://github.com/huggingface/lerobot
- Librería PEFT: https://github.com/huggingface/peft
