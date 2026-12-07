# forkger/manga-panel-rfdetr

## Resumen

Manga Panel Detector es un modelo de deteccion de objetos especializado en paginas de manga, desarrollado por el usuario forkger como fine-tune de RF-DETR Medium (Roboflow). Detecta tres clases de regiones sobre una pagina completa: paneles (viñetas), texto (bocadillos y cartelas) y cuerpos (figuras de personajes). Resuelve un problema concreto en el pipeline de lectores de comics digitales: la segmentacion automatica de la pagina para ofrecer modos de lectura panel a panel en dispositivos moviles.

El modelo se distribuye en dos formatos equivalentes derivados del mismo checkpoint: Core ML ML Program en FP16 (58 MB) para iPhone e iPad, y ONNX en FP32 (121 MB, opset 17) para Android, Windows, Linux, macOS y web. Su integracion de referencia es KMReader, un lector de comics open source para plataformas Apple, que lo usa desde la version 7.4 en su modo de lectura por paneles.

Se trata de un detector de regiones, no de un modelo de reconocimiento: no transcribe texto ni identifica personajes. Su valor esta en la eficiencia en dispositivo (del orden de 50 ms por pagina en un A18 con Neural Engine) y en una precision alta sobre el dominio de manga japones, con un mAP@[.5:.95] global de 0.815 y AP@50 de 0.951 sobre el conjunto de test de Manga109-s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer DETR con backbone, fine-tune desde checkpoint COCO de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 576x576) |
| Tipos de cuantizacion | FP16 (Core ML ML Program), FP32 (ONNX) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje; entrenado solo con manga japones) |
| Licencia | Apache-2.0 (pesos), con obligacion de atribucion a Manga109-s y conservacion del fichero NOTICE |
| Formato de pesos | `.mlpackage` (Core ML), `.onnx` (ONNX, opset 17) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Medium, un detector de la familia DETR (set prediction con transformer), preentrenado en COCO. Sobre ese checkpoint se realizo un fine-tune supervisado con el dataset Manga109-s (v2026): 87 volumenes, 15.588 paginas individuales tras dividir las dobles paginas, con anotaciones de paneles tomadas de `frame`, texto de `text` y cuerpos de `body`. La particion se hizo por libro sin solapamiento: 70 volumenes de entrenamiento, 13 de validacion y 4 de test.

El entrenamiento uso resolucion 576, 50 epocas y seleccion del checkpoint por mejor EMA de validacion en mAP@[.5:.95]. La conversion a Core ML se hizo con la herramienta `landchenxuan/rf-detr-to-coreml` en FP16. Al ser un DETR, la decodificacion aplica sigmoide sobre los logits y umbraliza; no requiere supresion de no maximos (NMS) gracias a la prediccion por conjuntos. El modelo emite 300 candidatos con cajas normalizadas `(cx, cy, w, h)` y logits por clase (canal 1 = panel, 2 = text, 3 = body).

## Capacidades

- Deteccion de paneles (viñetas) en paginas de manga, incluida la mayoria de paneles con borde.
- Deteccion de regiones de texto (bocadillos y cartelas) sin reconocimiento optico de caracteres.
- Deteccion de figuras de personajes (`body`), sin identificacion de quien aparece.
- Inferencia en dispositivo en iOS/iPadOS via Core ML con aceleracion por Neural Engine en A14 y posteriores.
- Inferencia multiplataforma via ONNX (Android, Windows, Linux, macOS, web).
- Salida puramente geometrica (cajas y etiquetas), apta para integrarse en cualquier aplicacion de lectura.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.

## Casos de uso

- Lectura panel a panel en lectores de comics: el detector segmenta la pagina en viñetas y el lector aplica orden de lectura y zoom; es el uso de referencia en KMReader con umbrales de 0.40 para panel y 0.50 para text y body.
- Reencuadre automatico en visores moviles: con las cajas normalizadas se puede generar una vista secuencial adaptada a pantallas pequeñas sin recortes manuales.
- Indexacion y catalogacion de bibliotecas de manga: extraer el numero de paneles, la densidad de texto y la presencia de personajes por pagina para metadatos o busqueda.
- Preprocesado para OCR: usar las cajas de `text` como regiones candidatas que alimenten un motor OCR posterior, reduciendo el area a procesar.
- Herramientas de accesibilidad: generar descripciones o navegacion estructurada por panel para lectores con dificultades visuales, combinando la deteccion con modulos externos.
- Analisis editorial y de estilo: medir distribucion de paneles y densidad de dialogo por pagina u obra para estudios de composicion o comparativas entre series.
- Aplicaciones web de lectura: el ONNX FP32 permite ejecutar la deteccion en el navegador o en servidor sin dependencia de Core ML.

