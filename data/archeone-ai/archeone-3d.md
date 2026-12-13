# ArcheOne-AI/ArcheOne-3D

## Resumen

ArcheOne-3D es un modelo de lenguaje multimodal desarrollado por ArcheOne-AI en colaboración con la Huazhong University of Science and Technology, diseñado específicamente para la tarea de grounding 3D monocuolar con instrucciones libres. A partir de una imagen RGB monocuolar, una profundidad registrada opcional, los intrínsecos de cámara y una instrucción de usuario o un prompt 2D, el modelo predice cajas delimitadoras 3D métricas (9 grados de libertad) para los objetos referidos. El modelo unifica lenguaje, observación RGB, profundidad opcional y prompts 2D en un único modelo autorregresivo.

El modelo se construye mediante fine-tuning sobre Qwen3.5-4B, un transformer multimodal de aproximadamente 4.860 millones de parámetros totales, y se distribuye con licencia Apache 2.0. Su relevancia radica en que aborda el problema de la percepción 3D en robótica y agentes encarnados (embodied AI), donde la estimación de pose y dimensiones métricas de objetos a partir de una sola imagen es crítica para la manipulación y la navegación.

ArcheOne-3D acepta cuatro modalidades de prompt (caja 2D, punto 2D, etiqueta de categoría e instrucción en lenguaje natural) y produce una salida estructurada tipo JSON con centro, dimensiones y ángulos de Euler de cada objeto referido, lo que facilita su integración en pipelines robóticos y de visión por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen3.5-4B |
| Parametros totales | 4.863.918.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ArcheOne-3D es un modelo vision-language de arquitectura transformer construido mediante fine-tuning supervisado sobre Qwen3.5-4B, un modelo multimodal de aproximadamente 4.860 millones de parámetros. El modelo integra en un único modelo autorregresivo la imagen RGB, una profundidad registrada opcional, los intrínsecos de cámara y el prompt del usuario (texto o coordenadas 2D). La salida se genera como un array tipo JSON con una entrada por objeto referido, conteniendo etiqueta de categoría y una caja de 9 grados de libertad `[x, y, z, w, h, l, roll, pitch, yaw]`, con centro y dimensiones en metros en el sistema de coordenadas de cámara y ángulos de Euler normalizados por π.

El modelo se distribuye a través de la librería ms-swift y el pipeline de inferencia liberado está construido sobre dicha integración, orientado a Python 3.12. Para la estimación de intrínsecos de cámara cuando no los proporciona el usuario, el pipeline recurre al checkpoint WildCamera. El modelo se apoya en componentes auxiliares como LingBot-Depth y SAM 2.1, según los agradecimientos de la model card. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada; el dataset ArcheOne-3D-Data aparece marcado como "coming soon".

## Capacidades

- Grounding 3D monocuolar: predicción de cajas delimitadoras 3D métricas (9 DoF) a partir de una imagen RGB.
- Prompts multimodales: acepta cajas 2D `[x1, y1, x2, y2]`, puntos 2D `[x, y]`, etiquetas de categoría (p. ej. `chair`, `bottle`, `person`) e instrucciones en lenguaje natural (p. ej. "the red mug on the table").
- Uso opcional de profundidad: admite un mapa de profundidad registrado (en milímetros) para mejorar la estimación métrica.
- Estimación de intrínsecos de cámara: el pipeline integra WildCamera para estimar intrínsecos cuando el usuario no los proporciona.
- Detección y grounding de objetos por categoría: localiza todos los objetos de una categoría dada en la escena.
- Salida estructurada: genera un array tipo JSON con etiqueta y caja 9-DoF por objeto, apto para consumo programático.
- Capacidades multilingües: limitadas al inglés según la model card.
- Orientación a embodied AI y robótica: diseñado para percepción 3D en agentes encarnados.

## Casos de uso

