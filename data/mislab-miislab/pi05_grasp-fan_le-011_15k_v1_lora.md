# MISLab-MiiSLab/pi05_grasp-fan_Le-011_15k_v1_Lora

## Resumen

`pi05_grasp-fan_Le-011_15k_v1_Lora` es un adaptador LoRA publicado por el grupo MISLab-MiiSLab sobre el modelo base `lerobot/pi05_base`. No se trata de un modelo de lenguaje generativo al uso, sino de un ajuste fino mediante PEFT (Parameter-Efficient Fine-Tuning) orientado a robótica, concretamente a tareas de agarre (grasping) sobre un objeto identificado como "fan" (ventilador). El nombre del repositorio sugiere un entrenamiento de aproximadamente 15 000 pasos ("15k") en su versión 1.

El modelo base, `lerobot/pi05_base`, pertenece a la familia Pi0 (Physical Intelligence), modelos de política visuomotora diseñados para control robótico de propósito general a partir de observaciones visuales y comandos en lenguaje natural. El adaptador LoRA permite especializar ese modelo base en una tarea concreta de manipulación sin reentrenar todos los parámetros, lo que reduce drásticamente el coste computacional y el tamano del artefacto (0,2 GB en el repositorio).

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de nicho, con documentación practicamente inexistente (la model card es la plantilla por defecto de Hugging Face sin rellenar), cero descargas y cero likes en el momento de la consulta. Resulta útil como ejemplo de flujo de trabajo PEFT aplicado a políticas robóticas y como punto de partida para quien quiera reproducir o adaptar el ajuste, pero no debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `lerobot/pi05_base` (política visuomotora Pi0) |
| Parametros totales | No disponible (el adaptador pesa 0,2 GB; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio contiene safetensors del adaptador) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de baja rango insertadas en las capas del modelo base `lerobot/pi05_base`, que permanece congelado. La arquitectura subyacente corresponde a la familia Pi0 de Physical Intelligence: una política visuomotora que combina un codificador visual con un transformer de acción, entrenada para mapear observaciones (imágenes de cámara) y comandos de lenguaje a secuencias de acciones motoras. El adaptador modifica únicamente un subconjunto de pesos, lo que explica el reducido tamano del repositorio (0,2 GB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o episodios, la composicion de las trayectorias, ni sobre si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas robóticas). El nombre del repositorio indica una tarea de agarre de un ventilador ("grasp-fan"), un identificador de experimento ("Le-011") y un presupuesto de entrenamiento de 15 000 pasos ("15k_v1"). La model card no documenta hiperparámetros, régimen de precisión ni infraestructura de cómputo. La referencia bibliográfica incluida (arXiv:1910.09700) corresponde al artículo de Lacoste et al. sobre impacto ambiental del aprendizaje automático, citado en la plantilla por defecto, no a un paper del modelo.

## Capacidades

- Control robótico de agarre: el adaptador especializa el modelo base para ejecutar la tarea de agarrar un objeto tipo ventilador a partir de observaciones visuales.
- Percepción visuomotora: hereda del modelo base la capacidad de procesar imágenes de cámara y generar acciones motoras.
- Condicionamiento por lenguaje: el modelo base Pi0 acepta instrucciones en lenguaje natural, aunque no se documenta el soporte multilingüe del adaptador.
- Ajuste eficiente: al ser un adaptador LoRA, puede combinarse con el modelo base y cargarse con la librería PEFT sin duplicar los pesos completos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación en manipulación robótica: servir como referencia reproducible de un ajuste LoRA sobre Pi0 para una tarea de agarre concreta, permitiendo comparar hiperparámetros y curvas de aprendizaje.
- Prototipado de políticas especializadas: cargar el adaptador junto con `lerobot/pi05_base` para evaluar el comportamiento en un entorno simulado antes de transferir a un robot real.
- Benchmark interno de PEFT en robótica: usar el artefacto como línea base para medir la eficacia de LoRA frente a ajuste completo en tareas de grasping.
- Educación y formación: ejemplo didáctico de cómo se estructura un repositorio PEFT (configuración del adaptador, safetensors, tags de base_model) para quienes aprenden el ecosistema Hugging Face.
- Reutilización como punto de partida: el adaptador puede servir de inicialización para un ajuste posterior en una tarea de agarre similar, reduciendo el tiempo de entrenamiento.
- Integración en pipelines de LeRobot: al estar vinculado a `lerobot/pi05_base`, puede incorporarse a los flujos de evaluación y despliegue del framework LeRobot de Hugging Face, siempre que se valide previamente su rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El adaptador en sí ocupa 0,2 GB, pero requiere cargar el modelo base `lerobot/pi05_base`, cuyos requisitos de memoria no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible. Al tratarse de una política visuomotora, es previsible que requiera GPU con suficiente memoria para el modelo base y el procesamiento de imágenes, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada. No hay datos que permitan afirmar si cabe en una RTX 4090 u otras GPU consumer.
- Opciones de despliegue: carga mediante la librería PEFT (`peft`) junto con el modelo base; el ecosistema LeRobot de Hugging Face es el entorno natural. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pi05_grasp-fan_Le-011_15k_v1_Lora` (este) | No disponible (adaptador de 0,2 GB) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA sobre Pi0 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría. La comparación más directa es con el propio modelo base sin adaptar, pero tampoco se documentan sus métricas.

## Limitaciones y advertencias

- Documentación inexistente: la model card es la plantilla por defecto sin rellenar; no hay informacion sobre entrenamiento, datos, evaluación ni uso previsto.
- Licencia no especificada: no puede determinarse si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- Especialización muy estrecha: el adaptador está entrenado para una única tarea de agarre ("grasp-fan"); no debe esperarse generalización a otros objetos o entornos sin validación.
- Sin evidencia de rendimiento: cero descargas y ausencia de benchmarks implican que el modelo no ha sido validado por terceros.
- Dependencia del modelo base: cualquier limitación, sesgo o restricción de licencia de `lerobot/pi05_base` se hereda y condiciona el uso del adaptador.
- Riesgo de sobreajuste: con 15 000 pasos sobre una tarea concreta, es plausible un sobreajuste al entorno de entrenamiento, aunque no se dispone de datos para confirmarlo.
- Sin soporte multilingüe documentado: se desconoce el comportamiento ante instrucciones en castellano u otros idiomas.
- Fecha de creación futura: el repositorio figura creado el 2026-12-10, lo que puede indicar un error de metadatos o una fecha programada; conviene verificar la integridad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/pi05_grasp-fan_Le-011_15k_v1_Lora
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper citado en la plantilla (impacto ambiental, no del modelo): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact#compute
- Documentación de PEFT: https://huggingface.co/docs/peft
- Framework LeRobot: https://github.com/huggingface/lerobot
