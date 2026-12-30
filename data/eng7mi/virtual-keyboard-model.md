# eng7mi/virtual-keyboard-model

## Resumen

`eng7mi/virtual-keyboard-model` es un clasificador MLP de parámetros mínimos (2.978 pesos) diseñado para detectar el gesto de "pinch" (contacto entre la punta del pulgar y la del índice) a partir de 12 características geométricas derivadas de los 21 puntos de mano de MediaPipe Hands. Lo desarrolla eng7mi dentro del proyecto `ai-vision-suite`, cuyo objetivo es construir un teclado virtual controlado por gestos para aplicaciones de accesibilidad, entornos con higiene exigente, juegos y presentaciones.

El problema que resuelve es el paso de decisión de bajo nivel en una tubería de interacción mano-ordenador: dado un vector de 12 distancias y ángulos normalizados por el tamaño de la palma, distingue entre "pinch" (pulsación de tecla) y no-pinch (mano abierta, gesto de señal, puño cerrado o un "hover" en el que ambas puntas se acercan sin tocarse). Su reducido tamaño permite ejecutarlo en CPU en menos de 0,07 ms por fotograma, lo que lo hace viable en tiempo real incluso en hardware modesto.

Es relevante por su enfoque de ingeniería: en lugar de un modelo de visión grande, combina un extractor determinista de características (MediaPipe) con un clasificador probado bajo un estricto control de error (3.600 muestras de test, macro-F1 de 0,9991) y con artefactos ONNX y PyTorch exportados. El repositorio pesa 0,0 GB y las descargas y likes registrados son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptron multicapa): Linear 12→64 + ReLU, Linear 64→32 + ReLU, Linear 32→2 |
| Parametros totales | 2.978 (limite hardcodeado de 200.000 en codigo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; la entrada es un vector fijo de 12 features por fotograma |
| Tipos de cuantizacion | No disponible; exportado en PyTorch y ONNX (probado con onnxruntime) |
| Idiomas soportados | ar, en (referido a las cadenas configuradas de la simulación, no a un modelo de lenguaje) |
| Licencia | MIT segun la model card y los metadatos de Hugging Face; la model card indica además CC BY 4.0 para los pesos y el dataset, con atribución |
| Formato de pesos | PyTorch y ONNX |
| Entrada | Vector float32 de longitud 12 (feature names documentados en `config.json`) |
| Salida | Logits de longitud 2: `[not_pinch, pinch]`; probabilidad = softmax(logits)[1] |
| Pipeline Hugging Face | No disponible |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura es un perceptrón multicapa deliberadamente diminuto: tres capas lineales (12→64, 64→32 y 32→2) con activación ReLU entre ellas. Cada una de las 12 entradas es una distancia o un ángulo calculados en el plano (x, y) entre puntos de la mano de MediaPipe, normalizados por la distancia muñeca–MCP del dedo corazón (`d(0, 9)`). El cuarto canal (z) se excluye explícitamente por su nivel de ruido. El índice 1 de la salida corresponde a la clase `pinch`.

El entrenamiento usó un dataset procedente de un generador procedural propio (24.000 muestras, partición estratificada 70/15/15 por par clase×pose) con 12 epochs, CrossEntropy, optimizador Adam (learning rate 0,002, weight decay 1e-4), parada temprana sobre macro-F1 de validación (mejor epoch 6) y semilla fija 42. El coste de entrenamiento reportado es de 11,36 s sobre 2 vCPU. La composición del dataset es un 35 % de pinch, 24 % mano abierta, 12 % señal, 10 % puño cerrado y 19 % negativos difíciles de tipo "hover".

Una innovación destacable es el control de estado que acompaña al clasificador: el modelo solo devuelve probabilidad, y la decisión de pulsación real la gestiona una máquina de estados exportada en `config.json` con parámetros de umbral (`confidence_threshold` 0,90), debounce (`debounce_frames` 2), cooldown (350 ms), `release_confidence` 0,50, supresión de movimiento (`travel_suppression_ms` 150 ms) y un modo alternativo `dwell` de 12 fotogramas. También se exige compatibilidad numérica entre PyTorch y ONNX (diferencia máxima ≤ 1e-3; la medición reportada es 9,54e-07).

## Capacidades

- Clasificación binaria de gesto de pinch a partir de geometría de mano (12 features).
- Extracción determinista de features desde los 21 keypoints de MediaPipe Hands (la tubería completa está en el proyecto `virtual_keyboard`, no en el repo de pesos).
- Soporte de inferencia en ONNX Runtime (CPUExecutionProvider) y PyTorch.
- Integración con una máquina de estados probada para convertir probabilidad en pulsaciones de tecla estables (debounce, cooldown, supresión de movimiento, modo dwell).
- Robustez frente a escala del usuario gracias a la normalización por tamaño de palma.
- Soporte multi-idioma en la simulación de teclado (20 frases árabe/inglés, CER = 0).
- No dispone de tool calling, agentes, razonamiento de múltiples pasos ni modalidades distintas de la geometría de mano.

## Casos de uso

- Accesibilidad para personas con movilidad reducida: el modelo convierte gestos de pinch en pulsaciones de teclado, y su arquitectura de 2.978 parámetros permite ejecutarlo en CPU a 0,0665 ms por fotograma, lo que da margen para procesar tracking y vídeo en paralelo en equipos modestos.
- Entornos quirúrgicos o de laboratorio: sustituye teclados físicos por gestos sin contacto. El modo `dwell` de 12 fotogramas proporciona una alternativa sin pinch cuando llevar guantes impide el gesto preciso.
- Aplicaciones de defensa frente a activaciones involuntarias: la máquina de estados atenúa las pulsaciones en movimiento (150 ms de supresión de travel) y aplica cooldown de 350 ms, reduciendo los falsos positivos en uso continuo.
- Kioscos interactivos y presentaciones: los eventos de pinch se traducen en «clic» sobre botones virtuales proyectados; el modelo trabaja a 10 KHz de throughput de inferencia y deja casi todo el presupuesto de cómputo al tracking.
- Investigación en HCI: extractor + MLP + máquina de estados forman una base reproducible para estudiar latencias y tasas de error de diferentes configuraciones de umbral y debounce.
- Prototipado de juegos controlados por gesto: la salida ONNX se integra fácilmente en un pipeline de visión; el modelo añade poca complejidad y la interfaz de 12 features permite reentrenar con muestras de un usuario concreto.
- Punto de partida para fine-tuning personalizado: la model card sugiere recoger unos cientos de ejemplos reales por usuario para mejorar la generalización; el pequeño tamaño del MLP permite reentrenarlo en segundos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados externamente):

