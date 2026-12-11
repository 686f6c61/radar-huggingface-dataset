# anguoyang/ddrnet23-slim-qcs6490

## Resumen

DDRNet-23-slim es un modelo de segmentación semántica en tiempo real con arquitectura DDRNet (Deep Dual-Resolution Network), una red de dos ramas con resoluciones paralelas que combina una rama de alta resolución con una de baja resolución para preservar detalle espacial sin renunciar a un campo receptivo amplio. Este repositorio concreto, publicado por el usuario anguoyang, no contiene pesos del modelo, sino la primera medición pública de su rendimiento de inferencia sobre el SoC Qualcomm QCS6490 montado en el kit Dragonwing RB3 Gen 2 Vision Kit, dentro del ecosistema Qualcomm AI Hub.

El interés del artefacto es fundamentalmente de despliegue en el borde: cuantifica cuánto tarda un modelo de segmentación de 19 clases de Cityscapes a resolución completa de 1024×2048 en hardware embebido de gama media-alta, con el runtime QNN de Qualcomm y compilación por defecto del AI Hub en fp32 sin cuantización explícita. El resultado reportado es de 219,8 ms por inferencia (219.788 µs), un dato que no existía en el `perf.yaml` de `qai-hub-models` 0.66.0 para este modelo.

La ficha describe, por tanto, un modelo de segmentación más una medición de referencia; no debe interpretarse como un checkpoint listo para descargar ni como un modelo generativo. La licencia del modelo original es MIT, aunque este repositorio no redistribuye pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DDRNet-23-slim (Deep Dual-Resolution Network, dos ramas paralelas de resolución) |
| Parametros totales | no disponible (el ONNX exportado ocupa 22.836.797 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1×3×1024×2048) |
| Tipos de cuantizacion | no disponible en este repositorio; la medición usa fp32 ONNX con opciones por defecto del AI Hub, sin cuantización explícita |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (modelo upstream); este repositorio no redistribuye pesos ni artefactos compilados |
| Formato de pesos | no se publican pesos; el autor exportó ONNX desde la definición `ddrnet23_slim` de `qai-hub-models` 0.66.0 |

## Arquitectura y entrenamiento

DDRNet-23-slim es una red convolucional de segmentación semántica diseñada para operar en tiempo real. Su rasgo distintivo es la estructura de doble resolución: una rama de alta resolución mantiene detalles finos mientras una rama de baja resolución captura contexto global, y ambas se fusionan mediante bloques de intercambio bilateral. La variante "slim" reduce el número de canales y bloques respecto a DDRNet-23 completo, lo que la hace adecuada para hardware con presupuesto térmico y de cómputo limitado.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset más allá de las 19 clases de Cityscapes, ni sobre el uso de técnicas de ajuste fino o destilación. La model card solo documenta el proceso de exportación a ONNX y la compilación en QNN, no el entrenamiento. La innovación relevante aquí no es arquitectónica sino metodológica: la publicación de un perfil de inferencia reproducible mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), con identificadores de job de compilación (`jgl90j08g`) y perfilado (`jpvy1j1jp`) verificables.

## Capacidades

