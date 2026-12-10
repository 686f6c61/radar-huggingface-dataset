# aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9

## Resumen

MiniVLA es un modelo de política visomotora (vision-language-action, VLA) de escala reducida, desarrollado por aegean-ai, orientado a control robótico en entornos simulados. Esta variante concreta, `minivla-clawgrab-ppo-60it-gamma0p9`, parte de una política entrenada por imitación (behavioral cloning) y se afina mediante Proximal Policy Optimization (PPO) contra una recompensa dispersa de tipo "delivery" en la tarea ClawGrab. El factor de descuento empleado es gamma = 0,9 y el ajuste se extiende durante 60 iteraciones.

El modelo es minúsculo: el recuento de parámetros en safetensors es de 915.853, es decir, menos de un millón de parámetros. Esto lo sitúa en la categoría de políticas ligeras pensadas para experimentación rápida y despliegue en hardware modesto, no como un modelo de lenguaje general. La model card es extremadamente escueta y no documenta arquitectura, datos de entrenamiento ni resultados de evaluación más allá de una tabla con un campo `history` que contiene una lista de 7 valores.

Su relevancia es acotada: se trata de un artefacto de investigación publicado bajo licencia Apache 2.0, sin descargas ni interacciones registradas en el momento de la consulta. Resulta útil como referencia para reproducir pipelines de RL sobre políticas VLA pequeñas, pero no dispone de documentación suficiente para evaluar su rendimiento de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA; arquitectura concreta no documentada) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Por la nomenclatura (MiniVLA) y el tamaño (menos de un millón de parámetros), se trata de una política visomotora compacta que probablemente combina un codificador visual ligero con una cabeza de acción, pero la model card no confirma ni la familia de backbone ni la dimensionalidad de las observaciones o acciones.

El proceso de entrenamiento sí está parcialmente descrito: se parte de una política de behavioral cloning y se aplica PPO durante 60 iteraciones con una recompensa dispersa de reparto ("sparse delivery reward") y un factor de descuento gamma de 0,9. No se especifican el número de entornos paralelos, el tamaño del dataset de imitación, la composición de las observaciones ni si hubo fases adicionales de ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Control visomotor en la tarea ClawGrab dentro de un entorno simulado: genera acciones a partir de observaciones, entrenado específicamente para esa tarea.
- Aprendizaje por refuerzo con recompensa dispersa: la variante PPO está optimizada para maximizar la señal de reparto, no para conversación ni generación de texto libre.
- Punto de partida reutilizable: al derivar de una política de behavioral cloning, puede servir como inicialización para otros ajustes con RL.
- No hay evidencia de soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- Capacidades multilingües: no disponibles; el modelo no procesa lenguaje natural de forma documentada.
- No se documentan modos especiales (thinking, visión general, audio) más allá del uso visomotor implícito en una política VLA.

## Casos de uso

- Reproducción de experimentos de RL sobre políticas VLA: el modelo sirve como checkpoint de referencia para comparar curvas de recompensa con gamma 0,9 frente a otras variantes del mismo autor.
- Ablación de hiperparámetros de PPO: al existir variantes con distintos valores de gamma e iteraciones, permite aislar el efecto del descuento en tareas de reparto con recompensa dispersa.
- Punto de partida para fine-tuning en tareas de manipulación similares: una política de menos de un millón de parámetros se ajusta rápido en una sola GPU consumer.
- Docencia y prototipado en robótica simulada: el tamaño reducido permite ejecutar rollouts completos en portátiles sin infraestructura dedicada.
- Integración en pipelines de evaluación automatizada: sirve como baseline ligero para medir la dificultad de la tarea ClawGrab antes de probar políticas mayores.
- Investigación sobre recompensas dispersas: útil para estudiar técnicas de shaping o curriculum que complementen la señal de reparto original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una tabla con un campo `history` descrito como "list of 7 values", sin contexto sobre qué métrica representa ni cómo interpretarla, por lo que no se puede presentar como resultado de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 915.853 parámetros (unos 3,7 MB de pesos en fp32 y aproximadamente 1,8 MB en fp16), más el coste del codificador visual y del entorno de simulación, no documentados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 o superior cubre con holgura la inferencia. Para entrenamiento PPO con entornos paralelos, se recomienda al menos una RTX 4090 o una A100 si se escala el número de entornos.
- Cabe en GPU consumer: sí, en cualquier GPU con más de 4 GB de VRAM, incluidas GTX 1650 o superiores.
- Opciones de despliegue: al ser un checkpoint safetensors de política, requiere el código de entrenamiento original (no incluido en la información disponible); no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minivla-clawgrab-ppo-60it-gamma0p9 | 915.853 | no disponible | ClawGrab (VLA simulado) | apache-2.0 | Hugging Face |
| Otras variantes MiniVLA de aegean-ai | no disponible | no disponible | ClawGrab (VLA simulado) | apache-2.0 (presumible) | Hugging Face |
| Políticas VLA de referencia (p. ej. OpenVLA, RT-2) | miles de millones | no aplicable | Manipulación robótica general | variable | Hugging Face / papers |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Las políticas VLA de referencia citadas son órdenes de magnitud mayores y no son directamente comparables en coste de despliegue.

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica arquitectura, datos de entrenamiento, métricas de evaluación ni instrucciones de uso, lo que dificulta la reproducibilidad.
- Especialización estrecha: el modelo está entrenado para una única tarea (ClawGrab) en un entorno simulado; no se espera transferencia directa a otros dominios sin fine-tuning.
- Sin evidencia de robustez: no hay datos sobre generalización a variaciones de iluminación, posiciones de objetos o dinámicas del simulador.
- Riesgo de sobreajuste a la recompensa: con 60 iteraciones de PPO y recompensa dispersa, es plausible un ajuste excesivo a la función de recompensa concreta, aunque no se documenta.
- Sesgos: no disponibles; al no procesar lenguaje natural, los sesgos sociales típicos de los LLM no aplican de forma directa, pero podrían existir sesgos en la distribución de entrenamiento no documentada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validación externa.
- Advertencia de producción: no se recomienda su uso en sistemas físicos reales sin una evaluación exhaustiva previa en simulación y sin el código de entrenamiento asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9
- Perfil del autor: https://huggingface.co/aegean-ai
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
