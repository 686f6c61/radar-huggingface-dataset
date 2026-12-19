# aitf-ub-b2-2026/ub-sr-04-cctv-smoking-mobilenetv4-fp32

## Resumen

UB-SR-04 es un clasificador binario de imagen especializado en detectar si una persona está fumando en secuencias de CCTV. Lo desarrolla el equipo 4 (`ub-sr-04`) del programa AITF Komdigi × Universitas Brawijaya Batch 2 (2026), en el marco de un proyecto de analítica de vídeo para escuelas («Sekolah Rakyat»). El modelo se apoya en el backbone MobileNetV4-conv-small de `timm` (congelado, preentrenado en ImageNet) al que se añade una cabeza logística entrenada para la tarea de tabaquismo.

Su relevancia práctica radica en el diseño orientado a coste computacional: el clasificador no se ejecuta sobre cada fotograma, sino únicamente cuando un modelo de pose previo detecta que la muñeca de una persona se aproxima a la cara (distancia muñeca-nariz inferior a 0,18 veces la altura de la caja de la persona, con confianza superior a 0,5 en nariz y muñeca). Cuando no se activa, el coste de CPU es de 0 ms. El checkpoint pesa 9,8 MB, tiene 2,50 M de parámetros y requiere 0,38 GFLOPs por recorte de 224×224, lo que lo hace apto para despliegue en CPU en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4-conv-small (backbone congelado preentrenado en ImageNet) + cabeza logística lineal |
| Parametros totales | 2,50 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imagen) |
| Tipos de cuantizacion | FP32 (no se ha cuantizado a INT8) |
| Idiomas soportados | `id` (indonesio), según metadatos; la tarea es de visión, no lingüística |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`, checkpoint FP32 de 9,8 MB) |

## Arquitectura y entrenamiento

El modelo emplea el backbone `mobilenetv4_conv_small.e2400_r224_in1k` de `timm` (versión 1.0.30, licencia Apache-2.0), con los pesos congelados y sin fine-tuning del backbone. Sobre las características extraídas se entrena una única cabeza logística (`heads["merokok"]`) con pesos `w` y sesgo `b`, aplicada tras la proyección del backbone sin clases (`num_classes=0`). El coste por inferencia es de 0,38 GFLOPs por recorte de 224×224 y 2,50 M de parámetros totales.

El pipeline de entrada recibe hasta 8 recortes cuadrados de la zona de mano y boca extraídos del fotograma original, centrados en `(nose_x, nose_y + 0,045 × box_h)` con lado `0,39 × box_h`, redimensionados con letterbox a 224×224 RGB y normalizados con estadísticas de ImageNet (`mean=[0.485, 0.456, 0.406]`, `std=[0.229, 0.224, 0.225]`). La decisión final promedia las dos puntuaciones más altas de los recortes de un clip o ventana y declara positivo si el resultado es mayor o igual que 0,6206. Si no se activa ningún recorte, el estado es `skipped` (`no_hand_mouth_crop`), que no equivale a negativo.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO (no aplicables a una tarea de clasificación de imagen). La evaluación se realizó con validación cruzada out-of-fold de 5 pliegues por ubicación de cámara sobre clips sintéticos (24 positivos y 145 negativos, una semilla, etiquetas en borrador).

## Capacidades

- Clasificación binaria de imagen para detección de tabaquismo en recortes de CCTV.
- Activación condicionada por un modelo de pose externo (gesto de mano hacia la cara), lo que reduce el coste computacional a 0 ms cuando no hay disparador.
- Agregación multi-recorte: combina hasta 8 recortes por clip o ventana promediando los dos scores más altos.
- Estado explícito de omisión (`skipped`) cuando no se generan recortes, diferenciado del negativo.
- Inferencia en CPU con 8,2 ms por recorte en FP32 con 8 hilos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá de la tarea visual.

## Casos de uso

- Monitorización de zonas escolares: integrado en un pipeline de CCTV con un detector de pose (por ejemplo, Pose 26n INT8), el modelo se dispara solo cuando se detecta el gesto de llevar la mano a la boca, permitiendo alertas de tabaquismo con F1 de 0,82 en clips sintéticos.
- Analítica de vídeo en dispositivos de borde: con 2,50 M de parámetros y 0,38 GFLOPs por recorte, cabe en CPU de bajo consumo y puede ejecutarse en grabadores o mini-PC sin GPU dedicada.
- Filtrado previo en revisiones manuales: el modelo prioriza clips sospechosos para que un operador humano revise solo los positivos, reduciendo el volumen de revisión frente a un clasificador sobre cuerpo completo (baseline WS3 con F1 de 0,23 y 92 % de falsos positivos).
- Detección de infracciones en espacios regulados: aplicable a zonas donde fumar está prohibido, siempre que se combine con reglas de agregación en el backend para mitigar confusiones con comer o beber.
- Investigación en visión aplicada: sirve como ejemplo reproducible de clasificador ligero con backbone congelado y cabeza lineal, útil para comparar estrategias de activación condicionada por pose.
- Prototipado de sistemas de alerta en tiempo real: el umbral de 0,6206 y el promedio de los dos mejores recortes permiten ajustar sensibilidad y especificidad según la tasa de falsos positivos aceptable.
- Auditoría de grabaciones almacenadas: al procesar clips con ventanas de pose a 3 FPS, puede aplicarse a material archivado para localizar episodios de tabaquismo sin requerir GPU.

## Benchmarks y rendimiento

| Configuracion de pose (3 FPS) | F1 tabaquismo | Tiempo CPU por recorte |
|---|---:|---:|
| Pose 26s INT8 | 0,79 | 8,2 ms (PyTorch FP32, 8 hilos) |
| Pose 26n INT8 | 0,82 | 8,2 ms |
| Pose 26s FP32 | 0,71 | 8,2 ms |
| Baseline WS3 (recorte de cuerpo completo) | 0,23 (92 % de falsos positivos) | No disponible |

Los resultados proceden de validación cruzada out-of-fold de 5 pliegues por ubicación de cámara sobre clips sintéticos (24 positivos, 145 negativos, una semilla, etiquetas en borrador). El tiempo por recorte es idéntico en todas las filas (8,2 ms) porque el clasificador se ejecuta siempre en FP32; lo que varía es la calidad de los recortes que genera cada configuración de pose.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo está pensado para CPU (8,2 ms por recorte en FP32 con 8 hilos).
- GPU recomendadas: no disponibles ni necesarias; cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: sí, aunque su despliegue previsto es en CPU; el checkpoint de 9,8 MB cabe en cualquier GPU.
- Opciones de despliegue: PyTorch con `timm` (carga directa del checkpoint `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: 8,2 ms por recorte de 224×224 en PyTorch FP32 con 8 hilos; menos del 1 % de carga de CPU del sistema según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UB-SR-04 (MobileNetV4-conv-small + cabeza) | 2,50 M | Recortes 224×224 | F1 0,82 con Pose 26n INT8 | other | Hugging Face |
| Baseline WS3 (recorte de cuerpo completo) | No disponible | Cuerpo completo | F1 0,23, 92 % de falsos positivos | No disponible | Referencia interna del autor |
| MobileNetV4-conv-small (`timm`, ImageNet) | ~2,4 M (backbone) | 224×224 | Preentrenado en ImageNet; sin cabeza de tabaquismo | Apache-2.0 | `timm` 1.0.30 |

