# fattymango/gegen-pitch

## Resumen

Gegen pitch keypoints es un modelo de deteccion de puntos clave (keypoints) de campo de futbol, desarrollado por el usuario fattymango como componente del proyecto Gegen, una herramienta local y gratuita de analisis de partidos para ligas amateur. El modelo localiza esquinas, bordes del area, circulo central y otros puntos de referencia del terreno de juego en cada fotograma, lo que permite proyectar el video sobre una plantilla de campo de 105 x 68 metros sin intervencion manual. Su proposito es resolver la calibracion automatica de camara en grabaciones de seguimiento (follow-cam) de tipo Veo, un escenario donde los modelos entrenados con retransmisiones profesionales fallan con frecuencia.

Tecnicamente es un fine-tuning del modelo HRNet de PnLCalib (variante `SV_kp`, obra de Marc Gutierrez-Perez bajo licencia CC BY 4.0), configurado como `hrnetv2_w48` y con 57 keypoints sobre la plantilla estandar de campo. El ajuste se realizo sobre fotogramas de partidos amateur de Veo, con lineas desgastadas, sombras y cesped deteriorado, complementados con datos sinteticos de pintura desvaida y parches secos.

El modelo se distribuye como un `state_dict` de PyTorch de 265 MB, pensado como reemplazo directo de `SV_kp` dentro del pipeline de PnLCalib. Es relevante para quienes construyen analitica deportiva de bajo coste: demuestra que un modelo de keypoints afinado con datos de dominio amateur puede sustituir a soluciones de retransmision en flujos locales con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W48 (config `hrnetv2_w48.yaml` de PnLCalib) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en precision original de PyTorch) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `state_dict` de PyTorch (`.pth`), 265 MB |

## Arquitectura y entrenamiento

El modelo emplea HRNet, una red convolucional que mantiene representaciones de alta resolucion en paralelo a lo largo de toda la profundidad de la red mediante fusiones repetidas entre ramas. En esta configuracion (`hrnetv2_w48`) predice 57 keypoints definidos sobre la plantilla de campo de 105 x 68 metros, lo que permite estimar la homografia entre la imagen y el plano del terreno. El checkpoint es un reemplazo directo de los pesos `SV_kp` de PnLCalib, por lo que hereda su interfaz de inferencia y su modelo de lineas asociado.

El entrenamiento parte de los pesos originales de PnLCalib y se afina con fotogramas extraidos de partidos amateur grabados con camara de seguimiento Veo. Las etiquetas se generan a partir de ajustes de campo sobre partidos completos (script `gegen/kp_veo.py`) y solo se conservan los fotogramas en los que las lineas pintadas confirman el ajuste, lo que reduce el ruido de etiquetado. A ese conjunto se anaden aumentaciones sinteticas de pintura desvaida, sombras y zonas de cesped seco (script `gegen/kp_train.py`). No se documentan el numero de imagenes, el numero de epochs ni la funcion de perdida empleada.

## Capacidades

- Deteccion de 57 keypoints de campo de futbol sobre la plantilla de 105 x 68 metros (esquinas, bordes del area, circulo central y otros puntos de referencia).
- Calibracion automatica de camara: a partir de los keypoints se puede estimar la homografia imagen-campo y mapear el video sobre el plano del terreno.
- Robustez especifica frente a condiciones de grabacion amateur: pintura desvaida, sombras, cesped desgastado y camaras de seguimiento.
- Integracion directa con PnLCalib como sustituto de `SV_kp`, incluyendo su modelo de lineas de campo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de regresion de coordenadas.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni generacion de texto.

## Casos de uso

