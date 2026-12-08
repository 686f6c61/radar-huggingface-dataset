# edwinsst/BeachVolley-3D-Weights

## Resumen

BeachVolley-3D v3 Multi-Lens es un conjunto de pesos publicado por el desarrollador independiente edwinsst orientado a la estimacion de profundidad monocula metrica y a la localizacion 3D de jugadores en partidos de voley playa. El paquete combina un modelo de profundidad basado en Depth-Anything-V2-Metric-Outdoor-Small afinado para dos lentes de smartphone (1x con distancia focal aproximada de 1637 px y 0.5x ultra gran angular con fx aproximada de 934 px) junto con una red de fusion residual denominada Player3DFusionNet v3 que convierte las salidas de profundidad y las cajas 2D en coordenadas 3D sobre el plano del campo.

El problema que aborda es la localizacion tridimensional de deportistas sin necesidad de LiDAR en el momento de la inferencia. Tradicionalmente, la reconstruccion metrica en deportes requiere calibracion de camara y sensores de profundidad; este modelo aprende una supervision LiDAR (Clean-GT-v2) durante el entrenamiento y luego generaliza a imagenes monoculares de movil. La propuesta es relevante para analitica deportiva de bajo coste, ya que permite procesar grabaciones de movil convencionales y obtener posiciones metricas de jugadores con errores medios del orden de decimetros en varios escenarios.

