# ayazelrico/Milyonus-Optic-Tracking-2.4

## Resumen

Milyonus Optic Tracking 2.4 es un modelo de visión por computador orientado al seguimiento facial multi-tarea en tiempo real, desarrollado por el autor independiente Ayaz Elrico y publicado en Hugging Face bajo licencia MIT. Su objetivo es ofrecer una alternativa de pila completa a MediaPipe Face Landmarker, con control total sobre los pesos y el pipeline de entrenamiento e inferencia, algo que no permite la solución de Google al ser una librería cerrada en cuanto a modelos.

El modelo combina un tronco CNN multi-escala con un transformer espacial ViT de 12 capas, un transformer temporal y varias cabezas de salida especializadas. Con aproximadamente 116,7 millones de parámetros, cubre cinco tareas simultáneas: 478 puntos de referencia faciales en 3D, 52 blendshapes compatibles con ARKit, pose de cabeza en 3D, una puntuación continua de foco o atención y un embedding de seguimiento multi-rostro, además de clasificación de expresión en 8 clases.

Es relevante ahora porque el repositorio incluye no solo los pesos, sino también un stack completo de fine-tuning (carga de vídeo, generación automática de etiquetas con MediaPipe, bucle de entrenamiento multi-tarea y esqueleto de evaluación). Ahora bien, el propio autor advierte de que los pesos publicados están inicializados y no entrenados sobre datos reales, por lo que su uso en producción requiere un proceso de ajuste fino previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: tronco CNN multi-escala + ViT espacial de 12 capas + transformer temporal + cabezas multi-tarea |
| Parametros totales | 116.650.334 (~116,7 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen RGB de 256x256 recomendada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (etiqueta de idioma del repositorio); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors); requiere los ficheros configuration_optic_tracking.py y modeling_optic_tracking.py del repositorio |

## Arquitectura y entrenamiento

La arquitectura es un diseno hibrido multi-tarea. Un tronco CNN multi-escala extrae caracteristicas de la imagen de entrada a varias resoluciones; sobre esas caracteristicas opera un transformer espacial de 12 capas que modela dependencias globales del rostro. A continuacion, un transformer temporal procesa la secuencia de fotogramas para dar coherencia al seguimiento a lo largo del tiempo. Finalmente, varias cabezas especializadas producen las salidas: 478 landmarks 3D, 52 blendshapes ARKit, pose de cabeza 3D, puntuacion de foco continua, clasificacion de expresion en 8 clases y un embedding de identidad para seguimiento multi-rostro.

El repositorio no documenta el volumen de tokens ni la composicion del dataset de entrenamiento, y el autor indica explicitamente que los pesos actuales estan inicializados y no entrenados sobre datos reales. El flujo previsto de entrenamiento consiste en generar etiquetas automaticamente con MediaPipe Face Landmarker a partir de videos MP4/MOV y capturas de pantalla, y ajustar el modelo con `scripts/train_finetune.py`, que implementa perdida multi-tarea, planificador coseno, recorte de gradiente y reanudacion desde checkpoint. No se menciona el uso de RLHF ni DPO, algo coherente con un modelo de vision supervisado.

## Capacidades

- Deteccion y prediccion de 478 puntos de referencia faciales en 3D.
- Estimacion de 52 blendshapes compatibles con el estandar ARKit, utiles para animacion facial y avatares.
- Estimacion de pose de cabeza en 3D (orientacion del rostro).
- Puntuacion continua de foco o atencion, pensada para analisis de concentracion.
- Clasificacion de expresion facial en 8 clases.
- Embedding de seguimiento para identificación y seguimiento de multiples rostros.
- Procesamiento en tiempo real, disenado para ejecucion on-device o en servidor.
- Entrada de imagen RGB, con resolucion recomendada de 256x256.
- No incluye tool calling, razonamiento multi-paso ni capacidades de texto, vision general o audio.

## Casos de uso

