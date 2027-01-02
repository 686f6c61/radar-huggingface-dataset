# berkimren/grapevine-bunch-detection-yolo11s-640-v1

## Resumen

El modelo `grapevine-bunch-detection-yolo11s-640-v1`, desarrollado por el usuario de Hugging Face `berkimren`, es un detector de objetos basado en la arquitectura YOLO11 en su variante "small" (YOLO11s) de Ultralytics, especializado en la detección de racimos de uva en viñedos. Resuelve una tarea concreta de visión por computador aplicada a viticultura: localizar racimos de uva en fotografías tomadas con teléfono móvil, con una única clase de detección (`grape_bunch`).

El modelo fue entrenado desde pesos preentrenados en COCO a una resolución de 640 píxeles durante un máximo de 100 épocas sobre una sola GPU, empleando un conjunto de datos propio y reorganizado por bloques temporales de captura. Su relevancia radica en ser un punto de partida reproducible y ligero para tareas de agricultura de precisión, con métricas declaradas por el autor de 95,3 % de mAP@50 y 81,3 % de mAP@50-95.

Al tratarse de un modelo pequeño de detección, está pensado para inferencia rápida en equipos modestos, con miras a su despliegue en escenarios de campo como estimación de cosecha o seguimiento de maduración de la uva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una sola etapa |
| Parámetros totales | no disponible (variante "small" de YOLO11; cifra exacta no declarada) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, ventana no textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea YOLO11s, la variante "small" de la familia YOLO11 de Ultralytics, un detector de objetos de una sola etapa basado en redes convolucionales con cuello de agregación de características. La resolución de entrada durante el entrenamiento e inferencia es de 640 × 640 píxeles, y se partió de pesos preentrenados en COCO para acelerar la convergencia.

El entrenamiento se realizó durante hasta 100 épocas sobre una sola GPU en la plataforma EVREN. El conjunto de datos empleado es `berkimren/grapevine-bunch-detection-yolo` (CC BY 4.0), derivado del dataset original de Isabel Pinheiro publicado en Zenodo (DOI 10.5281/zenodo.7717055). Este conjunto consta de 903 fotografías tomadas con teléfono (540 × 720 px) con un total de 1.051 cajas anotadas; de las 10.010 imágenes originales de la fuente, 9.107 eran aumentadas, y el autor conservó únicamente las originales. Dado que fotografías consecutivas similares quedaban repartidas entre distintos subconjuntos en la partición original, se generó una nueva partición en 57 bloques por instante de captura, dando lugar a 650 imágenes de entrenamiento, 130 de validación y 123 de test. Algunos racimos en segundo plano no están etiquetados, lo que conviene tener en cuenta al interpretar las métricas.

## Capacidades

- Detección de objetos de una única clase (`grape_bunch`) mediante cajas delimitadoras.
- Inferencia sobre fotografías de viñedo, incluyendo imágenes de teléfono móvil a resolución moderada.
- Salida de cajas con puntuaciones de confianza y visualización integrada mediante Ultralytics.
- Procesamiento en lotes y por lotes de imágenes mediante la API de Ultralytics (`model.predict`).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- **Estimación de cosecha en campo:** el modelo localiza y cuenta racimos de uva en fotografías tomadas por el viticultor; con 95,3 % de mAP@50 sobre el conjunto de validación, permite obtener un recuento aproximado que sirva de base para estimar el rendimiento por parcela.
- **Seguimiento de maduración:** integrado en una aplicación móvil, el detector permite fotografiar periódicamente los mismos sarmientos y registrar el número y tamaño de racimos a lo largo de la campaña, apoyando decisiones de vendimia.
- **Cosecha selectiva asistida:** embarcado en un dispositivo con cámara (Raspberry Pi o dron de bajo coste) para señalizar racimos maduros o a recolectar, aprovechando la ligereza del modelo YOLO11s.
- **Análisis retrospectivo de parcelas:** procesamiento por lotes de archivos fotográficos históricos para construir series temporales de detecciones y detectar zonas de baja productividad.
- **Punto de partida para ajuste fino:** base preentrenada para fine-tuning en otras variedades o condiciones de iluminación, al proporcionar una arquitectura Ultralytics estándar y un flujo de entrenamiento reproducible.
- **Control de calidad en bodega o campo:** verificación rápida de la presencia de racimos en imágenes de recepción o de inspección mediante API Python sencilla (`YOLO(...).predict(...)`).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index, no verificados externamente):

