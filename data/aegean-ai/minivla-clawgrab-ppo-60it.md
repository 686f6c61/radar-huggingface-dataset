# aegean-ai/minivla-clawgrab-ppo-60it

## Resumen

PicoVLA-D es un modelo de vision-lenguaje-accion (VLA) de la familia MiniVLA, desarrollado por aegean-ai, ajustado mediante PPO (Proximal Policy Optimization) contra una recompensa dispersa de entrega. La variante publicada corresponde a la configuracion base con gamma 0.99 y parte de una politica entrenada por clonacion de comportamiento (behavioral cloning).

El modelo se publica como checkpoint de investigacion en el Hub de Hugging Face, con licencia Apache 2.0 y pesos en formato safetensors. El repositorio tiene un tamano reportado de 0.0 GB y registra 39 descargas y 0 likes en el momento de la consulta.

La relevancia de este checkpoint radica en que documenta un paso concreto del pipeline de entrenamiento por refuerzo de un agente VLA (ajuste PPO sobre una politica BC), lo que permite reproducir o comparar etapas intermedias del entrenamiento. La informacion publica disponible es muy limitada: no se detallan arquitectura, contexto, idiomas ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA de la familia MiniVLA; detalles no publicados) |
| Parametros totales | no disponible (metadatos del Hub: 915.853 parametros de pesos) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint corresponde a un ajuste por PPO de una politica inicial obtenida mediante clonacion de comportamiento, optimizada contra una recompensa dispersa de entrega ("sparse delivery reward"). La variante publicada es la configuracion base con factor de descuento gamma igual a 0.99 y se identifica como "60it" en el identificador del repositorio, lo que sugiere 60 iteraciones de entrenamiento, aunque este dato no se confirma explicitamente en la model card.

La model card solo incluye una tabla con una metrica denominada "history", cuyo valor es una lista de 7 valores; no se especifica que representa dicha metrica ni se publican curvas de recompensa, tasas de exito ni detalles del entorno de simulacion. No hay informacion sobre el dataset de clonacion de comportamiento, el numero de tokens o episodios, ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Modelo de vision-lenguaje-accion (VLA) orientado a tareas de manipulacion o navegacion con recompensa de entrega, segun la descripcion del autor.
- Generacion de acciones a partir de observaciones visuales y, presumiblemente, instrucciones en lenguaje natural (no confirmado en la informacion disponible).
- Ajuste por refuerzo con PPO sobre una politica de clonacion de comportamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un agente VLA, pero no se documentan capacidades de planificacion explicita).
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): vision presumible por su naturaleza VLA; no confirmado en la model card.

## Casos de uso

- Investigacion en aprendizaje por refuerzo para robotica: el checkpoint sirve como referencia intermedia del pipeline BC + PPO para comparar curvas de recompensa y estabilidad del entrenamiento frente a otras variantes de gamma o numero de iteraciones.
- Reproduccion de experimentos: al estar etiquetado como "baseline: gamma 0.99", permite replicar el punto de partida de ablaciones sobre el factor de descuento en tareas de entrega con recompensa dispersa.
- Evaluacion de politicas VLA en simulacion: puede cargarse en el entorno de entrenamiento original (no especificado) para medir tasas de exito en tareas de entrega.
- Analisis de olvido catastrofico tras RL: comparar el comportamiento del checkpoint PPO frente a la politica BC original para cuantificar la degradacion o mejora en tareas auxiliares.
- Docencia y formacion: ejemplo practico de ajuste PPO sobre una politica de imitacion en el ambito de agentes embodied.
- Punto de partida para fine-tuning adicional: al tener licencia Apache 2.0 y pesos safetensors, puede reutilizarse como inicializacion para nuevos ciclos de RL o para destilacion.
- Integracion en pipelines de investigacion reproducibles: el identificador y la variante permiten fijar una version concreta del checkpoint en scripts de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una metrica "history" con una lista de 7 valores sin definicion ni unidades.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 915.853 parametros de pesos en los metadatos del Hub, el checkpoint es muy pequeno y cabria en cualquier GPU consumer, pero no se confirma el tamano real del modelo completo (el repo reporta 0.0 GB).
- GPU recomendadas: no disponible; por el tamano aparente, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: presumiblemente si, dado el reducido numero de parametros reportado, sin confirmacion del autor.
- Opciones de despliegue: no disponible. Al ser un modelo VLA, requeriria un entorno de simulacion o robot para su ejecucion, no solo un servidor de inferencia de texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it | 915.853 (metadatos Hub) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints MiniVLA de aegean-ai | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Politica BC base (punto de partida) | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta arquitectura, contexto, idiomas, datos de entrenamiento ni metricas de evaluacion, lo que impide validar su rendimiento.
- Riesgo de alucinacion y comportamiento impredecible: al ser un checkpoint intermedio de PPO sobre una politica BC, puede presentar politicas suboptimas o inestables fuera del entorno de entrenamiento.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: el modelo esta orientado a investigacion en robotica/agentes VLA; no se recomienda su uso en produccion sin evaluacion exhaustiva en el entorno objetivo.
- El repositorio reporta 0.0 GB de tamano, lo que sugiere que los pesos pueden no estar completos o que el checkpoint es extremadamente pequeno; conviene verificar los archivos antes de su uso.
- No se especifica el entorno de simulacion ni la tarea concreta de "delivery", lo que dificulta la reproduccion.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
