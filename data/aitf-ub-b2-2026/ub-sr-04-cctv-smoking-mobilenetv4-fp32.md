# aitf-ub-b2-2026/ub-sr-04-cctv-smoking-mobilenetv4-fp32

## Resumen

UB-SR-04 es un clasificador de imagen binario especializado en la detección de conductas de fumar en secuencias de CCTV. Lo desarrolla el equipo 4 (`ub-sr-04`) en el marco del programa AITF Komdigi en colaboración con la Universidad de Brawijaya (lote 2, 2026), y está pensado para el sistema de analítica de vídeo del programa de escuelas Sekolah Rakyat. El modelo no procesa el fotograma completo: se activa bajo demanda cuando un modelo de estimación de pose detecta que la muñeca de una persona se aproxima a su cara, y solo entonces clasifica recortes cuadrados de la zona mano-boca.

Técnicamente es un MobileNetV4-conv-small preentrenado en ImageNet, con el backbone congelado y una cabeza logística ligera entrenada para la tarea. El checkpoint pesa 9,8 MB, tiene 2,50 millones de parámetros y consume 0,38 GFLOPs por recorte de 224×224, lo que lo hace apto para ejecución en CPU junto al resto del pipeline. La decisión final se toma agregando los dos recortes con mayor puntuación dentro de una ventana o clip, con un umbral de 0,6206.

