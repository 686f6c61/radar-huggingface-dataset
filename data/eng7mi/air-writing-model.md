# eng7mi/air-writing-model

## Resumen

air-writing-model es un clasificador de trazos de escritura en el aire desarrollado por Abdulaziz Mohammed Alqudimi (usuario eng7mi) dentro del proyecto Alqudimi AI Vision Suite. No es un modelo de lenguaje: recibe una trayectoria 2D capturada con MediaPipe Hands, la remuestrea a 64 puntos y normaliza, y devuelve una distribución de probabilidad sobre 26 clases (20 letras latinas derivadas del dataset UCI Character Trajectories y 6 gestos de control sintéticos: swipe_left, swipe_right, swipe_up, swipe_down, circle y v_shape).

El modelo combina dos capas Conv1d con una GRU y una capa lineal final, con un total de 84.410 parámetros, muy por debajo del límite de 2 millones que el propio proyecto se impone. Se publica en PyTorch y ONNX (opset 17, batch dinámico), con licencia MIT y pesos de apenas unos kilobytes. Su relevancia radica en que ofrece un pipeline completo y reproducible para interacción hombre-máquina sin contacto (HCI), con métricas verificables, inferencia en 0,23 ms en ONNX y una ruta clara para integrarse en aplicaciones de escritura aérea.

Los resultados declarados por el autor son una precisión del 99,01% y un macro-F1 de 0,9883 sobre un benchmark controlado de 1.015 muestras, aunque el propio autor advierte que la generalización a escritores no vistos cae al 86,41% en una partición por clusters.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal 1D-CNN + GRU (Conv1d 2→32, Conv1d 32→64, GRU 64→128, Linear 128→26) |
| Parametros totales | 84.410 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 64 puntos (secuencia de 64 x 2) |
| Tipos de cuantizacion | No disponible (se publican pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | ar, en (reconocimiento de caracteres latinos; el árabe no está representado en los datos de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17, batch dinámico); archivos auxiliares labels.json y config.json |

## Arquitectura y entrenamiento

La red procesa secuencias de 64 puntos bidimensionales (x, y) mediante dos capas Conv1d: la primera con 32 canales, kernel 5 y padding 2 seguida de ReLU; la segunda con 64 canales, kernel 3 y padding 1 seguida de ReLU. La salida convolucional entra en una GRU de 128 unidades (batch_first) y termina en una capa lineal de 128 a 26 clases. Se entrenó con CrossEntropyLoss con pesos de clase balanceados y optimizador Adam con tasa de aprendizaje 1e-3. La model card no informa del número de épocas ni de hiperparámetros de regularización.

Los datos de entrenamiento provienen de dos fuentes: el dataset UCI Character Trajectories (2.858 muestras correspondientes a 20 letras latinas, licencia CC BY 4.0) y 3.900 trayectorias sintéticas de gestos (650 por gesto, también CC BY 4.0), generadas por el propio proyecto. El pipeline previo al modelo usa MediaPipe Hands para rastrear la punta del índice (punto 8); detecta el modo pluma cuando la punta del pulgar (4) se aproxima al nudillo del índice (6) o a su punta (8) por debajo de un umbral configurable (0,08 por defecto); cierra el trazo tras 5 fotogramas consecutivos sin pluma; y remuestrea el recorrido a 64 puntos con interpolación lineal y normalización unit-span con inversión del eje y para pasar de coordenadas de imagen a coordenadas de escritura. No se menciona RLHF, DPO ni ningún ajuste posterior al entrenamiento supervisado.

## Capacidades

- Clasificación de trazos de escritura aérea en 26 clases: 20 letras latinas y 6 gestos de control.
- Reconocimiento de trayectos 2D continuos con remuestreo y normalización de escala y posición.
- Integración con MediaPipe Hands para seguimiento de la punta del índice en tiempo real.
- Detección de modo pluma mediante proximidad pulgar-índice, con umbral configurable.
- Segmentación de trazos por ausencia de pluma durante 5 fotogramas consecutivos.
- Inferencia en dos formatos: PyTorch (3,07 ms medios, 3,09 ms p95 por muestra) y ONNX (0,23 ms medios, 0,25 ms p95).
- Batch dinámico en ONNX, adecuado para servir peticiones de distinto tamaño.
- Salida de probabilidades por clase con etiquetas en labels.json.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni modo de pensamiento.

## Casos de uso

- Escritura aérea en tiempo real en aplicaciones de realidad aumentada o VR: el modelo clasifica cada trazo cerrado por MediaPipe en menos de 1 ms en ONNX, lo que permite componer palabras sobre superficies virtuales con latencia imperceptible para el usuario.
- Control gestual sin contacto en entornos sanitarios o industriales: los 6 gestos de control (swipe_left, swipe_right, swipe_up, swipe_down, circle, v_shape) sirven para navegar menús o activar acciones sin tocar pantallas, útil en quirófanos o cadenas de montaje.
- Sistemas de accesibilidad para personas con movilidad reducida: la detección de micro-escritura aérea permite introducir comandos o caracteres latinos sin periféricos físicos, con un modelo de 84.410 parámetros desplegable en hardware modesto.
- Prototipado de interfaces HCI en investigación: el pipeline completo (MediaPipe + remuestreo + clasificador) es reproducible y ligero, lo que facilita la evaluación académica de técnicas de reconocimiento de trazos frente a baseline.
- Integración en aplicaciones de educación infantil de lectoescritura: el reconocimiento de 20 letras latinas permite juegos de trazo aéreo, con la ventaja de que el modelo y el código son abiertos y auditables.
- Firma o sello manuscrito en kioscos: cada trazo se captura, clasifica y puede registrarse junto con la trayectoria normalizada, siendo la inferencia ONNX de 0,23 ms compatible con servidores modestos.
- Automatización de gestos de navegación en pantallas grandes de presentación: los gestos de dirección y el círculo se utilizable para pasar diapositivas o avanzar contenido sin mando, con la advertencia de calibrar el umbral de pluma antes de producción.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card, no verificados por terceros):

