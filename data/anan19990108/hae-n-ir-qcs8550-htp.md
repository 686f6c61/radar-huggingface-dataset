# anan19990108/hae-n-ir-qcs8550-htp

## Resumen

HAE Nano IR es un modelo de detección de objetos ultraligero especializado en la detección de personas en imágenes térmicas en escala de grises de 640 × 512 píxeles. Lo publica el usuario anan19990108 como derivado cuantizado y empaquetado del checkpoint `hae-n-ir-ext-kdf_lwir.onnx` de alexshynkarenk0/hae-n-ir-ext-kdf, bajo licencia MIT.

Su relevancia radica en el despliegue en el borde (edge AI): el repositorio distribuye el mismo modelo en múltiples formatos (ONNX FP32 e INT8, TFLite FP16 e INT8, y contextos nativos QNN para el HTP del Qualcomm QCS8550), con pesos que van de 0,08 MB a 0,36 MB. El preprocesado de imagen y la decodificación de cajas se ejecutan en el host, mientras que la inferencia se delega al acelerador HTP del SoC o a CPU.

El modelo está pensado para escenarios de visión térmica de bajo consumo (vigilancia, robótica, drones), donde el tamaño reducido y la cuantización W8A8 permiten latencias por debajo del milisegundo en el HTP del QCS8550.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de objetos (arquitectura concreta no disponible; el repo distribuye el grafo en ONNX, TFLite y QNN) |
| Parametros totales | No disponible (el checkpoint FP32 ONNX ocupa 0,22 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite), W8A8 INT8 con QDQ (ONNX y TFLite), INT8 nativo QNN |
| Idiomas soportados | No aplica (detección visual); la metadata declara `en` |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`, `context_int8.bin`) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna (tipo de backbone, cabeza de detección o mecanismo de decodificación) ni sobre el proceso de entrenamiento del checkpoint base `alexshynkarenk0/hae-n-ir-ext-kdf`. La model card solo indica que el modelo detecta personas en imágenes térmicas LWIR de 640 × 512 en escala de grises, que el preprocesado y la decodificación de cajas se ejecutan en el host y que el checkpoint upstream es `hae-n-ir-ext-kdf_lwir.onnx` (revisión `fe90c50eebb6f3afd3d1277d151edff489b84eb5`).

La aportación técnica de este repositorio es el empaquetado y la cuantización para el HTP del Qualcomm QCS8550 (HTP v73) con QAIRT 2.47.0.260601: se ofrecen variantes W8A8 con QDQ para ONNX Runtime (QNN EP) y TFLite (delegado QNN), además de contextos nativos QNN específicos del objetivo. La cuantización reduce el tamaño del modelo de 0,22 MB (FP32) a 0,08 MB (TFLite INT8) y 0,13 MB (ONNX INT8) manteniendo E/S en FP32.

## Capacidades

- Detección de personas en imágenes térmicas en escala de grises de 640 × 512 píxeles.
- Salida de cajas delimitadoras, puntuaciones de confianza e identificadores de clase (el ejemplo ONNX escribe `boxes`, `scores` y `class IDs` en `detections.json`).
- Inferencia en CPU (ONNX Runtime, TFLite) y aceleración en el HTP del QCS8550 mediante QNN.
- Ejecución en Android (contextos QNN, ONNX INT8 con QNN EP) y Linux aarch64 (TFLite INT8 con delegado QNN).
- No dispone de capacidades de lenguaje, tool calling, agentes, visión general ni audio: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia perimetral con cámaras térmicas: el modelo detecta personas en imágenes LWIR de 640 × 512 con un peso inferior a 0,4 MB, lo que permite integrarlo en dispositivos de bajo consumo sin renunciar a la detección en condiciones de poca luz.
- Drones y robótica de búsqueda y rescate: la variante TFLite INT8 (0,08 MB) y el contexto QNN nativo (0,21 MB) se despliegan en el HTP del QCS8550 con latencias de invocación de 0,44 ms (p50) en el subconjunto evaluado, adecuadas para procesar vídeo térmico en tiempo real.
- Cámaras inteligentes con SoC Qualcomm: el contexto QNN específico para HTP v73 con QAIRT 2.47 permite ejecutar la inferencia íntegramente en el acelerador, liberando la CPU para el preprocesado y la decodificación de cajas en el host.
- Sistemas de control de aforo en interiores con poca visibilidad: el modelo detecta personas en imágenes térmicas en escala de grises, útil en entornos con iluminación nula o humo.
- Integración en pipelines de visión en Android: los ejemplos de Android (flotante e INT8) documentan cómo cargar el modelo con el delegado QNN y ejecutar la detección en dispositivos QCS8550.
- Prototipado rápido en CPU: la variante ONNX FP32 (0,22 MB) se ejecuta con ONNX Runtime en CPU y sirve como referencia para validar el pipeline de preprocesado y decodificación antes de pasar al HTP.

## Benchmarks y rendimiento

Evaluación sobre el mismo subconjunto de 100 imágenes de HIT-UAV con decodificación de plateau emparejada:

| Variante | AP | AP50 | AP75 | Invoke p50 / p95 (ms) |
|---|---|---|---|---|
| Float baseline | 0,2345 | 0,4937 | 0,2093 | 0,671 / 0,679 |
| Full INT8 | 0,2260 | 0,4799 | 0,1930 | 0,439 / 0,446 |

Medición de `Invoke` en TFLite sobre HTP en Linux, con 10 calentamientos y 100 fotogramas de HIT-UAV. Los resultados archivados cubren también las rutas Android INT8 ONNX y nativa.

## Requisitos de hardware

- VRAM/RAM: el modelo ocupa entre 0,08 MB (TFLite INT8) y 0,36 MB (contexto QNN), por lo que la huella de memoria es despreciable; el consumo real depende del runtime y del búfer de la imagen de entrada (640 × 512).
- GPU/SoC recomendados: Qualcomm QCS8550 con HTP v73 y QAIRT 2.47.0.260601 para las variantes QNN y TFLite INT8; CPU para las variantes ONNX y TFLite de referencia.
- GPU de consumo: no aplica; el modelo está orientado a SoCs de borde, no a GPU de escritorio.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite con delegado QNN (Linux aarch64), contextos nativos QNN en Android.
- Latencia: 0,439 ms (p50) y 0,446 ms (p95) para la variante INT8 en HTP; 0,671 ms (p50) y 0,679 ms (p95) para la línea base en coma flotante, según las mediciones del repositorio.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de detección de personas en térmica con empaquetado específico para HTP de Qualcomm. Como referencia del mismo linaje, el checkpoint base `alexshynkarenk0/hae-n-ir-ext-kdf` es el origen del que derivan estas variantes cuantizadas; no se dispone de sus métricas ni de su tamaño en la información disponible.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado para detección de personas en imágenes térmicas LWIR en escala de grises de 640 × 512; no se garantiza su funcionamiento en imágenes RGB, otras resoluciones o dominios distintos.
- Los valores de AP son moderados (AP 0,2260 en INT8, AP50 0,4799), lo que indica una precisión limitada y un riesgo apreciable de falsos positivos y falsos negativos en producción.
- La cuantización INT8 reduce la precisión respecto a la línea base (AP de 0,2345 a 0,2260), por lo que conviene validar el umbral de confianza en el dominio de despliegue.
- Las variantes QNN y TFLite INT8 están vinculadas a versiones concretas de QAIRT (2.47.0.260601), HTP v73 y TFLite C 2.11.1; otras versiones o SoCs pueden requerir recompilación.
- La licencia MIT permite uso comercial, pero el repositorio incluye `NOTICE` y `THIRD_PARTY_LICENSES.txt` que deben revisarse antes de redistribuir.
- No se documentan sesgos demográficos ni condiciones de entrenamiento; la evaluación se limita a 100 imágenes de HIT-UAV.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/hae-n-ir-qcs8550-htp
- Checkpoint base: https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf
- Checkpoint upstream `hae-n-ir-ext-kdf_lwir.onnx`: https://huggingface.co/alexshynkarenk0/hae-n-ir-ext-kdf/blob/fe90c50eebb6f3afd3d1277d151edff489b84eb5/hae-n-ir-ext-kdf_lwir.onnx
- Repositorio de artefactos ONNX/TFLite/QNN: https://huggingface.co/anan19990108/hae-n-ir-htp-onnx-tflite-qnn
- Resultados completos de evaluación (referenciados en la model card): `./evaluation/results.json`