- Calibracion automatica de video amateur: el modelo detecta los keypoints del campo en cada fotograma y permite proyectar la grabacion sobre la plantilla 105 x 68 sin que el usuario marque puntos a mano, algo inviable en partidos de liga dominical.
- Analisis tactico local de partidos de liga regional: al obtener la homografia, se pueden calcular posiciones y distancias reales de jugadores sobre el campo, habilitando mapas de calor y metricas de movimiento sin infraestructura de retransmision.
- Generacion de estadisticas de posesion y zonas: con el campo mapeado, el pipeline de Gegen puede asignar cada deteccion de jugador a una zona del terreno y producir estadisticas agregadas por partido.
- Herramientas de entrenamiento para clubes modestos: un entrenador puede grabar con una camara Veo y obtener un mapa del campo para revisar la colocacion del equipo, usando una GPU CUDA local.
- Investigacion en vision deportiva: sirve como baseline afinado en dominio amateur para comparar con modelos entrenados en retransmision y medir la brecha de rendimiento entre ambos regimenes.
- Preprocesado para reidentificacion y seguimiento de jugadores: la homografia por fotograma es un paso previo habitual en pipelines de tracking, ya que permite normalizar las coordenadas de las detecciones antes de aplicar modelos de seguimiento.
- Prototipado de analitica de bajo coste: al ser un `state_dict` de 265 MB que sustituye a `SV_kp`, se puede insertar en instalaciones existentes de PnLCalib sin reescribir el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la model card solo indica que el mapeo automatico de campo requiere una GPU CUDA. Por el tamano del checkpoint (265 MB) y la arquitectura HRNet-W48, la inferencia cabe holgadamente en GPUs de consumo, aunque no se documenta el consumo exacto.
- GPU recomendadas: no se especifican modelos concretos; el requisito documentado es una GPU con soporte CUDA.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint, aunque el requisito exacto de VRAM no esta publicado.
- Opciones de despliegue: inferencia con PyTorch dentro del pipeline de PnLCalib y del proyecto Gegen; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Keypoints | Contexto de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gegen pitch keypoints | HRNet-W48 (PnLCalib) | 57 sobre plantilla 105 x 68 | Amateur (Veo follow-cam) + sinteticos | CC BY 4.0 | Hugging Face |
| PnLCalib `SV_kp` | HRNet (PnLCalib) | 57 sobre plantilla 105 x 68 | Retransmision profesional | CC BY 4.0 | GitHub de PnLCalib |
| Modelos de calibracion de retransmision (genericos) | no disponible | no disponible | Retransmision profesional | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que la informacion proporcionada no incluye otros modelos de keypoints de campo con datos verificables. La diferencia principal frente a `SV_kp` es el dominio de entrenamiento: Gegen anade fotogramas amateur con pintura desvaida y sombras, mientras que `SV_kp` se entreno con retransmisiones.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta afinado para grabaciones amateur de tipo Veo follow-cam; su comportamiento en retransmision profesional, camaras fijas u otras perspectivas no esta documentado.
- Dependencia de lineas visibles: las etiquetas de entrenamiento se filtraron exigiendo que las lineas pintadas confirmaran el ajuste, por lo que en campos sin lineas claras o con pintura practicamente invisible el rendimiento puede degradarse.
- Requiere GPU CUDA para el mapeo automatico de campo segun la model card; no se documenta un modo CPU.
- Sin datos de evaluacion publicados: no hay metricas de error de keypoints ni de precision de homografia, lo que impide cuantificar su ventaja frente a `SV_kp`.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones, agentes ni tool calling, y no debe evaluarse con benchmarks de NLP.
- Sesgos: no documentados; al entrenarse con un unico tipo de camara y ligas amateur, puede estar sesgado hacia esas condiciones de iluminacion, cesped y encuadre.
- Riesgo de fallo silencioso: una calibracion incorrecta puede producir proyecciones erroneas sin aviso, por lo que en produccion conviene validar la homografia con el modelo de lineas de PnLCalib.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es obligatorio citar al autor del fine-tuning y a Marc Gutierrez-Perez por los pesos base de PnLCalib.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca validacion externa de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fattymango/gegen-pitch
- Repositorio del proyecto Gegen: https://github.com/fattymango/gegen
- Repositorio de PnLCalib: https://github.com/mguti97/PnLCalib
- Paper de PnLCalib: https://arxiv.org/abs/2404.08401
