# HXX/Trace-WAM

## Resumen

Trace-WAM es un modelo de accion y mundo (world-action model) orientado a robotica de manipulacion, desarrollado por el grupo de investigacion liderado por Xu Hu y publicado en arXiv con el identificador 2610.36840. El modelo aprende a actuar prediciendo trayectorias de movimiento 3D, un enfoque que combina la prediccion de la dinamica del entorno con la generacion de acciones motoras, y se distribuye como checkpoints preentrenados junto con los datos de entrenamiento de LIBERO, incluidas anotaciones de movimiento 3D.

El repositorio incluye dos checkpoints principales: uno entrenado sobre las cuatro suites de LIBERO (con evaluacion zero-shot en LIBERO-Plus) y otro para RoboCasa-GR1 en regimen few-shot, ambos con 26.000 pasos de entrenamiento. Ademas, se publican los datasets completos de LIBERO en formato LeRobot v2.1 y las anotaciones de trayectorias de puntos 3D, lo que facilita la reproducibilidad y el ajuste fino por parte de la comunidad.

La relevancia de Trace-WAM reside en su enfoque de world-action model: en lugar de mapear directamente observaciones a acciones, predice la evolucion 3D de la escena y deriva de ella la accion, lo que puede mejorar la generalizacion en tareas de manipulacion. El modelo se publica bajo licencia MIT, lo que permite uso comercial y modificacion sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con prediccion de movimiento 3D (detalles especificos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo mas alla de su naturaleza de world-action model. El enfoque declarado en el titulo del paper es "aprender a actuar mediante prediccion de movimiento 3D": el modelo predice trayectorias de puntos 3D en la escena y utiliza esa prediccion como base para generar acciones de manipulacion. No se especifican el numero de parametros, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Los checkpoints publicados corresponden a 26.000 pasos de entrenamiento. El checkpoint de LIBERO se entrena sobre las cuatro suites (spatial, object, goal y 10) y se evalua en zero-shot sobre LIBERO-Plus. El checkpoint de RoboCasa-GR1 se entrena en regimen few-shot con un 10% de los datos, con evaluacion en distribucion (ID) y fuera de distribucion (OOD). Se publican ademas las anotaciones de trayectorias de movimiento 3D para las cuatro suites de LIBERO (aproximadamente 5,9 GB), lo que sugiere que la supervision de movimiento 3D es una parte central del pipeline de entrenamiento.

## Capacidades

- Manipulacion robotica: generacion de acciones motoras para tareas de manipulacion en entornos simulados (LIBERO, RoboCasa-GR1).
- Prediccion de movimiento 3D: estimacion de trayectorias de puntos 3D en la escena como representacion intermedia para la accion.
- Generalizacion zero-shot: el checkpoint de LIBERO se evalua en LIBERO-Plus sin ajuste adicional.
- Aprendizaje few-shot: el checkpoint de RoboCasa-GR1 se entrena con solo el 10% de los datos.
- Evaluacion ID y OOD: capacidad declarada de operar tanto en distribucion como fuera de ella en el benchmark RoboCasa-GR1.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes conversacionales ni audio.
- No se documentan capacidades multilingues (el modelo no es linguistico).

## Casos de uso

- Manipulacion robotica en simulacion con LIBERO: el checkpoint `libero_tracewam` permite reproducir y evaluar las cuatro suites de LIBERO, sirviendo como linea base para investigacion en aprendizaje por imitacion.
- Investigacion en world-action models: el modelo y las anotaciones de movimiento 3D publicadas permiten estudiar como la prediccion de dinamica 3D influye en la calidad de las acciones generadas.
- Ajuste fino few-shot en nuevos entornos: el checkpoint de RoboCasa-GR1 demuestra un regimen de entrenamiento con el 10% de datos, replicable en otros dominios de manipulacion con pocas demostraciones.
- Evaluacion de robustez OOD: el checkpoint de LIBERO se evalua en LIBERO-Plus, lo que permite usar el modelo para medir degradacion fuera de distribucion en tareas de manipulacion.
- Generacion de datos sinteticos de trayectorias: las anotaciones de movimiento 3D pueden reutilizarse para entrenar otros modelos de prediccion de movimiento o para aumentar datasets existentes.
- Reproducibilidad de experimentos: la publicacion de datasets en formato LeRobot v2.1 y de los scripts de descarga facilita la replicacion de los resultados del paper en entornos de investigacion.
- Prototipado de politicas de control en laboratorio: el modelo puede integrarse en pipelines de simulacion (por ejemplo, con LIBERO) para comparar estrategias de control antes de transferir a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en LIBERO (4 suites), LIBERO-Plus zero-shot y RoboCasa-GR1 few-shot (ID y OOD), pero no incluye las cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio (35,7 GB) incluye checkpoints y datos, por lo que el peso del checkpoint individual no puede deducirse de ese dato.
- GPU recomendadas: no disponible. Al tratarse de un modelo de robotica con posible componente visual, es probable que requiera GPU con memoria suficiente para el checkpoint y el procesamiento de observaciones, pero no se especifica.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no es un modelo linguistico). El despliegue se realiza cargando los pesos `.pt` con PyTorch y el `config.yaml` incluido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models para manipulacion) ni sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse en simulacion (LIBERO, RoboCasa-GR1), el modelo puede no transferir directamente a entornos reales sin ajuste.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la prediccion de movimiento 3D puede desviarse de la dinamica real en escenarios no vistos.
- Limitaciones de contexto o idioma: no aplica (modelo no linguistico). La ventana de observacion y el horizonte de prediccion no se especifican.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion. No se indican restricciones adicionales.
- Caveats para produccion: el modelo se distribuye como checkpoints de investigacion con 26.000 pasos de entrenamiento; no se documentan pruebas en hardware real, latencias ni robustez en produccion. El repositorio incluye datos de entrenamiento, por lo que el tamano de descarga (35,7 GB) debe considerarse en el despliegue.
- No se documentan los parametros del modelo, lo que dificulta estimar requisitos de memoria y computo.

## Enlaces

- Hugging Face: https://huggingface.co/HXX/Trace-WAM
- Paper (arXiv): https://arxiv.org/abs/2610.36840
- Project page: https://trace-wam.github.io/
- Dataset LIBERO original: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
- Dataset RoboCasa-GR1: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim
- Licencia MIT: https://opensource.org/licenses/MIT
