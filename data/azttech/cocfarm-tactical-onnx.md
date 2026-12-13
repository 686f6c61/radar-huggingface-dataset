# azttech/cocfarm-tactical-onnx

## Resumen

COCFARM Tactical ONNX es un modelo de deteccion de objetos exportado a formato ONNX, especializado en identificar defensas y estructuras del videojuego Clash of Clans en capturas de pantalla. Lo desarrolla el usuario azttech como componente del proyecto COCFARM, una herramienta de analisis tactico orientada a la inferencia local en CPU. El modelo se basa en la arquitectura YOLO11s y se distribuye como pesos ONNX verificados para su uso con onnxruntime, opencv-python y numpy, sin necesidad de un entorno PyTorch en tiempo de ejecucion.

El modelo resuelve un problema muy acotado: la deteccion automatica de 16 clases de estructuras defensivas (cañones, torres, morteros, xbows, infiernos, aguilas, etc.) sobre imagenes de 640x640 pixeles. Su relevancia es practica para desarrolladores que construyen asistentes de planificacion de ataques o herramientas de analisis de bases, ya que permite integrar vision por computador en pipelines ligeros sin dependencias pesadas.

Se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y con informacion tecnica limitada en la model card: no se detallan parametros totales, contexto (no aplica, es vision), ni resultados de benchmarks. La licencia es CC BY 4.0, lo que permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (deteccion de objetos, single-stage) |
| Parametros totales | no disponible (variante "s" de YOLO11; cifra exacta no publicada en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, opset 12; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`coc_defenses.onnx`), con lista de clases y umbrales en `coc_defenses.json` |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s, un detector de objetos de una sola etapa de la familia Ultralytics YOLO11, exportado a ONNX con opset 12 y entrada fija de 640x640 pixeles. El modelo fue exportado desde el checkpoint `roshanasad/coc-defense-detector`, que a su vez se entreno sobre el dataset `keremberke/clash-of-clans-object-detection` bajo licencia CC BY 4.0. La model card no proporciona detalles sobre el numero de tokens de entrenamiento (no aplica), composicion exacta del dataset, numero de imagenes, epocas ni tecnicas de aumento de datos.

La innovacion principal del artefacto no esta en el entrenamiento sino en el empaquetado: se ofrecen pesos ONNX verificados para inferencia 100% local en CPU mediante onnxruntime, eliminando la dependencia del runtime de PyTorch. El repositorio incluye un fichero JSON con la lista de 16 clases y los umbrales por defecto, lo que facilita la integracion directa en aplicaciones de vision. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, ya que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 pixeles, con salida de cajas delimitadoras y clases.
- Reconocimiento de 16 clases de estructuras de Clash of Clans: `ad`, `airsweeper`, `bombtower`, `canon`, `clancastle`, `eagle`, `inferno`, `kingpad`, `mortar`, `queenpad`, `rcpad`, `scattershot`, `th13`, `wardenpad`, `wizztower`, `xbow`.
- Inferencia local en CPU con onnxruntime, sin necesidad de GPU ni de PyTorch.
- Integracion con opencv-python y numpy para preprocesado y postprocesado de imagenes.
- Umbrales de confianza y NMS configurables a traves del fichero JSON incluido.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues.

## Casos de uso

- Planificacion de ataques en Clash of Clans: el modelo detecta las defensas presentes en una captura de la base enemiga y permite a una herramienta calcular rutas de ataque o priorizar objetivos segun el armamento identificado.
- Asistentes de analisis de bases para clanes: integrado en una aplicacion de escritorio o web, el modelo procesa capturas de pantalla y genera un inventario estructurado de defensas para comparar bases entre miembros del clan.
- Automatizacion de scouting en herramientas de terceros: al ejecutarse en CPU con onnxruntime, puede desplegarse en servidores modestos o incluso en el navegador mediante ONNX Runtime Web para analizar imagenes subidas por el usuario.
- Generacion de datasets etiquetados: el detector puede usarse como pre-etiquetador para anotar nuevas capturas de bases y acelerar la creacion de datasets propios de vision.
- Investigacion en vision por computador aplicada a videojuegos: sirve como caso de estudio reproducible de exportacion YOLO11 a ONNX y de inferencia en CPU, util para docencia o pruebas de concepto.
- Modulo de vision en bots o herramientas de asistencia: puede integrarse en pipelines que capturan la pantalla del juego y necesitan localizar estructuras concretas para tomar decisiones automatizadas, siempre respetando los terminos de servicio aplicables.
- Control de calidad de capturas: verificar que una imagen contiene las defensas esperadas antes de procesarla en etapas posteriores del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado, ya que el modelo esta pensado para CPU con onnxruntime. En GPU, una YOLO11s en ONNX requiere tipicamente menos de 2 GB de VRAM, aunque no se documenta cifra oficial.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT); no se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: si, cualquier GPU moderna con al menos 2 GB de VRAM deberia poder ejecutar la variante "s" en ONNX, aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: onnxruntime (CPU o GPU), opencv-python para preprocesado, numpy para postprocesado; tambien es posible usar ONNX Runtime Web para despliegue en navegador.
- Latencia y throughput estimados: no disponibles. Al ser una YOLO11s a 640x640, en CPU moderna se espera un orden de decenas de milisegundos por imagen, pero no se confirma en la documentacion.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| azttech/cocfarm-tactical-onnx | YOLO11s (ONNX) | no disponible | 640x640 | CC BY 4.0 | Hugging Face |
| roshanasad/coc-defense-detector | YOLO (checkpoint origen) | no disponible | no disponible | no disponible | Hugging Face |
| keremberke/clash-of-clans-object-detection (dataset) | no aplica (dataset) | no aplica | no aplica | CC BY 4.0 | Hugging Face |
| Ultralytics YOLO11s (modelo base) | YOLO11s | ~9,4 M (cifra publica de Ultralytics, no confirmada en esta ficha) | 640x640 | AGPL-3.0 / Enterprise | Ultralytics |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre imagenes de Clash of Clans; su rendimiento fuera de ese dominio sera deficiente.
- No se documentan metricas de precision (mAP, precision, recall) ni resultados de validacion, por lo que se desconoce su calidad real.
- La lista de clases es fija (16 estructuras); no detecta tropas, edificios no defensivos ni niveles de mejora.
- La resolucion de entrada esta fijada a 640x640; capturas con relaciones de aspecto muy distintas requeriran redimensionado y podrian degradar la deteccion.
- No hay informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion demografica o de escenarios.
- Riesgo de alucinacion: como todo detector de objetos, puede generar falsos positivos en imagenes con elementos visualmente similares a las defensas.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero el modelo base YOLO11 de Ultralytics esta bajo AGPL-3.0, lo que puede imponer obligaciones adicionales segun el uso; conviene revisar la cadena de licencias.
- El uso de herramientas de asistencia en juegos puede entrar en conflicto con los terminos de servicio del juego; el desarrollador debe evaluar el riesgo legal.
- Repositorio con cero descargas y sin comunidad: no hay garantias de mantenimiento ni soporte.
- La fecha de creacion indicada (2026-12-13) es futura respecto a la fecha habitual de consulta; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/azttech/cocfarm-tactical-onnx
- Checkpoint de origen: https://huggingface.co/roshanasad/coc-defense-detector
- Dataset de entrenamiento: https://huggingface.co/datasets/keremberke/clash-of-clans-object-detection
- Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