- Segmentación semántica densa de 19 clases de Cityscapes (carretera, acera, edificio, vegetación, persona, vehículo, etc.).
- Inferencia sobre imágenes de resolución completa 1024×2048 con salida de máscara 1×19×128×256.
- Ejecución en el SoC Qualcomm QCS6490 mediante el runtime QNN.
- Despliegue en el kit Dragonwing RB3 Gen 2 Vision Kit.
- Perfilado reproducible a través de Qualcomm AI Hub.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Segmentación en tiempo real en robótica móvil embebida: sobre el QCS6490, con 219,8 ms por fotograma, el modelo permite procesar aproximadamente 4,5 FPS a resolución completa, suficiente para navegación asistida o detección de superficies transitables en robots de interior.
- Vehículos autónomos de bajo coste y prototipos ADAS: la segmentación de 19 clases de Cityscapes es directamente aplicable a la comprensión de escena urbana en plataformas con presupuesto energético restringido.
- Cámaras inteligentes y videovigilancia: la máscara de salida a 128×256 puede postprocesarse para delimitar zonas de interés, peatones o calzada sin enviar vídeo a la nube.
- Drones y sistemas aéreos no tripulados: el consumo del QCS6490 y la ventana de 219,8 ms permiten integrar segmentación a bordo para aterrizaje o evitación de obstáculos con frecuencia de actualización moderada.
- Evaluación de hardware para equipos de ingeniería: el repositorio sirve como referencia reproducible (con job IDs) para comparar el QCS6490 frente a otros SoCs en tareas de segmentación, dentro del barrido qcs-bench.
- Selección de modelos en pipelines de visión en el borde: permite decidir si DDRNet-23-slim cumple el presupuesto de latencia de una aplicación antes de invertir en cuantización o en un modelo mayor.
- Docencia e investigación en eficiencia de despliegue: ofrece un caso medido y documentado de exportación ONNX, compilación QNN y perfilado con AI Hub.

## Benchmarks y rendimiento

La información disponible solo incluye la medición de latencia en el QCS6490. No se han publicado resultados de benchmarks de precisión (mIoU, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado | 219,8 ms (219.788 µs) |
| Entrada | 1×3×1024×2048 |
| Salida | 1×19×128×256 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones por defecto de AI Hub (sin cuantización explícita) |
| Fecha de medición | 2026-11-25 |
| Job de compilación | jgl90j08g |
| Job de perfilado | jpvy1j1jp |

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 en el kit Dragonwing RB3 Gen 2 Vision Kit.
- VRAM: no disponible; el despliegue es sobre memoria unificada del SoC, no sobre GPU discreta.
- GPU recomendadas: no disponibles para este artefacto; el runtime es QNN, orientado a la NPU/Hexagon del QCS6490.
- ¿Cabe en GPU de consumo? No aplica: es un modelo de borde para un SoC específico; no se documenta despliegue en RTX 4090, A100 ni H100.
- Opciones de despliegue: Qualcomm AI Hub con runtime QNN; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia: 219,8 ms por inferencia a 1024×2048 en fp32 sin cuantización; el throughput estimado es de aproximadamente 4,5 FPS a esa resolución.
- Nota: la cifra es una estimación de perfilado por grafo, no una latencia extremo a extremo de aplicación.

## Comparativa con modelos similares

No se dispone en la información proporcionada de mediciones comparables de otros modelos de segmentación sobre el mismo QCS6490, ni de resultados de precisión de DDRNet-23-slim frente a alternativas. La comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto/entrada | Latencia en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DDRNet-23-slim (esta medición) | no disponible | 1024×2048 | 219,8 ms | MIT (upstream) | Medición pública; sin pesos en el repo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos compilados: solo publica números y método. No es descargable como modelo utilizable.
- La licencia del modelo upstream es MIT, pero conviene verificar los términos de uso del dataset Cityscapes para aplicaciones comerciales.
- La medición es una estimación de perfilado por grafo (`estimated_inference_time`), no una latencia extremo a extremo de aplicación; el rendimiento real en producción puede diferir.
- Se ejecuta en fp32 sin cuantización explícita; una cuantización posterior podría reducir la latencia, pero no se documenta su impacto en precisión.
- No se reportan métricas de calidad de segmentación (mIoU, precisión por clase), por lo que no es posible evaluar la idoneidad del modelo para una tarea concreta solo con esta ficha.
- Modelo limitado a 19 clases de Cityscapes; no generaliza a otras taxonomías sin reentrenamiento.
- Sin capacidades de lenguaje, tool calling ni razonamiento: no debe confundirse con un LLM.
- El hardware de referencia es específico (QCS6490); los números no son extrapolables a otras plataformas sin medición propia.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de segmentación errónea en condiciones de iluminación o dominios distintos al de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/ddrnet23-slim-qcs6490
- Colección de modelos medidos qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación e integración: https://forwarddeployedge.com/solutions/evaluation/
