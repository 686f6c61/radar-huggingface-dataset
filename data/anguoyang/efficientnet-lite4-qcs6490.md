# anguoyang/efficientnet-lite4-qcs6490

## Resumen

EfficientNet-Lite4 es una red neuronal convolucional para clasificación de imágenes en 1.000 clases, derivada de la familia EfficientNet y adaptada por Google para inferencia eficiente en dispositivos de borde. Este repositorio concreto, publicado por el usuario anguoyang, no contiene pesos ni artefactos compilados: es una ficha de medición que documenta el primer perfil público de rendimiento de este modelo sobre el SoC Qualcomm QCS6490, montado en el kit Dragonwing RB3 Gen 2 Vision Kit.

El interés del artefacto es acotado pero útil para quien despliegue visión artificial en hardware Qualcomm: aporta un dato de latencia medido con el runtime QNN a través de la API de Qualcomm AI Hub, con entrada de 1×3×300×300 y salida de 1.000 logits, y documenta el método reproducible (IDs de trabajos de compilación y perfilado). Cubre un hueco en el `perf.yaml` de `qai-hub-models` 0.66.0, que no tenía entrada de rendimiento para este modelo en la RB3.

No es un modelo entrenado por el autor ni una versión modificada: los pesos subyacentes son los de EfficientNet-Lite4 original (licencia Apache-2.0), exportados a ONNX desde la definición de `qai-hub-models` 0.66.0. La relevancia es, por tanto, de benchmarking de despliegue en borde, no de capacidades nuevas del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (familia EfficientNet, variante Lite4) |
| Parámetros totales | no disponible (pesos ONNX de 51.860.633 bytes) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | fp32 en la medición publicada; el autor indica que no se aplicó cuantización explícita (opciones de compilación por defecto de AI Hub) |
| Idiomas soportados | no aplica (visión) |
| Licencia | Apache-2.0 para el modelo original; este repositorio solo publica mediciones, sin pesos ni artefactos compilados |
| Formato de pesos | ONNX (exportado de `qai-hub-models` 0.66.0); no se distribuyen pesos en este repo |

## Arquitectura y entrenamiento

EfficientNet-Lite4 es una CNN de la familia EfficientNet, en la que el escalado compuesto de profundidad, anchura y resolución se ajusta manualmente para hardware de borde. La variante Lite sustituye operaciones poco amigables para cuantización entera (por ejemplo, swish por ReLU6) y simplifica el bloque de atención, lo que la hace apta para aceleradores móviles. La entrada del modelo es una imagen de 300×300 píxeles en formato NCHW y la salida son 1.000 logits correspondientes a las clases de ImageNet.

Este repositorio no aporta información sobre el entrenamiento: no se detallan tokens, composición del dataset, ni si hubo ajuste fino o RL. El autor documenta únicamente el proceso de medición: exportación a ONNX desde la definición de `qai-hub-models` 0.66.0, envío a la API de Qualcomm AI Hub con `submit_inference_job(..., profile=True)` y lectura de `execution_summary.estimated_inference_time`. El dato es una estimación por grafo, no una latencia de aplicación de extremo a extremo. Se menciona que la medición se obtuvo tras corregir el arnés de barrido para alimentar las entradas en formato NCHW, como espera el modelo de PyTorch.

## Capacidades

- Clasificación de imágenes en 1.000 clases (ImageNet), con entrada RGB de 300×300 píxeles.
- Inferencia en dispositivo de borde sobre el SoC Qualcomm QCS6490 mediante el runtime QNN.
- Perfilado de rendimiento reproducible a través de Qualcomm AI Hub (trabajos de compilación y perfilado con identificadores públicos).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No incluye modo de razonamiento ni etiquetas think; no es un modelo generativo.

## Casos de uso