Su relevancia radica en el diseño de eficiencia: al condicionar la inferencia a la detección de pose, el coste en CPU es nulo cuando no hay movimiento de mano hacia la cara, y el coste por recorte es de 8,2 ms en FP32 con 8 hilos. Es un ejemplo de modelo de visión pequeño y acoplado a un pipeline, más que un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4-conv-small (backbone congelado preentrenado en ImageNet) + cabeza logística |
| Parámetros totales | 2,50 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen) |
| Tipos de cuantización | FP32 únicamente; no se ha cuantizado a INT8 |
| Idiomas soportados | `id` (indonesio), según metadatos; la tarea es visual, no lingüística |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`), checkpoint `smoking_mobilenetv4_v2.0.0-rc1.pt` |

## Arquitectura y entrenamiento

El modelo parte de `mobilenetv4_conv_small.e2400_r224_in1k` de `timm` (versión 1.0.30, licencia Apache-2.0), una CNN ligera de la familia MobileNetV4 (Qin et al., 2024). El backbone se mantiene congelado con los pesos de ImageNet y sobre él se entrena una cabeza logística independiente para la clase "merokok" (fumar), almacenada en el checkpoint bajo `heads["merokok"]` con sus pesos `w` y `b`. La entrada es un recorte cuadrado centrado en `(nose_x, nose_y + 0.045 × box_h)` con lado `0.39 × box_h`, redimensionado con letterbox a 224×224 RGB y normalizado con media y desviación típica de ImageNet.

El pipeline genera hasta 8 recortes por ventana o clip, calcula la probabilidad sigmoide de cada uno y promedia las dos puntuaciones más altas; si el resultado es mayor o igual a 0,6206, la ventana se marca como positiva. Si no se genera ningún recorte, el estado es `skipped` con motivo `no_hand_mouth_crop`, no negativo. No se documenta el volumen de datos de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF o DPO; la evaluación se realizó sobre clips sintéticos con etiquetas en borrador y una sola semilla.

## Capacidades

- Clasificación binaria de conducta de fumar a partir de recortes de imagen de la zona mano-boca.
- Activación condicionada por un modelo de pose externo: solo se invoca cuando la distancia muñeca-nariz es menor que `0.18 × altura de la caja de la persona` y las confianzas de nariz y muñeca superan 0,5.
- Agregación multi-recorte con umbral calibrado (0,6206) para reducir falsos positivos a nivel de ventana.
- Ejecución en CPU con latencia de 8,2 ms por recorte en FP32 con 8 hilos.
- Integración con `timm` y PyTorch; el checkpoint incluye un manifiesto `manifest.json` con checksums SHA-256 y configuración de preprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto: es un clasificador de imagen acotado a una tarea.

## Casos de uso

- Monitorización de zonas escolares: el clasificador se integra en el sistema de analítica de CCTV de Sekolah Rakyat para emitir alertas cuando se detecta conducta de fumar en áreas vigiladas, activándose solo tras la señal del modelo de pose.
- Filtrado previo en pipelines de vídeo de bajo coste: al no consumir CPU cuando no hay gesto mano-cara, permite desplegar analítica sobre muchas cámaras con hardware modesto.
- Alertas con umbral configurable: el backend puede subir el umbral por encima de 0,6206 o combinar la señal con reglas adicionales para reducir falsos positivos en escenas con comida o bebida.
- Investigación y prototipado en visión aplicada: sirve como referencia de arquitectura backbone congelado más cabeza ligera para tareas de detección de conductas concretas.
- Auditoría y trazabilidad: el manifiesto con checksums y la configuración de preprocesado facilitan la verificación de integridad del modelo en despliegues institucionales.
- Evaluación comparativa de detectores de pose: los resultados publicados muestran cómo cambia el F1 del clasificador según el modelo de pose que alimenta los recortes (26s INT8, 26n INT8, 26s FP32).
- Docencia y experimentación con `timm`: el código de ejemplo permite cargar el backbone y la cabeza por separado y reproducir la agregación de puntuaciones.

## Benchmarks y rendimiento

Evaluación out-of-fold con 5 particiones por ubicación de cámara sobre clips sintéticos (24 positivos y 145 negativos, una semilla, etiquetas en borrador):

| Configuración de pose (3 FPS) | F1 de fumar | Tiempo de CPU por recorte |
|---|---:|---:|
| Pose 26s INT8 | 0,79 | 8,2 ms (PyTorch FP32, 8 hilos) |
| Pose 26n INT8 | 0,82 | 8,2 ms (PyTorch FP32, 8 hilos) |
| Pose 26s FP32 | 0,71 | 8,2 ms (PyTorch FP32, 8 hilos) |
| Baseline WS3 (recortes de cuerpo completo) | 0,23 (92 % de falsos positivos) | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica en el uso previsto; el modelo está diseñado para inferencia en CPU. En GPU, el checkpoint de 9,8 MB ocupa un espacio despreciable.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch puede ejecutarlo, pero el diseño apunta a CPU.
- GPU de consumo: cabe en cualquier GPU de consumo, aunque no aporta ventaja frente a la CPU para esta carga.
- Despliegue: PyTorch con `timm` 1.0.30; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput: 8,2 ms por recorte en CPU con 8 hilos; menos del 1 % de la carga total de CPU del sistema según el autor.
- Almacenamiento: repositorio de 0,0 GB según Hugging Face; checkpoint de 9,8 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UB-SR-04 (este modelo) | 2,50 M | recortes 224×224 | F1 0,71-0,82 según pose | other | Hugging Face |
| Baseline WS3 (recortes de cuerpo completo) | no disponible | recortes de cuerpo completo | F1 0,23 (92 % FA) | no disponible | no disponible |
| MobileNetV4-conv-small base (ImageNet) | ~2,5 M (backbone) | 224×224 | no aplica a esta tarea | Apache-2.0 | `timm` |

No se dispone de comparaciones con otros clasificadores de detección de tabaquismo en la información proporcionada.

## Limitaciones y advertencias

- Falsos positivos conocidos: comer y beber pueden parecer muy similares a fumar a resolución de CCTV; el fixture `smoking-drinking-02` obtiene una puntuación de 0,710. Se recomienda un umbral más estricto o reglas de agregación en el backend.
- Evaluación limitada: solo sobre clips sintéticos con etiquetas en borrador y una semilla; no se ha calibrado con grabaciones de campo operativas.
- Dependencia del modelo de pose: el rendimiento varía notablemente según el detector que alimenta los recortes (F1 de 0,71 a 0,82), por lo que el resultado final no es atribuible solo a este clasificador.
- Licencia "other": no se detallan los términos de uso comercial; es necesario revisar las condiciones del autor antes de un despliegue en producción.
- Sin cuantización INT8: el autor no la aplicó por ser ya muy ligero; no hay datos de rendimiento en otras precisiones.
- Cobertura de idioma declarada `id`, aunque la tarea es visual; no hay capacidades de texto, razonamiento ni multilingüismo.
- Riesgo de sesgo no evaluado: no se documenta la diversidad demográfica, de iluminación o de ángulos de cámara del conjunto de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-smoking-mobilenetv4-fp32
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Paper de MobileNetV4 (Qin et al., 2024): https://arxiv.org/abs/2404.10518
