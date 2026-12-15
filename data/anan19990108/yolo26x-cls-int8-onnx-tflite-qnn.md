# anan19990108/yolo26x-cls-int8-onnx-tflite-qnn

## Resumen

YOLO26X-cls INT8 es una versión cuantizada a 8 bits del clasificador de imágenes YOLO26X de Ultralytics, distribuida en tres formatos de despliegue (ONNX, TFLite y QNN context) para plataformas Linux AArch64 con aceleración HTP de Qualcomm. El modelo clasifica imágenes RGB de 224×224 en las 1.000 clases de ImageNet y devuelve logits crudos cuantizados en lugar de probabilidades, lo que preserva el orden del Top-5 en puntuaciones bajas.

Lo publica el usuario anan19990108 como derivado del checkpoint oficial `yolo26x-cls.pt` (release v8.4.0) de Ultralytics. La relevancia de esta ficha radica en su enfoque de despliegue en el borde: pesos y activaciones W8A8 con entrada entera, validación específica sobre el SDK QAIRT 2.47 y el SoC ID 603, y mediciones de latencia reproducibles sobre Linux con el backend QNN.

El paquete ocupa 0,2 GB en el repositorio e incluye los grafos, el `config.json` con las 1.000 etiquetas y los parámetros exactos de cuantización (escalas y zero points), scripts de ejemplo y manifiestos SHA-256 para verificar la integridad de los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN clasificadora (familia YOLO26, variante X de clasificación); detalles internos no disponibles |
| Parametros totales | no disponible (el grafo cuantizado ONNX ocupa 28,92 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224×224 RGB) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones), bias y acumulación INT32 en HTP |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ), TFLite, QNN context (binario específico de plataforma) |

## Arquitectura y entrenamiento

El modelo parte del clasificador oficial `yolo26x-cls.pt` de Ultralytics, release v8.4.0, con SHA-256 original `ee88a0c71e9596cdfdbb71892725929cb4489b874d24fb581d20bffe79724386`. La arquitectura concreta de la red no se detalla en la información disponible; se sabe que opera sobre entradas RGB de 224×224 en formato NHWC y produce 1.000 logits de clase.

La cuantización se aplica de extremo a extremo: entrada entera (UINT8 en ONNX y QNN, INT8 desplazado −128 en TFLite), pesos y activaciones en 8 bits, y salida en logits enteros. El autor elimina la Softmax terminal y su cuantización de probabilidades para conservar el ordenamiento Top-5; la decodificación se realiza como `(code − zero_point) × scale`, y los empates se rompen por ID de clase ascendente. El contexto QNN nativo está compilado para el SoC ID 603 con QAIRT 2.47 sobre Linux AArch64, e incorpora una corrección de compatibilidad de atención de target respecto al modelo de referencia. Los datos de entrenamiento originales (composición del dataset, número de imágenes, uso de aumento de datos) no están disponibles.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet sobre recortes RGB de 224×224.
- Inferencia con cuantización INT8 completa (W8A8) en aceleradores HTP de Qualcomm.
- Salida de logits enteros con escalas y zero points documentados en `config.json`, lo que permite ranking Top-1 y Top-5 sin pérdida de orden.
- Tres contratos de despliegue intercambiables: ONNX QDQ con QNN EP, TFLite con delegado QNN y contexto QNN nativo.
- Ejecución en CPU mediante backends Python de ejemplo (ONNX y TFLite).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador puro.
- No incluye detección de objetos, segmentación ni otras tareas de la familia YOLO.

## Casos de uso

- Clasificación en dispositivos Qualcomm con NPU: el contexto QNN nativo (SoC ID 603, QAIRT 2.47) permite ejecutar inferencia W8A8 sobre HTP con latencias p95 inferiores a 5 ms por imagen, adecuado para cámaras industriales o robótica embebida donde no hay GPU.
- Filtrado rápido de imágenes en pipelines de datos: el modelo puede etiquetar lotes de recortes 224×224 para preclasificar datasets antes de un etiquetado humano, aprovechando la ventana de latencia de milisegundos y el tamaño reducido del grafo (≈29 MiB).
- Moderación o triaje visual en el borde: al devolver logits enteros con zero point y escala, se pueden aplicar umbrales deterministas sobre las clases de interés sin depender de operaciones de Softmax en el dispositivo.
- Despliegue en Linux AArch64 con delegado TFLite: para entornos que ya usan TFLite, el modelo ofrece la latencia p95 más baja medida (1,666 ms en el fixture de 500 imágenes), útil en aplicaciones de tiempo real con presupuesto de milisegundos.
- Integración en pipelines ONNX existentes: el grafo QDQ con entrada UINT8 NHWC y salida UINT8 logits se puede cargar con ONNX Runtime y el QNN Execution Provider, lo que facilita sustituir clasificadores FP32 sin reescribir la capa de preprocesado.
- Validación de cuantización propia: el repositorio incluye instrucciones de reconstrucción y `evaluation/results.json`, por lo que sirve como referencia para equipos que necesiten reproducir una cuantización INT8 validada frente a FP32 con métricas por distribución (ImageNetV2 MatchedFrequency, Threshold0.7 y TopImages).