- Clasificación de imágenes en tiempo real en cámaras inteligentes: con 28,0 ms de inferencia estimada por imagen en el QCS6490, el modelo permite procesar en torno a 35 imágenes por segundo en el acelerador, suficiente para etiquetado continuo de fotogramas en dispositivos de vigilancia o domótica.
- Validación de pipelines de despliegue en hardware Qualcomm: sirve como referencia para comprobar que la cadena de exportación ONNX, compilación con AI Hub y ejecución con QNN funciona correctamente antes de abordar modelos mayores.
- Selección de hardware para visión en el borde: el dato de latencia permite comparar el QCS6490 con otras plataformas (por ejemplo, Jetson o Raspberry Pi con aceleradores) antes de comprometer un diseño.
- Prototipado de aplicaciones de inventario o control de calidad: la clasificación en 1.000 clases de ImageNet cubre categorías genéricas de objetos y sirve para validar la viabilidad de un clasificador antes de entrenar una cabeza específica.
- Estimación de presupuesto térmico y energético: al conocer el tiempo de inferencia por grafo, se puede dimensionar la frecuencia de muestreo y el número de cámaras por dispositivo en un despliegue multi-cámara.
- Reproducibilidad de benchmarks: los identificadores de trabajo (`jpvn8mdmg` para compilación, `jg9qr2mvp` para perfilado) permiten a otros equipos repetir la medición y verificar la cifra en sus propias condiciones.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 28,0 ms (28.014 µs) |
| Entrada | 1 × 3 × 300 × 300 |
| Salida | 1 × 1.000 logits |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones de compilación por defecto de AI Hub |
| Fecha de medición | 2026-11-19 |

No se han publicado resultados de benchmarks de precisión (top-1, top-5) en la información disponible. La única cifra es la latencia estimada por grafo; el autor advierte explícitamente de que no equivale a la latencia de una aplicación de extremo a extremo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en el SoC QCS6490 con memoria unificada, no en una GPU discreta.
- GPU recomendadas: el despliegue documentado usa la NPU/Hexagon del QCS6490 a través del runtime QNN. Para otras plataformas no hay datos en la información disponible.
- ¿Cabe en GPU de consumo? No hay mediciones publicadas para GPU de consumo. Por tamaño (pesos ONNX de unos 51,9 MB en fp32), cabría holgadamente en cualquier GPU con más de 1 GB de memoria, pero no se aportan cifras de latencia en ese escenario.
- Opciones de despliegue: Qualcomm AI Hub (compilación y perfilado), runtime QNN en el dispositivo. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 28,0 ms por inferencia estimada en el QCS6490, lo que equivale a unos 35,7 imágenes por segundo en el acelerador, sin contar preprocesado, transferencia de datos ni postprocesado.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye mediciones de otros modelos sobre el mismo QCS6490 ni comparaciones con alternativas de clasificación de imágenes en el borde. El autor menciona que la colección qcs-model-zoo abarca 28 modelos en 14 categorías, pero no se aportan cifras comparativas en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos compilados: solo publica números y método. No se puede descargar el modelo desde aquí.
- La cifra de 28,0 ms es una estimación por grafo obtenida con la API de AI Hub, no una latencia medida en una aplicación real; el rendimiento en producción puede diferir por preprocesado, transferencias y concurrencia.
- La medición se hizo en fp32 sin cuantización explícita; una compilación con cuantización int8 probablemente daría latencias distintas (no documentadas).
- El modelo clasifica solo 1.000 clases de ImageNet; no es adecuado para categorías fuera de ese vocabulario sin reentrenamiento de la cabeza de clasificación.
- No hay información sobre sesgos del modelo en esta ficha; los sesgos heredados de ImageNet son un riesgo conocido en la familia, pero no se documentan aquí.
- La licencia del modelo original es Apache-2.0, lo que permite uso comercial; sin embargo, la licencia de este repositorio de mediciones no se especifica.
- El autor ofrece servicios de evaluación e integración a través de un enlace externo; conviene tratar esa referencia como material promocional, no como documentación técnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/efficientnet-lite4-qcs6490
- Colección qcs-model-zoo: https://huggingface.co/collections/anguoyang/qcs-model-zoo-6af6783416f932ebae149279
- Repositorio qcs-bench en GitHub: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación (autor): https://forwarddeployedge.com/solutions/evaluation/
