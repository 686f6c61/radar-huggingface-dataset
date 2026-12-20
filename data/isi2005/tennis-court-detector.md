# isi2005/tennis-court-detector

## Resumen

`tennis-court-detector` es un modelo de visión por computador publicado por el usuario isi2005 (integrado en el proyecto Open Tennis) que detecta la geometría de una pista de tenis en imágenes o vídeos con formato 16:9. A partir de un fotograma, devuelve una homografía de la pista, 16 puntos clave con nombre (incluidas esquinas fuera de encuadre) y 11 líneas de pista, lo que permite proyectar coordenadas de imagen a coordenadas de pista.

El modelo se distribuye como pesos ONNX (`court_lines_v1.1.onnx`, 57 MB) y utiliza una arquitectura HRNet-W32 con una cabeza de segmentación de líneas con stride 2. La inferencia se ejecuta en fp32 sobre pesos almacenados en fp16, con una entrada fija de `[N, 3, 288, 512]` en RGB y una salida de mapas de probabilidad de líneas de `[N, 11, 144, 256]`. El post-procesado (ajuste de líneas, intersecciones y homografía) reside en el paquete Python `tennis-court-detector`.

Es relevante porque resuelve una tarea muy específica del análisis deportivo (calibración automática de pista) con un modelo pequeño, desplegable en CPU/GPU consumer y con métricas publicadas sobre 89 fotogramas retenidos: error medio de línea de 1,7 px y error medio de punto clave de 5,7 px en fotogramas válidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRNet-W32 con cabeza de líneas stride 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos fp16 almacenados, cómputo fp32) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`court_lines_v1.1.onnx`, `court_lines_v1.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un backbone HRNet-W32 seguido de una cabeza de predicción de líneas con stride 2. La entrada es un fotograma RGB redimensionado a 288×512 (relación 16:9) con valores 0–255; la normalización está integrada en el grafo ONNX. La salida son 11 mapas de probabilidad sigmoide de 144×256, uno por cada línea de pista: `near_baseline`, `far_baseline`, `left_sideline`, `right_sideline`, `net`, `center`, `left_singles`, `right_singles`, `near_service`, `far_service` y `net_top`. El ajuste de líneas, el cálculo de intersecciones y la homografía se realizan fuera del modelo, en el paquete Python.

En cuanto al entrenamiento, la versión v1.1 parte de pesos HRNet-W32 preentrenados en ImageNet y se entrenó con 313 fotogramas; la versión v1.0 partía de pesos COCO pose y usó 356 fotogramas. En ambos casos se reservaron 43 fotogramas de validación únicamente para seleccionar el checkpoint. Los fotogramas provienen de vídeos de partidos y están etiquetados con puntos a lo largo de cada línea de pista. El dataset no se ha publicado.

## Capacidades

- Detección de la pista de tenis en imágenes o vídeos con formato 16:9.
- Predicción de 11 líneas de pista mediante mapas de probabilidad por píxel.
- Estimación de 16 puntos clave con nombre, incluidas esquinas fuera de encuadre.
- Cálculo de homografía para proyectar coordenadas imagen a coordenadas de pista (`to_court`).
- Procesamiento de vídeo completo mediante `detect_video`.
- Indicador de validez (`ok`) para descartar fotogramas no fiables.
- No soporta texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Calibración automática de retransmisiones: el modelo obtiene la homografía de la pista en cada fotograma, lo que permite superponer gráficos (por ejemplo, zonas de servicio o marcas de jugador) sin calibración manual.
- Análisis táctico de partidos: proyectando las posiciones de los jugadores a coordenadas de pista con `to_court`, se pueden calcular distancias recorridas, cobertura de pista y patrones de movimiento.
- Detección de saques y líneas: los mapas de `near_service`, `far_service` y las líneas de fondo permiten comprobar si un bote cae dentro o fuera.
- Automatización de anotación de vídeo: el paquete puede procesar un `match.mp4` completo y marcar fotogramas válidos frente a no válidos (`ok`), acelerando la revisión manual.
- Integración en pipelines de visión deportiva: al ser un ONNX de 57 MB con entrada fija, se puede ejecutar en servidores modestos o en el borde para preprocesar flujos de cámara.
- Investigación en visión por computador: sirve como baseline reproducible para tareas de detección de líneas y puntos clave en escenas deportivas con homografía.
- Herramientas de entrenamiento para jugadores: a partir de la homografía se pueden generar visualizaciones de trayectorias y mapas de calor por zona de pista.

## Benchmarks y rendimiento

Evaluación sobre 89 fotogramas retenidos, nunca usados en entrenamiento ni en selección de modelo.

| Version | Metrica | Media | Mediana |
|---|---|---|---|
| v1.1 | Error de línea (px originales) | 1,7 | 1,2 |
| v1.1 | Error de punto clave en fotogramas `ok` (px) | 5,7 | 3,7 |
| v1.0 | Error de línea (px originales) | 2,1 | 1,2 |
| v1.0 | Error de punto clave en fotogramas `ok` (px) | 6,0 | 4,1 |

En v1.1, 88 de 89 fotogramas devolvieron `ok`; el fallo restante corresponde a una cámara a ras de suelo, marcada como no `ok`. En v1.0 fueron 87 de 89. El error de punto clave se mide sobre las cuatro esquinas de la pista y los dos postes de la red.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos de 57 MB en fp16 y cómputo fp32, el uso de memoria es bajo (del orden de cientos de MB incluyendo activaciones).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con soporte ONNX Runtime es suficiente (por ejemplo, RTX 3060 o superior).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; también es viable en CPU.
- Opciones de despliegue: ONNX Runtime (el paquete oficial usa ONNX), y potencialmente cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. Se trata de un modelo muy específico de detección de pista de tenis y no se dispone de alternativas con datos verificables para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Solo admite imágenes en formato landscape 16:9.
- Vistas diagonales de esquina, cámaras a ras de suelo y lentes ojo de pez fuertes producen resultados poco fiables.
- El dataset de entrenamiento no está publicado, lo que dificulta la reproducibilidad del entrenamiento.
- El error de punto clave (5,7 px de media) es mayor que el error de línea; en aplicaciones que requieran precisión subpíxel en esquinas conviene validar el caso de uso.
- El paquete publicado descarga por defecto `court_lines_v1.onnx` (v1.0); para usar v1.1 hay que pasar el fichero explícitamente.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- Riesgo de alucinación no aplica (modelo de visión); el riesgo principal es devolver una homografía incorrecta en fotogramas no válidos, por lo que debe comprobarse el indicador `ok`.

## Enlaces

- Hugging Face: https://huggingface.co/isi2005/tennis-court-detector
- Repositorio del modelo: https://github.com/iroblesrazzaq/tennis-court-detector
- Proyecto Open Tennis: https://github.com/Open-Tennis
