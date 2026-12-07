# LibreYOLO/LibreUniMatchl-flow-kitti

## Resumen

LibreUniMatchl-flow-kitti es un modelo de estimacion de flujo optico (optical flow) empaquetado para la libreria LibreYOLO bajo su tarea `flow`. Se trata de un reempaquetado del checkpoint `gmflow-scale2-regrefine6-kitti15` del proyecto UniMatch (autonomousvision), un modelo GMFlow con escala 2 y seis pasos de refinamiento por regresion local, ajustado (finetune) sobre el dataset KITTI 2015. El autor del reempaquetado es LibreYOLO y los pesos originales pertenecen a autonomousvision (Universidad de Tubinga / MPI-IS), con codigo bajo licencia MIT.

El modelo resuelve el problema de estimar el movimiento denso entre dos imagenes consecutivas (par estereo temporal), devolviendo un campo de flujo de dimensiones (H, W, 2) en pixeles sobre el lienzo original. Es relevante para pipelines de vision por computador que necesitan flujo optico de calidad sobre escenas de conduccion, ya que el checkpoint esta especificamente ajustado sobre KITTI 2015, el benchmark de referencia para flujo optico en entornos viales.

La arquitectura subyacente es GMFlow (Global Matching Flow), un transformer de matching global con refinamiento iterativo, no un detector de objetos ni un LLM. El repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere un empaquetado ligero o que el tamano no se ha reportado correctamente. El modelo se publico en noviembre de 2026 y acumula 63 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GMFlow (Global Matching Flow) con escala 2 y 6 pasos de refinamiento por regresion local (regrefine6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT (segun el proyecto que lo publica; ver advertencias) |
| Formato de pesos | checkpoint `.pt` con esquema LibreYOLO (tarea `flow`) |
| Entrada | par de imagenes (`frame1.jpg`, `frame2.jpg`) |
| Salida | campo de flujo `(H, W, 2)` float32 en pixeles, con conversion a rueda de color Middlebury |
| Dataset de ajuste | KITTI 2015 |

## Arquitectura y entrenamiento

El modelo se basa en GMFlow, una arquitectura que reformula la estimacion de flujo optico como un problema de matching global entre caracteristicas de dos imagenes, en lugar del enfoque clasico de correlacion local por costo. La variante utilizada es `gmflow-scale2-regrefine6`, que opera a escala 2 y aplica seis pasos de refinamiento por regresion local para mejorar la precision del campo de flujo. Esta variante forma parte del trabajo UniMatch de Xu et al. (IEEE TPAMI 2023), que unifica flujo optico, estereo y estimacion de profundidad bajo una misma formulacion.

El checkpoint original procede del MODEL_ZOO de autonomousvision en el commit `943a99006950ab6c84ea72a72beb147fdd03c19a` y ha sido ajustado sobre KITTI 2015, el dataset de referencia para flujo optico en escenas de conduccion. El reempaquetado por parte de LibreYOLO es exclusivamente de metadatos: los tensores originales se almacenan sin cambios dentro del esquema de checkpoint de LibreYOLO (tarea `flow`) y los parametros aprendidos no se han modificado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de KITTI 2015, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Estimacion de flujo optico denso entre dos imagenes consecutivas, devolviendo un campo de flujo `(H, W, 2)` en pixeles sobre el lienzo original.
- Conversion del flujo a representacion visual mediante rueda de color Middlebury (`r.flow.to_rgb()`).
- Ajuste especifico para escenas de conduccion (KITTI 2015), lo que favorece el rendimiento en entornos viales.
- Integracion con la libreria LibreYOLO mediante la API `LibreYOLO("LibreUniMatchl-flow-kitti.pt")` y la tarea `flow`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo thinking, vision de alto nivel, audio ni generacion de texto.

## Casos de uso

- Estimacion de movimiento en conduccion autonoma: el modelo calcula el flujo optico entre fotogramas consecutivos de camaras a bordo, lo que permite estimar el movimiento aparente de la escena y alimentar modulos de odometria visual o deteccion de obstaculos. Su ajuste sobre KITTI 2015 lo hace adecuado para este dominio.
- Analisis de video de trafico: procesar pares de fotogramas de camaras de vigilancia vial para cuantificar el desplazamiento de vehiculos y peatones, usando el campo de flujo como senal densa de movimiento.
- Estabilizacion y compensacion de movimiento: el flujo entre fotogramas permite estimar el movimiento global de camara y aplicar correcciones en pipelines de estabilizacion de video.
- Interpolacion de fotogramas: el campo de flujo denso entre dos imagenes es la base para generar fotogramas intermedios en postproduccion o en sistemas de vision de bajo consumo.
- Seguimiento de objetos y segmentacion guiada por movimiento: usar el flujo como caracteristica auxiliar para separar objetos en movimiento del fondo estatico en escenas viales.
- Evaluacion comparativa de algoritmos de flujo: al ser un checkpoint de referencia de UniMatch/GMFlow para KITTI, sirve como linea base reproducible en experimentos academicos de estimacion de flujo.
- Preprocesado para modelos de mayor nivel: el flujo denso puede alimentar modulos de prediccion de trayectorias o de comprension de escena en sistemas ADAS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los metadatos no reportan numero de parametros ni tamano real del checkpoint; el repositorio figura como 0.0 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por la naturaleza de GMFlow con refinamiento iterativo, se espera que requiera una GPU con soporte CUDA, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria LibreYOLO (`from libreyolo import LibreYOLO`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables dentro de la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo se enmarca en la familia UniMatch/GMFlow, cuyos checkpoints originales (por ejemplo, `gmflow-scale2-regrefine6-kitti15`) son la fuente directa de este reempaquetado y podrian servir como alternativa equivalente con el codigo original de autonomousvision.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreUniMatchl-flow-kitti | no disponible | no aplica | no disponible | MIT (segun LibreYOLO) | Hugging Face (LibreYOLO) |
| gmflow-scale2-regrefine6-kitti15 (original) | no disponible | no aplica | no disponible | no especificada por el publicador | MODEL_ZOO de autonomousvision |
| Otros modelos de flujo optico | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia MIT es una interpretacion declarada por LibreYOLO: el publicador original (autonomousvision) no publica una licencia separada para los pesos, por lo que la concesion MIT es implicita del proyecto que los redistribuye y no esta confirmada por el autor original. Revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El modelo esta ajustado especificamente sobre KITTI 2015; su rendimiento puede degradarse en dominios distintos (interiores, escenas no viales, condiciones de iluminacion atipicas).
- No es un modelo de lenguaje ni de vision de alto nivel: no genera texto, no responde preguntas y no tiene capacidades de razonamiento simbolico.
- No se dispone de informacion sobre sesgos, tasas de error ni comportamiento en condiciones adversas.
- El tamano del repositorio figura como 0.0 GB, lo que puede indicar un empaquetado ligero o un reporte incorrecto; conviene verificar el peso real del checkpoint antes de planificar el despliegue.
- No se documentan requisitos de hardware ni latencias, lo que dificulta la planificacion de produccion.
- Al ser un reempaquetado de metadatos, cualquier mejora o correccion futura depende del proyecto upstream (autonomousvision/unimatch).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreUniMatchl-flow-kitti
- Repositorio LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio upstream UniMatch: https://github.com/autonomousvision/unimatch
- Checkpoint original: https://s3.eu-central-1.amazonaws.com/avg-projects/unimatch/pretrained/gmflow-scale2-regrefine6-kitti15-25b554d7.pth
- Paper: Xu, Zhang, Cai, Rezatofighi, Yu, Tao y Geiger. "Unifying Flow, Stereo and Depth Estimation." IEEE TPAMI 2023.
