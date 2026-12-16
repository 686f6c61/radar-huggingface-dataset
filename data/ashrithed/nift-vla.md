# Ashrithed/nift-vla

## Resumen

Nift-VLA es un modelo de visión-lenguaje-acción (VLA, Vision-Language-Action) orientado a conducción autónoma, publicado por el usuario Ashrithed en Hugging Face. Por sus etiquetas (autonomous-driving, alpamayo, carla, mcity) se infiere que el modelo está construido sobre la familia Alpamayo, un linaje de modelos VLA para conducción autónoma, y que se ha entrenado o evaluado en entornos de simulación como CARLA y Mcity. El repositorio ocupa 96,8 GB en formato safetensors, lo que sugiere un modelo de gran tamaño, aunque no se han publicado detalles sobre arquitectura, número de parámetros ni longitud de contexto.

La relevancia de este tipo de modelos radica en que combinan percepción visual, comprensión del lenguaje y generación de acciones de control (trayectorias, comandos de dirección y aceleración) en un único modelo extremo a extremo, lo que simplifica las pilas de conducción autónoma tradicionales basadas en módulos separados. Sin embargo, la información pública disponible en la ficha de Hugging Face es muy limitada: no hay model card descriptiva, no se especifican idiomas, pipeline ni resultados de benchmarks, y el acceso está restringido (gated), requiriendo aceptar condiciones antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas sugieren VLA basado en Alpamayo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura en la ficha de Hugging Face. Las etiquetas del repositorio (`alpamayo`, `autonomous-driving`, `carla`, `mcity`) indican que el modelo pertenece a la categoría de modelos visión-lenguaje-acción para conducción autónoma y que probablemente se apoya en la arquitectura Alpamayo. Los modelos VLA de esta familia suelen combinar un codificador visual (procesamiento de imágenes de cámaras del vehículo), un modelo de lenguaje que interpreta instrucciones y contexto de escena, y una cabeza de acción que genera trayectorias o comandos de control.

Respecto al entrenamiento, no se dispone de datos sobre el número de tokens, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO. La mención de CARLA (simulador de conducción) y Mcity (entorno de pruebas de vehículos conectados y autónomos de la Universidad de Michigan) sugiere que el entrenamiento o la evaluación incluyeron datos sintéticos de simulación y posiblemente datos de pruebas reales en circuito, pero no se aportan cifras ni detalles verificables.

## Capacidades

- Percepción visual de escenas de conducción a partir de imágenes de cámara (inferido de la categoría VLA y la etiqueta `autonomous-driving`).
- Generación de acciones de control o trayectorias de conducción (inferido de la naturaleza VLA del modelo).
- Comprensión de instrucciones en lenguaje natural para tareas de conducción (inferido de la componente de lenguaje de los modelos VLA).
- Evaluación en entornos simulados como CARLA y Mcity (según las etiquetas del repositorio).
- No se dispone de información sobre soporte de tool calling, capacidades de agente, razonamiento multi-paso, multilingüismo ni modos especiales como thinking mode, visión o audio más allá de lo inferido por la categoría del modelo.

## Casos de uso

- Investigación en conducción autónoma extremo a extremo: el modelo puede emplearse como referencia o línea base en experimentos de planificación de trayectorias dentro de simuladores como CARLA, permitiendo comparar enfoques VLA frente a pilas modulares tradicionales.
- Evaluación en entornos simulados de tráfico urbano: gracias a la integración con CARLA y Mcity, puede utilizarse para validar comportamientos de conducción en escenarios reproducibles antes de pasar a pruebas en pista.
- Desarrollo de asistentes de conducción basados en lenguaje: un modelo VLA permite que el conductor o un sistema superior emita instrucciones en lenguaje natural ("gira a la derecha en la próxima intersección") y el modelo traduzca esa intención en acciones de control.
- Generación de datos sintéticos de conducción: el modelo puede servir para etiquetar o generar trayectorias en datasets de conducción, facilitando el entrenamiento de otros modelos downstream.
- Prototipado de sistemas de navegación asistida en vehículos autónomos de bajo nivel (nivel 2-3), donde la interpretación conjunta de escena e instrucciones reduce la complejidad de la pila de software.
- Benchmarking académico de modelos VLA: investigadores pueden comparar el rendimiento de Nift-VLA frente a otros modelos de la familia Alpamayo o alternativas en tareas estandarizadas de conducción simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 96,8 GB en safetensors, lo que sugiere que la inferencia en precisión completa requeriría hardware de gama alta (varias GPU o una GPU con 80 GB o más), pero no se confirma el número de parámetros ni la precisión de los pesos.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es probable que se necesiten GPU de centro de datos como A100 80 GB o H100, aunque no hay datos oficiales.
- Compatibilidad con GPU de consumo: no confirmada. Con cuantización a 8 o 4 bits podría ser posible en RTX 4090 (24 GB) si el modelo tiene del orden de 10-20 mil millones de parámetros, pero esto es especulativo y no está documentado.
- Opciones de despliegue: no disponible. No se especifican integraciones con vLLM, llama.cpp, Ollama, TGI ni otros motores de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas. La categoría de modelos VLA para conducción autónoma incluye trabajos como los de la familia Alpamayo (mencionada en las etiquetas) y otros modelos visión-lenguaje-acción publicados en la literatura, pero no se han aportado parámetros, contexto, rendimiento ni licencia de Nift-VLA que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nift-VLA | no disponible | no disponible | no disponible | other (gated) | Hugging Face, acceso restringido |
| Alternativas VLA para conducción | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos, lo que limita la reproducibilidad inmediata.
- Ausencia de model card: no hay documentación sobre arquitectura, datos de entrenamiento, sesgos ni evaluación, lo que dificulta la validación técnica.
- Licencia "other": las condiciones de uso comercial no están claramente especificadas en la información disponible; es imprescindible revisar el texto completo de la licencia antes de cualquier uso en producción.
- Riesgo de alucinación y comportamiento impredecible: como todo modelo VLA entrenado parcialmente en simulación, puede presentar un rendimiento deficiente en escenarios del mundo real no cubiertos por el dataset de entrenamiento (dominio shift).
- Sesgos desconocidos: no se ha publicado información sobre la composición del dataset ni sobre sesgos geográficos, climáticos o de condiciones de tráfico.
- Idiomas no especificados: no se indica qué idiomas comprende el modelo, lo que es relevante si se pretende usar con instrucciones en castellano u otros idiomas.
- Sin benchmarks públicos: la ausencia de métricas verificables impide comparar su rendimiento con alternativas y evaluar su madurez para producción.
- Tamaño del repositorio (96,8 GB): implica requisitos de almacenamiento y ancho de banda considerables para descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Ashrithed/nift-vla
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
