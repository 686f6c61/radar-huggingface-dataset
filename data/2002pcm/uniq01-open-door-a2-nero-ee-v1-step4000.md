# 2002pcm/uniq01-open-door-a2-nero-ee-v1-step4000

## Resumen

UNiQ-0.1 V1 para NERO+A2 Door Opening es un checkpoint de política visión-lenguaje-acción (VLA) desarrollado por el usuario 2002pcm, afinado a partir de nvidia/Cosmos-Reason2-2B. El modelo está diseñado específicamente para la tarea de abrir puertas en un robot móvil manipulador, tomando imágenes de cabeza y muñeca, el estado de cuerpo completo y una instrucción en lenguaje natural para predecir comandos de acción a 30 Hz.

La relevancia de este checkpoint es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, publicado como paso intermedio (step 4000) de un proceso de entrenamiento. Emplea flow matching gaussiano para generar trayectorias de acción, una técnica que modela la distribución de acciones como un proceso de transporte continuo, y se apoya en el backbone Cosmos-Reason2-2B de NVIDIA para las capacidades de razonamiento visual.

El modelo predice 40 acciones por chunk a 30 Hz, incluyendo comandos de efector final, pinza y velocidad de base, lo que lo sitúa en el ámbito de la manipulación móvil. No hay información disponible sobre licencia, idiomas soportados ni benchmarks estándar de robótica, por lo que su evaluación pública es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre backbone Cosmos-Reason2-2B con flow matching gaussiano |
| Parametros totales | 491.031.179 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre nvidia/Cosmos-Reason2-2B, un backbone de razonamiento visión-lenguaje, y se afina como política de acción mediante flow matching gaussiano. La entrada combina imágenes de cabeza y muñeca, el estado de cuerpo completo del robot y una instrucción en lenguaje natural. La salida es un chunk de 40 acciones a 30 Hz que incluye comandos de efector final, pinza y velocidad de base.

El checkpoint corresponde al paso 4.000 de entrenamiento y se distribuye como pesos en bruto. La evaluación reportada por el autor usa inferencia con 10 pasos de denoising y 8 candidatos bajo Sampling MPC, obteniendo un error de comando normalizado de 0,03332 sobre tres semillas de inferencia en las mismas cinco demostraciones reservadas, puntuando solo las primeras diez acciones de cada chunk en replay offline. No se dispone de información sobre composición del dataset, número de tokens de entrenamiento ni uso de RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas de manipulación móvil: efector final, pinza y velocidad de base.
- Generación de chunks de 40 acciones a 30 Hz para control a corto plazo.
- Fusión de entradas multimodales: imágenes de cabeza y muñeca más estado de cuerpo completo.
- Condicionamiento por instrucción en lenguaje natural.
- Soporte de muestreo múltiple con Sampling MPC (8 candidatos en la configuración reportada).
- Inferencia con denoising de 10 pasos mediante flow matching.
- Especialización en la tarea concreta de apertura de puertas en la plataforma NERO+A2.

## Casos de uso

- Apertura de puertas en robots móviles manipuladores: el modelo está entrenado específicamente para esta tarea en la plataforma NERO+A2, prediciendo comandos de efector final, pinza y base a 30 Hz.
- Investigación en políticas VLA: sirve como checkpoint de referencia para estudiar flow matching aplicado a control robótico y comparar estrategias de muestreo.
- Evaluación de Sampling MPC con múltiples candidatos: la configuración de 8 candidatos y 10 pasos de denoising permite analizar el compromiso entre calidad de acción y coste computacional.
- Replay offline de demostraciones: útil para validar pipelines de evaluación sobre las cinco demostraciones reservadas del autor.
- Base para fine-tuning en tareas de manipulación móvil similares: al partir de Cosmos-Reason2-2B, puede adaptarse a otras tareas que requieran razonamiento visual y control de base.
- Integración en el servidor de políticas UNiQ: el checkpoint se carga directamente con `scripts/eval/serve_policy.py` para despliegue local en experimentos de laboratorio.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Error de comando normalizado | 0,03332 | 8 candidatos, Sampling MPC, 3 semillas, 5 demostraciones reservadas, primeras 10 acciones por chunk en replay offline |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 491 millones de parámetros en safetensors y un repo de 2,0 GB, la inferencia en precisión completa requeriría del orden de varios GB, aunque no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: servidor de políticas UNiQ mediante `scripts/eval/serve_policy.py` con los parámetros `--ckpt`, `--embodiment a2_nero_droid_ee`, `--denoising-steps 10`, `--samples 8` y `--host`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UNiQ-0.1 V1 (este) | 491 M | no disponible | Apertura de puertas, manipulación móvil | no disponible | Hugging Face, 0 descargas |
| nvidia/Cosmos-Reason2-2B | no disponible | no disponible | Razonamiento visión-lenguaje | no disponible | Hugging Face (modelo base) |
| Alternativas VLA de manipulación móvil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una única tarea (apertura de puertas) y una única plataforma (NERO+A2), por lo que su generalización a otros robots o tareas es incierta.
- Checkpoint intermedio: corresponde al paso 4.000, sin garantía de ser la versión final ni la mejor del entrenamiento.
- Evaluación limitada: solo cinco demostraciones reservadas y tres semillas, en replay offline, sin despliegue en robot real reportado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Idiomas no disponibles: no se especifica el idioma de las instrucciones de lenguaje natural.
- Riesgo de sobreajuste a las condiciones de las demostraciones de entrenamiento.
- Sin datos públicos de sesgos, alucinación o robustez ante entradas fuera de distribución.
- Repositorio con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2002pcm/uniq01-open-door-a2-nero-ee-v1-step4000
- Modelo base: https://huggingface.co/nvidia/Cosmos-Reason2-2B
