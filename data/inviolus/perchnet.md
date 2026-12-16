# inviolus/PerchNet

## Resumen

PerchNet es un modelo de segmentación de imagen TinyML desarrollado por inviolus, diseñado para funcionar en microcontroladores ESP32-P4 y ESP32-S3 integrados en drones. Su tarea es identificar zonas de aterrizaje seguras a partir de una imagen cenital (nadir) de 160x160 píxeles RGB y un vector de metadatos solares y de altitud de 5 dimensiones, produciendo un mapa de seguridad de 40x40 celdas con tres clases: suelo seguro, obstáculo (roca o arbusto) y peligro por sombra o pendiente. El modelo se enmarca en la plataforma de relay autónomo de búsqueda y rescate Mother V5.

La relevancia de PerchNet radica en su tamaño extremadamente reducido: entre 33,5 y 47,3 KB en cuantización completa INT8, con 9.995 a 18.395 parámetros, lo que permite inferencia local en microcontroladores sin depender de conectividad ni de cómputo en la nube. Emplea exclusivamente operadores nativos de `esp-tflite-micro` (CONV_2D, DEPTHWISE_CONV_2D, RESIZE_NEAREST_NEIGHBOR, CONCATENATION, FULLY_CONNECTED, LOGISTIC, MUL, ADD), lo que garantiza compatibilidad directa con el runtime de TensorFlow Lite Micro en ESP32.

La versión v0.1 se distribuye en tres variantes: PerchNet-FiLM para ESP32-P4 con modulación FiLM basada en el vector solar, PerchNet-Nano para nodos de cámara 360° en ESP32-S3, y PerchNet-Baseline como ablación sin FiLM. El autor advierte explícitamente de que los modelos no están certificados para vuelo hasta ser validados con vídeo real etiquetado de zonas de aterrizaje nadir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de segmentación densa (conv + depthwise conv + FiLM en variante FiLM) |
| Parametros totales | 18.395 (FiLM), 9.995 (Nano), 14.251 (Baseline) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada 160x160x3 RGB + vector 5D) |
| Tipos de cuantizacion | Full INT8 (entrada, pesos y salida) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | TFLite (`.tflite`, INT8 estático, batch=1) |

## Arquitectura y entrenamiento

PerchNet es una red convolucional ligera para segmentación densa con salida de 40x40x3 logits. La variante FiLM incorpora modulación Feature-wise Linear Modulation condicionada por un vector de 5 dimensiones que codifica azimut solar, elevación solar y altitud normalizada (`clip(alt_m/15, 0, 1)`). Esta modulación permite que el modelo ajuste sus estimaciones de peligro por sombra según la geometría solar real. La variante Nano reduce parámetros a 9.995 para caber en ESP32-S3, y la Baseline elimina la rama FiLM como ablación de control.

El entrenamiento se realizó sobre texturas aéreas reales de terreno mediterráneo y kárstico procedentes de los conjuntos HERIDAL, SARD y Serbia (5.542 fotos) con una partición estricta 70/15/15 a nivel de imagen para evitar fuga de datos. Sobre esas texturas se generaron obstáculos 3D y sombras direccionales mediante ray-casting físico con la relación `L = H / tan(el)`, junto con negativos duros (parches de suelo oscuro o nubes etiquetados como seguros, y rocas sin sombra en días nublados etiquetados como obstáculo). No se menciona uso de RLHF ni DPO, al tratarse de un modelo de visión supervisado.

## Capacidades

- Segmentación semántica de imagen nadir en tres clases: suelo seguro, obstáculo (roca o arbusto) y peligro por sombra o pendiente.
- Salida de mapa de seguridad de 40x40 celdas a partir de entrada de 160x160x3 RGB.
- Condicionamiento por metadatos solares y de altitud (variantes FiLM y Nano): el modelo modula activamente la estimación de peligro según elevación solar y altitud.
- Inferencia 100% INT8 con operadores nativos de `esp-tflite-micro`, sin operadores personalizados.
- Ejecución en microcontroladores ESP32-P4 y ESP32-S3 con tamaño de modelo inferior a 50 KB.
- Recomendación implícita de zona de aterrizaje 4x4 a partir del mapa de seguridad (precisión reportada del 99,0-100% en el conjunto de test sintético).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Aterrizaje autónomo de drones de búsqueda y rescate: el modelo procesa el fotograma nadir en el propio ESP32-P4 del dron y genera un mapa de seguridad de 40x40 celdas que el planificador de trayectoria usa para seleccionar una zona de aterrizaje 4x4 segura durante la aproximación final a 10-15 m AGL.
- Nodos de cámara 360° en enjambre: la variante Nano (33,5 KB) cabe en ESP32-S3 y permite que cada nodo evalúe localmente su sector sin transmitir vídeo al nodo central, reduciendo ancho de banda y latencia en redes de relay.
- Detección de peligros por sombra en terrenos kársticos: la modulación FiLM ajusta la clasificación de sombras según la elevación solar real, evitando falsos seguros en días de sol bajo donde las sombras alargadas ocultan grietas o desniveles.
- Validación previa al despliegue en simulación: el modelo puede ejecutarse en Python con el intérprete TFLite para probar mapas de seguridad sobre fotos aéreas etiquetadas antes de flashear el firmware en el microcontrolador.
- Integración en pipelines de firmware TinyML: al usar solo operadores nativos de `esp-tflite-micro`, el modelo se integra directamente en proyectos ESP-IDF sin necesidad de portar kernels personalizados.
- Ablación y estudio de sensibilidad solar: la variante Baseline sin FiLM sirve como control experimental para cuantificar cuánto aporta el condicionamiento solar en la reducción de falsos seguros.
- Monitorización de zonas de aterrizaje en operaciones de emergencia: el mapa de seguridad puede registrarse junto con la telemetría para revisar a posteriori por qué el dron eligió una zona concreta.