- Manipulación robótica: dado un brazo robótico con cámara RGB, el modelo permite localizar un objeto referido por instrucción ("the red mug on the table") y obtener su caja 3D métrica para planificar la aprehensión, gracias a la salida de centro y dimensiones en metros en coordenadas de cámara.
- Navegación de agentes encarnados: un agente móvil puede usar el modelo para identificar obstáculos o puntos de interés por categoría (`chair`, `person`) y obtener su extensión 3D, lo que facilita la planificación de trayectorias con información de profundidad y pose.
- Anotación automática de datasets 3D: el modelo puede generar cajas 3D métricas a partir de imágenes monoculares y prompts de categoría, reduciendo el coste de etiquetado manual en pipelines de datos para visión 3D.
- Selección de regiones en herramientas de edición 3D: a partir de un clic (punto 2D) o una caja 2D dibujada por el usuario, el modelo eleva la selección a una caja 3D, lo que permite integraciones en herramientas de anotación o edición de escenas.
- Robótica asistencial: un robot de asistencia puede interpretar instrucciones en lenguaje natural para localizar objetos cotidianos y estimar su pose 3D, apoyándose en la profundidad opcional para escenas interiores.
- Inspección y realidad aumentada: dado un punto 2D sobre un objeto en una imagen, el modelo devuelve su caja 3D métrica, útil para superponer información o medir dimensiones en aplicaciones de AR e inspección visual.
- Investigación en grounding 3D: el modelo sirve como línea base reproducible (licencia Apache 2.0, pesos safetensors) para experimentos de grounding 3D monocuolar con prompts libres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.860 millones de parámetros en safetensors (repo de 11,0 GB), la inferencia en precisión nativa requiere del orden de 10-12 GB de VRAM, y en cuantización de 8 bits o 4 bits podría reducirse aproximadamente a 5-6 GB o 3-4 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, una GPU con 16 GB o más (p. ej. RTX 4090, A100, H100) es adecuada para precisión nativa.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de 16 GB o más con cuantización, aunque no se confirma en la información disponible.
- Opciones de despliegue: el pipeline oficial usa ms-swift sobre Python 3.12; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArcheOne-3D | 4.860 M | no disponible | Grounding 3D monocuolar con prompts libres | Apache 2.0 | Hugging Face |
| Qwen3.5-4B (modelo base) | ~4.000 M | no disponible | Vision-language general | no disponible en la informacion | Hugging Face |
| Alternativas de grounding 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas de rendimiento con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo solo declara soporte para inglés, lo que limita su uso con instrucciones en castellano u otros idiomas.
- Dependencia de calibración: la precisión métrica depende de los intrínsecos de cámara; si no se proporcionan, se estiman con WildCamera, lo que puede introducir error.
- Profundidad opcional: sin mapa de profundidad, la estimación métrica puede ser menos precisa; con profundidad, esta debe estar registrada y en milímetros.
- Riesgo de alucinación: como modelo generativo, puede producir cajas o etiquetas para objetos no presentes o con poses incorrectas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el modelo base Qwen3.5-4B, puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las licencias de los componentes auxiliares (WildCamera, LingBot-Depth, SAM 2.1) antes de desplegar en producción.
- Madurez: el modelo tiene muy pocas descargas (4) y ningún "like", y el dataset asociado aún no está publicado, lo que sugiere un ecosistema incipiente.
- Contexto: no se especifica la longitud de contexto soportada, lo que limita la planificación para escenas con muchas referencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArcheOne-AI/ArcheOne-3D
- Página del proyecto: https://archeone-ai.github.io/ArcheOne-3D
- Paper en arXiv: https://arxiv.org/search/?query=ArcheOne-3D&searchtype=all (referencia arXiv:2604.08626)
- Dataset (próximamente): https://huggingface.co/datasets/ArcheOne-AI/ArcheOne-3D-Data
- Código en GitHub: https://github.com/ArcheOne-AI/ArcheOne-3D
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- LingBot-Depth: https://github.com/Robbyant/lingbot-depth
- SAM 2.1: https://github.com/facebookresearch/sam2
- ms-swift: https://github.com/modelscope/ms-swift
