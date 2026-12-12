# CourtRef/ece-253-models

## Resumen

ECE 253 pickleball detector checkpoints es un conjunto de pesos derivados de Ultralytics YOLO11n, un detector de objetos de la familia YOLO de última generación. Lo publica el usuario CourtRef en Hugging Face como material auxiliar de un estudio académico de preprocesamiento (asignatura ECE 253). El modelo parte del checkpoint COCO oficial de YOLO11n (release v8.3.0 de Ultralytics) y se reentrena para detectar una única clase: la pelota de pickleball.

El problema que aborda es muy acotado: la detección de la bola en fotogramas de vídeo de partidos de pickleball, como paso previo a tareas de seguimiento y análisis. No es un modelo de propósito general ni un modelo de lenguaje: es un detector de objetos convolucional de tipo YOLO, con unos 2,6 millones de parámetros en su variante nano y un tamaño de pesos de aproximadamente 5,57 MB.

Su relevancia es fundamentalmente metodológica y educativa. La model card documenta con precisión el proceso de entrenamiento (90 fotogramas originales, una única sesión, validación con solo 10 fotogramas) y advierte explícitamente de que el modelo memoriza su conjunto de entrenamiento y de que el tamaño de validación es insuficiente para extraer conclusiones sobre métodos de preprocesamiento. El repositorio figura como privado y con un único registro de descarga, por lo que debe tratarse como un artefacto de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red convolucional de detección de objetos en una etapa |
| Parametros totales | no disponible (la variante YOLO11n de Ultralytics ronda los 2,6 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de visión); etiquetas de clase en inglés (`item`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` (checkpoint de Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura es YOLO11n, la variante nano de la familia YOLO11 de Ultralytics: un detector de objetos en una sola etapa, totalmente convolucional, con cuello de botella CSP y cabeza de detección desacoplada. El punto de partida es el checkpoint COCO oficial de la release v8.3.0 de Ultralytics (SHA-256 `0ebbc80d…44ee1`), cuyos pesos son AGPL-3.0, lo que se propaga a este derivado.

El reentrenamiento utiliza los 90 fotogramas originales (sin preprocesar) del conjunto `seven100-v1`, con etiquetas de `seven100-v1-review1` revisadas por un único anotador humano. La configuración es: una sola clase (Ultralytics la nombra `item`), `imgsz` 1280, 60 épocas, batch 4, semilla 0, modo determinista, aumento de datos por defecto y entrenamiento en Apple MPS. Se conservan los pesos de la última época. No se usaron fotogramas de validación durante el entrenamiento. No se documenta ningún proceso de RLHF, DPO ni innovación arquitectónica adicional: es un fine-tuning estándar de Ultralytics.

## Capacidades

- Detección de objetos de una única clase: la pelota de pickleball, en fotogramas de vídeo.
- Localización con cajas delimitadoras y puntuaciones de confianza (salida estándar de YOLO).
- Inferencia sobre imágenes individuales o flujos de vídeo mediante la librería `ultralytics`.
- Exportación a otros formatos (ONNX, TensorRT, etc.) mediante las utilidades de Ultralytics, aunque no se documenta en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Detección de la bola en vídeos de partidos de pickleball: el modelo localiza la pelota fotograma a fotograma como entrada para un pipeline de seguimiento (tracking) y análisis táctico. Es adecuado por su bajo coste computacional, aunque su fiabilidad está limitada por el escaso conjunto de entrenamiento.
- Prototipado académico de preprocesamiento: sirve como referencia base para comparar métodos de preprocesamiento de imagen en el estudio ECE 253, ya que la model card documenta la configuración exacta y los hashes de los pesos.
- Reproducción de experimentos: al incluir semilla, configuración y SHA-256, permite replicar el fine-tuning en un entorno controlado con MPS o CUDA.
- Análisis de sesiones de entrenamiento deportivo: integrado en una herramienta que marque la posición de la bola para revisar jugadas, siempre con supervisión humana dado el bajo recall.
- Docencia de visión por computador: ejemplo mínimo de fine-tuning de YOLO11n sobre un dataset reducido, útil para ilustrar el sobreajuste y la necesidad de validación representativa.
- Filtro previo en sistemas de anotación: como primer paso para sugerir cajas de la bola a anotadores humanos, reduciendo el trabajo manual en la creación de nuevos datasets.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de validación del autor:

| Metrica | Valor |
|---|---|
| Conjunto de validacion | 10 fotogramas, una sola sesion |
| Recall (S) a confianza 0.25 | 0.347 |
| Bolas detectadas | 5 de 10 |
| Recall del modelo preentrenado (referencia) | 0.142 |

No se han publicado resultados de benchmarks estándar (COCO mAP, etc.) en la información disponible. El propio autor advierte de que diez fotogramas no permiten confirmar diferencias entre métodos de preprocesamiento y de que el modelo memoriza sus 90 fotogramas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para el modelo en precisión completa (pesos de 5,57 MB); el consumo real lo domina el tamaño de la imagen de entrada (`imgsz` 1280).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; también funciona en CPU y en Apple Silicon vía MPS, como en el entrenamiento original.
- Cabe holgadamente en GPU consumer, incluida la gama baja.
- Opciones de despliegue: `ultralytics` (PyTorch), exportación a ONNX o TensorRT mediante la propia librería. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECE 253 pickleball detector (este) | no disponible (YOLO11n) | no aplica | Recall 0.347 en 10 fotogramas | AGPL-3.0 | Hugging Face, repo privado, 1 descarga |
| YOLO11n COCO (Ultralytics) | ~2,6 M (no confirmado) | no aplica | mAP COCO estándar (no disponible aquí) | AGPL-3.0 | Público, ampliamente usado |
| YOLOv8n (Ultralytics) | ~3,2 M (no confirmado) | no aplica | mAP COCO estándar (no disponible aquí) | AGPL-3.0 | Público, ampliamente usado |

No se dispone de datos de rendimiento comparables para los modelos de referencia en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Sobreajuste severo: entrenado con solo 90 fotogramas y validado con 10; el autor indica que el modelo memoriza su conjunto de entrenamiento.
- Recall bajo: 0.347 y 5 de 10 bolas detectadas a confianza 0.25, insuficiente para uso autónomo en producción.
- Una única clase (`item`): no detecta jugadores, pistas ni otros objetos.
- Sesgo de dominio: entrenado con fotogramas de una sola sesión y un único anotador; probable degradación ante cambios de iluminación, cámara o escena.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que lo integre y su distribución en red; revisar antes de cualquier uso comercial.
- Repositorio marcado como privado y con un único registro de descarga: disponibilidad y mantenimiento no garantizados.
- No hay información sobre sesgos demográficos, alucinación (no aplica a detección) ni limitaciones idiomáticas.
- No debe usarse como base para decisiones automatizadas sin validación adicional en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/CourtRef/ece-253-models
- Repositorio de código del proyecto (rama `member/yuan-lin-contrast`, ruta `workspaces/contrast/experiments/finetune-a-v1/`): no disponible como URL pública en la información proporcionada
- Dataset de entrenamiento `CourtRef/ece-253`: privado, no disponible públicamente
- Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics: https://docs.ultralytics.com
