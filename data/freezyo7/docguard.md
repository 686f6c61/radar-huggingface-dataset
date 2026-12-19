# freezyo7/DocGuard

## Resumen

DocGuard es un clasificador de imágenes basado en MobileNetV3-Small (`mobilenetv3_small_100`) desarrollado por el usuario freezyo7 y publicado en Hugging Face bajo licencia MIT. Su propósito es detectar defectos habituales en la captura de documentos de identidad antes de ejecutar OCR o verificación de identidad en flujos KYC (Know Your Customer). Clasifica cada imagen en una de cinco categorías: `blur`, `cropped`, `glare`, `rotated` o `valid`.

El modelo se distribuye en dos formatos: PyTorch (`docguard_mobilenetv3.pt`, 5,94 MB) y ONNX opset 17 (`docguard_mobilenetv3.onnx`, 5,82 MB, con eje de batch dinámico). Con una latencia media de 1,48 ms por imagen en CPU con ONNX Runtime, está pensado para precribado rápido en entornos sin GPU, integrándose como filtro previo a pipelines de verificación documental.

Su relevancia radica en que aborda un problema real de producción en KYC: rechazar capturas defectuosas antes de gastar cómputo en OCR o modelos de verificación biométrica. No obstante, se entrenó exclusivamente con datos sintéticos, por lo que su uso en producción regulada requiere ajuste fino y validación con documentos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (`mobilenetv3_small_100`, timm) |
| Parametros totales | No disponible (repo de 0,0 GB; pesos de 5,94 MB en PyTorch) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de imágenes) |
| Tipos de cuantizacion | No disponible (se distribuye en float32 PyTorch y ONNX) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y ONNX opset 17 (`.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea la red convolucional MobileNetV3-Small de la librería `timm`, inicializada con pesos preentrenados en ImageNet y con la cabeza de clasificación adaptada a 5 clases. La entrada es una imagen RGB redimensionada a 224×224, escalada a `[0, 1]` y normalizada con media `[0.485, 0.456, 0.406]` y desviación `[0.229, 0.224, 0.225]` de ImageNet.

El entrenamiento se realizó sobre 2.500 tarjetas de identidad sintéticas sin PII (500 plantillas base divididas 70/15/15 antes de aplicar las transformaciones de defectos). Se usó `AdamW` con `lr=3e-4` y `weight_decay=1e-4`, scheduler `CosineAnnealingLR`, pérdida `CrossEntropyLoss`, batch size 32 y 12 épocas (semilla 42, entrenamiento en CPU). El mejor checkpoint fue el de la época 8, con macro-F1 de validación de 0,9947. No se menciona RLHF, DPO ni técnicas de aumento adicionales más allá de las transformaciones sintéticas de defectos.

## Capacidades

- Clasificación de imágenes de documentos de identidad en 5 clases: `blur` (desenfoque gaussiano o de movimiento), `cropped` (recorte del 18 %–35 % de un lado o esquina), `glare` (reflejos especulares radiales), `rotated` (rotación ±15°–45°, 90° o 180°) y `valid` (documento completo, nítido y bien encuadrado).
- Salida de logits por clase, con probabilidades obtenibles mediante softmax.
- Inferencia en CPU con ONNX Runtime a 1,48 ms de media por imagen (p95 de 1,59 ms).
- Exportación ONNX con eje de batch dinámico, apta para procesamiento por lotes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un clasificador de visión puro).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Precribado en flujos KYC: el modelo actúa como primer filtro antes del OCR y la verificación de identidad, descartando capturas con desenfoque, recortes, reflejos o rotaciones que degradarían los modelos posteriores. Su latencia de 1,48 ms en CPU permite procesar cientos de imágenes por segundo sin GPU.
- Validación en aplicaciones móviles de onboarding: al ser un modelo de ~6 MB, puede empaquetarse en apps cliente para avisar al usuario en tiempo real de que la foto del documento no es válida antes de enviarla al servidor.
- Enrutamiento condicional en pipelines documentales: clasificar la imagen y decidir automáticamente si se envía a OCR, se solicita recaptura al usuario o se marca para revisión manual.
- Control de calidad en digitalización masiva: procesar lotes de documentos escaneados o fotografiados y separar automáticamente los que cumplen criterios mínimos de calidad.
- Benchmarking de modelos de visión ligeros: servir como referencia reproducible de un clasificador MobileNetV3-Small entrenado con datos sintéticos y métricas publicadas (99,73 % de accuracy en test sintético).
- Demostraciones y prototipos de verificación documental: integrarse en pruebas de concepto de sistemas de identidad sin necesidad de infraestructura GPU.
- Detección de defectos en imágenes de documentos en entornos de bajo recurso: su formato ONNX permite despliegue en dispositivos edge o contenedores CPU-only.

## Benchmarks y rendimiento

Evaluación sobre el split de test sintético retenido (N = 375), mejor checkpoint de la época 8:

| Metrica | Valor |
|---|---:|
| Test accuracy | 99,73 % (374 / 375) |
| Test macro-F1 | 0,9973 |
| Test cross-entropy loss | 0,0089 |
| Latencia media PyTorch CPU | 11,08 ms |
| Latencia media ONNX Runtime CPU | 1,48 ms |
| Diferencia máxima PyTorch vs ONNX (bs=1 / bs=4) | 3,53e-05 / 8,96e-05 (tol = 1e-04) |

| Clase | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|
| `blur` | 1,0000 | 1,0000 | 1,0000 | 75 |
| `cropped` | 1,0000 | 1,0000 | 1,0000 | 75 |
| `glare` | 1,0000 | 0,9867 | 0,9933 | 75 |
| `rotated` | 1,0000 | 1,0000 | 1,0000 | 75 |
| `valid` | 0,9868 | 1,0000 | 0,9934 | 75 |

No se han publicado resultados de benchmarks en datos reales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquier configuración; el modelo pesa ~6 MB y procesa entradas de 224×224×3.
- GPU recomendadas: no requiere GPU; funciona en CPU a 1,48 ms por imagen con ONNX Runtime. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) aceleraría la inferencia, pero no es necesaria.
- Cabe en cualquier GPU consumer y también en dispositivos edge, Raspberry Pi o contenedores CPU-only.
- Opciones de despliegue: ONNX Runtime (recomendado, con `CPUExecutionProvider`), PyTorch, y exportación a otros runtimes compatibles con ONNX (TensorRT, OpenVINO) si se requiere mayor aceleración.
- Latencia y throughput estimados: 1,48 ms de media por imagen en CPU con ONNX Runtime (p50 1,48 ms, p95 1,59 ms); 11,08 ms de media en PyTorch CPU. El throughput depende del número de núcleos y del tamaño de batch.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, cualquier otro clasificador de calidad documental basado en MobileNetV3-Small o EfficientNet-B0 tendría un perfil de tamaño y latencia similar, pero no se han encontrado datos concretos de alternativas para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Brecha de dominio sintético: entrenado exclusivamente con tarjetas de identidad sintéticas sobre fondos neutros y limpios. Los documentos reales presentan diseños diversos, hologramas, sombras, dedos u oclusiones, superficies desordenadas y perspectivas inclinadas pronunciadas, lo que puede degradar significativamente el rendimiento.
- Salida de etiqueta única: solo predice una clase de defecto por imagen; defectos coexistentes (por ejemplo, desenfoque y reflejo a la vez) no se etiquetan conjuntamente.
- Riesgo de sobreajuste a las plantillas sintéticas: las métricas del 99,73 % de accuracy se obtuvieron sobre un split del mismo dominio sintético, por lo que no son extrapolables a datos reales.
- Uso previsto limitado: prototipado, benchmarking y demos de precribado. No debe desplegarse directamente en flujos KYC regulados en producción sin ajuste fino, calibración y validación con documentos reales y consentidos.
- Sin información sobre sesgos, idiomas ni cobertura geográfica de documentos de identidad.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor advierte explícitamente contra el despliegue directo en producción regulada sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/freezyo7/DocGuard
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