El repositorio ocupa aproximadamente 0.1 GB e incluye varios checkpoints: el ViT de profundidad afinado, dos cabezas de fusion calibradas sobre el modelo afinado o sobre salidas zero-shot, y dos cabezas multivista de referencia para 1x. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors (para el modelo de profundidad) y en formato PyTorch .pt (para las cabezas de fusion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT encoder-decoder para estimacion de profundidad (Depth-Anything-V2-Metric-Outdoor-Small) + MLP residual de 10 caracteristicas (Player3DFusionNet v3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo de profundidad) y .pt de PyTorch (cabezas de fusion) |

## Arquitectura y entrenamiento

El componente principal es un Depth-Anything-V2-Metric-Outdoor-Small, un transformer de vision con encoder tipo ViT y decoder de profundidad que produce mapas de profundidad metrica absoluta. Sobre esta base, el autor ha realizado un fine-tuning conjunto multi-lente normalizando por distancia focal, de modo que el mismo modelo procesa imagenes de 1x y de 0.5x sin recalibracion explicita. La supervision proviene de LiDAR etiquetado como Clean-GT-v2, y el historial de entrenamiento se incluye en el repositorio en el fichero `finetune_history.json`.

La segunda pieza es Player3DFusionNet v3, una red MLP residual que toma 10 caracteristicas derivadas de las salidas de profundidad (estadisticos como IQM e IQR), de las cajas 2D normalizadas, de la profundidad del rayo al suelo en el tobillo y de la profundidad del rayo al suelo en la base de la caja delimitadora (`bbox_geom_z_cam_m`). Existen variantes calibradas sobre el modelo afinado (FT+BBox) y sobre las salidas zero-shot del modelo base (Raw+BBox), lo que permite elegir entre maxima precision o mayor generalizacion a dominios no vistos. No se documenta el uso de RLHF ni de DPO, ya que la tarea es de regresion geometrica supervisada.

## Capacidades

- Estimacion de profundidad monocula metrica en metros absolutos para escenas deportivas al aire libre.
- Localizacion 3D de jugadores sobre el plano del campo a partir de una unica imagen y una caja 2D.
- Soporte nativo de dos lentes de smartphone: 1x (fx aproximada de 1637 px) y 0.5x ultra gran angular (fx aproximada de 934 px).
- Funcionamiento sin LiDAR en inferencia: la supervision LiDAR solo se emplea en entrenamiento.
- Generalizacion cross-lens: la cabeza de fusion entrenada en 1x puede aplicarse a 0.5x con degradacion controlada.
- No incluye generacion de texto, razonamiento linguistico, tool calling, agentes ni capacidades multilingues.
- No incluye vision multimodal generativa ni audio.

## Casos de uso

- Analitica de voley playa con movil: procesar grabaciones de partidos amateur capturadas con un smartphone y obtener posiciones metricas de los jugadores en cada fotograma, habilitando estadisticas de desplazamiento y cobertura de pista sin equipamiento profesional.
- Arbitraje asistido y revision de jugadas: calcular la posicion 3D de cada jugador respecto a la red y a las lineas para verificar contactos y faltas de posicion con errores medios por debajo de medio metro en escenarios laterales.
- Retransmision aumentada de bajo coste: superponer graficos de posicion y trayectorias sobre el video original a partir de las coordenadas 3D estimadas, util para producciones modestas con camara unica.
- Seguimiento de carga fisica y rendimiento: derivar distancias recorridas y velocidades aproximadas por jugador a partir de la secuencia de posiciones 3D, apoyando la planificacion de entrenamientos.
- Investigacion en vision deportiva: usar los checkpoints como baseline reproducible para estudiar generalizacion cross-lens y fusion de pistas geometricas en localizacion 3D monocula.
- Docencia y formacion tactica: generar visualizaciones 3D de la disposicion en pista para explicar sistemas de juego y posicionamiento defensivo.
- Prototipos de analitica en tiempo casi real: integrar el modelo en un pipeline de deteccion 2D mas fusion para emitir posiciones en streaming, dado el bajo coste computacional del ViT Small y del MLP de fusion.

## Benchmarks y rendimiento

Resultados publicados por el autor en las particiones de test Clean-GT-v2 LiDAR. Se muestra el error absoluto medio (MAE) de profundidad y de localizacion 3D en metros.

| Metodo | test_behind_unseen (1x, N=775) Prof. / 3D MAE | test_side_unseen (1x, N=1361) Prof. / 3D MAE | test_wide_unseen (0.5x, N=1303) Prof. / 3D MAE | Saltos altos >= 0.40 m (N=36) 3D / abs(dZ) MAE |
|---|---|---|---|---|
| Zero-Shot DAV2-Small Raw | 6.283 m / 6.369 m | 8.325 m / 8.661 m | 22.638 m / 24.094 m | 17.473 m / 1.303 m |
| Homografia 2D BBox open source (Z=0) | 0.452 m / 1.145 m | 0.391 m / 1.162 m | 0.516 m / 1.221 m | 3.794 m / 1.460 m |
| Cross-Lens (FusionNet 1x sobre 0.5x) | — | — | 4.232 m / 4.528 m | 3.140 m / 0.527 m |
| DAV2-Small v3 Multi-Lens FT | 1.086 m / 1.116 m | 0.291 m / 0.378 m | 0.537 m / 0.602 m | 2.130 m / 0.421 m |
| Player3DFusionNet v3 (Raw+BBox) | 0.485 m / 0.525 m | 0.273 m / 0.366 m | 0.473 m / 0.540 m | 3.157 m / 0.544 m |
| Player3DFusionNet v3 (FT+BBox) | 0.769 m / 0.813 m | 0.243 m / 0.338 m | 0.426 m / 0.490 m | 1.725 m / 0.438 m |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del ViT Small (repo de 0.1 GB) se espera un consumo moderado, apto para GPUs de gama media, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible; por tamano del modelo, una GPU consumer moderna deberia ser suficiente, pero el autor no especifica modelos concretos.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (AutoImageProcessor y AutoModelForDepthEstimation) para el modelo de profundidad; las cabezas de fusion se cargan como checkpoints .pt de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BeachVolley-3D v3 Multi-Lens | no disponible | Imagen monocula 1x / 0.5x | MAE 3D entre 0.338 m y 0.813 m en los splits publicados | Apache 2.0 | Hugging Face |
| Depth-Anything-V2-Metric-Outdoor-Small (base) | no disponible | Imagen monocula | Zero-shot en este dominio: MAE 3D de 6.369 m a 24.094 m | Apache 2.0 (segun modelo base) | Hugging Face |
| Homografia 2D BBox open source (Z=0) | no aplica | Caja 2D + plano del suelo | MAE 3D de 1.145 m a 1.221 m, con fallos grandes en saltos altos | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado en voley playa al aire libre; su rendimiento fuera de ese dominio no esta documentado.
- Los resultados se han medido sobre particiones Clean-GT-v2 LiDAR; el comportamiento con camaras, iluminacion o superficies distintas puede degradarse.
- El escenario de saltos altos (>= 0.40 m) sigue mostrando errores notables (MAE 3D de 1.725 m en la mejor variante), por lo que la localizacion vertical es menos fiable que la horizontal.
- La variante Raw+BBox generaliza mejor en algunos splits pero es menos precisa que FT+BBox en escenarios laterales y en 0.5x.
- No se documentan sesgos demograficos ni de genero, pero al ser un modelo de vision aplicado a personas podria heredar sesgos del dataset de entrenamiento, no disponible publicamente.
- Riesgo de alucinacion geometrica: en oclusiones o cajas 2D erroneas la fusion puede producir coordenadas 3D fisicamente imposibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar en el dominio propio antes de produccion.
- No dispone de capacidades linguisticas, de tool calling ni de agentes; no debe presentarse como un modelo de lenguaje.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/edwinsst/BeachVolley-3D-Weights
- Demo Gradio: https://huggingface.co/spaces/edwinsst/BeachVolley-3D-Analytics
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Metric-Outdoor-Small-hf
