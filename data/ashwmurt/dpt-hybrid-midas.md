# ashwmurt/dpt-hybrid-midas

## Resumen

DPT-Hybrid-MiDaS es un modelo de estimación de profundidad monocular (relative depth estimation) basado en el Dense Prediction Transformer (DPT) de MiDaS v3.0, originalmente publicado por Intel. Combina un stem convolucional BiT-R50 con un encoder ViT-Base y un decoder convolucional DPT que fusiona progresivamente los tokens intermedios del transformer hasta obtener un mapa de profundidad a resolución completa. El modelo predice profundidad inversa relativa (hasta una escala y desplazamiento globales desconocidos), no distancia métrica.

El repositorio `ashwmurt/dpt-hybrid-midas` es una receta independiente empaquetada para el ecosistema Qualcomm AI Hub Models: envuelve el checkpoint de Hugging Face `Intel/dpt-hybrid-midas` (122M parámetros) a su resolución nativa de 384x384 y proporciona artefactos compilados (ONNX, QNN_DLC y TFLITE) listos para desplegar en dispositivos Snapdragon y Dragonwing. Es relevante para desarrolladores que necesitan estimación de profundidad en tiempo real en el borde (móvil, IoT, robótica) con cuantización w8a8 y aceleración NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPT híbrido: stem convolucional BiT-R50 + encoder ViT-Base + decoder convolucional DPT |
| Parametros totales | 122M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a8 (int8 pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DPT (Dense Prediction Transformer) aplicada a estimación de profundidad monocular. Un stem convolucional BiT-R50 procesa la imagen de entrada y alimenta un encoder ViT-Base; el decoder convolucional DPT reensambla y fusiona progresivamente los tokens intermedios del transformer para reconstruir un mapa de profundidad denso a resolución completa. La entrada nativa es de 384x384 píxeles.

Fue entrenado sobre MIX-6, una mezcla de seis conjuntos de datos de profundidad, con el objetivo de lograr transferencia zero-shot. La salida es profundidad inversa relativa, normalizada hasta una escala y un desplazamiento globales desconocidos, por lo que no proporciona distancias métricas absolutas. El repositorio de `ashwmurt` no aporta detalles adicionales sobre el entrenamiento (número de tokens, composición exacta del dataset, RLHF/DPO u otras innovaciones); esa información no está disponible en la documentación proporcionada.

## Capacidades

- Estimación de profundidad monocular densa a partir de una única imagen RGB.
- Predicción de profundidad inversa relativa (no métrica) con transferencia zero-shot.
- Entrada de imagen a resolución nativa 384x384.
- Ejecución en dispositivo (on-device) mediante runtimes ONNX, QNN_DLC y TFLITE con aceleración NPU.
- Cuantización w8a8 con pérdida mínima de precisión (δ1 de 92.1 frente a 92.6 en float).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Realidad aumentada en móvil: el modelo genera mapas de profundidad a ~27-36 ms por frame en un Snapdragon 8 Elite, lo que permite oclusión y colocación de objetos virtuales coherente con la escena en aplicaciones AR.
- Robótica de bajo consumo: en kits como el Dragonwing RB3 Gen 2 Vision Kit (QCS6490) se ejecuta en CPU a ~1 s por imagen, adecuado para navegación lenta o detección de obstáculos en robots de interior.
- Automoción y ADAS embebido: la versión ONNX w8a8 a ~42 ms en NPU de chips Dragonwing IQ-9075 permite estimar profundidad para alertas de colisión o asistencia de aparcamiento sin depender de LiDAR.
- Drones y cámaras inteligentes: la variante TFLITE w8a8 (105 MB) cabe en dispositivos con poca memoria y ofrece estimación de profundidad para evitación de obstáculos o seguimiento de sujetos.
- Segmentación y edición de imagen: el mapa de profundidad sirve como entrada auxiliar para desenfoque de fondo (bokeh), recorte de primer plano o generación de efectos de parallax en pipelines de edición.
- Wearables y gafas inteligentes: la inferencia en NPU con 8-11 MB de memoria pico en float permite integrar percepción de profundidad en dispositivos con presupuesto energético muy ajustado.
- Análisis de escenas en IoT industrial: cámaras conectadas pueden estimar distancias relativas para control de presencia, conteo de personas o monitorización de espacios con hardware Qualcomm de bajo coste.

## Benchmarks y rendimiento

Delta Threshold Accuracy (δ1) en NYUv2 (porcentaje de píxeles con error inferior al 25 %; mayor es mejor), evaluado sobre 100 muestras del split de validación. Referencia PyTorch: 92.6; benchmark publicado: 92.6.

| Runtime | Precisión | δ1 (Samsung Galaxy S25) | Δ vs. PyTorch |
|---|---|---|---|
| ONNX | float | 92.6 | 0 |
| ONNX | w8a8 | 92.1 | -0.5 |
| QNN_DLC | float | 92.6 | 0 |
| TFLITE | w8a8 | 92.3 | -0.3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 122M parámetros; en float ocupa ~429 MB en disco (ONNX/QNN_DLC) y en w8a8 ~356 MB (ONNX) o ~105 MB (TFLITE). La memoria pico medida en dispositivo varía entre 0 y 2325 MB según runtime y chipset.
- GPU recomendadas: no se proporcionan datos de GPU de escritorio; el foco del repositorio es NPU de Qualcomm (Snapdragon 8 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750, QCS6490, QCS8550).
- Cabe en hardware consumer: sí, en móviles y placas embebidas con NPU Qualcomm; no hay datos de ejecución en GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime, Qualcomm AI Hub Workbench (QAIRT 2.51), LiteRT 1.4.2 (TFLITE), QNN_DLC; el checkpoint original es PyTorch.
- Latencia y throughput estimados (Samsung Galaxy S25, Snapdragon 8 Elite, NPU): ONNX float 35.99 ms; ONNX w8a8 26.85 ms; QNN_DLC float 39.78 ms; TFLITE w8a8 111.28 ms. En Dragonwing IQ-9075: ONNX w8a8 42.14 ms. En QCS6490 (CPU): TFLITE w8a8 1051.87 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPT-Hybrid-MiDaS (este repo) | 122M | 384x384 | no aplica | Apache 2.0 | Hugging Face + artefactos Qualcomm |
| Intel/dpt-hybrid-midas | 122M | 384x384 | no aplica | Apache 2.0 | Hugging Face (checkpoint original) |
| Alternativas de depth estimation (p. ej. MiDaS v3.1, ZoeDepth) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks frente a otros modelos de estimación de profundidad en la información proporcionada.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa hasta una escala y desplazamiento globales desconocidos; no sirve para medir distancias métricas sin calibración adicional.
- Resolución de entrada fija de 384x384; escenas con detalles finos o campos de visión amplios pueden perder precisión.
- Modelo de visión sin capacidades lingüísticas, de razonamiento ni de tool calling.
- Riesgo de degradación en dominios muy distintos a MIX-6 (interiores, exteriores, escenas sintéticas); la transferencia zero-shot no garantiza precisión en todos los entornos.
- La cuantización w8a8 introduce una pérdida pequeña pero medible (δ1 -0.3 a -0.5); en aplicaciones críticas conviene validar con datos propios.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones de los datasets de entrenamiento originales (MIX-6) si el uso es comercial.
- El repositorio es una receta de terceros (`ashwmurt`) con 0 descargas y 1 like; no es el repositorio oficial de Intel ni de Qualcomm, por lo que la reproducibilidad y el mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/ashwmurt/dpt-hybrid-midas
- Checkpoint original: https://huggingface.co/Intel/dpt-hybrid-midas
- Implementación DPT: https://github.com/isl-org/DPT
- Qualcomm AI Hub Models: https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper DPT (arXiv:2103.13413): https://arxiv.org/abs/2103.13413
- Dataset NYUv2: https://cs.nyu.edu/~fergus/datasets/nyu_depth_v2.html
