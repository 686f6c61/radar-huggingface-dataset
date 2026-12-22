# leeyunjai/easydetect-hub

## Resumen

easydetect-hub es un repositorio de modelos de visión por computador publicado por el usuario leeyunjai (proyecto easydetect) que reúne 551 modelos ya entrenados y listos para ejecutar sobre 219 conjuntos de datos públicos. La propuesta es deliberadamente pragmática: cada modelo es un único fichero `.onnx` que embebe los nombres de clase y el umbral de confianza, de modo que la inferencia se reduce a una llamada `Detector("modelo.onnx")("foto.jpg")` sin necesidad de PyTorch ni de GPU.

La familia se organiza en cuatro variantes: `ed-s` a 320 px (225 modelos), `ed-s` a 640 px (225), `ed-l` a 640 px (24, pensado para GPU) y clasificadores `ed-s` a 224 px (77). La arquitectura base es un DETR en tiempo real de aproximadamente 10 millones de parámetros para la variante `ed-s`, sin NMS que ajustar, lo que simplifica el despliegue en entornos de borde.

Su relevancia actual radica en el enfoque de despliegue: los modelos están pensados para ejecutarse en CPU de portátil, NPU de Intel (vía OpenVINO) o Raspberry Pi 4B, con cuantización INT8 y latencias declaradas de 26 ms en CPU Intel a 640 px, 38 ms en NPU y 318 ms en Raspberry Pi 4B a 320 px. Cubre cuatro tareas (detección con cajas, segmentación con máscaras, keypoints y clasificación de imagen) sobre dominios muy diversos: objetos generales, personas, seguridad y tráfico, agricultura, submarino, aéreo, médico, documentos, industria, juegos y vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR en tiempo real (sin NMS) |
| Parametros totales | ~10 M en la variante ed-s (no disponible para ed-l) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | INT8 (8 bits), además de pesos en precisión original |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | other / dataset-terms; la base ed-s es Apache-2.0, cada modelo hereda los términos de su dataset |
| Formato de pesos | ONNX (un único fichero por modelo) |

## Arquitectura y entrenamiento

La arquitectura es DETR (Detection Transformer) en su variante de tiempo real, con un backbone y un decoder de queries que produce directamente las cajas, máscaras o keypoints sin necesidad de post-procesado NMS. La variante `ed-s` ronda los 10 millones de parámetros y se ofrece a dos resoluciones de entrada, 320 px y 640 px; la variante `ed-l` a 640 px está pensada para GPU y obtiene puntuaciones superiores a `ed-s`. Los clasificadores `ed-s` a 224 px completan la familia.

No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta de los datasets ni si se emplearon técnicas de ajuste fino específicas como RLHF o DPO (no aplicables en un modelo de visión). Cada modelo se ha entrenado sobre un dataset público concreto y se evalúa sobre las imágenes de validación de ese mismo dataset siguiendo el protocolo COCO, incluyendo la versión cuantizada a 8 bits. El repositorio incluye además checkpoints para ajuste fino y una herramienta, easydetect lab, que permite entrenar con imágenes propias desde el navegador, incluso sin conexión.

## Capacidades

- Detección de objetos con cajas delimitadoras (211 detectores).
- Segmentación de instancias con máscaras (11 modelos).
- Detección de keypoints o pose (3 modelos).
- Clasificación de imagen (77 clasificadores a 224 px).
- Ejecución en un único fichero ONNX con nombres de clase y umbral embebidos.
- Inferencia sin PyTorch: solo requiere ONNX Runtime y OpenVINO.
- Soporte de cuantización INT8 para dispositivos de borde.
- Ejecución en CPU de portátil, NPU de Intel y Raspberry Pi 4B.
- Reconocimiento de dibujos de Quick, Draw! (100 categorías en versión clasificador y detector, 345 en las variantes `quickdraw` y `quickdraw-det`).
- Cobertura de 219 datasets públicos en 13 categorías temáticas (objetos generales, personas, seguridad y tráfico, animales, agricultura, submarino, aéreo, médico, documentos, industria, juegos y vídeo, entre otras).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües por ser un modelo de visión.

## Casos de uso

