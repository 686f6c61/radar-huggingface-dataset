# azttech/cocfarm-tactical-onnx

## Resumen

COCFARM Tactical ONNX (versión 3.0.0) es un detector de objetos basado en YOLOv11s, exportado a formato ONNX y optimizado para inferencia en CPU, desarrollado por el usuario azttech. Su propósito es identificar 22 clases de edificios y elementos defensivos de Clash of Clans (ayuntamiento, torres inferno, lanzacohetes, muros de almacenamiento, etc.) en capturas de la aldea, y proporcionar metadatos de política táctica para el escaneo de bases y la selección de hechizos con bloqueo de oleadas en tiempo real.

El modelo se distribuye como un paquete de dos ficheros: `coc_defenses.onnx` (pesos del detector) y `coc_defenses.json` (metadatos de política dinámica con umbrales por clase, IoU cruzado entre clases, pesos de rol y posiciones de hechizos). El repositorio ocupa aproximadamente 0,1 GB y se ejecuta mediante ONNX Runtime sin necesidad de GPU, con una latencia mediana de 78,2 ms por imagen a 640x640.

Su relevancia radica en que combina un detector YOLOv11s afinado con aumentos específicos del dominio (ambientes invernales, nocturnos y tintes de aura de hechizo) con una capa de metadatos tácticos que permite a un agente automatizado priorizar objetivos y coordinar el uso de hechizos, todo bajo licencia CC BY 4.0 y con despliegue puramente local en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11s (detector de objetos de una etapa), exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`coc_defenses.onnx`) + metadatos JSON (`coc_defenses.json`) |
| Resolucion de entrada | 640x640 |
| Numero de clases | 22 |
| Libreria de inferencia | onnxruntime |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLOv11s de detección de objetos de una etapa, entrenado para localizar y clasificar 22 clases del dominio Clash of Clans: `ad`, `airsweeper`, `eagle`, `inferno`, `scattershot`, `monolith`, `firespitter`, `spell_tower`, `xbow`, `wizztower`, `clancastle`, `townhall`, `bombtower`, `mortar`, `cannon`, `archertower`, `heropad`, `gold_storage`, `elixir_storage`, `dark_storage`, `collector` y `giga_bomb`. La inferencia se realiza sobre imágenes de 640x640 y el postprocesado aplica NMS con un IoU cruzado entre clases de 0,48 y umbrales de confianza calibrados por clase (`class_conf`).

El entrenamiento se realizó sobre la unión de cuatro conjuntos de datos con licencia CC BY 4.0 (`Pranjal-ClashOfClan-yolo11`, `keremberke/clash-of-clans-object-detection`, `5wybysbth/ClashOfClans-HomeVillage-Detection` y `roshanasad/coc-defense-detector`), con 990 imágenes de entrenamiento y 50 de validación pura. Se aplicaron aumentos específicos del dominio: ambientación invernal y nocturna, tintes de aura de hechizo (púrpura para Rage, dorado para Warden, cian para Freeze), escalado por compresión y negativos duros de fondo vacío. El paquete JSON asociado define metadatos de política dinámica: `class_conf`, `cross_iou`, `role_weights` (`core`, `freeze`, `zap`, `rage`, `threat`) y `spell_tiles`.

## Capacidades

- Detección de objetos en imágenes de aldeas de Clash of Clans con 22 clases de edificios y elementos defensivos.
- Localización con cajas delimitadoras y puntuaciones de confianza por clase.
- Postprocesado con NMS de IoU cruzado entre clases (0,48) y umbrales de confianza calibrados por clase.
- Metadatos de política táctica: pesos de rol (`core`, `freeze`, `zap`, `rage`, `threat`) para priorizar objetivos.
- Soporte de selección de hechizos mediante `spell_tiles` y bloqueo de oleadas en tiempo real.
- Inferencia en CPU mediante ONNX Runtime con `ORT_ENABLE_ALL`.
- Robustez ante variaciones visuales: ambientes invernales, nocturnos, tintes de aura de hechizo y compresión de imagen.
- No soporta generación de texto, tool calling, agentes de lenguaje ni capacidades multilingües; es exclusivamente un modelo de visión por computador.

## Casos de uso

