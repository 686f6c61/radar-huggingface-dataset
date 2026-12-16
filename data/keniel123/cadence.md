# keniel123/cadence

## Resumen

CADENCE es un sistema de recuperación de malla corporal completa (whole-body human mesh recovery) a partir de vídeo, desarrollado por Peart, Chauhan, Bodala y Vishwakarma en la Universidad de Southampton. Su objetivo es estimar parámetros del modelo corporal SMPL-X de forma temporalmente coherente en secuencias de vídeo, preservando de manera explícita el movimiento expresivo de las manos, un aspecto que los estimadores por fotograma suelen degradar. La relevancia del trabajo radica en esa combinación de coherencia temporal y fidelidad en manos, útil para aplicaciones como el reconocimiento de lengua de signos.

El repositorio de Hugging Face no contiene un modelo de lenguaje, sino los pesos de un pipeline de visión por computador distribuido en tres ficheros: un estimador por fotograma (`cadence_per_frame.pt`, 260 MB), una vía de alta resolución para manos (`hand_pathway.pt`, 74 MB) y un refinador temporal (`temporal_refiner.pt`, 7,5 MB). El backbone visual C-RADIOv4-SO400M de NVIDIA no se redistribuye y se descarga en tiempo de carga mediante `torch.hub`. El tamaño total del repositorio es de 0,3 GB.

La licencia es `cadence-research-only` (uso exclusivamente en investigación no comercial), condicionada por los conjuntos de datos de entrenamiento y por el propio modelo SMPL-X. El código fuente se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador con backbone C-RADIOv4-SO400M, estimador por fotograma SMPL-X, vía dedicada de manos con LoRA y refinador temporal multicadencia |
| Parametros totales | No disponible (los pesos se distribuyen en ficheros de 260 MB, 74 MB y 7,5 MB; no se indica el recuento de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa secuencias de vídeo; no se especifica la longitud máxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; no aplica idioma de texto) |
| Licencia | `cadence-research-only` (solo investigación no comercial); código MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

CADENCE se organiza en tres etapas encadenadas. La primera es un estimador de malla corporal completa SMPL-X por fotograma que combina un backbone visual C-RADIOv4-SO400M con proyecciones y una adaptación de tipo LoRA de rango 32 en la etapa final. La segunda es una vía específica de manos de alta resolución, con su propio LoRA sobre el backbone, orientada a preservar el detalle de los dedos. La tercera es un refinador temporal de 7,5 MB, descrito por los autores como consciente de la cinemática y adaptativo al contenido, que opera a múltiples cadencias temporales para imponer coherencia entre fotogramas.

No se detallan en la información disponible el número de tokens ni la composición completa del conjunto de entrenamiento, aunque la model card menciona explícitamente AGORA, BEDLAM y UBody como parte de los datos utilizados. No se indica si hubo etapas de ajuste fino con refuerzo o preferencias, algo que en cualquier caso no aplica de forma directa a un modelo de estimación de pose. La innovación técnica destacada es la combinación de la vía de manos con el refinador temporal multicadencia para evitar el temblor y la pérdida de expresión manual típicos de los estimadores por fotograma.

## Capacidades

- Recuperación de malla corporal completa (whole-body) en formato SMPL-X a partir de vídeo.
- Estimación de pose por fotograma con un backbone visual C-RADIOv4-SO400M.
- Vía dedicada de manos de alta resolución para preservar el movimiento expresivo de dedos y muñecas.
- Refinamiento temporal multicadencia para garantizar coherencia entre fotogramas consecutivos.
- Procesamiento de secuencias de vídeo mediante el script `demo/run_video.py`.
- Aplicación orientada al reconocimiento de lengua de signos, según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Reconocimiento de lengua de signos: el modelo proporciona mallas SMPL-X temporalmente coherentes con manos expresivas, que sirven como representación intermedia para clasificadores de signos o para anotación asistida de corpus.
- Captura de movimiento sin marcadores: a partir de vídeo monocámara se obtienen parámetros SMPL-X por fotograma, utilizables en animación, videojuegos o análisis biomecánico.
- Rehabilitación y seguimiento clínico: el refinador temporal reduce el ruido fotograma a fotograma, lo que permite medir rangos de movimiento de manos y articulaciones en secuencias de ejercicio.
- Análisis ergonómico en entornos industriales: la coherencia temporal facilita el cálculo de ángulos articulares y la detección de posturas de riesgo en vídeo de planta.
- Interacción persona-máquina: la preservación del gesto manual permite construir interfaces basadas en gestos a partir de vídeo estándar.
- Investigación en animación y avatares: los parámetros SMPL-X estimados pueden transferirse directamente a avatares 3D y a pipelines de reobjetivación.
- Producción de datos sintéticos y aumento de datasets: el modelo puede etiquetar automáticamente vídeo no anotado con mallas corporales para entrenar otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman aproximadamente 341 MB, a lo que hay que añadir el backbone C-RADIOv4-SO400M descargado en tiempo de carga y las activaciones del pipeline.
- GPU recomendadas: no disponible; el uso de un backbone tipo SO400M sugiere GPUs con al menos 8-12 GB de VRAM para procesar vídeo con comodidad.
- Compatibilidad con GPU de consumo: previsiblemente sí en tarjetas de gama media-alta (por ejemplo, RTX 3060 en adelante), aunque no se documenta oficialmente.
- Opciones de despliegue: ejecución mediante PyTorch y el repositorio oficial (`scripts/download_weights.py` y `demo/run_video.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CADENCE | Whole-body HMR en vídeo con SMPL-X | No disponible (pesos de 341 MB) | No disponible | `cadence-research-only` | Pesos en Hugging Face, código en GitHub |
| Modelos HMR por fotograma (por ejemplo, estimadores SMPL-X de un solo frame) | HMR por fotograma | No disponible | No aplica | Variable según modelo | No disponible en la información proporcionada |
| Otros estimadores temporales de malla corporal | HMR en vídeo | No disponible | No disponible | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos cuantitativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: `cadence-research-only`, solo para investigación no comercial. Los pesos se entrenaron con AGORA, BEDLAM y UBody y con el modelo SMPL-X, cuyas licencias restringen el uso comercial.
- El modelo SMPL-X debe descargarse por separado desde `smpl-x.is.tue.mpg.de` y aceptar su licencia.
- El backbone C-RADIOv4-SO400M no se redistribuye; se obtiene de NVIDIA vía `torch.hub` en tiempo de carga, lo que introduce una dependencia externa.
- No hay información sobre sesgos, robustez ante oclusiones, condiciones de iluminación adversas ni dominios no representados en el entrenamiento.
- No se documentan límites de longitud de secuencia ni comportamiento en vídeos muy largos.
- Al ser un modelo de visión, no aplican consideraciones de idioma de texto; la etiqueta de idiomas figura como no disponible.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar el rendimiento frente a alternativas.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopción muy limitada y ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/keniel123/cadence
- Código: https://github.com/keniel123/cadence
- Página del proyecto: https://keniel123.github.io/cadence
- Paper: https://arxiv.org/abs/2611.26783
- Licencia: https://github.com/keniel123/cadence#license
- SMPL-X: https://smpl-x.is.tue.mpg.de
