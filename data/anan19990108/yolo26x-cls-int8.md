# anan19990108/yolo26x-cls-int8

## Resumen

YOLO26X classification INT8 es una versión cuantizada a 8 bits del clasificador de imágenes YOLO26X de Ultralytics, publicada por el usuario anan19990108. El modelo realiza clasificación de imágenes a 224×224 sobre las 1.000 clases de ImageNet y se distribuye en tres formatos de despliegue: ONNX, TFLite y un contexto nativo QNN para aceleradores HTP de Qualcomm. La cuantización es W8A8 (pesos y activaciones en entero de 8 bits) con entrada RGB entera y salida de logits cuantizados en lugar de probabilidades.

El modelo está pensado para inferencia en el borde (edge) sobre hardware Qualcomm, con latencias de milisegundos por imagen y una precisión Top-1/Top-5 que se mantiene a menos de un punto porcentual del modelo FP32 original en los conjuntos evaluados. Su relevancia radica en que ofrece un contrato de salida en logits enteros que preserva el orden Top-5 incluso con puntuaciones pequeñas, algo que se pierde al cuantizar la Softmax final.

El repositorio ocupa 0,2 GB e incluye los pesos en tres formatos, un `config.json` con las 1.000 etiquetas, nombres de tensores, formas, escalas y puntos cero, así como scripts de ejemplo y de reconstrucción. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificación de imágenes (familia YOLO26 de Ultralytics, variante X) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224×224) |
| Tipos de cuantizacion | INT8 (W8A8: pesos y activaciones de 8 bits, sesgo y acumulación en INT32) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (28,92 MiB), TFLite (28,97 MiB), contexto QNN nativo (28,81 MiB) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint oficial del clasificador YOLO26X de Ultralytics (release v8.4.0, SHA-256 `ee88a0c71e9596cdfdbb71892725929cb4489b874d24fb581d20bffe79724386`). La arquitectura es la red de clasificación de la familia YOLO26 en su variante X, operando sobre recortes RGB de 224×224 y prediciendo las 1.000 clases de ImageNet. No se dispone de datos sobre el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste como RLHF o DPO, ya que se trata de un modelo de visión y la información proporcionada no los detalla.

La innovación técnica principal es la cuantización W8A8 con un contrato de salida en logits enteros. El modelo elimina la cuantización terminal de Softmax/probabilidad y devuelve logits cuantizados: el decodificado se realiza como `(code − zero_point) × scale`, ordenando los códigos de forma descendente y rompiendo empates por ID de clase. Esto preserva el orden Top-5 en puntuaciones pequeñas. La entrada es RGB entera: UINT8 en ONNX y QNN, e INT8 menos 128 en TFLite, en formato NHWC. El `config.json` documenta las 1.000 etiquetas, los nombres exactos de tensores, formas, escalas y puntos cero. El contexto QNN nativo es específico de target (SoC ID 603, QTI Linux AArch64, QAIRT 2.47).

## Capacidades

- Clasificación de imágenes a 224×224 sobre las 1.000 clases de ImageNet.
- Inferencia cuantizada a 8 bits (W8A8) con salida de logits enteros que preserva el orden Top-5.
- Tres formatos de despliegue: ONNX (con QDQ y EP de QNN validado en Linux), TFLite (con delegate de QNN validado en Linux) y contexto QNN nativo para HTP.
- Ejecución en CPU mediante backends de ONNX y TFLite, y ejecución acelerada en HTP de Qualcomm en Linux AArch64.
- Scripts de ejemplo para clasificar imágenes locales (`examples/classify.py`) y para el flujo nativo HTP (`examples/run-native.sh`).
- Instrucciones de reconstrucción para reproducir los grafos ONNX y TFLite a partir de artefactos fijados.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, al ser un modelo de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con acelerador Qualcomm: el modelo se despliega como contexto QNN nativo sobre HTP (SoC ID 603) y clasifica imágenes en aproximadamente 1,7–4,8 ms p95 según el runtime, adecuado para cámaras y dispositivos móviles con presupuesto de latencia muy ajustado.
- Filtrado y enrutado previo en pipelines de visión: usar la clasificación Top-5 para decidir qué modelo más pesado (detección, segmentación) aplicar después, reduciendo cómputo en imágenes que no requieren procesamiento adicional.
- Moderación y etiquetado automático de contenido: clasificar lotes de imágenes en servidores CPU con ONNX o TFLite para asignar etiquetas ImageNet y alimentar sistemas de búsqueda o catalogación.
- Integración en aplicaciones móviles Android mediante TFLite: el formato TFLite (28,97 MiB) con entrada INT8 permite empaquetar el clasificador en apps con el delegate de QNN en Linux y backends CPU en el resto de plataformas.
- Verificación de precisión en producción: el contrato de logits enteros permite reproducir el orden Top-5 sin pérdida de resolución en puntuaciones pequeñas, útil en sistemas que necesitan rankings fiables en colas largas de clases.
- Prototipado e investigación en cuantización: el repositorio incluye `evaluation/results.json`, scripts de reconstrucción y `SHA256SUMS`, lo que facilita reproducir las mediciones de precisión y latencia y comparar contratos de despliegue entre ONNX, TFLite y QNN nativo.
- Clasificación en entornos sin GPU: los ejemplos de Python usan backends CPU de ONNX y TFLite, permitiendo ejecutar el clasificador en máquinas convencionales con un peso de menos de 30 MiB por formato.

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, prediciendo las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,87% / 88,25% | 68,59% / 88,12% | 68,74% / 88,14% | 68,59% / 88,12% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,50% / 94,16% | 76,42% / 94,13% | 76,47% / 94,00% | 76,42% / 94,13% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 84,91% / 97,34% | 84,78% / 97,39% | 84,85% / 97,36% | 84,78% / 97,39% |