| Muestra | Metrica | Valor |
|---|---|---|
| Test accuracy (3.600 muestras) | accuracy | 0,9992 |
| Test macro-F1 | macro_f1 | 0,9991 |
| Matriz de confusion (test) | [[TV, FP], [FN, TV]] | [[2338, 2], [1, 1259]] |
| Simulacion con 680 pulsaciones (20 frases ar/en) | recall / CER | 1,000 / 0 |
| Simulacion con 58 pinches incidentales (falsos positivos) | tasa de falsos positivos | 0,0 % |
| Paridad PyTorch/ONNX | diferencia maxima | 9,54e-07 |
| Inferencia ONNX (batch 1) | latencia p50 | 0,0088 ms |
| Linea completa del fotograma (features + inferencia + calibracion + layout + máquina de estados) | latencia media | 0,0665 ms |
| Smoke test sobre dos imagenes reales de mano abierta | confianza en `not_pinch` | 1,000000 y 0,993779 |

Las métricas se han obtenido sobre el dataset sintético del propio proyecto. No constan comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: confirmada como modo de ejecución (onnxruntime con `CPUExecutionProvider`); 0,0088 ms p50 en batch 1 para ONNX.
- VRAM y memoria: el MLP ocupa 2.978 parámetros (kilobytes), por lo que no requiere memoria relevante. El consumo sí depende del tracker de MediaPipe y del bucle de captura de cámara.
- GPU: no se recomienda ni se documenta su uso; el modelo no lo necesita. Con MediaPipe Hand Landmarker en ejecución pueden usarse cuadros integrados o GPUs de consumo para el streaming de vídeo.
- Despliegue: ONNX Runtime como opción principal, PyTorch para entrenamiento o fine-tuning. No se documenta soporte de vLLM, TGI, llama.cpp ni Ollama (son herramientas para LLM y aquí no aplican).
- Latencia y throughput: 0,0088 ms p50 de inferencia ONNX; 0,0665 ms de media en el pipeline completo del fotograma; entrenamiento en 11,36 s sobre 2 vCPU.

