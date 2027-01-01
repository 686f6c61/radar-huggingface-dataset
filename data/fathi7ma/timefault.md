# Fathi7ma/TimeFault

## Resumen

TimeFault es un modelo de clasificación de series temporales con arquitectura de red convolucional temporal (CNN temporal) muy pequeña, desarrollado por Fathima Yunus (usuario Fathi7ma) como experimento educativo de física aplicada al razonamiento sobre la dirección del tiempo. El modelo estima la dirección de reproducción de movimiento vertical alrededor de un rebote: recibe únicamente coordenadas de trayectoria (ventanas de 13 muestras a 30 Hz centradas en el contacto) y predice si el movimiento es hacia adelante o invertido.

Su relevancia reside en su diseño extremadamente compacto (416 parámetros) y en su mecanismo de decisión asimétrico: la puntuación se obtiene como la diferencia entre la salida de la red para la ventana original y la ventana invertida, lo que garantiza antisimetría. Incluye un umbral de abstención calibrado (2.39817) que permite rechazar casos ambiguos, como rebotes perfectamente elásticos donde no existe evidencia direccional fiable.

El autor lo presenta explícitamente como un experimento educativo con rebotes pasivos, no apto para decisiones forenses ni como prueba de edición de vídeo. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN temporal (dos convoluciones de anchura 3 con 12 y 8 canales, ReLU y capa lineal de lectura) |
| Parametros totales | 416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: ventanas de 13 muestras a 30 Hz centradas en el impacto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo numérico sobre series temporales) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`, idéntico al state dict de `tf.Arrow()`), más `timefault.py` y `model.json` |

## Arquitectura y entrenamiento

La red es una rama compartida formada por dos convoluciones de anchura 3 con 12 y 8 canales de salida respectivamente, activaciones ReLU y una capa lineal de lectura, sumando 416 parámetros. La puntuación se calcula como `f(x) − f(reverse(x))`, de modo que invertir la ventana de entrada cambia el signo de la salida. Las puntuaciones por trayectoria se promedian antes de aplicar el umbral de decisión (2.39817); las puntuaciones son márgenes sin calibrar.

El entrenamiento se realizó sobre 5.000 trayectorias simuladas que generan 13.495 ventanas de impacto, durante 12 épocas con AdamW, tasa de aprendizaje 0.007 y tamaño de lote 256. El umbral de abstención corresponde al percentil 99 de los valores absolutos de las puntuaciones sobre 1.000 trayectorias elásticas separadas. Cada ventana de entrada representa 13 muestras a 30 Hz centradas en el contacto, expresadas como altura sobre el contacto dividida por la altura máxima de la ventana. El seguimiento de objetos y el preprocesado se ejecutan por separado en el navegador; la red solo recibe coordenadas.

## Capacidades

- Clasificación binaria de dirección de reproducción (adelante o invertida) a partir de trayectorias verticales alrededor de un impacto.
- Estimación de dirección por trayectoria: se aceptan ventanas de impacto múltiples y se promedian sus puntuaciones antes de decidir.
- Abstención explícita: emite "Uncertain" cuando la puntuación absoluta media queda por debajo del umbral 2.39817.
- Entrada numérica exclusivamente (coordenadas normalizadas); no procesa píxeles ni vídeo directamente.
- Separación de carriles: el Space que acompaña al modelo rastrea cada objeto en su propio carril, permitiendo vídeos con movimientos simultáneos en direcciones distintas.
- Rechazo de trayectorias sin impactos (no se generan ventanas si no hay contacto).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Demostración educativa de física y simetría temporal: el modelo permite ilustrar en el aula por qué la dirección del tiempo en un rebote elástico es indistinguible, usando el mecanismo de abstención como evidencia cuantitativa.
- Prototipado de pipelines de análisis de trayectorias: sirve como referencia mínima (416 parámetros) para validar un flujo completo de seguimiento, extracción de ventanas alrededor del impacto y clasificación direccional antes de escalar a modelos mayores.
- Detector de inversión en vídeos sintéticos de rebotes: en escenarios controlados con cámara fija y rebotes con pérdida de energía, puede señalar si un clip se ha reproducido al revés, con la salvedad de que no debe usarse como prueba forense.
- Filtro de calidad en conjuntos de datos de física simulada: puede etiquetar automáticamente trayectorias generadas hacia adelante o invertidas en datasets de simulación, ayudando a detectar errores de signo en la generación.
- Componente de un Space interactivo en el navegador: su tamaño reducido y su ejecución con NumPy y PyTorch permiten integrarlo en demos web donde el seguimiento se hace en el cliente y la inferencia es casi instantánea.
- Investigación sobre abstención y calibración de umbrales: el modelo y su `metrics.json` sirven como caso de estudio reproducible de cómo un umbral derivado de datos separados controla la cobertura de decisiones en condiciones ambiguas.

## Benchmarks y rendimiento

| Test simulado | Precisión con elección forzada | Regla simple de altura | Decisiones tras abstención |
|---|---:|---:|---:|
| Pérdida de energía ordinaria | 100% | 100% | 1.500 / 1.500 |
| Pérdida de energía pequeña | 97,0% | 73,4% | 464 / 1.500 |
| Perfectamente elástico | 50,2% | 51,5% | 24 / 1.500 |

La regla de comparación usa las alturas seis fotogramas antes y después del impacto. El resultado con pérdida de energía pequeña exige elección forzada; en la demo el modelo se abstiene en la mayoría de esas trayectorias. En movimiento perfectamente elástico no hay indicio direccional fiable, por lo que la abstención es el comportamiento deseado. El `metrics.json` del repositorio contiene todos los resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; con 416 parámetros en float32 el estado del modelo ocupa unos pocos kilobytes. No se han publicado mediciones de VRAM.
- GPU recomendadas: ninguna en particular; el modelo funciona en CPU sin problema. Cualquier GPU consumer (por ejemplo, una RTX 4090) o incluso un portátil sin GPU dedicada es suficiente.
- Cabe en cualquier GPU consumer y también en dispositivos sin GPU.
- Opciones de despliegue: PyTorch directamente (como en el ejemplo de la model card), con `timefault.py` y `model.json` en la misma carpeta; los pesos también están en `model.safetensors`. El Space usa ejecución en navegador para el seguimiento y la demo. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. Dado el tamaño, la inferencia sobre unas pocas ventanas es trivial, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. Se trata de un experimento de 416 parámetros con un propósito educativo muy específico (dirección temporal en rebotes), sin alternativas directamente equivalentes documentadas en la model card ni en los metadatos.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TimeFault | 416 | no disponible (ventanas de 13 muestras) | ver tabla de benchmarks | no disponible | Hugging Face (repo `Fathi7ma/TimeFault`) |
| Alternativa comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el entrenamiento se basa en trayectorias simuladas, por lo que puede no reflejar condiciones de vídeo real.
- Riesgo de alucinación: no aplica como generación de texto, pero las puntuaciones son márgenes sin calibrar y pueden inducir decisiones erróneas si no se respeta el umbral de abstención.
- Limitaciones de contexto: la entrada debe ser una ventana de 13 muestras a 30 Hz centrada en el contacto, expresada como altura sobre el contacto normalizada por la altura máxima de la ventana; se rechazan trayectorias sin impactos.
- El movimiento de cámara, la oclusión, fuerzas aplicadas y errores de seguimiento pueden invertir la evidencia aparente.
- Los dos ejemplos grabados que ayudaron a desarrollar el tracker no permiten medir generalización.
- Restricciones de licencia: la licencia no está especificada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat importante para producción: el propio autor indica que no debe usarse como prueba de edición ni para decisiones forenses; es un experimento educativo con rebotes pasivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fathi7ma/TimeFault
- Space de la demo (seis rondas): https://huggingface.co/spaces/Fathi7ma/TimeFault
- Dataset de entrenamiento: https://huggingface.co/datasets/Fathi7ma/TimeFault-Bounces
- Notebook de Colab: https://huggingface.co/spaces/Fathi7ma/TimeFault/resolve/main/TimeFault.ipynb?download=true
- Código del navegador: https://huggingface.co/spaces/Fathi7ma/TimeFault/tree/main/src
