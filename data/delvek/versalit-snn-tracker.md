# delvek/versalit-snn-tracker

## Resumen

Versalit SNN-Tracker es un pipeline de visión artificial orientado al seguimiento de objetos múltiples (multi-object tracking) sobre flujos de eventos generados por una cámara neuromórfica simulada (DVS). Lo desarrolla Delvek de Sousa, ingeniero de IA e investigador de la UFPA, dentro del proyecto Versalit. Su particularidad es que prescinde por completo de una CNN de detección: la detección es puramente geométrica (aglomerados densos de eventos), el rastreo se resuelve con un filtro de Kalman escrito desde cero y la clasificación de cada objeto rastreado la realiza una red neuronal de impulsos (SNN) de 595.412 parámetros.

El modelo no es un LLM ni un transformer generativo, sino un sistema de detección y clasificación de objetos en vídeo. El pipeline convierte vídeo convencional en eventos ON/OFF mediante un simulador DVS, detecta regiones densas de eventos, asigna identificadores estables mediante Kalman y clasifica cada recorte 2×48×48 en cuatro clases: persona, coche, bicicleta y camión/autobús. El clasificador SNN opera con 10 pasos de tiempo y voto por mayoría sobre los últimos 15 fotogramas.

Es relevante por su enfoque de eficiencia energética inspirado en hardware neuromórfico: solo lo que se mueve genera cómputo, y la detección no requiere entrenamiento. Está publicado bajo licencia Apache-2.0 y el repositorio incluye el código completo del pipeline, los scripts de recolección de datos y los pesos entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: simulador DVS + detección geométrica por componentes conectados + filtro de Kalman + SNN convolucional con neuronas LIF |
| Parametros totales | 595.412 (solo el clasificador SNN; detección y rastreo no tienen parámetros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa flujos de vídeo fotograma a fotograma con 10 pasos de tiempo por recorte |
| Tipos de cuantizacion | No disponible (pesos en PyTorch nativo, `blob_snn.pt`) |
| Idiomas soportados | Portugués (pt), inglés (en) — a efectos de documentación y etiquetas; el modelo procesa vídeo, no texto |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`checkpoints/blob_snn.pt`) |

## Arquitectura y entrenamiento

El sistema se compone de cuatro etapas encadenadas. Primero, un simulador de cámara de eventos (DVS) convierte el vídeo en un flujo de eventos ON/OFF basado en el contraste en log-intensidad con referencia adaptativa. Segundo, la detección aplica dilatación morfológica, componentes conectados y un filtro de densidad para producir cajas delimitadoras, sin ninguna red neuronal. Tercero, un filtro de Kalman con estado [x, y, vx, vy] y asociación voraz por centroide predicho mantiene las identidades de las pistas. Cuarto, una SNN clasifica el recorte de eventos 2×48×48 de cada pista.

La SNN consta de dos convoluciones con neuronas LIF (leaky integrate-and-fire), una capa densa de 128 neuronas y una salida que acumula potencial durante 10 pasos de tiempo, entrenada con gradiente sustituto en PyTorch puro. El entrenamiento se realizó sobre 2.880 recortes (720 por clase) extraídos automáticamente de vídeos públicos de YouTube mediante `yt-dlp`, usando los primeros 40 segundos y guardando el mayor aglomerado de eventos de cada fotograma. No se menciona uso de RLHF ni DPO (no aplica a este dominio). Las etiquetas son débiles: cada recorte hereda la clase de la búsqueda que trajo el vídeo, sin anotación manual.

## Capacidades

- Detección de objetos en movimiento sin CNN de detección, mediante agrupamiento espacial de eventos.
- Seguimiento multi-objeto con identidades estables mediante filtro de Kalman y asociación por centroide.
- Clasificación en cuatro clases: persona, coche, bicicleta y camión/autobús.
- Conteo de objetos por cruce de línea con margen y por sentido.
- Procesamiento de flujos de eventos neuromórficos (DVS simulada).
- Voto por mayoría sobre los últimos 15 fotogramas para estabilizar la clase de cada pista.
- Eficiencia computacional: los objetos estáticos no generan eventos ni consumen procesamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica (procesa vídeo, no texto).

## Casos de uso