| Métrica | Valor |
|---|---|
| mAP@50 (box) | 0,95306 (95,3 %) |
| mAP@50-95 (box) | 0,8132 (81,3 %) |
| Precision (declarada en model card) | 92,8 % |
| Recall (declarado en model card) | 91,6 % |

Rendimiento por clase (según model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| grape_bunch | 95,3 % | 92,8 % | 91,6 % |

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible como cifra oficial; por tratarse de un YOLO11s a 640 px, cabe esperar un consumo bajo (del orden de 1-2 GB en FP32, inferior en FP16), si bien el dato no está declarado.
- **GPU recomendadas:** entrenamiento realizado en una única GPU (modelo no especifica cuál); para inferencia se recomienda cualquier GPU consumer con soporte CUDA (por ejemplo, RTX 3060 o superior) o incluso CPU en escenarios de baja cadencia.
- **¿Cabe en GPU consumer?** Sí, al ser una variante "small" de YOLO11 diseñada para equipos modestos, aunque el fabricante no aporta una tabla de compatibilidad concreta.
- **Opciones de despliegue:** paquete `ultralytics` (PyTorch) con pesos `best.pt`; exportación a formatos adicionales (ONNX, TensorRT, CoreML, TFLite) mediante las utilidades propias de Ultralytics, aunque no se declara explícitamente en la model card cuáles están validadas.
- **Latencia y throughput estimados:** no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos oficiales entre este modelo y otros detectores de racimos de uva en la información proporcionada.

| Modelo | Parámetros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grapevine-bunch-detection-yolo11s-640-v1 | no disponible (variante small) | no aplica | 0,95306 (declarado) | AGPL-3.0 | Hugging Face |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos de los datos:** el conjunto de entrenamiento contiene únicamente 903 fotografías reales tomadas con teléfono en condiciones concretas de iluminación y variedad de uva; el rendimiento puede degradarse frente a otras variedades, condiciones de luz, cámaras o resoluciones.
- **Etiquetado incompleto:** la model card reconoce que algunos racimos en segundo plano no están anotados, por lo que los falsos positivos en esas zonas podrían estar subestimados y las métricas pueden ser optimistas respecto al uso real.
- **Riesgo de alucinación:** como todo detector, puede generar cajas falsas sobre texturas, hojas o sombras con apariencia de racimo, especialmente con umbrales de confianza bajos.
- **Alcance limitado:** se trata de una única clase (`grape_bunch`); no reconoce variedad, estado de madurez ni estado sanitario.
- **Idioma:** no aplica (modelo de visión); no ofrece capacidades lingüísticas.
- **Licencia:** los pesos están bajo **AGPL-3.0** por haberse producido con Ultralytics YOLO; el uso comercial requiere licencia Enterprise de Ultralytics. El dataset subyacente está bajo CC BY 4.0, lo que obliga a citar al autor del dataset (Isabel Pinheiro, 2023) en caso de reutilización.
- **Aviso de producción:** conviene validar el modelo con imágenes propias antes de cualquier despliegue operativo; las métricas son declaradas por el autor y no verificadas de forma independiente.

## Enlaces

- Hugging Face del modelo: [berkimren/grapevine-bunch-detection-yolo11s-640-v1](https://huggingface.co/berkimren/grapevine-bunch-detection-yolo11s-640-v1)
- Dataset en Hugging Face: [berkimren/grapevine-bunch-detection-yolo](https://huggingface.co/datasets/berkimren/grapevine-bunch-detection-yolo)
- Dataset original en Zenodo: [https://doi.org/10.5281/zenodo.7717055](https://doi.org/10.5281/zenodo.7717055)
- Plataforma de entrenamiento EVREN: [https://evren.ssyz.org.tr/models/u9f8927a84422/bagda-uzum-salkimi-tespiti-yolo11s](https://evren.ssyz.org.tr/models/u9f8927a84422/bagda-uzum-salkimi-tespiti-yolo11s)
