# fangfang777/act_M4_nodwell_v3_scratch

## Resumen

`fangfang777/act_M4_nodwell_v3_scratch` es un modelo de política robótica basado en la arquitectura ACT (Action Chunking with Transformers), publicado por el usuario fangfang777 en Hugging Face bajo la librería LeRobot. No es un modelo de lenguaje, sino un checkpoint de control para manipulación robótica: recibe observaciones del entorno (típicamente imágenes de cámara y estado del robot) y predice secuencias de acciones motoras en forma de "chunks" de acciones. El identificador sugiere un entrenamiento desde cero ("scratch") sobre una tarea o variante concreta ("M4_nodwell_v3").

El modelo tiene 51.673.736 parámetros (aproximadamente 51,7 millones) y un repositorio de 0,2 GB en formato safetensors. Su relevancia es acotada: se trata de un checkpoint experimental de un usuario individual, sin descargas ni "likes" en el momento de la consulta, con acceso restringido (gated) y sin licencia ni idiomas declarados. Resulta útil únicamente como referencia para quien trabaje con LeRobot y quiera inspeccionar o reproducir un entrenamiento ACT concreto, no como componente listo para producción.

No hay información pública sobre el dataset de entrenamiento, la tarea exacta, la configuración de cámaras ni métricas de éxito, por lo que cualquier evaluación debe hacerse tras solicitar acceso y revisar los ficheros del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), según tag `act` y librería LeRobot |
| Parametros totales | 51.673.736 (~51,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria / pipeline | LeRobot; pipeline `robotics` |
| Tamano del repositorio | 0,2 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones en Hugging Face |
| Descargas / likes | 0 / 0 en el momento de la consulta |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de imitación (behavior cloning) diseñada para manipulación robótica de precisión. Combina un backbone de visión (habitualmente ResNet) que codifica las observaciones de cámara con un transformer encoder-decoder que, condicionado por el estado conjunto del robot y las representaciones visuales, predice un chunk de acciones futuras (típicamente entre 10 y 100 pasos) en lugar de una sola acción. Esta predicción por bloques reduce el error de acumulación y mitiga el problema de las pausas o la varianza en demostraciones humanas. En la implementación de LeRobot, el modelo se entrena con un objetivo de regresión L1 sobre las acciones del chunk y se despliega con un ensamblado temporal (temporal ensembling) que promedia predicciones solapadas para suavizar el control.

El sufijo `scratch` del identificador indica que el checkpoint se entrenó desde inicialización aleatoria, sin pesos preentrenados de visión, lo cual es coherente con un experimento de usuario. No se dispone de información sobre el número de episodios de demostración, la composición del dataset, el número de pasos de entrenamiento, la resolución de las cámaras ni si se aplicó algún tipo de aumento de datos o regularización. Tampoco consta que se haya usado RLHF, DPO ni ningún método de refinamiento por refuerzo, algo esperable en un modelo de imitación supervisada.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación (posición articular o efector final, según la configuración del dataset).
- Condicionamiento multimodal: imágenes de cámara (una o varias) más estado proprioceptivo del robot.
- Ejecución de políticas de imitación entrenadas por behavior cloning sobre demostraciones.
- Compatible con el ecosistema LeRobot para entrenamiento, evaluación y despliegue en robots reales o simulados.
- No soporta generación de texto, razonamiento lingüístico, código ni matemáticas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No tiene capacidades multilingües ni modo de razonamiento explícito.
- No se han documentado capacidades de visión general (VQA, detección, etc.); la visión se usa únicamente como entrada de la política.

## Casos de uso

- Investigación en imitación robótica: servir como checkpoint de referencia para comparar curvas de entrenamiento ACT desde cero frente a inicializaciones preentrenadas en un mismo entorno de laboratorio.
- Reproducción de experimentos LeRobot: al estar en formato safetensors y con la librería declarada, puede cargarse con las utilidades de LeRobot para inspeccionar la configuración de la política y reproducir el pipeline de evaluación.
- Manipulación de precisión en tareas de "pick and place": la predicción por chunks de ACT reduce la varianza del control en tareas que requieren inserción o colocación fina, siempre que el dataset de entrenamiento cubra esas trayectorias.
- Control de robots de bajo coste con GPU de consumo: con ~51,7 M de parámetros, la inferencia cabe holgadamente en GPUs de gama media, lo que permite desplegar la política en estaciones locales junto al robot.
- Base para fine-tuning en una tarea nueva: el checkpoint puede reentrenarse con demostraciones adicionales del mismo robot para adaptar la política a variaciones de objeto o posición.
- Docencia y formación en robótica basada en aprendizaje: ejemplo práctico de un pipeline completo (dataset, entrenamiento ACT, evaluación) para cursos o talleres con LeRobot.
- Evaluación comparativa de estrategias de inicialización: al haberse entrenado desde cero, permite medir la brecha de rendimiento frente a políticas con backbone preentrenado en el mismo conjunto de demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No constan tasas de éxito en tareas, métricas de error de acción ni comparaciones con otras políticas en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con ~51,7 M de parámetros en fp32 el peso ocupa del orden de 200 MB, por lo que la política en sí cabe en cualquier GPU con 1-2 GB libres, y el consumo real vendrá dominado por el backbone de visión y el tamaño del batch de observaciones.
- GPU recomendadas: no hay recomendación oficial; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para inferencia en tiempo real de una política ACT.
- Cabe en GPU consumer: sí, previsiblemente en GPUs de gama media y baja; no se especifica el modelo mínimo probado.
- Opciones de despliegue: LeRobot (carga nativa de safetensors); no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen del backbone de visión, la resolución de entrada y el hardware, y no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fangfang777/act_M4_nodwell_v3_scratch` | ~51,7 M | No disponible (chunk de acciones ACT) | No disponible | No disponible | Gated en Hugging Face |
| ACT original (Zhao et al., 2023) | ~80 M (configuración de referencia) | Chunk de 100 acciones en el paper | Tasas de éxito publicadas en tareas ALOHA | Código abierto (repositorio oficial) | Pesos y código públicos en el repo del paper |
| Políticas LeRobot de referencia (p. ej. ACT/Diffusion Policy en el Hub de LeRobot) | Variable, del orden de decenas de millones | Configurable | Métricas por tarea en sus model cards | Variable según checkpoint | Públicas en el Hub de Hugging Face |
| Diffusion Policy (Chi et al., 2023) | Del orden de decenas de millones | Horizonte de predicción configurable | Tasas de éxito publicadas en benchmarks de manipulación | Código abierto | Pesos y código públicos |

La comparación es aproximada: no hay métricas publicadas para este checkpoint concreto, y las cifras de los modelos de referencia provienen de sus publicaciones originales, no de una evaluación homogénea.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no se puede asumir uso comercial; hay que contactar con el autor o solicitar acceso y revisar los términos.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar; no es un modelo de uso inmediato.
- Sin documentación de la tarea: se desconoce el robot, el dataset, la configuración de cámaras y el entorno para el que se entrenó, por lo que no es transferible sin validación previa.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un entrenamiento desde cero con un dataset presumiblemente pequeño, la generalización a objetos, iluminación o posiciones nuevas es incierta.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de que la política funcione de forma fiable en el robot real.
- Sesgos de las demostraciones: las políticas de imitación heredan los sesgos y la distribución de las trayectorias humanas del dataset, incluidas posibles asimetrías o preferencias del operador.
- Sin soporte de lenguaje ni de instrucciones en lenguaje natural: no puede interpretar órdenes textuales; la tarea está fijada por el entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay comunidad que haya validado el checkpoint, lo que aumenta el riesgo de ficheros incompletos o configuraciones no probadas.
- Fecha de creación declarada en 2026: conviene verificar la integridad y procedencia del repositorio antes de usarlo en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/fangfang777/act_M4_nodwell_v3_scratch
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- Paper Diffusion Policy: https://arxiv.org/abs/2303.04137