| Metrica | Valor |
|---|---|
| Test accuracy (benchmark controlado, 1.015 muestras) | 0,9901 |
| Test macro-F1 | 0,9883 |
| Accuracy en partición por clusters de escritores (640 muestras reservadas) | 0,8641 |
| Diferencia máxima PyTorch vs ONNX | 2,4e-06 (umbral 1e-3) |
| Latencia PyTorch, batch 1 | 3,07 ms medio / 3,09 ms p95 |
| Latencia ONNX, batch 1 | 0,23 ms medio / 0,25 ms p95 |

No se han publicado resultados de benchmarks frente a modelos externos en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 10 MB con pesos float32 en CPU o GPU; el modelo cabe con holgura en cualquier GPU y en la mayoría de CPU actuales.
- GPU recomendadas: no requiere GPU; el cuello de botella real es la captura MediaPipe, no la inferencia. Cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090) ejecuta el modelo sin despeinarse.
- Cabe en consumer GPU: sí, en todas. También en Raspberry Pi 4 y similares usando ONNX.
- Opciones de despliegue: PyTorch (checkpoint .pt), ONNX Runtime (opset 17, batch dinámico), TensorRT o OpenVINO a través de ONNX, y despliegue web con onnxruntime-web. No usa vLLM ni llama.cpp porque no es un LLM.
- Latencia y throughput estimados: 3,07 ms por muestra en PyTorch y 0,23 ms en ONNX con batch 1; el throughput en lote puede escalar linealmente con el tamaño de batch, aunque no se publican mediciones concretas.
- Dependencias adicionales: Python 3.10+, MediaPipe Hands y NumPy; el repo original está en GitHub (ai-vision-suite).

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada con otros clasificadores de escritura aérea como Air-Writing-LM, MMGCN o enfoques basados en Transformers. A modo de referencia estructural, se comparan características del propio modelo frente a alternativas genéricas de la categoría:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| air-writing-model (eng7mi) | 84.410 | 64 puntos 2D | MIT | Hugging Face + GitHub |
| Clasificadores basados en CNN-LSTM para escritura aérea (literatura) | No disponible | No disponible | varia | no disponible |
| Modelos de reconocimiento de trazos con Transformers (literatura) | No disponible | No disponible | varia | no disponible |
| MMGCN u otros enfoques multimodales | No disponible | no disponible | no disponible | no disponible |

No hay cifras de parámetros, contexto ni rendimiento de los comparables en la información disponible; la comparación numérica queda fuera del alcance de esta ficha.

## Limitaciones y advertencias

- Los resultados de precisión y macro-F1 se miden sobre una partición controlada (split estratificado aleatorio), no sobre escritores no vistos. La propia model card informa de una caída al 86,41% en partición por clusters, lo que indica sobreajuste a los escritores del dataset UCI.
- El umbral de modo pluma por defecto (0,08) provoca falsos positivos en posturas de mano abierta: en una imagen real (hand_open_01.jpg) la distancia pulgar-nudillo fue de 0,0489 y pulgar-punta de 0,0743, ambas por debajo del umbral. Se recomienda bajar el umbral a ~0,04 o usar la calibración cuádruple del motor.
- La lengua árabe se declara en los metadatos, pero no está representada en los datos de entrenamiento; el autor señala que la aplicación escribe «مرحبا» mediante la transliteración latina m-a-r-h-a-b-a, lo que supone una limitación importante para usuarios que esperen reconocimiento árabe real.
- El modelo solo clasifica 26 clases cerradas; no genera texto libre ni reconoce palabras o frases completas sin una capa de segmentación y composición externa.
- No se han publicado pesos cuantizados; el usuario debe aplicar su propia cuantización si necesita reducir todavía más el tamaño.
- El pipeline depende de MediaPipe Hands, cuya precisión de detección condiciona el rendimiento real en producción, más allá de las métricas sobre trazos ya extraídos.
- Licencia MIT: uso comercial permitido con atribución, pero los datos de UCI tienen licencia CC BY 4.0 y exigen también atribución.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha; no existeValidación independiente de las métricas declaradas.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de clasificación errónea cuando la trayectoria es ambigua o el gesto es parecido a una letra; no hay sistema de rechazo en la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/air-writing-model
- Dataset asociado: https://huggingface.co/eng7mi/air-writing-dataset
- Código fuente y proyecto completo: https://github.com/Alqudimi/ai-vision-suite
- Dataset UCI Character Trajectories (fuente original): no disponible en la información proporcionada (el autor lo enlaza desde el repositorio)
- Métricas crudas del autor: carpeta metrics/ dentro del repositorio de Hugging Face
- Citación BibTeX: Alqudimi, Abdulaziz Mohammed (2026), Air Writing Recognition (model) — Alqudimi AI Vision Suite, https://huggingface.co/eng7mi/air-writing-model
