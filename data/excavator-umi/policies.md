# excavator-umi/policies

## Resumen

`excavator-umi/policies` es un repositorio de políticas de control robótico para una excavadora, desarrollado por el usuario `excavator-umi` sobre el modelo base `physical-intelligence/pi05_base` (la familia pi0.5 de Physical Intelligence) y el framework `openpi`. El objetivo es aprender movimiento relativo del cazo (*relative-bucket-motion*) a partir de datos de teleoperación y demostraciones recogidas con el sistema UMI (*Universal Manipulation Interface*), una metodología de captura de datos sin hardware robot específico.

El repositorio no es un modelo de lenguaje, sino un conjunto de checkpoints de política (posiblemente varias variantes o tareas) para el pipeline de robótica de Hugging Face. Su relevancia radica en que aplica modelos de visión-lenguaje-acción (VLA) de última generación a maquinaria pesada, un dominio donde los datos de entrenamiento son escasos y donde el control de precisión del cazo tiene impacto directo en seguridad y productividad. El tamaño del repositorio (3365,1 GB) indica que contiene múltiples checkpoints en precisión completa.

El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de `physical-intelligence/pi05_base`, familia pi0.5; VLA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 3365,1 GB; probablemente safetensors, sin confirmar) |
| Modelo base | `physical-intelligence/pi05_base` |
| Pipeline | robotics |
| Tamaño del repositorio | 3365,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

No se dispone de detalles específicos de la arquitectura en la información proporcionada. El modelo deriva de `physical-intelligence/pi05_base`, un modelo de la familia pi0.5 de Physical Intelligence, orientado a visión-lenguaje-acción (VLA) para control robótico. Los tags del repositorio indican que se entrena con el framework `openpi` y datos del dataset `excavator-umi/data`, con el objetivo declarado de predecir movimiento relativo del cazo de una excavadora.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó RLHF/DPO ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). El uso de UMI sugiere que las demostraciones se capturaron con un dispositivo portátil de seguimiento en lugar de teleoperación con el robot real, pero este extremo no se confirma en la información disponible.

## Capacidades

- Control robótico de una excavadora mediante predicción de movimiento relativo del cazo.
- Aprendizaje por imitación a partir de demostraciones capturadas con UMI (según los tags del repositorio).
- Integración con el framework `openpi` para entrenamiento e inferencia de políticas VLA.
- Hereda las capacidades del modelo base `physical-intelligence/pi05_base` (visión-lenguaje-acción), aunque no se detallan en la información disponible.
- No hay información disponible sobre tool calling, soporte de agentes, capacidades multilingües, modo de razonamiento, visión o audio más allá de lo que implica un modelo VLA.

## Casos de uso

- Automatización de excavación en obra civil: la política puede generar comandos de movimiento del cazo a partir de observaciones visuales, reduciendo la dependencia de operadores expertos en tareas repetitivas de movimiento relativo.
- Asistencia al operador en máquinas pesadas: integrada en un lazo de control de bajo nivel, la política puede proponer trayectorias del cazo que el operador supervisa, útil en entornos donde el error tiene consecuencias de seguridad.
- Recolección de datos y evaluación en simulación: al estar construida sobre `openpi`, puede desplegarse en entornos simulados para validar políticas antes de transferirlas a la excavadora real.
- Investigación en VLA para maquinaria pesada: sirve como referencia reproducible (con acceso gated) para estudiar la transferencia de modelos pi0.5 a dominios con pocos datos y acción continua.
- Entrenamiento de políticas de movimiento relativo: el repositorio puede utilizarse como punto de partida para fine-tuning con nuevos datos de excavadora recogidos con UMI.
- Benchmarking de métodos de imitación en robótica de construcción: permite comparar el rendimiento de pi0.5 frente a otras políticas en una tarea de manipulación de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3365,1 GB, lo que sugiere múltiples checkpoints en precisión completa; la VRAM necesaria para un único checkpoint no se puede estimar sin conocer el número de parámetros.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (familia pi0.5) y el pipeline de robótica, es razonable esperar requisitos de GPU de centro de datos (A100/H100) para entrenamiento y de gama alta para inferencia, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: el repositorio está asociado a `openpi`; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a LLM y no necesariamente aplicables a políticas VLA).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `excavator-umi/policies` | no disponible | no disponible | no disponible | no disponible | gated en Hugging Face |
| `physical-intelligence/pi05_base` | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Otras políticas VLA para robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede limitar la reproducibilidad y el uso comercial.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido habitual de LLM, pero en políticas VLA existe riesgo de acciones erróneas o inseguras del cazo; no hay información sobre mecanismos de seguridad.
- Limitaciones de contexto o idioma: no disponible.
- Tamaño del repositorio (3365,1 GB): requiere almacenamiento y ancho de banda considerables; no es viable en estaciones de trabajo convencionales sin planificación previa.
- Dominio muy específico (excavadora, movimiento relativo del cazo): la política probablemente no generaliza fuera de la tarea y el entorno de entrenamiento; no hay datos sobre robustez ante cambios de iluminación, terreno o máquina.
- No hay información sobre el proceso de entrenamiento ni sobre validación en máquina real, por lo que no se puede evaluar su fiabilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/excavator-umi/policies
- Modelo base: https://huggingface.co/physical-intelligence/pi05_base
- Dataset asociado (según tags): `excavator-umi/data` (no se proporciona URL directa en la información disponible)
- Framework `openpi` (según tags): no se proporciona URL en la información disponible
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
