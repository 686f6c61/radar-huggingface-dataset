# Kentucky-ai/opentakeoff-door-detector

## Resumen

OpenTakeoff door detector es un modelo de deteccion de objetos especializado en localizar puertas sobre planos arquitectonicos (floor plans). Lo desarrolla Kentucky AI como parte de OpenTakeoff, una aplicacion open source de mediciones y takeoff para construccion. El modelo resuelve un problema muy concreto del sector AEC: la lectura automatica de puertas en planos, una tarea que tradicionalmente se hace a mano y que consume horas de trabajo de estimacion.

Tecnicamente es un RF-DETR Medium (variante de DETR desarrollada por Roboflow) afinado para deteccion sobre imagenes de planos renderizadas en escala de grises a 20 pixeles por pie. Cuenta con 33.779.494 parametros y se distribuye tanto en safetensors como en ONNX (fp32 de 122 MB e int8 de 34 MB). No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones, sino que emite cajas delimitadoras con clase y puntuacion de confianza.

Su relevancia actual radica en que combina dos estrategias complementarias: un lector de arcos de puerta basado en el linework vectorial del PDF y este modelo visual que cubre lo que el linework no puede leer (paginas escaneadas, huecos encajados, algunas puertas correderas y seccionales). Segun la model card, esa fusion eleva la deteccion del 71% al 87% en un conjunto de 24 laminas dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer de deteccion de objetos, familia DETR) |
| Parametros totales | 33.779.494 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada por tiles de 640 px reescalados a 768 x 768) |
| Tipos de cuantizacion | fp32 (ONNX, 122 MB) e int8 (ONNX, 34 MB, solo CPU) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, ONNX, PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo se basa en RF-DETR Medium, una arquitectura de deteccion de objetos de la familia DETR que combina un backbone convolucional con un decoder transformer para predecir conjuntos de cajas y clases sin necesidad de anchors ni de supresion no maxima agresiva. La entrada es una pagina de plano renderizada en escala de grises a 20 pixeles por pie, recortada en tiles de 640 px con stride 480 y reescalada a 768 x 768; la escala debe ser correcta para que el modelo funcione.

El entrenamiento se realizo sobre aproximadamente 27.000 tiles extraidos de laminas reales de proyectos comerciales, civiles y multifamiliares. Las etiquetas de puertas fueron validadas por un estimador o tomadas directamente de las capas CAD del arquitecto. Las laminas originales no se distribuyen. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). Las clases entrenadas son: swing, sliding, pocket, bifold, overhead, elevator, opening (cased) y swing doorway strip.

## Capacidades

- Deteccion de puertas de batiente (swing) sobre imagenes de planos arquitectonicos.
- Deteccion parcial de puertas correderas (sliding), plegables (bifold) y seccionales (overhead), aunque con menor recall.
- Deteccion de huecos encajados (cased openings) que el linework vectorial no identifica.
- Deteccion de puertas de ascensor (clase elevator, aunque no se evalua en los tests).
- Deteccion de puertas en paginas escaneadas, donde el lector vectorial no encuentra nada.
- Salida en formato JSON por caja: coordenadas en puntos PDF, puntuacion de confianza y clase.
- Ejecucion en CPU mediante el modelo ONNX int8 y en GPU mediante fp32.
- Integracion como segunda etapa detras de un lector de linework (fusion de resultados).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Estimacion de cantidades en takeoff: el modelo alimenta la aplicacion OpenTakeoff para contar puertas automaticamente en un proyecto, reduciendo el trabajo manual de medicion por divisiones CSI.
- Digitalizacion de planos escaneados: en laminas sin capa vectorial, el modelo recupera puertas que el lector de linework no puede leer (en el conjunto de prueba, 139 de 165 puertas en una pagina escaneada).
- Preprocesado en pipelines de presupuestacion: se ejecuta sobre el PDF completo con `detect_onnx.py` y genera un JSON por pagina que alimenta el sistema de costes.
- Control de calidad de planos: comparar las puertas detectadas por el modelo con las del linework permite identificar discrepancias o puertas omitidas en el dibujo.
- Procesamiento por lotes en servidor: al ser un modelo pequeno (34 MB en int8), puede ejecutarse en CPU en pipelines de ingesta de planos sin GPU dedicada.
- Investigacion en vision aplicada a AEC: sirve como punto de partida para fine-tuning en otras clases de elementos (ventanas, sanitarios, mobiliario) sobre planos.
- Asistencia en revision de planos de demolicion y reforma: el conjunto de prueba incluye laminas de demolicion con hatch denso, donde el modelo mantiene deteccion util.