Cada runtime queda a menos de un punto porcentual de FP32 en cada métrica y distribución. Threshold0.7 y TopImages son subconjuntos disjuntos fijos; TopImages se evaluó tras superar las dos puertas anteriores. El solapamiento con el entrenamiento upstream es desconocido y estos no son resultados oficiales de validación de ImageNet.

Latencia en Linux (JPEG a Top-5, p95):

| Runtime | p95 | Referencia p95 | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,409 ms | 2,564 ms | 6,03% |
| TFLite QNN delegate | 1,666 ms | 1,742 ms | 4,32% |
| QNN nativo | 4,816 ms | 5,087 ms | 5,32% |

Mediciones emparejadas del mismo checkpoint en Linux: orden ABBABAAB, diez calentamientos, 500 imágenes por ejecución, core 7; mediana de cuatro valores p95 por brazo. Incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia en HTP y ranking; excluye lecturas de fichero e inicialización. Los pesos y activaciones se ejecutan como W8A8 en HTP con sesgo/acumulación INT32; la decodificación de imagen y el ranking se ejecutan en el host. Las mediciones de potencia, térmica y memoria no están disponibles.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; cada formato pesa entre 28,81 y 28,97 MiB, por lo que el consumo de memoria es reducido y compatible con dispositivos de borde.
- GPU recomendadas: no se especifican GPU de escritorio; el despliegue validado es sobre acelerador HTP de Qualcomm (SoC ID 603, QTI Linux AArch64, QAIRT 2.47) y backends CPU de ONNX y TFLite.
- Compatibilidad con GPU de consumo: no disponible; no se reportan pruebas en RTX 4090, A100, H100 ni similares.
- Opciones de despliegue: ONNX Runtime con QNN EP, TFLite con delegate de QNN, QNN nativo (contexto `.bin` específico de target) y backends CPU de ONNX/TFLite mediante los ejemplos de Python.
- Latencia y throughput: p95 de 1,666 ms (TFLite QNN delegate), 2,409 ms (ONNX QNN EP) y 4,816 ms (QNN nativo) por imagen en Linux, de JPEG a Top-5. El throughput no se reporta de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26X classification INT8 (este) | no disponible | imagen 224×224 | 68,59–68,74% Top-1 en ImageNetV2 MatchedFrequency | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLO26X classification FP32 (Ultralytics) | no disponible | imagen 224×224 | 68,87% Top-1 en ImageNetV2 MatchedFrequency | AGPL-3.0 | Ultralytics assets v8.4.0 |
| Otras variantes YOLO26 de clasificación (n, s, m, l) | no disponible | imagen 224×224 | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos comparativos con otros clasificadores cuantizados de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de un clasificador ImageNet, hereda los sesgos de las clases y del dataset de entrenamiento upstream.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la clasificación puede asignar etiquetas incorrectas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: la entrada es una imagen RGB de 224×224; no hay soporte de texto ni multilingüismo. El modelo solo produce etiquetas de las 1.000 clases de ImageNet.
- Restricciones de licencia: AGPL-3.0, lo que impone obligaciones de copyleft en el uso y distribución; revisar las notas de terceros (`THIRD_PARTY_LICENSES.txt`) antes de uso comercial.
- El contexto QNN nativo es específico de target (SoC ID 603, QAIRT 2.47) y no es portable a otros aceleradores sin reconstrucción.
- La salida son logits cuantizados, no probabilidades; cualquier umbral o calibración debe aplicarse tras decodificar con `(code − zero_point) × scale`.
- Los resultados de precisión no son oficiales de ImageNet y el solapamiento con el entrenamiento upstream es desconocido.
- Las mediciones de potencia, térmica y memoria no están disponibles.
- El modelo se validó en Linux AArch64 con QNN; el soporte en otras plataformas se limita a los backends CPU de ONNX y TFLite.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26x-cls-int8
- Repositorio del paquete (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO26X classifier (Ultralytics v8.4.0): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26x-cls.pt
- Detalles de evaluación: archivo `evaluation/results.json` en el repositorio
- Instrucciones de reconstrucción: archivo `examples/rebuild/README.md` en el repositorio