## Benchmarks y rendimiento

Precisión Top-1 / Top-5 sobre recortes RGB idénticos, prediciendo las 1.000 clases:

| Evaluación | Imágenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 68,87% / 88,25% | 68,59% / 88,12% | 68,74% / 88,14% | 68,59% / 88,12% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,50% / 94,16% | 76,42% / 94,13% | 76,47% / 94,00% | 76,42% / 94,13% |
| ImageNetV2 TopImages (confirmación disjunta final) | 3869 | 84,91% / 97,34% | 84,78% / 97,39% | 84,85% / 97,36% | 84,78% / 97,39% |

Latencia Linux (JPEG a Top-5, p95, orden ABBABAAB, 10 calentamientos, 500 imágenes por ejecución, core 7, mediana de cuatro p95 por brazo; incluye decodificación JPEG en memoria, redimensionado/recorte, empaquetado, inferencia HTP y ranking; excluye lectura de ficheros e inicialización):

| Runtime | p95 JPEG a Top-5 | p95 de referencia | Reducción |
|---|---:|---:|---:|
| ONNX QNN EP | 2,409 ms | 2,564 ms | 6,03% |
| TFLite QNN delegate | 1,666 ms | 1,742 ms | 4,32% |
| QNN nativo | 4,816 ms | 5,087 ms | 5,32% |

El autor advierte de que estas no son resultados oficiales de validación de ImageNet y que el solapamiento con el entrenamiento upstream es desconocido. Las mediciones de potencia, temperatura y memoria no están disponibles.

## Requisitos de hardware

- VRAM/tamaño en memoria: cada grafo ocupa entre 28,81 y 28,97 MiB; el repositorio completo son 0,2 GB. No se publican cifras de memoria en ejecución.
- Aceleradores recomendados: HTP de Qualcomm con SoC ID 603 y QAIRT 2.47 sobre Linux AArch64 para el contexto nativo; el delegado y el EP QNN requieren runtimes QNN compatibles.
- CPU: los ejemplos Python usan backends CPU de ONNX y TFLite, por lo que el modelo puede ejecutarse sin NPU, aunque no se publican latencias en CPU.
- GPU: no se menciona soporte GPU ni requisitos de CUDA; no disponible para A100, H100 o RTX 4090.
- Despliegue: ONNX Runtime con QNN Execution Provider, TFLite con delegado QNN, y QNN nativo mediante `examples/run-native.sh`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de visión).
- Latencia: p95 de 1,666 ms (TFLite QNN delegate) a 4,816 ms (QNN nativo) en el fixture de 500 imágenes descrito; throughput no publicado.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros clasificadores en la información disponible. Los únicos puntos de referencia son el propio modelo FP32 del que deriva y las tres variantes de runtime incluidas en el repositorio.

| Modelo | Parámetros | Contexto | Top-1 (ImageNetV2 MatchedFrequency) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26X-cls INT8 (ONNX) | no disponible | no aplica | 68,59% | AGPL-3.0 | Hugging Face |
| YOLO26X-cls INT8 (TFLite) | no disponible | no aplica | 68,74% | AGPL-3.0 | Hugging Face |
| YOLO26X-cls INT8 (QNN nativo) | no disponible | no aplica | 68,59% | AGPL-3.0 | Hugging Face |
| YOLO26X-cls FP32 (referencia) | no disponible | no aplica | 68,87% | AGPL-3.0 | Ultralytics (release v8.4.0) |

## Limitaciones y advertencias

- Las cifras de precisión proceden de ImageNetV2 y de subconjuntos disjuntos fijados por el autor; no son resultados oficiales de validación de ImageNet y el solapamiento con los datos de entrenamiento upstream es desconocido.
- La salida son logits enteros, no probabilidades: cualquier consumidor debe aplicar `(code − zero_point) × scale` y ordenar los códigos de forma descendente, rompiendo empates por ID de clase.
- El contexto QNN nativo es específico de plataforma (SoC ID 603, QAIRT 2.47, Linux AArch64); no es portable a otros SoC ni versiones de SDK sin recompilación.
- La licencia AGPL-3.0 impone obligaciones de copyleft en servicios en red; para uso comercial propietario conviene revisar el cumplimiento o contactar con Ultralytics por licencias alternativas.
- No se han publicado mediciones de potencia, temperatura ni memoria, lo que dificulta dimensionar despliegues embebidos con restricciones térmicas.
- No hay información sobre sesgos del clasificador ni sobre el rendimiento en dominios distintos de ImageNet (imágenes médicas, industriales, baja iluminación).
- El modelo solo realiza clasificación de imagen completa; no detecta objetos ni proporciona localizaciones.
- El autor no documenta el proceso de calibración de la cuantización ni el conjunto de calibración empleado.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn
- Checkpoint original YOLO26X-cls (v8.4.0): https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26x-cls.pt
- Repositorio Ultralytics: https://github.com/ultralytics
- Detalles de evaluación: https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn/blob/main/evaluation/results.json
- Instrucciones de reconstrucción: https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn/blob/main/examples/rebuild/README.md
- Licencia: https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/anan19990108/yolo26x-cls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