- Seguimiento facial en tiempo real para avatares y filtros: el modelo entrega landmarks y blendshapes ARKit de forma simultanea, lo que permite animar un avatar directamente a partir de la camara sin post-procesado adicional.
- Analisis de atencion en entrevistas o sesiones formativas: la puntuacion de foco continua y la pose de cabeza permiten estimar el grado de atencion del usuario a lo largo del tiempo, siempre que el modelo se haya ajustado antes con datos del dominio.
- Control por gestos faciales en interfaces de accesibilidad: los blendshapes y la pose de cabeza pueden mapearse a acciones de la interfaz, con la ventaja de que el modelo es lo bastante pequeno (116,7 M de parametros) para ejecutarse en dispositivo.
- Seguimiento multi-rostro en videoconferencias: el embedding de identidad permite mantener la asociacion entre detecciones a lo largo de los fotogramas en escenas con varias personas.
- Investigacion en comprension facial multi-tarea: el repositorio incluye scripts de evaluacion (NME de landmarks, MAE de foco, correlacion de blendshapes) que facilitan la experimentacion academica.
- Sustitucion de MediaPipe en productos con requisitos de propiedad de pesos: al estar bajo licencia MIT y con el codigo de modelado incluido, permite integrar y modificar el pipeline completo sin depender de una libreria externa.
- Generacion de datos etiquetados a partir de video: el script `dataset_video.py` usa MediaPipe para etiquetar automaticamente MP4/MOV y capturas, lo que sirve para construir datasets propios de seguimiento facial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `results` del model-index esta vacio y el autor no reporta metricas de NME, MAE ni correlacion en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 116,7 M de parametros en precision FP32 el peso ronda los 0,47 GB, por lo que en FP16 cabria en menos de 0,3 GB, mas el coste de activaciones para lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente para inferencia en lotes pequenos; para fine-tuning se recomienda una GPU de 8 GB o superior.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: el repositorio proporciona `scripts/inference.py` con PyTorch y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Milyonus Optic Tracking 2.4 | 116,7 M | 478 landmarks, 52 blendshapes, pose, foco, expresion, embedding multi-rostro | MIT | Pesos inicializados, requiere fine-tuning |
| MediaPipe Face Landmarker | No disponible | Landmarks, blendshapes, matriz de transformacion facial | Apache 2.0 (libreria) | Modelo preentrenado listo para uso |
| MediaPipe Face Mesh | No disponible | Malla facial de 468 puntos | Apache 2.0 (libreria) | Modelo preentrenado listo para uso |

La comparacion directa con MediaPipe es la mas pertinente porque el propio autor lo cita como referencia. La diferencia clave es que Milyonus ofrece pesos y pipeline abiertos bajo MIT, mientras que MediaPipe distribuye tareas preentrenadas dentro de su ecosistema. En cambio, MediaPipe esta listo para produccion desde el primer momento, mientras que Milyonus requiere un proceso de ajuste fino. No se dispone de datos de benchmarks que permitan comparar precision entre ambos.

## Limitaciones y advertencias

- Los pesos publicados estan inicializados y no entrenados; el rendimiento sobre imagenes reales sera pobre hasta que se realice un fine-tuning.
- El proceso de etiquetado automatico depende de MediaPipe Face Landmarker, lo que introduce una dependencia externa en el pipeline de entrenamiento.
- El modelo no estima edad ni genero, por decision de diseno y en linea con MediaPipe.
- No se documentan sesgos conocidos, pero al ser un modelo facial sin entrenamiento publicado, no hay garantias sobre equidad entre demografias.
- Riesgo de alucinacion en el sentido de predicciones poco fiables fuera de la distribucion de entrenamiento, especialmente si el ajuste fino se hace con datos limitados.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias de rendimiento ni soporte.
- El repositorio tiene un unico like y 83 descargas, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ayazelrico/Milyonus-Optic-Tracking-2.4
- MediaPipe Face Landmarker (referencia citada por el autor): https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