- Detección de objetos en tiempo real en portátil sin GPU: usar `ed-s-640` con ONNX Runtime sobre CPU Intel permite procesar una imagen cada 26 ms, adecuado para prototipos de visión en equipos de desarrollo sin acelerador.
- Vigilancia de incendios con el modelo D-Fire: detectar humo y llama en imágenes de cámara con la variante `ed-s-320` cuantizada a INT8, pensada para dispositivos de bajo consumo en campo.
- Agricultura de precisión con Global Wheat Head 2021: contar espigas de trigo en imágenes de campo para estimar rendimiento, aprovechando que el modelo está entrenado específicamente sobre ese dataset.
- Control de calidad industrial en Raspberry Pi 4B: desplegar un detector `ed-s-320` INT8 a 318 ms por imagen para inspección en línea de piezas o residuos (Recode waste), sin necesidad de servidor GPU.
- Análisis de pose animal con SwinePose y AP-10K: monitorizar postura y comportamiento de ganado porcino o animales salvajes mediante los modelos con keypoints.
- Clasificación de documentos y pantallas: emplear los clasificadores `ed-s-224` para categorizar capturas, documentos o elementos de interfaz en pipelines de automatización.
- Reconocimiento de dibujos en aula o aplicación educativa: usar `quickdraw-100/ed-s-224-cls` o `quickdraw-det-100/ed-s-640` para identificar en tiempo real lo que un niño dibuja en el navegador.
- Detección de piezas de ajedrez o cartas en aplicaciones de juego: los modelos de RF100 (chess-pieces, poker-cards, uno-deck) permiten digitalizar tableros o manos de cartas a partir de una foto.
- Análisis de imágenes médicas o de microscopía: los modelos entrenados sobre datasets de esa categoría sirven como punto de partida para clasificación y detección en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que cada modelo se evalúa sobre las imágenes de validación de su dataset siguiendo el protocolo COCO (incluida la versión INT8) y que las cifras aparecen en las tablas del repositorio, pero no se incluyen valores concretos en la información proporcionada.

Sí se declaran cifras de latencia para la variante `ed-s`:

| Escenario | Resolución | Latencia |
|---|---|---|
| CPU Intel | 640 px | 26 ms por imagen |
| NPU Intel (OpenVINO) | 640 px | 38 ms por imagen |
| Raspberry Pi 4B (INT8) | 320 px | 318 ms por imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; para `ed-s` (~10 M parámetros) el peso en FP32 ronda los 40 MB y en INT8 unos 10 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la variante `ed-l` a 640 px está pensada para GPU (no se especifica modelo concreto); `ed-s` funciona sin GPU.
- Cabe en GPU consumer: sí, cualquier GPU con unos pocos cientos de MB de VRAM es suficiente para `ed-s`; `ed-l` también cabe en tarjetas consumer, aunque no se detallan requisitos.
- Cabe en dispositivos de borde: sí, Raspberry Pi 4B con cuantización INT8 a 320 px (318 ms por imagen) y NPU de Intel vía OpenVINO (38 ms a 640 px).
- Opciones de despliegue: ONNX Runtime, OpenVINO, y la librería `easydetect` (instalable con `pip install easydetect`, que arrastra ONNX Runtime y OpenVINO). No requiere PyTorch salvo para ajuste fino.
- Latencia y throughput estimados: 26 ms/imagen en CPU Intel a 640 px, 38 ms/imagen en NPU Intel a 640 px y 318 ms/imagen en Raspberry Pi 4B a 320 px en INT8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| easydetect-hub (ed-s) | ~10 M | 320 px y 640 px | dataset-terms (base Apache-2.0) | ONNX, 551 modelos en 219 datasets |
| DETR original (Facebook) | ~41 M (ResNet-50) | 800 px | Apache-2.0 | PyTorch, pesos públicos |
| YOLOv8n | ~3,2 M | 640 px | AGPL-3.0 | PyTorch, ONNX, ampliamente desplegado |
| RT-DETR (variantes pequeñas) | ~20 M | 640 px | Apache-2.0 | PyTorch, pesos públicos |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, resolución, licencia y formato de despliegue.

## Limitaciones y advertencias

- Licencia: la licencia es `other` con nombre `dataset-terms`; la base `ed-s` es Apache-2.0, pero cada modelo hereda los términos de su dataset de origen. Es obligatorio revisar los términos de cada dataset antes de uso comercial y mantener la atribución.
- Sesgos: al entrenarse sobre datasets públicos específicos, cada modelo hereda los sesgos de su dataset (distribución de clases, condiciones de captura, geografía, etc.).
- Alucinación: como todo detector, puede producir detecciones falsas positivas o clasificaciones erróneas, especialmente con umbrales bajos o entradas fuera de dominio.
- Dominio limitado: cada modelo está especializado en un dataset concreto; no hay un modelo universal y usar uno fuera de su dominio degrada el rendimiento.
- Cobertura lingüística: no aplica; no es un modelo de texto.
- Sin datos de benchmarks en la información disponible: no se pueden verificar numéricamente las afirmaciones de rendimiento frente a alternativas.
- Tamaño del repositorio: 74,5 GB en total, lo que exige descargar solo las carpetas o ficheros necesarios en lugar del repositorio completo.
- `inference: false` en los metadatos de Hugging Face: la inferencia gestionada del Hub no está habilitada; hay que ejecutar localmente con `easydetect` u ONNX Runtime.
- No se especifican requisitos de `ed-l` ni su número de parámetros en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/leeyunjai/easydetect-hub
- Demo en navegador: https://themakerrobot.github.io/easydetect/
- Space: https://huggingface.co/spaces/leeyunjai/easydetect
- PyPI: https://pypi.org/project/easydetect/
- GitHub: https://github.com/themakerrobot/easydetect
- easydetect lab (entrenamiento): https://github.com/themakerrobot/easydetect-lab
- Licencia: https://huggingface.co/leeyunjai/easydetect-hub#licence
