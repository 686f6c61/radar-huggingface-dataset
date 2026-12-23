# mumucc1/MOJITO

## Resumen

MOJITO es un modelo de conducción autónoma end-to-end publicado en ECCV 2026, cuyo checkpoint oficial está alojado en Hugging Face bajo el identificador mumucc1/MOJITO. Su propuesta central es el Modal Joint Attention, un mecanismo de atención conjunta que actualiza simultáneamente las características de cámara, LiDAR y acciones, de modo que el planificador puede acceder directamente a la información sensorial en bruto cuando genera las trayectorias del vehículo, en lugar de depender de representaciones intermedias fusionadas de forma tardía.

El modelo resuelve el problema clásico de la pérdida de información en pipelines de conducción autónoma modular: al unificar la percepción y la planificación en un único proceso de aprendizaje conjunto, MOJITO obtiene resultados destacados en los benchmarks NAVSIM v1 y NAVSIM v2 (88.9 de PDMS y 88.4 de EPDMS respectivamente en el split navtest). No se trata de un modelo de lenguaje ni de un chatbot, sino de un modelo de visión y planificación específico para conducción autónoma, por lo que su relevancia se centra en la comunidad de investigación en conducción autónoma end-to-end.

El repositorio pesa aproximadamente 2,5 GB y distribuye los pesos en formato checkpoint de PyTorch (mojito.ckpt). El código y la documentación de configuración, entrenamiento y evaluación están disponibles en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modal Joint Attention sobre características de cámara, LiDAR y acciones (conducción end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplicable (modelo de percepción y planificación) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch (.ckpt) |

## Arquitectura y entrenamiento

MOJITO se basa en el mecanismo de Modal Joint Attention, que actualiza de forma conjunta las características procedentes de la cámara, del LiDAR y de las acciones del vehículo. La innovación principal es que el planificador no consume representaciones fusionadas a posteriori, sino que atiende directamente a las características sensoriales multimodales en el momento de generar las trayectorias, lo que permite un aprendizaje unificado de percepción y planificación.

No se han publicado detalles sobre el número de tokens o muestras de entrenamiento, la composición del dataset, el uso de técnicas tipo RLHF/DPO (no aplicables en este dominio) ni el tamaño exacto del modelo en la información disponible. Los resultados reportados corresponden a configuraciones con entradas de cámara y LiDAR, y la versión evaluada en NAVSIM v2 corresponde únicamente a la Stage 1 del modelo.

## Capacidades

- Planificación de trayectorias end-to-end para conducción autónoma a partir de entradas de cámara y LiDAR.
- Fusión multimodal conjunta de cámara, LiDAR y acciones mediante Modal Joint Attention, sin fusiones tardías que degraden la información sensorial.
- Evaluación en benchmarks estandarizados de planificación (NAVSIM v1 y v2) con métricas PDMS y EPDMS.
- Reentrenamiento y evaluación reproducibles gracias al código y a la guía de configuración publicadas en GitHub.
- No es un modelo generativo de texto: no soporta chat, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en conducción autónoma end-to-end: sirve como baseline o punto de partida para comparar nuevos métodos de planificación sobre NAVSIM, gracias a sus resultados publicados y a su código abierto.
- Reproducción de resultados académicos: el checkpoint oficial y la guía de evaluación permiten reproducir los 88.9 de PDMS en NAVSIM v1 navtest y los 88.4 de EPDMS en NAVSIM v2.
- Estudio de fusión multimodal cámara-LiDAR: el mecanismo de Modal Joint Attention puede analizarse o adaptarse a otras tareas de percepción robótica que combinen múltiples sensores.
- Desarrollo de planificadores para simuladores: puede integrarse en pipelines de simulación basados en NAVSIM para probar políticas de conducción antes de pasar a pruebas reales.
- Ablaciones sobre atención multimodal: al unificar el acceso sensorial del planificador, es útil para experimentar con qué modalidades contribuyen más a la calidad de la trayectoria.
- Transferencia a plataformas de robótica móvil: la arquitectura de planificación con sensores de cámara y LiDAR puede adaptarse, con el trabajo de ingeniería correspondiente, a robots de navegación autónoma en entornos estructurados.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados para MOJITO con entradas de cámara y LiDAR:

| Benchmark | Split | Metrica | Puntuacion |
|---|---|---|---:|
| NAVSIM v1 | navtest | PDMS | 88.9 |
| NAVSIM v2 | navtest (solo Stage 1) | EPDMS | 88.4 |

No se incluyen en la información disponible comparativas directas con otros modelos; para comparaciones detalladas, consultar el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (2,5 GB) sugiere un modelo moderado, pero no se publica el consumo exacto.
- GPU recomendadas: no disponible; la guía de configuración del repositorio de GitHub detalla el entorno de evaluación.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de un checkpoint de PyTorch con entradas de cámara y LiDAR, probablemente requiera una GPU con suficiente memoria para procesar nubes de puntos, pero no hay datos publicados.
- Opciones de despliegue: descarga del checkpoint mojito.ckpt mediante `hf download` o directamente desde Hugging Face; ejecución a través del repositorio oficial de código en GitHub. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Modalidades | Benchmark principal | Licencia |
|---|---|---|---|---|
| MOJITO | Conduccion end-to-end | Camara + LiDAR + acciones | NAVSIM v1 PDMS 88,9 / NAVSIM v2 EPDMS 88,4 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente en los datos proporcionados para comparar con modelos concretos de la misma categoria; se recomienda consultar las tablas de resultados del paper para comparativas con otros métodos de NAVSIM.

## Limitaciones y advertencias

- La licencia no está especificada en la model card, por lo que las condiciones de uso comercial deben verificarse antes de cualquier despliegue en producción.
- No se publican detalles sobre el número de parámetros, el dataset de entrenamiento ni el procedimiento exacto de entrenamiento en la información disponible; es necesario recurrir al paper para estos datos.
- La evaluación en NAVSIM v2 corresponde únicamente a la Stage 1 del modelo, por lo que los resultados de EPDMS no reflejan el pipeline completo.
- Al tratarse de un modelo de investigación de conducción autónoma, no debe usarse en vehículos reales sin validación extensa; los benchmarks de simulación no garantizan un comportamiento seguro en escenarios del mundo real.
- No se documenta información sobre sesgos, riesgo de alucinación (no aplicable a este tipo de modelo) ni fallos conocidos en escenarios extremos.
- El repositorio registra cero descargas, lo que sugiere adopción muy reciente o limitada por parte de la comunidad.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/mumucc1/MOJITO
- Checkpoint mojito.ckpt: https://huggingface.co/mumucc1/MOJITO/resolve/main/mojito.ckpt
- Paper en Hugging Face: https://huggingface.co/papers/2607.23511
- Paper en arXiv: https://arxiv.org/abs/2607.23511
- Repositorio de código y documentación: https://github.com/mumucc01/MOJITO
- Guía de configuración y evaluación: https://github.com/mumucc01/MOJITO#local-setup-guide