## Benchmarks y rendimiento

Datos publicados en la model card, evaluados sobre un conjunto de test sintético de 300 escenas con sombras generadas por ray-casting:

| Modelo | Tamano INT8 | Parametros | Epocas | mIoU INT8 (3 clases) | Recall de peligro | Falso seguro critico | Precision pad 4x4 |
|---|---:|---:|---:|---:|---:|---:|---:|
| PerchNet-FiLM | 47,3 KB | 18.395 | 35 | 67,4% | 85,5% | 14,49% | 99,3% (298/300) |
| PerchNet-Nano | 33,5 KB | 9.995 | 33 | 58,4% | 89,0% | 11,04% | 99,0% (297/300) |
| PerchNet-Baseline | 39,3 KB | 14.251 | 154 | 78,9% | 91,5% | 8,46% | 100,0% (300/300) |

Prueba de sensibilidad al ángulo solar (escenas con `el=15°`, comparando vector verdadero frente a vector corrupto `el=60°`):

| Modelo | Meta verdadera (Recall / Falso seguro) | Meta corrupta (Recall / Falso seguro) | Sensibilidad FiLM |
|---|---|---|---|
| PerchNet-Baseline | 94,2% / 5,76% | 94,2% / 5,76% | 0,0 pts (ciego al sol) |
| PerchNet-FiLM | 91,6% / 8,39% | 78,5% / 21,53% | -13,1 pts recall / 2,6x falso seguro |
| PerchNet-Nano | 95,3% / 4,75% | 86,3% / 13,69% | -9,0 pts recall / 2,9x falso seguro |

La caída de cuantización float32 a INT8 reportada es inferior a 0,6 puntos en todos los modelos. No se han publicado resultados sobre vídeo real etiquetado de aterrizaje.

## Requisitos de hardware

- VRAM/RAM: no aplica GPU; el modelo ocupa entre 33,5 y 47,3 KB en INT8, más buffers de activación de `esp-tflite-micro` (no cuantificados en la información disponible).
- Microcontroladores objetivo: ESP32-P4 (variante FiLM) y ESP32-S3 (variante Nano).
- GPU recomendadas: no aplica para despliegue; para entrenamiento o evaluación en Python se usa el intérprete TFLite sobre CPU.
- Cabe en consumer GPU: no aplica; el modelo está pensado para microcontroladores.
- Opciones de despliegue: `esp-tflite-micro` en firmware ESP-IDF; intérprete TFLite de TensorFlow en Python para pruebas; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión TFLite).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Las tres variantes de PerchNet (FiLM, Nano y Baseline) se comparan entre sí en la tabla de benchmarks anterior, pero no se ofrecen alternativas externas de segmentación TinyML para drones con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El autor indica explícitamente que los modelos v0.1 no están certificados para vuelo hasta ser validados con vídeo real etiquetado de zonas de aterrizaje nadir.
- Las métricas publicadas proceden de un conjunto de test sintético de 300 escenas con sombras generadas por ray-casting, no de vuelos reales.
- La tasa de falso seguro crítico es elevada en las variantes FiLM (14,49%) y Nano (11,04%), lo que implica riesgo de clasificar como segura una zona peligrosa.
- Las variantes FiLM y Nano se entrenaron solo 33-35 épocas (checkpoints de convergencia rápida); la Baseline con 154 épocas obtiene mejor mIoU (78,9% frente a 67,4% y 58,4%).
- La variante Baseline es ciega al ángulo solar (sensibilidad FiLM de 0,0 puntos), por lo que no debe usarse en escenarios con sombras direccionales variables.
- El modelo está entrenado sobre texturas mediterráneas y kársticas (HERIDAL, SARD, Serbia); su generalización a otros biomas o tipos de terreno no está verificada.
- La entrada está fija a 160x160x3 RGB y batch=1; no admite resoluciones superiores ni procesamiento por lotes.
- Licencia MIT: permite uso comercial sin restricciones, pero no exime de la responsabilidad de validar el modelo antes de usarlo en operaciones reales de vuelo.
- No dispone de mecanismos de abstención ni de estimación de incertidumbre; el mapa de seguridad se emite siempre con tres clases.

## Enlaces

- Hugging Face: https://huggingface.co/inviolus/PerchNet
- Repositorio del modelo (archivos `.tflite` y `config.json`): https://huggingface.co/inviolus/PerchNet/tree/main
- Overlays cualitativos: https://huggingface.co/inviolus/PerchNet/tree/main/overlays
- Conjuntos de datos citados: HERIDAL, SARD y Serbia (enlaces no proporcionados en la información disponible)
- Documentación de `esp-tflite-micro`: no disponible en la información proporcionada