## Benchmarks y rendimiento

Precision sobre 4 libros de Manga109-s (724 paginas) excluidos de entrenamiento y validacion, medida sobre el modelo PyTorch antes de la conversion:

| Clase | AP@[.5:.95] | AP@50 |
|---|---|---|
| panel | 0.911 | 0.977 |
| text | 0.866 | 0.976 |
| body | 0.667 | 0.901 |
| todas | 0.815 | 0.951 |

Latencia por pagina en dispositivo (Core ML, FP16), medida en el modo panel de KMReader:

| Dispositivo | Unidades de computo | Tiempo por pagina |
|---|---|---|
| iPhone 12 mini (A14) | Neural Engine (`.all`) | ~85-230 ms |
| iPhone XR (A12) | CPU (`.cpuOnly`) | ~730 ms |
| iPhone 16 (A18) | Neural Engine (`.all`) | ~30-170 ms (tipico ~50 ms) |

No se han publicado resultados comparativos frente a otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los artefactos (58 MB FP16, 121 MB FP32) el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; en el ecosistema Apple se aprovecha el Neural Engine (A14 en adelante). En A12 el modelo no compila para Neural Engine ni GPU y requiere fallback a `.cpuAndGPU` o `.cpuOnly`; en el simulador de iOS debe usarse `.cpuOnly`.
- Cabe en GPU de consumo: si, dado el reducido tamano de los pesos; no se publican requisitos minimos.
- Opciones de despliegue: Core ML en iOS/iPadOS/macOS (iOS 16+, macOS 13+), ONNX Runtime en Android, Windows, Linux, macOS y web.
- Latencia y throughput: ~50 ms por pagina tipicos en A18, ~85-230 ms en A14, ~730 ms en A12 con CPU. La primera carga en dispositivo compila y cachea una version especifica (segundos en A18, uno o dos minutos en A14); las cargas posteriores son rapidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. Cualitativamente:

| Modelo | Tarea | Clases | Licencia | Formatos |
|---|---|---|---|---|
| Manga Panel Detector (forkger) | Deteccion de paneles, texto y cuerpos en manga | 3 | Apache-2.0 | Core ML, ONNX |
| RF-DETR Medium (Roboflow, base) | Deteccion de objetos generica (COCO) | 80 | Apache-2.0 | PyTorch, ONNX |
| Detectores genericos tipo YOLO | Deteccion de objetos generica | variable | variable | multiples |

La ventaja del modelo es la especializacion en manga y el empaquetado listo para dispositivo; su limitacion frente a detectores genericos es el dominio estrecho (solo manga japones).

## Limitaciones y advertencias

- Los paneles sin borde se detectan con menos fiabilidad; Manga109 anota mejor los marcos con borde y el modelo hereda ese sesgo. Un lector debe tratar "sin paneles detectados" como "mostrar la pagina completa".
- Manga109-s solo contiene manga japones; se espera menor precision en webtoons, comics occidentales y estilos artisticos muy distintos.
- `text` es un detector de regiones sin reconocimiento de texto; `body` marca figuras, no identidades.
- El modelo no realiza orden de lectura, limpieza de solapamientos ni encuadre de zoom; esas funciones deben implementarse aparte.
- La licencia Apache-2.0 exige conservar el fichero NOTICE y atribuir el modelo y el uso de Manga109-s en la aplicacion o publicacion; el repositorio no incluye imagenes ni anotaciones del dataset.
- Riesgo de alucinacion de cajas en paginas fuera de dominio (falsos positivos) al no haber NMS y depender solo del umbral de score.
- No se publican datos sobre sesgos demograficos ni de otro tipo; al ser un detector geometrico, el riesgo principal es de cobertura y no de contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/forkger/manga-panel-rfdetr
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Dataset Manga109-s: https://huggingface.co/datasets/hal-utokyo/Manga109-s
- KMReader (lector de comics open source): https://github.com/kmworks/kmreader
- Herramienta de conversion a Core ML: https://github.com/landchenxuan/rf-detr-to-coreml
- Paper Manga109-v2026 (referencia en la cita): no disponible como enlace directo en la informacion proporcionada
