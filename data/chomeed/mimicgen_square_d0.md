# chomeed/mimicgen_square_d0

## Resumen

DVD: Square-D0 (MimicGen) es un paquete de artefactos para la tarea Square-D0 del banco MimicGen, publicado por el autor chomeed como material reproducible del articulo *Online Robot Policy Refinement via Dynamics-Value Decomposition* (DVD), aceptado en ICLR 2027. El metodo parte de una politica de imitacion congelada basada en flux-matching (un DiT multitarea) que propone bloques de 8 acciones y la refina mediante aprendizaje por refuerzo online. En lugar de una funcion Q, DVD puntua cada bloque de acciones prediciendo el siguiente estado latente con un modelo de dinamica y evaluandolo con un modelo de valor.

El repositorio no contiene un modelo de lenguaje, sino un ecosistema completo de entrenamiento y evaluacion robotico: 1.000 demostraciones en formato LeRobot v3.0, la politica base, 200 rollouts (100 exitosos y 100 fallidos), el modelo de dinamica sobre caracteristicas congeladas de DINOv2-S/14 de dos camaras, un ensemble de tres redes de valor y un modelo RoboMeter-4B ajustado con LoRA para etiquetar progreso de tarea. Su relevancia reside en que permite reproducir los checkpoints refinados de DICE-RL+DVD y DSRL+DVD sin reentrenar desde cero, aunque el peso total del repositorio es de 15,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de imitacion flow-matching con DiT multitarea; modelo de dinamica Transformer sobre caracteristicas DINOv2-S/14; ensemble de 3 redes de valor con lectura por atencion |
| Parametros totales | no disponible (el repositorio empaqueta varios modelos; RoboMeter-4B es de 4B parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como contexto textual; horizonte de prediccion de 8 pasos (ablaciones con bloques de 16 y 24 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch `.pt`, `.zip`, LeRobot dataset v3.0, LoRA adapter |

## Arquitectura y entrenamiento

DVD separa el aprendizzato de control en dos componentes aprendidos: un modelo de dinamica que, dado un bloque de acciones, predice las caracteristicas visuales de DINOv2-S/14 de dos camaras de 224x224 y la propiocepcion 8 pasos hacia delante, y un modelo de valor que evalua el estado latente predicho. El modelo de valor es un ensemble de tres redes con una lectura de atencion de 4 queries por camara, inicializado con etiquetas de progreso de RoboMeter-4B ajustado con LoRA durante 1.000 pasos (variante `failure_cut`, que recorta los rollouts fallidos en el punto de no retorno). La politica base se entreno por imitacion sobre las 1.000 demostraciones (153.477 frames a 20 Hz) durante 40.000 pasos, y propone bloques de 8 acciones.

El refinamiento online emplea dos algoritmos de RL comparados en el articulo, DICE-RL y DSRL, ambos acoplados al evaluador DVD. Los checkpoints publicados corresponden a 600.000 pasos de entorno en las semillas 43 y 44, y a 1.000.000 pasos en la semilla 45. El modelo de dinamica usado por los resultados principales es `wm_dinov2s14_ph_conv_150k_cont150k`, tras entrenamiento continuado; existe una version previa (`wm_dinov2s14_ph_conv_150k`) que ningun experimento del articulo carga. Las ablaciones retraen el predictor para bloques de 16 y 24 acciones.

## Capacidades

- Generacion de bloques de acciones robóticas de 8 pasos mediante politica flow-matching.
- Prediccion de estados latentes futuros (caracteristicas visuales y propiocepcion) con un modelo de dinamica Transformer.
- Evaluacion de progreso de tarea con un modelo de valor en ensemble.
- Etiquetado automatico de progreso sobre frames de rollout con RoboMeter-4B (LoRA).
- Refinamiento online de politicas congeladas mediante DICE-RL y DSRL.
- Soporte de multiples camaras (dos vistas de 224x224) y control a 20 Hz.
- Ablaciones disponibles para bloques de accion de 16 y 24 pasos.
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, tool calling ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados del articulo DVD: cargando `refined_policies/dicerl_dvd/seed43/` y `dsrl_dvd/seed43/` se obtienen exactamente los checkpoints de 600k pasos que publica el articulo, sin reentrenar.
- Investigacion en RL offline-online para robotica: el par modelo de dinamica mas modelo de valor permite probar nuevos algoritmos de refinamiento sobre una politica base congelada.
- Ablaciones de horizonte de accion: las variantes `k16` y `k24` de `dynamics/ablations/` permiten evaluar el efecto de bloques largos en la prediccion latente.
- Aprendizaje por imitacion desde demostraciones: `demos/` (1.000 episodios, 153.477 frames) sirve como dataset de partida para entrenar politicas flow-matching nuevas en Square-D0.
- Etiquetado de progreso en tareas de manipulacion: `robometer/` permite anotar progreso por frame en rollouts propios con una adaptacion LoRA sobre RoboMeter-4B.
- Analisis de fallos: `rollouts/failure/` contiene 100 episodios fallidos de la politica base, utiles para estudiar modos de fallo y el criterio de recorte `failure_cut`.
- Comparacion con baselines Direct-Q: el evaluador `q` permite contrastar el enfoque DVD frente a una funcion Q convencional usando la misma politica base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card detalla configuraciones de entrenamiento, semillas y mapeos entre metodos y ficheros, pero no incluye tasas de exito, tiempos de entrenamiento ni metricas numericas de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El peso de los ficheros orienta el consumo: politica base 1,00 GB, modelo de dinamica 0,36 GB, modelos de valor 0,03 GB, RoboMeter 9,44 GB y politicas refinadas 3,60 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; la carga del modelo RoboMeter-4B en precision estandar (9,44 GB con adaptador y modelo fusionado) apunta a GPUs con al menos 16-24 GB de VRAM, pero el repositorio no lo especifica.
- Opciones de despliegue: scripts propios del repositorio `github.com/chomeed/dvd` (`scripts/fetch_assets.sh`); no se mencionan vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. El entorno opera a 20 Hz y los bloques de accion son de 8 pasos, pero no se aportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DVD: Square-D0 (MimicGen) | Politica flow-matching + dinamica + valor para Square-D0 | 15,4 GB | Bloques de 8 pasos (ablaciones 16 y 24) | no disponible | Público en Hugging Face |
| Direct-Q (baseline incluido) | Politica base con funcion Q | Incluido en el repo | Bloques de 8 pasos | no disponible | En `refined_policies/` |
| Otras tareas DVD | Mismo pipeline sobre otras tareas MimicGen | no disponible | no disponible | no disponible | Coleccion DVD en Hugging Face |

La comparativa se limita a los propios artefactos del articulo: no se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional general: su uso esta restringido a control robotico en la tarea Square-D0 de MimicGen.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Los idiomas y la cuantizacion no estan documentados.
- El modelo RoboMeter-4B ocupa 9,44 GB porque incluye tanto el adaptador LoRA como el modelo fusionado; esto duplica datos y aumenta los requisitos de disco.
- El repositorio no incluye los buffers de replay ni los checkpoints intermedios, de modo que no se puede reanudar el entrenamiento en puntos intermedios.
- Tampoco se incluyen los encoders congelados DINOv2-S/14 y CLIP ViT-B/16 ni el modelo base RoboMeter-4B, que deben descargarse de sus publicaciones originales.
- El modelo `wm_dinov2s14_ph_conv_150k` no se carga en ningun experimento del articulo; usarlo por error no reproduce los resultados principales.
- Las semillas 43 y 44 corresponden a 600k pasos y la semilla 45 solo conserva el checkpoint de 1M pasos, por lo que las comparaciones entre semillas no son homogeneas.
- Los ficheros de DSRL son un `.zip` y un `_svg.pt` que deben cargarse juntos; separarlos invalida la politica.
- No se han publicado benchmarks, tasas de exito ni datos de latencia en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/mimicgen_square_d0
- Codigo: https://github.com/chomeed/dvd
- Coleccion DVD con las demas tareas: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
