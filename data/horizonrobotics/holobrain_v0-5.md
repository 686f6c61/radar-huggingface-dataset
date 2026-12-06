# HorizonRobotics/HoloBrain_v0.5

## Resumen

HoloBrain-0.5 Continuous es un modelo vision-lenguaje-accion (VLA) desarrollado por Horizon Robotics para manipulacion robotica multi-embodiment. Se construye sobre el modelo de lenguaje y vision Qwen3.5-2B, al que anade una cabeza de accion basada en un decodificador de difusion que genera trayectorias continuas de control a partir de observaciones visuales e instrucciones en lenguaje natural. El repositorio publica exclusivamente los pesos de la politica continua, junto con las configuraciones de procesamiento e inferencia para los simuladores LIBERO y RoboTwin 2.0.

El modelo resuelve el problema de traducir instrucciones y observaciones multimodales en acciones motoras de baja latencia para brazos roboticos, con soporte para distintas morfologias (Aloha, UR5-Wsg) mediante procesadores especificos y descripciones URDF. Con 1.136.325.225 parametros en el checkpoint publicado (el backbone base Qwen3.5-2B se descarga por separado), el modelo esta pensado para evaluacion en simulacion y despliegue en pipelines de investigacion en robotica.

Su relevancia actual reside en la adopcion de un decodificador de difusion para acciones continuas sobre un VLM compacto de 2B parametros, lo que reduce los requisitos de computo frente a VLA de mayor tamano y facilita la iteracion en laboratorios con GPUs de gama alta consumer. La licencia Apache 2.0 sobre los pesos de la politica favorece su reutilizacion, si bien el backbone Qwen3.5-2B se rige por su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) sobre backbone Qwen3.5-2B con decodificador de accion por difusion |
| Parametros totales | 1.136.325.225 (checkpoint de politica publicado; el backbone Qwen3.5-2B se descarga aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos de la politica); Qwen3.5-2B bajo su propia licencia |
| Formato de pesos | safetensors (model.safetensors) + model.config.json |

## Arquitectura y entrenamiento

HoloBrain-0.5 combina un backbone vision-lenguaje Qwen3.5-2B con una cabeza de accion basada en un decodificador de difusion que produce acciones continuas. La politica incorpora geometria de robot y camara como entrada, lo que permite adaptar la generacion de trayectorias a la configuracion fisica del manipulador. El repositorio incluye procesadores e inferencia especificos para LIBERO, RoboTwin Aloha y RoboTwin UR5-Wsg, ademas de ficheros URDF que describen los robots referenciados por los procesadores de RoboTwin.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. La model card indica que el codigo y los pesos usan nombres de clase del codigo original de entrenamiento y que el paquete publico de HoloBrain incluye soporte de migracion para esos nombres. El modelo base Qwen3.5-2B debe descargarse por separado y mantenerse junto con su configuracion, tokenizer, procesador de vision y pesos.

## Capacidades