## Benchmarks y rendimiento

Resultados publicados en la model card (cada conjunto leido una sola vez, con ajustes fijados de antemano):

| Conjunto de prueba | Puertas encontradas | Falsos positivos | Precision |
|---|---|---|---|
| 24 laminas dificiles, 1.501 puertas etiquetadas a mano | 87% (1.308) | 145 | 90% |
| Mismas laminas, solo lector, sin modelo | 71% (1.065) | 90 | 92% |
| 10 laminas de licitacion publicas, 753 puertas (evaluacion por IA) | 81% (611) | 48 | 93% |

Con la regla estricta (la linea jamba a jamba debe estar tambien en la posicion correcta), el conjunto dificil alcanza el 81% frente al 60% del lector solo. El conjunto de 10 laminas fue evaluado por dos revisores IA, no por un estimador humano. Las puertas de ascensor no se puntuan.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 33,8 M de parametros; en fp32 ocupa unos 135 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer (4 GB o mas).
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU con la variante int8 de 34 MB.
- Opciones de despliegue: ONNX Runtime (recomendado, con `detect_onnx.py`), PyTorch con los pesos .pth o safetensors. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenTakeoff door detector (RF-DETR Medium) | 33,8 M | tiles 640 px a 768 x 768 | Deteccion de puertas en planos | AGPL-3.0 | Hugging Face |
| RF-DETR Medium base (Roboflow) | no disponible | entrada similar | Deteccion generica de objetos | no disponible en esta ficha | Roboflow / Hugging Face |
| YOLOv8 / YOLO11 (Ultralytics) | variable (nano a xlarge) | 640 px tipico | Deteccion generica | AGPL-3.0 (Ultralytics) | Hugging Face / GitHub |

No se dispone de datos de benchmarks de los modelos alternativos sobre este dominio concreto (planos arquitectonicos), por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Una lamina a escala 1 pulgada = 50 pies no produce ninguna deteccion; queda fuera de la tabla de resultados.
- Las puertas correderas, de bolsillo y seccionales se pierden con frecuencia.
- Falsos positivos habituales: puertas de aseos publicos (toilet stalls), puertas de ducha y cancelas.
- Usado en solitario, el modelo reporta muchas puertas por duplicado; debe ejecutarse detras del lector de linework y fusionar resultados.
- La escala de la pagina debe ser exacta (20 pixeles por pie); una escala incorrecta degrada la deteccion.
- El conjunto de 10 laminas frescas fue evaluado por IA, no por un estimador humano, por lo que la precision reportada puede no reflejar el criterio profesional.
- Riesgo de alucinacion: como todo detector, puede generar cajas sobre elementos que no son puertas (falsos positivos), lo que afecta directamente al conteo en presupuestos.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el codigo fuente derivado; conviene revisar implicaciones antes de integrarlo en productos propietarios.
- No procesa texto ni idiomas; no es apto para tareas de lenguaje.
- Las laminas de entrenamiento no se distribuyen, lo que limita la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kentucky-ai/opentakeoff-door-detector
- Repositorio OpenTakeoff: https://github.com/Kentucky-ai/opentakeoff
- Aplicacion OpenTakeoff: https://opentakeoff.kentucky-ai.com
- Detalles de evaluacion y fusion (DETAILS.md): referenciado en la model card, dentro del repositorio del modelo
- RF-DETR (Roboflow): no disponible en la informacion proporcionada
