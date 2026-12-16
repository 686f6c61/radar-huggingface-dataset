# aegean-ai/minivla-clawgrab-ppo-400k

## Resumen

`aegean-ai/minivla-clawgrab-ppo-400k` es un modelo de política para control robótico (visión-lenguaje-acción, VLA) publicado por el usuario `aegean-ai` en Hugging Face. Según la model card, se trata de un ajuste fino de PicoVLA-D mediante PPO (Proximal Policy Optimization) contra una recompensa dispersa de tipo "delivery", entrenado durante 400.000 pasos de entorno y partiendo de una política inicial obtenida por imitación (behavioral cloning). El nombre del repositorio sugiere el escenario de tarea "clawgrab", aunque la model card no lo detalla.

El modelo se distribuye en formato safetensors con licencia Apache 2.0. Los metadatos del Hub indican 915.853 parámetros de pesos completos, lo que lo sitúa en la categoría de modelos muy pequeños, orientados a inferencia embebida o a experimentación rápida en entornos simulados. No se proporcionan datos sobre arquitectura interna, longitud de contexto, idiomas ni benchmarks.

La relevancia de esta ficha es acotada: el repositorio tiene 37 descargas y 0 likes, la model card es mínima y el tamaño del repositorio se reporta como 0.0 GB, por lo que conviene tratarlo como un artefacto experimental de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLA según el nombre del repositorio y la model card) |
| Parametros totales | 915.853 (metadatos del Hub; no confirmado en la model card) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe únicamente el procedimiento de ajuste: PicoVLA-D fue afinado con PPO frente a una recompensa dispersa de entrega ("sparse delivery reward") durante 400.000 pasos de entorno, partiendo de una política de behavioral cloning. No se especifica la arquitectura base de PicoVLA-D (backbone visual, codificador de lenguaje, cabeza de acciones), ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases adicionales de RLHF o DPO.

La única tabla de métricas incluida en la model card contiene una fila con la clave `history` y el valor "list of 8 values", sin desglose numérico. No hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos.

## Capacidades

- Control robótico basado en política: el modelo está entrenado para seleccionar acciones en un entorno, según se deduce del uso de PPO y de la recompensa de entrega.
- Ajuste por refuerzo: la política resultante está optimizada para maximizar la recompensa dispersa definida en el entorno de entrenamiento.
- Punto de partida por imitación: hereda el comportamiento de la política de behavioral cloning previa.
- Generación de texto, razonamiento, código, matemáticas o visión general: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como política preentrenada por PPO para reproducir o comparar curvas de recompensa en el entorno "clawgrab" descrito en el nombre del repositorio.
- Punto de partida para ajuste fino adicional: al estar entrenado con behavioral cloning más PPO, puede inicializar experimentos posteriores de RL o de imitación en tareas de manipulación similares.
- Evaluación de recompensas dispersas: útil para estudiar cómo se comporta PPO con señales de recompensa escasas en tareas de entrega, un problema habitual en robótica.
- Simulación y banco de pruebas: al tener menos de un millón de parámetros, es viable ejecutarlo en CPU o en GPU de gama baja para pruebas rápidas de pipelines de evaluación.
- Docencia y prototipado: adecuado para demostrar el flujo completo de un pipeline VLA (behavioral cloning → PPO) en un curso o taller.
- Integración en entornos simulados de bajo coste: su tamaño reducido permite desplegarlo en paralelo en múltiples instancias de simulación para barridos de hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una fila `history` con el valor "list of 8 values", sin cifras interpretables.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 915.853 parámetros (aproximadamente 3,7 MB en pesos puros); no se dispone de cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integradas) debería ser suficiente.
- Cabe en GPU consumer: sí, con margen amplio, aunque no hay confirmación oficial.
- Opciones de despliegue: no disponible; al ser un modelo de política VLA, probablemente requiera un entorno de simulación o un wrapper específico en lugar de servidores de inferencia de texto como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas VLA pequeñas ajustadas con PPO) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Model card mínima: no se documentan arquitectura, datos de entrenamiento, idiomas ni métricas, lo que impide evaluar su comportamiento fuera del entorno para el que fue entrenado.
- Sesgos conocidos: no disponibles; al ser una política entrenada por RL en un entorno concreto, es probable que esté sobreajustada a la distribución de ese entorno.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la tarea "clawgrab".
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el autor no ofrece garantías.
- Caveats para producción: el repositorio tiene 37 descargas y 0 likes, el tamaño reportado es 0.0 GB y la fecha de creación es 2026-12-10; se recomienda tratar el artefacto como experimental y verificar la integridad de los pesos antes de cualquier uso.
- Ausencia de pipeline declarado: el campo `pipeline` del Hub está vacío, por lo que no hay una tarea estándar asociada que facilite su carga automática.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-400k