- **Aforo y conteo de peatones en espacios públicos**: con cámara fija, el pipeline detecta personas en movimiento, las rastrea con ID estable y cuenta cruces de línea por sentido, adecuado para control de aforo en estaciones o recintos.
- **Análisis de tráfico urbano**: clasificación de coches, bicicletas y camiones/autobuses en intersecciones con cámara fija, permitiendo estadísticas de flujo vehicular por carril y sentido sin necesidad de un detector CNN entrenado.
- **Vigilancia de bajo consumo en dispositivos embebidos**: al activarse solo con movimiento y emplear una SNN de 595K parámetros, es viable en hardware de borde o plataformas neuromórficas donde una CNN convencional resultaría costosa.
- **Monitorización de carriles bici**: conteo y clasificación de ciclistas frente a otros vehículos en infraestructura ciclista con cámara estática, útil para planificación urbana.
- **Investigación en visión neuromórfica**: base reproducible para experimentar con simuladores DVS, SNN con gradiente sustituto y filtros de Kalman, con código completo y scripts de entrenamiento incluidos.
- **Prototipado de sistemas de conteo en retail o accesos**: detección de personas que cruzan una línea en entradas de establecimientos con cámara fija, aprovechando el panel de estadísticas incluido en la demo.

## Benchmarks y rendimiento

Resultados del clasificador SNN sobre un split aleatorio del 20% de los 2.880 recortes (576 de test):

| Clase | Acierto |
|---|---|
| Persona | 90,2% |
| Coche | 93,3% |
| Bicicleta | 90,9% |
| Camión/autobús | 75,9% |
| **General** | **87,2%** |

Advertencia del autor: el split es por recorte y no por vídeo, por lo que recortes del mismo vídeo aparecen en entrenamiento y test; además, la época guardada es la de mejor accuracy sobre ese mismo test. El número es optimista para vídeos nuevos. El error más frecuente es confundir camión/autobús con bicicleta (23 de los 162 casos de test). No se han publicado resultados de benchmarks de detección o rastreo (métricas MOTA, IDF1, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el clasificador tiene 595.412 parámetros (del orden de unos pocos MB en FP32), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el pipeline.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050 en adelante sin problema).
- Opciones de despliegue: PyTorch nativo (única vía documentada); no se mencionan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplican).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de alternativas equivalentes documentadas en la información proporcionada. Como referencia cualitativa, el enfoque se diferencia de detectores CNN convencionales (YOLO, Faster R-CNN) en que no requiere entrenamiento para la detección y opera sobre eventos en lugar de píxeles, y de trackers como SORT o DeepSORT en que sustituye la etapa de apariencia por una SNN.

| Modelo | Detección | Rastreo | Clasificación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versalit SNN-Tracker | Geométrica (sin red) | Kalman desde cero | SNN 595K params | Apache-2.0 | Hugging Face |
| YOLO + DeepSORT | CNN entrenada | Kalman + apariencia | CNN | Varía | Amplia |
| SORT | CNN externa | Kalman | No incluye | MIT | Amplia |

## Limitaciones y advertencias

- **Requiere cámara fija**: con cámara en movimiento todo el escenario genera eventos y la detección geométrica deja de funcionar.
- Los objetos parados desaparecen (no generan eventos); el filtro de Kalman mantiene la pista unos fotogramas, no indefinidamente.
- Objetos solapados o pegados se fusionan en un único aglomerado.
- La clase camión/autobús es la más débil (75,9%) y se confunde con bicicleta.
- La DVS es simulada a partir de vídeo convencional; con una cámara de eventos real la calibración cambiaría.
- Etiquetas débiles derivadas de búsquedas de vídeo, sin anotación manual.
- Split de evaluación por recorte y no por vídeo, con selección de época sobre el test: la accuracy de 87,2% es optimista para vídeos nuevos.
- Riesgo de alucinación: no aplica a este dominio; el riesgo equivalente es la clasificación errónea o la pérdida de pistas.
- Licencia Apache-2.0 permite uso comercial, pero los vídeos de entrenamiento no se redistribuyen y su uso debe verificar los términos de cada fuente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delvek/versalit-snn-tracker
- Página del modelo con explicación completa: https://versalit.ia.br/modelos/snn-tracker.html
- Modelos abiertos de Versalit: https://versalit.ia.br/modelos/
- Repositorio de código (incluido en el propio repo de Hugging Face): https://huggingface.co/delvek/versalit-snn-tracker/tree/main/src
- Pesos del clasificador: https://huggingface.co/delvek/versalit-snn-tracker/tree/main/checkpoints