## Comparativa con modelos similares

| Aspecto | eng7mi/virtual-keyboard-model | MediaPipe Gesture Recognizer | Clasificacion de pinches con Vision Transformer (modelos generales de visión) |
|---|---|---|---|
| Parametros | 2.978 | Modelo CNN preentrenado de MediaPipe (tamaño no detallado en la documentación del repo) | Típicamente millones (100M+) |
| Contexto / entrada | Vector 12-D por fotograma | Imagen/vídeo del flujo de cámara | Fotogramas RGB |
| Latencia | 0,0088 ms ONNX CPU | Depende del pipeline de tracking y landmarks | Mayor, requiere GPU en la mayoría de los casos |
| Licencia | MIT / CC BY 4.0 según la model card | Apache 2.0 (MediaPipe) | Variada |
| Disponibilidad | PyTorch y ONNX en Hugging Face | MediaPipe oficial | Repositorios de terceros |

Los modelos de visión general solo se citan como referencia de tamaño y latencia; no se han publicado comparativas de precisión en la información disponible. No se han encontrado modelos equivalentes específicos de detección de pinch en la información proporcionada.

## Limitaciones y advertencias

- Dominio sintético: el entrenamiento se realizó sobre un cuerpo procedimental; la generalización a manos reales depende de la normalización por tamaño de palma y de la calibración de los cuatro ángulos por usuario. El propio autor recomienda recoger unos cientos de muestras reales por usuario y aplicar fine-tuning antes de un despliegue serio.
- Configuración frontal: la coordenada z está excluida, por lo que las tomas laterales o muy inclinadas quedan fuera del diseño.
- Sin validación independiente: las métricas del repo son sintéticas y no verificadas; el smoke test real se limita a dos imágenes de mano abierta.
- No es un modelo de lenguaje ni de visión general: no genera texto, no procesa imágenes y no admite tool calling ni razonamiento multi-paso.
- Licencia heterogénea: los metadatos de Hugging Face declaran MIT, mientras que la model card indica CC BY 4.0 para los pesos y el dataset (con atribución) y MIT para el código del proyecto. Conviene revisar `docs/LICENSES.md` en el proyecto antes de un uso comercial.
- Uso previsto restringido por el autor: interfaz alternativa de entrada. No se recomienda para aplicaciones médicas ni en sistemas críticos de seguridad.
- Privacidad: no almacena imágenes ni landmarks, solo procesa el vector de 12 características; esta afirmación es del autor y no está auditada.
- Repositorio con 0 descargas y 0 likes en el momento del análisis; no hay comunidad ni problemas conocidos documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/virtual-keyboard-model
- Dataset declarado: eng7mi/virtual-keyboard-dataset (referenciado desde la model card; no se ha incluido URL directa en la información disponible)
- Proyecto `ai-vision-suite` y rutas internas mencionadas en la model card: `docs/DATASET_CARD.md`, `docs/EVALUATION.md`, `docs/LICENSES.md`, `src/virtual_keyboard/engine.py`, `state_machine.py`, `artifacts/metrics/`, `config.json`, `model.onnx`
- No se han encontrado papers, blogs ni demos externos en la información disponible.
