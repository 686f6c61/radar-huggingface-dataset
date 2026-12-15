# anan19990108/hae-n-ir-htp

## Resumen

HAE Nano IR es un modelo de detección de objetos muy compacto, especializado en la detección de personas en imágenes térmicas en escala de grises de 640 × 512 píxeles. Lo publica el usuario anan19990108 como una conversión y cuantización del checkpoint original `alexshynkarenk0/hae-n-ir-ext-kdf` (concretamente `hae-n-ir-ext-kdf_lwir.onnx`), orientada a despliegue en dispositivos edge con aceleración por NPU/HTP de Qualcomm.

El modelo se distribuye en múltiples formatos (ONNX FP32 e INT8, TFLite FP16 e INT8 y contextos nativos QNN INT8), con pesos que ocupan entre 0,08 MB y 0,36 MB según la variante. El preprocesado de imagen y la decodificación de cajas se ejecutan en el host, mientras que la inferencia de la red se delega al runtime correspondiente (ONNX Runtime, TFLite con delegado QNN o el HTP de Qualcomm).

Su relevancia actual radica en que demuestra un flujo completo de despliegue edge para visión térmica con requisitos de memoria mínimos y latencias sub-milisegundo en el HTP de un QCS8550, lo que lo hace adecuado para aplicaciones de vigilancia, seguridad perimetral o robótica con restricciones severas de cómputo y energía.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de objetos (arquitectura interna no disponible) |
| Parametros totales | No disponible (pesos de 0,08 MB a 0,36 MB según formato) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | FP32, FP16, INT8 (W8A8 QDQ) |
| Idiomas soportados | Inglés (etiqueta de idioma del repo; el modelo es de visión) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un detector de objetos para imágenes térmicas en escala de grises de 640 × 512 píxeles, con una única tarea declarada: detección de personas. La decodificación de cajas utiliza un esquema de "matched plateau decoding" / "matched heatmap decoding" según las mediciones publicadas, lo que sugiere una salida basada en mapas de calor (heatmaps) en lugar de anchors clásicos.

El modelo deriva del checkpoint `hae-n-ir-ext-kdf_lwir.onnx` de `alexshynkarenk0/hae-n-ir-ext-kdf` (revisión `fe90c50eebb6f3afd3d1277d151edff489b84eb5`, licencia MIT). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un detector de objetos). La evaluación publicada se realizó sobre un subconjunto de 100 imágenes de HIT-UAV, lo que indica que el modelo está orientado a escenarios de visión térmica aérea (UAV).

## Capacidades

- Detección de personas en imágenes térmicas (LWIR) en escala de grises de 640 × 512 píxeles.
- Salida de cajas delimitadoras, puntuaciones de confianza e identificadores de clase (según el ejemplo ONNX CPU que escribe `detections.json`).
- Ejecución en dispositivos edge con aceleración por HTP de Qualcomm (QCS8550, HTP v73) mediante QNN.
- Compatibilidad con ONNX Runtime (CPU), TFLite (CPU y delegado QNN) y contextos nativos QNN.
- Cuantización INT8 W8A8 con entradas/salidas en FP32 para reducir el tamaño a 0,08–0,21 MB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión de una sola tarea).

## Casos de uso

- Vigilancia perimetral con cámaras térmicas: el modelo detecta personas en imágenes LWIR de 640 × 512 con un coste de memoria inferior a 0,4 MB, lo que permite integrarlo en cámaras IP con SoC Qualcomm y ejecutar inferencia continua a latencias sub-milisegundo en el HTP.
- Drones de búsqueda y rescate: al estar evaluado sobre HIT-UAV (visión térmica aérea), es adecuado para detectar personas desde UAV en condiciones de baja visibilidad, con la red ejecutándose en el HTP del dron y el preprocesado en el host.
- Robótica móvil con restricciones de energía: la variante TFLite INT8 (0,08 MB) cabe en memoria de un microcontrolador o SoC de bajo consumo, permitiendo detección de personas en tiempo real en robots de interior o exterior.
- Sistemas de seguridad industrial: detección de presencia humana en zonas peligrosas (hornos, maquinaria) mediante cámaras térmicas, con la variante ONNX INT8 ejecutándose en Android o Linux aarch64 sobre QCS8550.
- Integración en pipelines de visión embebida: el formato ONNX FP32 (0,22 MB) permite prototipar en CPU con ONNX Runtime y después desplegar la misma red cuantizada en el HTP sin cambiar la lógica de preprocesado y decodificación.
- Análisis offline de grabaciones térmicas: el ejemplo `infer.py` procesa imágenes individuales y genera `detections.json`, útil para auditoría de grabaciones o generación de datasets etiquetados en entornos con poca luz.
- Aplicaciones de aforo y conteo en interiores con cámaras térmicas: al detectar personas sin depender de la iluminación visible, permite contar ocupantes en pasillos o salas con privacidad mejorada respecto a cámaras RGB.

