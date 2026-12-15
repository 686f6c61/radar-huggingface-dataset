# aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1

## Resumen

PicoVLA-D es un modelo de política viso-lenguaje-acción (VLA) de pequeño tamaño desarrollado por aegean-ai, orientado a tareas de manipulación robótica. La variante publicada, `picovla-d-clawgrab-ppo-60it-epochs1`, es el resultado de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una política inicial entrenada por clonación de comportamiento (behavioral cloning), optimizando una recompensa dispersa de entrega ("sparse delivery reward"). El sufijo del nombre indica 60 iteraciones de entrenamiento y un epoch por batch.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y ocupa menos de 1 GB en el repositorio. Los metadatos del Hub reportan 915.853 parámetros en los pesos completos, lo que lo sitúa en la categoría de modelos ultraligeros, aptos para inferencia en hardware de borde o en el propio controlador del robot. La tarea concreta sugerida por el nombre ("clawgrab") apunta a agarre con pinza o garra.

No se dispone de información pública sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Por el nombre y la categoría ("PicoVLA-D"), se trata de una política viso-lenguaje-acción de dimensiones reducidas, pero no se especifican el backbone visual, el codificador de lenguaje, el mecanismo de fusión ni la cabeza de acciones.

El proceso de entrenamiento sí se describe parcialmente: se parte de una política entrenada por clonación de comportamiento y se aplica ajuste fino con PPO contra una recompensa dispersa de entrega. La variante publicada corresponde a 60 iteraciones de PPO con un epoch por batch. La model card menciona además un campo `history` con una lista de 7 valores, presumiblemente la curva de recompensa a lo largo del entrenamiento, pero no se incluyen los valores concretos en la información disponible.

## Capacidades

- Política de control para manipulación robótica: el modelo genera acciones a partir de observaciones, orientado a la tarea de agarre con garra ("clawgrab").
- Ajuste por refuerzo con PPO sobre recompensa dispersa de entrega, lo que indica capacidad de optimizar tareas de recompensa tardía.
- Punto de partida por clonación de comportamiento, lo que sugiere que la política base reproduce demostraciones.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Control de agarre en pinza robótica: el modelo actúa como política de bajo nivel que, dada la observación del entorno, produce la acción de cierre y sujeción de la garra. Su tamaño (menos de un millón de parámetros) permite ejecutarlo en el propio controlador o en una SBC embebida.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como punto de partida reproducible para estudiar PPO con recompensa dispersa sobre políticas de clonación de comportamiento, comparando variantes de iteraciones y epochs.
- Simulación y evaluación de políticas VLA ligeras: al ser un checkpoint pequeño y con licencia permisiva, es adecuado para integrarlo en pipelines de simulación (por ejemplo, entornos tipo Gym) y medir curvas de éxito en tareas de entrega.
- Prototipado de robots de bajo coste: la huella de parámetros permite desplegar la política en plataformas con recursos limitados donde modelos VLA de mayor tamaño no caben.
- Baseline en experimentos de fine-tuning con RL: puede usarse como referencia frente a otras variantes del mismo autor o a políticas entrenadas solo por imitación.
- Educación y docencia en VLA: por su reducido tamaño y licencia Apache 2.0, es un ejemplo práctico para explicar el flujo clonación de comportamiento seguido de PPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una tabla con el campo `history` descrito como "list of 7 values", sin valores numéricos ni métricas de éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (915.853 parámetros equivalen a unos 3,7 MB de pesos en fp32); en la práctica, el cuello de botella será el entorno de simulación o la carga del backbone visual, no los pesos.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para los pesos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB libres, y previsiblemente en CPU.
- Opciones de despliegue: no se documentan; al estar en safetensors, sería compatible con cargadores estándar de PyTorch o librerías de RL, pero no hay confirmación del autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (políticas VLA ligeras para manipulación). Los datos públicos del repositorio no incluyen métricas de rendimiento ni detalles de arquitectura que permitan comparar parámetros, contexto o éxito en tarea con otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1 | 915.853 | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas VLA ligeras | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta composición de datos ni dominio de entrenamiento más allá de la tarea de agarre.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto; el riesgo relevante es de fallo en la política (agarre fallido) fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se documenta ventana de contexto ni soporte multilingüe; el modelo es una política de control, no un modelo de lenguaje conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el modelo está entrenado para una tarea concreta ("clawgrab") y no se documentan métricas de éxito, robustez ni generalización; el uso en un robot real requeriría validación propia. El número de descargas (39) y de likes (0) indica un modelo muy reciente y poco contrastado.
- La model card es mínima y no incluye instrucciones de uso, formato de observaciones ni de acciones, lo que dificulta su integración directa sin inspeccionar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-ppo-60it-epochs1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