No se dispone de otros clasificadores públicos de tabaquismo en CCTV comparables en la información proporcionada.

## Limitaciones y advertencias

- Confusión con comer y beber: el fixture `smoking-drinking-02` obtiene una puntuación de 0,710, por encima del umbral de 0,6206; se recomienda un umbral más estricto o reglas de agregación de alertas en el backend.
- Evaluación limitada: solo sobre clips sintéticos con etiquetas en borrador y una única semilla; el modelo no está calibrado con grabaciones reales de campo.
- Dependencia del detector de pose: el rendimiento varía notablemente según la configuración de pose (F1 de 0,71 a 0,82), y la activación condicionada puede omitir casos si la pose no detecta el gesto.
- Sin cuantización INT8: el autor no la aplicó por ser ya muy ligero, por lo que no hay cifras de rendimiento en INT8.
- Licencia `other`: no se detallan los términos concretos; debe revisarse antes de uso comercial.
- Riesgo de alucinación no aplicable (es un clasificador, no generativo), pero sí de falsos positivos y negativos en condiciones de baja resolución o iluminación adversa.
- El estado `skipped` no debe interpretarse como negativo en los sistemas que consuman las salidas.

## Enlaces

- Hugging Face: https://huggingface.co/aitf-ub-b2-2026/ub-sr-04-cctv-smoking-mobilenetv4-fp32
- Repositorio `timm`: https://github.com/huggingface/pytorch-image-models
- Artículo MobileNetV4 (Qin et al., 2024): no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
