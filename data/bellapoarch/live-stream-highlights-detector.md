# bellapoarch/live-stream-highlights-detector

## Resumen

Bella Poarch Live Stream Highlights & Moments Detector es una herramienta de visión por computador publicada en Hugging Face por el usuario `bellapoarch` bajo licencia MIT. No se trata de un modelo de aprendizaje profundo entrenado con parámetros, sino de un pipeline de procesamiento de vídeo basado en OpenCV y NumPy que detecta cambios de escena y transiciones visuales en grabaciones de directos para extraer marcas de tiempo (timestamps) de posibles momentos destacados. El problema que aborda es el coste de revisar manualmente VODs de larga duración en busca de reacciones o clips virales.

La herramienta opera íntegramente en CPU, sin dependencias de deep learning ni pesos neuronales. El flujo consiste en convertir los fotogramas a escala de grises, aplicar un desenfoque gaussiano de 21x21, calcular la diferencia absoluta de píxeles entre fotogramas consecutivos con `cv2.absdiff` y registrar un timestamp cuando la puntuación de movimiento supera un umbral configurable, con un tiempo de enfriamiento (cooldown) de 5,0 segundos para evitar disparos duplicados. Soporta contenedores `.mp4`, `.mkv`, `.avi` y `.mov` en resoluciones 720p y 1080p a 30 o 60 FPS.

Es relevante como utilidad ligera y de bajo coste para flujos de edición de vídeo y curaduría de contenido, no como modelo de clasificación semántica de vídeo. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y su fecha de creación es el 8 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador con OpenCV (diferencia de fotogramas, desenfoque gaussiano, umbralización); no es una red neuronal |
| Parametros totales | no disponible (no hay pesos entrenados; 0 parámetros de modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa vídeo fotograma a fotograma) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (inglés, según la etiqueta de idioma del repositorio) |
| Licencia | MIT |
| Formato de pesos | no disponible (no hay pesos; el artefacto distribuible es código Python) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer, MoE ni SSM: es un pipeline determinista de procesamiento de imagen implementado sobre OpenCV y NumPy. Cada fotograma se convierte a escala de grises y se suaviza con un filtro gaussiano de 21x21 píxeles; a continuación se calcula la diferencia absoluta entre fotogramas consecutivos mediante `cv2.absdiff`, y cuando la puntuación de movimiento agregada supera un umbral (por defecto 28,0 en el ejemplo de uso) se registra el timestamp correspondiente. Un cooldown de 5,0 segundos impide que se emitan múltiples marcas para una misma transición.

No existe entrenamiento, ajuste fino, RLHF ni DPO, ya que no hay parámetros aprendidos. La "innovación" es puramente de ingeniería: un detector de cambios de escena barato y sin GPU que indexa automáticamente VODs para acelerar la revisión manual. Las dependencias declaradas son `opencv-python-headless` (>= 4.8.0) y `numpy` (>= 1.24.0).

## Capacidades