- Generacion de acciones continuas de manipulacion robotica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Control multi-embodiment: soporte para Aloha y UR5-Wsg en RoboTwin 2.0, y para tareas de LIBERO.
- Integracion de geometria de robot y camara en la politica, con descripciones URDF para los robots de RoboTwin.
- Comprension vision-lenguaje heredada del backbone Qwen3.5-2B (percepcion de escena e interpretacion de instrucciones).
- Decodificacion de acciones mediante difusion, orientada a trayectorias continuas y suaves.
- Evaluacion en simulacion mediante scripts dedicados (libero_eval.py, robotwin_eval.py).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agentico en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion con LIBERO: el modelo se evalua con `libero_eval.py` sobre suites como `libero_goal`, permitiendo medir la tasa de exito de la politica en tareas de objetivo antes de transferir a hardware real.
- Benchmarking en RoboTwin 2.0 con Aloha: mediante `robotwin_eval.py` y el procesador `robotwin2_0_processor`, se compara el rendimiento de la politica en tareas de limpieza y ensamblaje simulado.
- Evaluacion con morfologia UR5-Wsg: usando `robotwin2_0_ur5_wsg_processor` y los URDF correspondientes, se valida la adaptacion de la politica a un brazo industrial con pinza de dos dedos.
- Investigacion en VLA: el modelo sirve como base para experimentar con decodificadores de difusion sobre backbones VLM compactos de 2B parametros, reduciendo coste computacional frente a alternativas mayores.
- Desarrollo de pipelines de datos de robotica: la guia de HoloBrain documenta empaquetado de datos, entrenamiento, exportacion y evaluacion, lo que permite reentrenar o ajustar la politica con nuevos datasets.
- Prototipado de politicas de imitacion en laboratorio: al requerir el backbone Qwen3.5-2B por separado, el equipo puede sustituir o actualizar el VLM sin rehacer la cabeza de accion, facilitando iteraciones rapidas.
- Comparacion de politicas continuas frente a discretas: el autor publica una politica discreta separada (HoloBrain-v0.5-Discrete), lo que permite estudiar el impacto del tipo de decodificador en las mismas tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint de politica ocupa 2,4 GB en safetensors y requiere ademas el backbone Qwen3.5-2B (aproximadamente 4-5 GB en precision nativa, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por el tamano del conjunto (politica + backbone 2B) es razonable esperar GPUs con al menos 16-24 GB de VRAM para inferencia en precision nativa, aunque este dato no esta confirmado.
- Cabe en GPU consumer: probable en tarjetas con 16 GB o mas (RTX 4090, RTX 4080) si se aplica cuantizacion o se reduce precision, si bien no hay confirmacion oficial.
- Opciones de despliegue: el repositorio esta orientado a evaluacion en simulacion mediante el paquete HoloBrain (`pip install -e '.[holobrain]'`) y scripts de LIBERO y RoboTwin. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de accion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloBrain-0.5 Continuous | 1.136 M (politica) + Qwen3.5-2B | no disponible | Continua (difusion) | Apache 2.0 (politica) | Hugging Face + GitHub |
| HoloBrain-v0.5-Discrete | no disponible | no disponible | Discreta | no disponible | Hugging Face |
| Qwen3.5-2B (backbone) | ~2B | no disponible | N/A (VLM) | propia de Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. Otros VLA de referencia del sector (por ejemplo, OpenVLA o pi0) no aparecen mencionados en la documentacion consultada, por lo que no se incluyen comparaciones numericas.

## Limitaciones y advertencias

- El repositorio no incluye el backbone Qwen3.5-2B; es obligatorio descargarlo por separado y mantenerlo junto con su configuracion, tokenizer, procesador de vision y pesos, o la politica no cargara.
- La model card advierte de que la configuracion publicada usa nombres de clase del codigo original de entrenamiento; se requiere el soporte de migracion del paquete HoloBrain.
- Los pesos publicados corresponden solo a la politica continua; la politica discreta se distribuye en un repositorio aparte.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma.
- El uso previsto es la manipulacion robotica; no se describe su comportamiento fuera de simulacion ni garantias de transferencia a hardware real.
- La licencia Apache 2.0 cubre el codigo y los pesos de la politica, pero el backbone Qwen3.5-2B se rige por su propia licencia, que debe consultarse para uso comercial.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- Los simuladores (LIBERO, RoboTwin) y sus dependencias no forman parte del bundle del modelo y deben instalarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HorizonRobotics/HoloBrain_v0.5
- Politica discreta: https://huggingface.co/HorizonRobotics/HoloBrain-v0.5-Discrete
- Backbone Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Pagina del proyecto: https://horizonrobotics.github.io/holobrain-0.5-homepage/
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.34449
- Codigo fuente HoloBrain: https://github.com/HorizonRobotics/HoloBrain
- Guia de HoloBrain-0.5: https://github.com/HorizonRobotics/HoloBrain/blob/main/projects/v0.5/README.md