## Benchmarks y rendimiento

| Métrica | Float baseline | Full INT8 |
|---|---|---|
| AP | 0,2345 | 0,2260 |
| AP50 | 0,4937 | 0,4799 |
| AP75 | 0,2093 | 0,1930 |
| Invoke p50 (ms) | 0,671 | 0,439 |
| Invoke p95 (ms) | 0,679 | 0,446 |

Mediciones sobre el mismo subconjunto de 100 imágenes de HIT-UAV con decodificación de plateau emparejada, en Linux HTP TFLite `Invoke` con 10 warmups. La cuantización INT8 reduce la latencia mediana de 0,671 ms a 0,439 ms (aproximadamente un 35 % menos) con una caída de AP de 0,0085 puntos. Los resultados archivados también cubren las rutas Android INT8 ONNX y nativa.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: inferior a 1 MB para los pesos en todos los formatos (0,08 MB TFLite INT8, 0,13 MB ONNX INT8 / TFLite FP16, 0,21 MB QNN INT8, 0,22 MB ONNX FP32, 0,36 MB QNN context). El consumo adicional depende del runtime y del búfer de imagen de 640 × 512.
- GPU recomendadas: no requiere GPU; está diseñado para CPU, DSP o NPU/HTP.
- Cabe en GPU consumer: sí, aunque no es su objetivo; cualquier GPU puede ejecutar la variante ONNX con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite (CPU y delegado QNN), QNN nativo en Android/Linux aarch64 sobre QCS8550 HTP v73 con QAIRT 2.47.0.260601.
- Latencia y throughput estimados: p50 de 0,439 ms y p95 de 0,446 ms para la variante INT8 en HTP TFLite (Linux, QCS8550), lo que equivale a más de 2.000 inferencias por segundo en el HTP en condiciones de laboratorio.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los detectores de personas en visión térmica habituales (por ejemplo, variantes de YOLO adaptadas a LWIR) no aparecen referenciados en la ficha del autor, por lo que no es posible establecer una comparativa con datos verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAE Nano IR (este modelo) | No disponible (0,08–0,36 MB de pesos) | No aplica | AP 0,2260 (INT8) en HIT-UAV | MIT | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en detección de personas en imágenes térmicas LWIR en escala de grises de 640 × 512; no es un detector genérico de objetos ni procesa imágenes RGB.
- El AP absoluto es bajo (0,2260 en INT8, 0,2345 en FP32), lo que indica que la precisión es limitada y debe validarse en el escenario de despliegue concreto antes de usarlo en producción.
- La evaluación se realizó sobre solo 100 imágenes de HIT-UAV; el rendimiento en otros dominios (cámaras fijas, interiores, otras resoluciones) no está documentado.
- El preprocesado y la decodificación de cajas se ejecutan en el host, por lo que el coste total del pipeline no está incluido en las latencias de `Invoke` publicadas.
- Las variantes QNN están compiladas para un hardware muy específico (QCS8550, HTP v73, QAIRT 2.47.0.260601); no son portables a otras plataformas sin recompilación.
- La variante TFLite FP16 requiere un delegado QNN coincidente para ejecutarse en HTP.
- No se documentan sesgos conocidos ni riesgos de alucinación (no es un modelo generativo), pero al ser un detector de personas puede verse afectado por sesgos del dataset de entrenamiento original (no documentado).
- La licencia MIT permite uso comercial, pero el modelo base y las licencias de terceros deben revisarse en `THIRD_PARTY_LICENSES.txt` y `NOTICE`.
- El repositorio tiene 0 likes y 175 descargas, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden estar en un repositorio enlazado (`anan19990108/hae-n-ir-htp-onnx-tflite-qnn`) y no en el propio repo principal.

## Enlaces

- Hugging Face (repo principal): https://huggingface.co/anan19990108/hae-n-ir-htp
- Repositorio de artefactos enlazado: https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf
- Checkpoint base (revisión): https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf/blob/fe90c50eebb6f3afd3d1277d151edff489b84eb5/hae-n-ir-ext-kdf_lwir.onnx
- README detallado (revisión): https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn/blob/8d952550af3365d5f6ca80a4765fafc63b5a7e2a/README.md
- Resultados completos: https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- Configuración: https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn/blob/main/config.json
- Sumas SHA256: https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn/blob/main/SHA256SUMS
