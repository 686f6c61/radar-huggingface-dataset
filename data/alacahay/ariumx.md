# AlacaHay/ARIUMX

## Resumen

ARIUMX es un modelo de visión-lenguaje-acción (VLA) publicado por el usuario AlacaHay en Hugging Face, construido como un ajuste fino de SmolVLM2-500M-Video-Instruct mediante la librería LeRobot de Hugging Face. Con 450.046.176 parámetros totales y un repositorio de 0,9 GB, está diseñado para robótica de bajo coste: mapea observaciones multimodales (imágenes de varias vistas, estado propioceptivo y, opcionalmente, una instrucción en lenguaje natural) a acciones continuas que un brazo robótico puede ejecutar.

El modelo sigue la receta de SmolVLA, presentada en el artículo arXiv:2506.01844, que propone un VLA compacto entrenable en una sola GPU y desplegable en hardware de consumo, con un objetivo de entrenamiento basado en flow matching y aprendizaje por imitación. ARIUMX hereda esa arquitectura y la especializa mediante ajuste fino, por lo que su uso previsto es servir como punto de partida para tareas robóticas concretas más que como modelo generalista.

Es relevante ahora porque demuestra que un VLA funcional cabe en menos de 500 millones de parámetros y en menos de 1 GB de pesos, lo que abarata radicalmente la experimentación en robótica con hardware asequible (por ejemplo, brazos SO-100/SO-101). No obstante, se trata de un checkpoint con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación propia más allá de la plantilla de SmolVLA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLM2-500M-Video-Instruct; política SmolVLA con flow matching |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ARIUMX es un ajuste fino del modelo SmolVLM2-500M-Video-Instruct dentro del marco SmolVLA de LeRobot. La arquitectura combina un codificador visual y de lenguaje compacto (heredado de SmolVLM2) con una cabeza de política que genera acciones continuas mediante flow matching, en lugar de decodificación autorregresiva de tokens discretos. Las entradas son imágenes de varias vistas, el estado propioceptivo del robot y una instrucción de lenguaje opcional; la salida es un vector de acción continuo.

El entrenamiento se enmarca en aprendizaje por imitación sobre datos de demostración en formato LeRobotDataset. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO (en robótica de imitación no es lo habitual). Tampoco se documentan innovaciones adicionales más allá de las propias de SmolVLA: entrenamiento en una sola GPU, despliegue en hardware de consumo y uso de datos comunitarios para igualar a VLAs de mayor tamaño.

## Capacidades

- Generación de acciones continuas para control robótico a partir de observaciones visuales multi-vista y estado propioceptivo.
- Condicionamiento por instrucción en lenguaje natural (en inglés), opcional.
- Aprendizaje por imitación: se ajusta con demostraciones teleoperadas grabadas en formato LeRobotDataset.
- Integración nativa con el ecosistema LeRobot: carga vía `SmolVLAPolicy`, pre/post-procesadores y scripts `lerobot-train` y `lerobot-record`.
- Soporte de entrenamiento con precisión bfloat16 y gradient checkpointing.
- Capacidades de tool calling, agentes, matemáticas o visión general: no disponibles; el modelo está especializado en acción robótica, no en tareas de lenguaje general.

## Casos de uso

- Manipulación con brazo de bajo coste: ajustar ARIUMX sobre un brazo SO-100/SO-101 para tareas como "introducir un ladrillo de Lego en la caja transparente", usando las cámaras del robot como entrada y generando acciones continuas.
- Investigación en VLA con presupuesto reducido: servir como base para experimentar con flow matching y aprendizaje por imitación en una sola GPU, sin necesidad de clústeres.
- Prototipado rápido de políticas: partir del checkpoint y afinarlo con `lerobot-train` sobre un dataset propio de pocas horas de demostraciones.
- Evaluación en simulación y realidad: usar `lerobot-record` para ejecutar episodios de evaluación y comparar el rendimiento de la política ajustada frente a la base.
- Pick-and-place industrial ligero: entrenar tareas de recogida y colocación en líneas de montaje sencillas donde el coste del hardware importa.
- Docencia y formación en robótica: ilustrar el ciclo completo de captura de datos, entrenamiento y despliegue de un VLA en un curso práctico.
- Automatización de laboratorio: tareas repetitivas de manipulación de muestras o componentes donde se dispone de demostraciones teleoperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 0,9 GB; sumando activaciones y buffers de imagen, se estima un consumo de 2-4 GB de VRAM (estimación propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia; una RTX 4090 o A100 para entrenamiento cómodo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores; el propio diseño de SmolVLA apunta a hardware de consumo.
- Opciones de despliegue: librería LeRobot (`lerobot[smolvla]`) con PyTorch; el autor no documenta vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARIUMX | 450 M | no disponible | VLA robótica (fine-tune) | apache-2.0 | Hugging Face, 0 descargas |
| SmolVLA (lerobot/smolvla_base) | ~450 M | no disponible | VLA robótica (base) | apache-2.0 | Hugging Face, referencia oficial |
| SmolVLM2-500M-Video-Instruct | ~500 M | no disponible | Visión-lenguaje general | apache-2.0 | Hugging Face, ampliamente usado |
| OpenVLA | ~7 B | no disponible | VLA robótica | no disponible | Hugging Face |

La comparación directa con OpenVLA es desigual por tamaño (7 B frente a 450 M), pero ilustra la propuesta de SmolVLA: acercarse al rendimiento de VLAs grandes con una fracción de los parámetros. No se dispone de datos de rendimiento de ARIUMX para cuantificar esa comparación.

## Limitaciones y advertencias

- Modelo con cero descargas y cero likes: no hay evidencia de validación por la comunidad ni de reproducibilidad de resultados.
- Sin benchmarks publicados: no se puede confirmar que supere o iguale a la base SmolVLA en ninguna tarea.
- Solo inglés: las instrucciones en lenguaje natural deben formularse en inglés.
- Especializado en acción robótica: no es un modelo de propósito general; no debe usarse para generación de texto, código o razonamiento.
- Riesgo de alucinación y de acciones erráticas fuera de la distribución de entrenamiento; requiere supervisión y paradas de seguridad en entornos reales.
- La model card es una plantilla de SmolVLA: no documenta el dataset de ajuste, los hiperparámetros ni las tareas concretas, lo que dificulta evaluar su idoneidad.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- La fecha de creación indicada (2026-12-10) es futura respecto a la consulta; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AlacaHay/ARIUMX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Checkpoint de referencia SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Artículo SmolVLA: https://arxiv.org/abs/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de instalación de LeRobot: https://huggingface.co/docs/lerobot/installation