- Detección de cambios de escena y transiciones visuales en vídeo mediante diferencia de fotogramas.
- Extracción de marcas de tiempo (timestamps) de posibles momentos destacados en grabaciones de directos.
- Procesamiento de contenedores `.mp4`, `.mkv`, `.avi` y `.mov` en 720p y 1080p a 30 o 60 FPS.
- Ejecución en CPU sin dependencias de deep learning ni aceleración GPU.
- Umbral de sensibilidad configurable (parámetro `threshold`) y cooldown fijo de 5,0 segundos entre detecciones.
- API programática simple mediante la función `detect_stream_highlights` del módulo `inference.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión semántica, audio ni modo de pensamiento; no es un modelo generativo.

## Casos de uso

- Indexación de VODs de directos largos: ejecutar el detector sobre una grabación de varias horas para obtener una lista de timestamps candidatos y reducir el tiempo de revisión manual antes de editar clips.
- Pre-selección para equipos de edición: generar automáticamente marcadores en la línea de tiempo del editor (Premiere, DaVinci Resolve) a partir de los timestamps devueltos por `detect_stream_highlights`.
- Curaduría de contenido para redes: localizar transiciones bruscas asociadas a reacciones o cambios de escena que suelen coincidir con momentos virales en streams de entretenimiento.
- Automatización de pipelines de clipping: integrar la función en un script que corte segmentos alrededor de cada timestamp detectado y los envíe a un revisor humano o a un modelo de clasificación posterior.
- Monitorización de directos en tiempo casi real: ejecutar el detector sobre fragmentos recientes de un stream para alertar a un operador cuando se produce un cambio de escena relevante.
- Prototipado y docencia: ejemplo didáctico de procesamiento de vídeo con OpenCV, útil para enseñar diferencia de fotogramas, umbralización y cooldown en cursos de visión por computador.
- Filtrado previo barato en CPU: desplegarlo en servidores sin GPU como primera etapa de un pipeline más costoso, descartando tramos estáticos y reservando el cómputo caro para los segmentos marcados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones cuantitativas con otros detectores de cambios de escena.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la herramienta se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU (funciona con cualquier CPU x86 o ARM compatible con OpenCV y NumPy).
- Cabe en cualquier equipo consumer: portátiles, mini-PC y contenedores sin acelerador.
- Opciones de despliegue: script Python directo (`python inference.py`), contenedor Docker con `opencv-python-headless`, o integración como función dentro de un pipeline mayor.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen de la resolución, FPS y CPU, pero al ser operaciones por fotograma sin red neuronal el coste es bajo en comparación con modelos de visión profundos.

## Comparativa con modelos similares

| Herramienta | Tipo | Requiere GPU | Entrenamiento | Licencia | Detección semántica |
|---|---|---|---|---|---|
| bellapoarch/live-stream-highlights-detector | Diferencia de fotogramas con OpenCV | No | No | MIT | No |
| PySceneDetect | Detección de cortes de escena (varios algoritmos) | No | No | BSD-3-Clause | No |
| TransNetV2 | Red neuronal de detección de cortes de escena | Opcional | Sí | MIT (según distribución) | Parcial |
| CLIP / modelos vídeo-texto | Clasificación semántica de vídeo | Sí | Sí | Varía | Sí |

La comparativa se limita a alternativas de la misma categoría funcional (detección de cambios de escena); no se dispone de datos de rendimiento comparativo publicados para este repositorio.

## Limitaciones y advertencias

- No es un modelo de clasificación semántica: detecta movimiento y cambios de píxeles, no "momentos destacados" en sentido semántico; puede marcar transiciones irrelevantes y perder highlights que no impliquen cambio visual brusco.
- Sensible a ruido, movimiento de cámara, iluminación variable y compresión de vídeo; el umbral (28,0 por defecto en el ejemplo) requiere ajuste manual por fuente.
- El cooldown fijo de 5,0 segundos puede fusionar eventos próximos o descartar cortes legítimos en secuencias rápidas.
- Solo declara idioma inglés en los metadatos; no procesa audio ni texto, por lo que el idioma del stream es irrelevante para la detección pero no hay capacidades lingüísticas.
- Riesgo de alucinación no aplica (no es generativo), pero sí de falsos positivos y falsos negativos en la detección.
- Licencia MIT: permite uso comercial y modificación con atribución; la model card se describe como herramienta "no comercial" para fines educativos y de edición, lo que conviene verificar frente a los términos reales de la licencia.
- El repositorio usa marcas y referencias a una persona pública (`bellapoarch`); los derechos de imagen y marcas pertenecen a sus titulares y su uso puede estar restringido.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes): no hay evidencia de robustez en producción ni mantenimiento activo.
- No apto para despliegues que requieran comprensión del contenido, subtitulado, moderación o búsqueda semántica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bellapoarch/live-stream-highlights-detector
- Perfil del autor: https://huggingface.co/bellapoarch
- OpenCV (dependencia principal): https://opencv.org/
- Documentación de `cv2.absdiff`: https://docs.opencv.org/4.x/d2/de8/group__core__array.html
- NumPy: https://numpy.org/
