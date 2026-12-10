# Masaruno/tabletennis-table-detector

## Resumen

Tabletennis-table-detector es un modelo de deteccion de puntos clave (keypoint detection) especializado en localizar las cuatro esquinas de una mesa de tenis de mesa en fotogramas de retransmisiones deportivas. Lo desarrolla el usuario Masaruno como componente del proyecto PingPongTracker, una herramienta de grabacion y analisis de partidos. El modelo no es un LLM ni un modelo generativo: es una red convolucional de tipo SimpleBaseline que produce mapas de calor (heatmaps) para las cuatro esquinas (lejana-izquierda, lejana-derecha, cercana-derecha, cercana-izquierda), junto con una puntuacion de presencia de mesa y visibilidad por esquina.

Resuelve un problema muy concreto de vision por computador aplicada al deporte: determinar la geometria de la mesa en la camara principal de retransmision para permitir tareas posteriores de calibracion, seguimiento de la pelota y analisis tactico. La version 4 incorpora negativos de camaras laterales y repeticiones para evitar falsos positivos cuando la emision cambia de plano.

El modelo es pequeno (repo de 0.2 GB), se distribuye en formato Core ML (fp16) para macOS/iOS y como checkpoint PyTorch, y tiene licencia MIT. Su relevancia es practica y acotada: es una pieza de infraestructura para pipelines de analisis de tenis de mesa, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo SimpleBaseline con backbone ResNet18 y 3 capas deconvolucionales, salida de heatmaps |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 en el paquete Core ML; checkpoint PyTorch en precision original |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage) y PyTorch (.pt) |

Especificaciones adicionales: entrada de 512x288 RGB (equivalente a 1280x720 escalado por 0.4), stride de heatmap 4, salida de heatmaps de 4x72x128, mas presencia y visibilidad.

## Arquitectura y entrenamiento

La arquitectura sigue el esquema SimpleBaseline para estimacion de pose: un backbone ResNet18 que extrae caracteristicas y tres capas deconvolucionales que elevan la resolucion hasta producir mapas de calor con stride 4. La cabeza genera cuatro heatmaps (uno por esquina), una salida de presencia de mesa y una salida de visibilidad por esquina. La entrada es de 512x288 píxeles, lo que corresponde a fotogramas de 1280x720 reducidos a 0.4.

El entrenamiento se realizo en dos fases documentadas. La version 3 (noviembre de 2026) se entreno con objetivos amodales para esquinas ocluidas y oclusion sintetica, sobre 385 fotogramas etiquetados de 9 recintos y retransmisiones. La version 4 (noviembre de 2026) afino la v3 con 125 negativos de camaras laterales y repeticiones (presencia = 0), de modo que los planos que no son de camara principal ya no se clasifican como mesa; el total asciende a 510 fotogramas. En validacion, el error mediano en esquinas visibles es de 2.0 px y en esquinas ocluidas de 2.8 px sobre 1280x720; los negativos de camara lateral juzgados como "mesa presente" bajan de 32/32 en v3 a 2/32 en v4.

## Capacidades

- Deteccion de las cuatro esquinas de la mesa de tenis de mesa en fotogramas de camara principal de retransmision.
- Estimacion de presencia de mesa (score de mesa presente / ausente).
- Estimacion de visibilidad por esquina, util para esquinas ocluidas.
- Manejo de oclusiones gracias a objetivos amodales y oclusion sintetica en entrenamiento.
- Rechazo de planos que no son de camara principal (camaras laterales, repeticiones) tras el afinamiento de la v4.
- Inferencia en macOS/iOS mediante Core ML y en otras plataformas mediante el checkpoint PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues; es exclusivamente vision.

## Casos de uso

- Calibracion de camara en retransmisiones: las cuatro esquinas permiten estimar la homografia de la mesa y proyectar coordenadas de pista, paso previo al seguimiento de la pelota.
- Herramienta de grabacion de partidos (recorder_qt de PingPongTracker): el detector decide si el fotograma actual es de camara principal y contiene mesa antes de iniciar o mantener la grabacion.
- Filtrado de planos en pipelines de video: descartar automaticamente repeticiones y camaras laterales para quedarse solo con la vista principal, gracias al score de presencia afinado en la v4.
- Analisis tactico y estadisticas: una vez localizada la mesa, se pueden mapear posiciones de jugadores y golpeos a coordenadas normalizadas de la mesa.
- Anotacion semiautomatica de datasets: predecir esquinas para acelerar el etiquetado manual de nuevos fotogramas, con correccion posterior.
- Aplicaciones moviles en iOS/macOS: el paquete Core ML en fp16 permite inferencia en dispositivo para herramientas de entrenamiento o visualizacion en directo.
- Investigacion en vision deportiva: servir como baseline reproducible (SimpleBaseline + ResNet18) para tareas de keypoint detection en deportes de raqueta.

## Benchmarks y rendimiento

Los unicos datos de validacion publicados en la model card son errores de localizacion y tasas de falsos positivos, no benchmarks estandar.

| Metrica | v4 | v3 |
|---|---|---|
| Error mediano esquinas visibles (1280x720) | 2.0 px | no disponible |
| Error mediano esquinas ocluidas (1280x720) | 2.8 px | no disponible |
| Negativos de camara lateral juzgados "mesa presente" | 2/32 | 32/32 |

No se han publicado resultados de benchmarks estandar (MPII, COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0.2 GB) y un backbone ResNet18, la inferencia cabe holgadamente en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia con baja latencia.
- Cabe en GPU consumer: si, practicamente en todas; el paquete Core ML esta pensado para ejecucion en dispositivo Apple (Neural Engine / GPU).
- Opciones de despliegue: Core ML en macOS/iOS; PyTorch en el resto de plataformas; el pipeline completo (decodificacion, tracking) esta en la carpeta TableDetection del repositorio PingPongTracker.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual, el modelo se situa en la familia de detectores de keypoints tipo SimpleBaseline con backbone ResNet, pero no se aportan datos de otros modelos concretos para comparar parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tabletennis-table-detector | no disponible | no aplica | error mediano 2.0 px (visibles) | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo muy especializado: solo detecta mesas de tenis de mesa en camara principal de retransmision; no es util fuera de ese dominio.
- Entrenado con un conjunto pequeno (510 fotogramas de 9 recintos); puede generalizar mal a nuevas retransmisiones, iluminaciones o angulos no representados.
- Aun quedan falsos positivos en negativos de camara lateral (2/32 en v4), por lo que el score de presencia no es perfecto.
- El error en esquinas ocluidas (2.8 px mediano) es mayor que en visibles y puede degradarse con oclusiones severas no vistas en entrenamiento.
- No hay datos publicados sobre sesgos demograficos o de otro tipo, ni sobre comportamiento en condiciones de baja resolucion.
- Licencia MIT: permite uso comercial, pero conviene revisar las dependencias del pipeline PingPongTracker y los terminos de las retransmisiones utilizadas para entrenar.
- Para produccion, validar el modelo en el dominio concreto de despliegue antes de confiar en la presencia de mesa y en la precision de esquinas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Masaruno/tabletennis-table-detector
- Repositorio PingPongTracker (carpeta TableDetection): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Demo: no disponible
