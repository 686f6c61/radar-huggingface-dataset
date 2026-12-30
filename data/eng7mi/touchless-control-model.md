# eng7mi/touchless-control-model

## Resumen

Touchless control model es un modelo híbrido de reconocimiento de gestos desarrollado por eng7mi (Abdulaziz Mohammed Alqudimi) para interacción humano-computadora sin contacto mediante webcam y landmarks de mano extraídos con MediaPipe. Combina dos cabezas independientes: una MLP para clasificación de pose estática y una TCN dilatada causal para reconocimiento de gestos dinámicos, con un total aproximado de 256 k parámetros entre ambas.

El modelo resuelve el problema de controlar un ordenador sin periféricos físicos: apuntar, hacer clic, desplazar, hacer zoom o navegar presentaciones mediante gestos de la mano. Su diseño prioriza inferencia en CPU mediante ONNX Runtime o TFLite, con latencias de milisegundos por muestra que permiten control en tiempo real a 30 fps en un portátil convencional.

Es relevante ahora por su enfoque de exportación ligera (ONNX y TFLite fp16) y su vocabulario independiente del idioma, con interfaces en inglés y árabe. No obstante, el entrenamiento se realizó íntegramente con datos sintéticos generados biomecánicamente, por lo que la brecha de dominio con capturas reales es una consideración importante para su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: MLP estática (125 → 256 → 256 → 256 → 8) + TCN dilatada causal (4 bloques residuales, canales 64/64/96/96, dilataciones 1/2/4/8, kernel 3) |
| Parametros totales | ~256 k (~166 k MLP estática + ~90 k TCN dinámica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana temporal de 24 frames para la cabeza dinámica; la cabeza estática procesa 1 frame |
| Tipos de cuantizacion | fp32 (PyTorch/ONNX) y fp16 (TFLite) |
| Idiomas soportados | Árabe (ar), inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch, ONNX (opset 17, batch dinámico), TFLite (fp16) |

## Arquitectura y entrenamiento

El modelo se compone de dos cabezas especializadas. La cabeza estática es una MLP de cuatro capas con BatchNorm, ReLU y dropout de 0,15 que recibe un vector de 125 dimensiones por frame: 63 coordenadas normalizadas, 46 distancias por pares, 15 ángulos articulares y un indicador de lateralidad. Produce logits sobre 8 clases (7 poses de vocabulario más una clase de rechazo `null_static`). La cabeza dinámica es una TCN dilatada causal con cuatro bloques residuales, pooling temporal promedio y una capa lineal final; recibe ventanas de (24, 87) con 63 coordenadas normalizadas, 21 velocidades brutas de landmarks, la distancia pulgar-índice y 2 velocidades de palma, y clasifica sobre 6 clases (5 gestos de vocabulario más `null_dynamic`). Existe además una alternativa GRU (`DynamicGRU`, 2×96) entrenable mediante `touchless-train --dynamic-model gru`, descartada como primaria por su mayor latencia en CPU.

El entrenamiento se realizó con 124.800 muestras estáticas y 15.840 secuencias dinámicas generadas por un generador biomecánico de landmarks de mano en la convención de coordenadas de MediaPipe. El conjunto abarca 40 sujetos sintéticos distribuidos en 3 sesiones de captura, con niveles de ruido σ de 0,002 a 0,012, escalas de cámara de 0,15 a 0,26, guiñadas de ±10° y un 30 % de manos izquierdas. La partición es estrictamente por sujeto (28 entrenamiento / 6 validación / 6 prueba). No se emplean datos personales. La model card no especifica si hubo RLHF, DPO u otras fases de ajuste por preferencias.

## Capacidades

- Clasificación estática de 7 poses de mano: `open_palm`, `fist`, `point_index`, `pinch_index`, `pinch_middle`, `thumbs_up` y `thumbs_down`, más rechazo explícito de pose nula.
- Reconocimiento dinámico de 5 gestos de ventana temporal (24 frames) más rechazo de gesto nulo.
- Control de puntero, clics, desplazamiento, zoom y control de media/volumen mediante mapeo del vocabulario de gestos.
- Integración con MediaPipe para extracción de landmarks en tiempo real desde webcam.
- Inferencia en CPU con ONNX Runtime (por defecto) y en dispositivos móviles o de borde con TFLite fp16.
- Vocabulario independiente del idioma, con interfaz en inglés y árabe.
- Funciones de accesibilidad para interacción sin contacto.
- No incluye capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni modo de razonamiento: es un clasificador de gestos puro.

## Casos de uso

- Control de puntero sin contacto en portátiles con webcam: la cabeza estática traduce poses de mano en movimientos de cursor y clics, con una latencia de 0,018 ms por muestra en la cabeza MLP y un presupuesto total de unos 17–25 ms por frame incluyendo MediaPipe, suficiente para 30 fps.
- Presentaciones en salas con ordenadores compartidos: gestos dinámicos como navegación entre diapositivas se reconocen en ventanas de 24 frames sin necesidad de hardware adicional, reduciendo el contacto con superficies.
- Accesibilidad para usuarios con movilidad reducida: permite operar un escritorio mediante gestos de una única mano derecha o izquierda, dado que el modelo acepta un indicador de lateralidad y está entrenado con un 30 % de manos izquierdas.
- Aplicaciones de kiosco o paneles interactivos en árabe o inglés: el vocabulario de gestos no depende del idioma, por lo que la misma inferencia sirve para interfaces localizadas.
- Despliegue en dispositivos móviles o de borde: las exportaciones TFLite en fp16 con el modelo dinámico en formato channels-first (1, 87, 24) permiten ejecutar el pipeline en teléfonos o tarjetas de bajo consumo.
- Prototipos de control de media y volumen en entornos domésticos: gestos de pulgar o pellizcos se traducen en comandos de reproducción, con rechazo de gesto nulo (`null_dynamic`) para evitar activaciones accidentales.
- Investigación en interacción sin contacto: sirve como referencia ligera y reproducible (256 k parámetros) para comparar pipelines basados en landmarks frente a modelos de vídeo de extremo a extremo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Métrica | Valor |
|---|---|---|
| Clasificación estática (sujetos no vistos) | Accuracy | 0,999947 |
| Clasificación estática (sujetos no vistos) | Macro-F1 | 0,999947 |
| Reconocimiento dinámico (sujetos no vistos) | Accuracy | 1,000000 |
| Reconocimiento dinámico (sujetos no vistos) | Macro-F1 | 1,000000 |

Métricas adicionales de la model card (sujetos no vistos):

| Cabeza | Accuracy | Macro-P | Macro-R | Macro-F1 | Tasa de falsos positivos* |
|---|---|---|---|---|---|
| Estática | 0,99995 | 0,99995 | 0,99995 | 0,99995 | 0,0000 |
| Dinámica | 1,00000 | 1,00000 | 1,00000 | 1,00000 | 0,0000 |

*Proporción de muestras de la clase nula clasificadas con confianza como gesto del vocabulario (umbral estático 0,60; dinámico 0,72).

Robustez ante perturbaciones (sujetos de prueba):

| Perturbación | Accuracy estática | Accuracy dinámica |
|---|---|---|
| Ruido σ=0,002 / 0,006 | 0,9999 / 1,0 | — / 1,0 |
| Ruido σ=0,012 / 0,020 | 0,9996 / 0,9991 | 1,0 / 1,0 |
| Guiñada de muñeca ±10° / ±20° | ≥ 0,9999 / ≥ 0,9999 | — |
| Velocidad 0,8× / 1,25× | — | 1,0 / 1,0 |

Latencia en ONNX Runtime con 2 vCPU y una muestra:

| Cabeza | p50 | p95 |
|---|---|---|
| Estática | 0,018 ms | 0,026 ms |
| Dinámica | 0,118 ms | 0,135 ms |

El presupuesto completo del pipeline, incluyendo MediaPipe, se sitúa en aproximadamente 17–25 ms por frame en CPU de portátil.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está diseñado para inferencia en CPU y su tamaño (~256 k parámetros, repo de 0,0 GB) no requiere GPU.
- GPU recomendadas: no se precisan; cualquier CPU moderna de dos núcleos o más es suficiente. Los datos de latencia se midieron con 2 vCPU.
- Cabe en GPU de consumo: sí, aunque es innecesario; también cabe en dispositivos móviles de gama media mediante TFLite fp16.
- Opciones de despliegue: ONNX Runtime (CPU, opción por defecto), TFLite (móvil y borde), PyTorch (entrenamiento y validación). No se mencionan integraciones con vLLM, Ollama o TGI, que son servidores de modelos de lenguaje y no aplican a este clasificador.
- Latencia y throughput: 0,018 ms p50 / 0,026 ms p95 para la cabeza estática y 0,118 ms p50 / 0,135 ms p95 para la dinámica (ONNX Runtime, 2 vCPU); 17–25 ms por frame de extremo a extremo con MediaPipe, compatible con 30 fps.

## Comparativa con modelos similares

No hay comparativas oficiales en la información proporcionada con modelos de la misma categoría. La model card menciona una alternativa interna (`DynamicGRU`, 2×96) descartada por mayor latencia en CPU, y en la sonda con Jester se utilizaron clips del conjunto `20bn-jester` (CC BY 4.0) como referencia de datos reales, pero sin comparar rendimiento con otros modelos.

| Modelo | Parámetros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| touchless-control-model | ~256 k | 1 frame (estática) / 24 frames (dinámica) | 0,99995 / 1,00 (datos sintéticos, sujetos no vistos) | MIT | Hugging Face (eng7mi/touchless-control-model) |
| DynamicGRU (interna, alternativa) | ~90 k solo cabeza dinámica | 24 frames | No disponible | MIT | Código del mismo repo |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Brecha de dominio entre datos sintéticos y reales: una sonda con 48 clips reales del mirror de Jester (CC BY 4.0) solo detectó manos en 18 de 48 clips a la resolución nativa de 176×100, con 3 de 18 ventanas coincidiendo con la etiqueta y flips sistemáticos de dirección en el resto. El rendimiento en capturas reales con webcam no está validado a los mismos niveles que en datos sintéticos.
- Las métricas oficiales (accuracy y macro-F1 superiores a 0,999) son datos declarados por el autor con `verified: false`; deben interpretarse en el contexto del dataset sintético de evaluación.
- Sesgos y restricciones de diseño: entrenado con un 30 % de manos izquierdas y con un único sujeto por frame; no soporta gestos a dos manos ni multitudes de manos.
- Riesgo de falsos positivos en la clase nula: aunque la tasa reportada es 0,0000 con umbrales de 0,60 (estática) y 0,72 (dinámica), en entornos reales con iluminación, oclusiones o resoluciones bajas esa tasa puede degradarse.
- Fuera de alcance: traducción de lengua de signos (la semántica de etiquetas es distinta) y control de dispositivos críticos para la seguridad (medicina, maquinaria industrial).
- La resolución nativa baja de datos reales (176×100 con reescalado 4×) no representa los escenarios típicos de webcam moderna; la validación real debería hacerse con capturas propias antes de desplegar.
- Licencia MIT en pesos y código, con uso comercial permitido sin restricciones adicionales, pero el autor incluye un aviso de fecha 2026 y el repositorio figura sin descargas ni likes, lo que reduce la evidencia de uso en producción.
- Dependencia de MediaPipe para la extracción de landmarks: la calidad de la detección de mano condiciona directamente la del clasificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/touchless-control-model
- Dataset asociado: eng7mi/touchless-control-dataset
- Documentación adicional citada en la model card: DATASET_CARD.md, `docs/assets/confusion_*.png`, `checkpoints/real_data_validation.json`, `scripts/infer_tflite.py`
- Contacto del autor: abodx1234freey@gmail.com