- Automatización de granjas en Clash of Clans: el detector identifica en cada captura los edificios defensivos y los almacenes, permitiendo a un bot decidir qué objetivos atacar y en qué orden según los `role_weights` del JSON de política.
- Escaneo de bases para planificación de ataques: a partir de las cajas detectadas y las clases identificadas, un agente puede reconstruir la disposición de la aldea y calcular rutas de ataque o puntos de despliegue.
- Selección de hechizos con bloqueo de oleadas: los `spell_tiles` y los pesos de rol permiten coordinar el lanzamiento de hechizos (Rage, Freeze, Zap) en el momento y la posición adecuados durante un ataque en curso.
- Detección de objetivos prioritarios en tiempo real: con 78,2 ms de latencia mediana en CPU, el modelo puede procesar capturas a más de 10 fps en un equipo sin GPU, suficiente para seguir el ritmo de una partida.
- Análisis de composición de aldeas para investigación o estadística: procesar lotes de capturas para inventariar qué defensas aparecen con más frecuencia y en qué configuraciones.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime, puede integrarse en servidores pequeños, contenedores o dispositivos embebidos sin necesidad de acelerador gráfico.
- Integración en pipelines de visión con postprocesado personalizado: el par ONNX + JSON permite sustituir los umbrales por clase o los pesos de rol sin reentrenar el modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP@50 (validacion) | 0,8744 (+0,0274 respecto a v2.0.0) |
| mAP@50-95 (validacion) | 0,6825 |
| Latencia de inferencia en CPU (mediana) | 78,2 ms |
| Latencia de inferencia en CPU (p95) | 81,3 ms |
| Entorno de medida | ONNX Runtime CPU, `ORT_ENABLE_ALL`, entrada 640x640 |
| IoU cruzado entre clases para NMS | 0,48 |

No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el modo CPU documentado; el modelo está optimizado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles en la documentación; al ser un YOLOv11s de 640x640, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) podría acelerar la inferencia, pero el autor no publica cifras para GPU.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo (repositorio de ~0,1 GB), aunque no se documentan requisitos mínimos de VRAM.
- Opciones de despliegue: ONNX Runtime (modo CPU con `ORT_ENABLE_ALL`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: 78,2 ms mediana y 81,3 ms p95 por imagen en CPU, lo que equivale a aproximadamente 12-13 imágenes por segundo en un solo hilo de ejecución secuencial.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Entrada | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| COCFARM Tactical ONNX 3.0.0 | YOLOv11s | 22 (Clash of Clans) | 640x640 | CC BY 4.0 | ONNX + JSON | mAP@50 0,8744; mAP@50-95 0,6825; 78,2 ms CPU |
| YOLOv11s generico (Ultralytics) | YOLOv11s | 80 (COCO) | 640x640 | AGPL-3.0 / comercial | PyTorch, ONNX | No comparable en dominio Clash of Clans |
| Detector v2.0.0 del mismo autor | YOLOv11s | No disponible | 640x640 | CC BY 4.0 | No disponible | mAP@50 inferior en 0,0274 respecto a v3.0.0 |

No se dispone de datos publicados de otros detectores específicos de Clash of Clans en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó con 990 imágenes, un volumen reducido que puede provocar un rendimiento inferior en configuraciones de aldea, niveles de ayuntamiento o aspectos visuales poco representados en el conjunto de datos.
- Riesgo de falsos positivos y negativos: aunque el mAP@50 es alto (0,8744), el mAP@50-95 (0,6825) indica que la localización precisa de cajas puede degradarse en objetos pequeños o solapados.
- Limitaciones de dominio: el modelo solo detecta las 22 clases definidas; no reconoce tropas, hechizos en vuelo ni elementos no incluidos en el conjunto de entrenamiento.
- Dependencia de la resolución: la inferencia está fijada a 640x640; capturas con relaciones de aspecto o escalas muy distintas pueden requerir preprocesado adicional.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; es necesario citar al autor y la licencia en cualquier redistribución o producto derivado.
- Caveats para producción: el modelo no incluye lógica de decisión completa; los metadatos JSON (`class_conf`, `role_weights`, `spell_tiles`) deben interpretarse y aplicarse mediante código externo, y su calibración puede requerir ajustes según el entorno de captura.
- Sin soporte multilingüe ni de texto: no es adecuado para tareas de lenguaje, razonamiento simbólico ni agentes conversacionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/azttech/cocfarm-tactical-onnx
- Repositorio de datos `Pranjal-ClashOfClan-yolo11`: no disponible como enlace directo en la información proporcionada
- Repositorio de datos `keremberke/clash-of-clans-object-detection`: no disponible como enlace directo en la información proporcionada
- Repositorio de datos `5wybysbth/ClashOfClans-HomeVillage-Detection`: no disponible como enlace directo en la información proporcionada
- Repositorio de datos `roshanasad/coc-defense-detector`: no disponible como enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
